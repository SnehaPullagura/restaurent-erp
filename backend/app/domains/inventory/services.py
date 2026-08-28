from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import BadRequestException, NotFoundException
from app.domains.inventory.models import StockBalance, StockLedgerEntry, Warehouse, WastageRecord
from app.domains.inventory.schemas import StockAdjustmentRequest, WarehouseCreate, WastageRecordCreate
from app.domains.orders.models import Order, OrderItem
from app.domains.recipes.models import Ingredient, Recipe, RecipeItem


class InventoryService:
    @staticmethod
    async def create_warehouse(db: AsyncSession, data: WarehouseCreate) -> Warehouse:
        warehouse = Warehouse(
            branch_id=data.branch_id,
            name=data.name,
            code=data.code.upper(),
            is_primary=data.is_primary,
            is_active=data.is_active,
        )
        db.add(warehouse)
        await db.commit()
        await db.refresh(warehouse)
        return warehouse

    @staticmethod
    async def list_warehouses(db: AsyncSession, branch_id: str) -> List[Warehouse]:
        query = select(Warehouse).where(Warehouse.branch_id == branch_id, Warehouse.is_deleted == False)
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def record_movement(
        db: AsyncSession,
        warehouse_id: str,
        ingredient_id: str,
        movement_type: str,
        quantity_change: float,
        unit_cost: float = 0.0,
        reference_type: Optional[str] = None,
        reference_id: Optional[str] = None,
        recorded_by_id: Optional[str] = None,
        notes: Optional[str] = None,
    ) -> StockLedgerEntry:
        """Atomic stock ledger transaction and balance update."""
        # Find or initialize stock balance
        bal_query = select(StockBalance).where(
            StockBalance.warehouse_id == warehouse_id, StockBalance.ingredient_id == ingredient_id
        )
        bal_res = await db.execute(bal_query)
        balance = bal_res.scalar_one_or_none()

        if not balance:
            # Look up ingredient to get primary unit
            ing_res = await db.execute(select(Ingredient).where(Ingredient.id == ingredient_id))
            ing = ing_res.scalar_one_or_none()
            unit_str = ing.primary_unit if ing else "UNIT"
            if unit_cost == 0.0 and ing:
                unit_cost = ing.standard_cost

            balance = StockBalance(
                warehouse_id=warehouse_id,
                ingredient_id=ingredient_id,
                current_quantity=0.0,
                unit=unit_str,
                total_valuation_amount=0.0,
            )
            db.add(balance)
            await db.flush()

        current_qty = balance.current_quantity
        new_qty = round(current_qty + quantity_change, 3)

        # Update balance
        balance.current_quantity = new_qty
        balance.total_valuation_amount = max(0.0, round(new_qty * unit_cost, 2))

        # Create immutable ledger entry
        ledger_entry = StockLedgerEntry(
            warehouse_id=warehouse_id,
            ingredient_id=ingredient_id,
            movement_type=movement_type,
            quantity_change=quantity_change,
            balance_after=new_qty,
            unit_cost=unit_cost,
            total_cost=round(abs(quantity_change) * unit_cost, 2),
            reference_type=reference_type,
            reference_id=reference_id,
            recorded_by_id=recorded_by_id,
            notes=notes,
        )
        db.add(ledger_entry)
        await db.commit()
        await db.refresh(ledger_entry)
        return ledger_entry

    @staticmethod
    async def list_stock_balances(db: AsyncSession, branch_id: str) -> List[StockBalance]:
        query = (
            select(StockBalance)
            .join(Warehouse, Warehouse.id == StockBalance.warehouse_id)
            .options(selectinload(StockBalance.ingredient))
            .where(Warehouse.branch_id == branch_id)
        )
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def list_ledger_entries(db: AsyncSession, branch_id: str) -> List[StockLedgerEntry]:
        query = (
            select(StockLedgerEntry)
            .join(Warehouse, Warehouse.id == StockLedgerEntry.warehouse_id)
            .options(selectinload(StockLedgerEntry.ingredient))
            .where(Warehouse.branch_id == branch_id)
            .order_by(StockLedgerEntry.created_at.desc())
        )
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def record_wastage(db: AsyncSession, data: WastageRecordCreate, user_id: Optional[str] = None) -> WastageRecord:
        # Get ingredient cost
        ing_res = await db.execute(select(Ingredient).where(Ingredient.id == data.ingredient_id))
        ing = ing_res.scalar_one_or_none()
        unit_cost = ing.standard_cost if ing else 0.0
        total_loss_cost = round(data.quantity * unit_cost, 2)

        wastage = WastageRecord(
            branch_id=data.branch_id,
            warehouse_id=data.warehouse_id,
            ingredient_id=data.ingredient_id,
            quantity=data.quantity,
            unit=data.unit,
            total_cost=total_loss_cost,
            reason=data.reason,
            reported_by_id=user_id,
            approved_by_id=user_id,
            investigation_notes=data.investigation_notes,
            status="APPROVED",
        )
        db.add(wastage)
        await db.flush()

        # Write negative movement to stock ledger
        await InventoryService.record_movement(
            db=db,
            warehouse_id=data.warehouse_id,
            ingredient_id=data.ingredient_id,
            movement_type="WASTAGE",
            quantity_change=-abs(data.quantity),
            unit_cost=unit_cost,
            reference_type="WASTAGE_RECORD",
            reference_id=wastage.id,
            recorded_by_id=user_id,
            notes=f"Wastage reason: {data.reason}",
        )

        query = select(WastageRecord).options(selectinload(WastageRecord.ingredient)).where(WastageRecord.id == wastage.id)
        res = await db.execute(query)
        return res.scalar_one()

    @staticmethod
    async def deplete_order_inventory(db: AsyncSession, order_id: str) -> None:
        """Auto-deplete stock for all order items according to active recipes."""
        order_query = select(Order).options(selectinload(Order.items)).where(Order.id == order_id)
        order_res = await db.execute(order_query)
        order = order_res.scalar_one_or_none()
        if not order:
            return

        # Find primary warehouse for branch
        wh_query = select(Warehouse).where(Warehouse.branch_id == order.branch_id, Warehouse.is_primary == True)
        wh_res = await db.execute(wh_query)
        warehouse = wh_res.scalar_one_or_none()
        if not warehouse:
            # Fallback to any warehouse in branch
            wh_any_res = await db.execute(select(Warehouse).where(Warehouse.branch_id == order.branch_id))
            warehouse = wh_any_res.scalar_one_or_none()
            if not warehouse:
                return

        for item in order.items:
            # Look up active recipe for menu item
            rcp_query = (
                select(Recipe)
                .options(selectinload(Recipe.items))
                .where(Recipe.menu_item_id == item.menu_item_id, Recipe.is_active == True)
            )
            rcp_res = await db.execute(rcp_query)
            recipe = rcp_res.scalar_one_or_none()
            if not recipe:
                continue

            for rcp_item in recipe.items:
                # Quantity consumed = order item quantity * recipe item quantity * (1 + waste%)
                effective_qty = rcp_item.quantity * item.quantity * (1.0 + (rcp_item.waste_percentage / 100.0))
                await InventoryService.record_movement(
                    db=db,
                    warehouse_id=warehouse.id,
                    ingredient_id=rcp_item.ingredient_id,
                    movement_type="RECIPE_CONSUMPTION",
                    quantity_change=-effective_qty,
                    unit_cost=rcp_item.unit_cost,
                    reference_type="ORDER",
                    reference_id=order.order_number,
                    notes=f"Auto recipe consumption for {item.quantity}x {item.name}",
                )
