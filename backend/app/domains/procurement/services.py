import random
from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import BadRequestException, NotFoundException
from app.domains.inventory.services import InventoryService
from app.domains.procurement.models import GoodsReceiptNote, PurchaseOrder, PurchaseOrderItem, Supplier
from app.domains.procurement.schemas import GrnCreate, PurchaseOrderCreate, SupplierCreate


class ProcurementService:
    @staticmethod
    def _generate_po_number() -> str:
        date_str = datetime.now(timezone.utc).strftime("%Y%m")
        return f"PO-{date_str}-{random.randint(1000, 9999)}"

    @staticmethod
    def _generate_grn_number() -> str:
        date_str = datetime.now(timezone.utc).strftime("%Y%m")
        return f"GRN-{date_str}-{random.randint(1000, 9999)}"

    @staticmethod
    async def create_supplier(db: AsyncSession, data: SupplierCreate) -> Supplier:
        supplier = Supplier(
            organization_id=data.organization_id,
            name=data.name,
            code=data.code.upper(),
            contact_person=data.contact_person,
            phone=data.phone,
            email=data.email,
            tax_identifier=data.tax_identifier,
            payment_terms_days=data.payment_terms_days,
            rating=data.rating,
            is_active=data.is_active,
        )
        db.add(supplier)
        await db.commit()
        await db.refresh(supplier)
        return supplier

    @staticmethod
    async def list_suppliers(db: AsyncSession, org_id: str) -> List[Supplier]:
        query = select(Supplier).where(Supplier.organization_id == org_id, Supplier.is_deleted == False)
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def create_purchase_order(db: AsyncSession, data: PurchaseOrderCreate) -> PurchaseOrder:
        subtotal = sum(item.quantity * item.unit_price for item in data.items)
        tax = round(subtotal * 0.05, 2)  # 5% standard GST
        grand_total = round(subtotal + tax, 2)

        po = PurchaseOrder(
            organization_id=data.organization_id,
            branch_id=data.branch_id,
            supplier_id=data.supplier_id,
            purchase_request_id=data.purchase_request_id,
            po_number=ProcurementService._generate_po_number(),
            status="ISSUED",
            subtotal_amount=round(subtotal, 2),
            tax_amount=tax,
            total_amount=grand_total,
            notes=data.notes,
        )
        db.add(po)
        await db.flush()

        for item_data in data.items:
            line_total = round(item_data.quantity * item_data.unit_price, 2)
            po_item = PurchaseOrderItem(
                purchase_order_id=po.id,
                ingredient_id=item_data.ingredient_id,
                quantity=item_data.quantity,
                unit=item_data.unit.upper(),
                unit_price=item_data.unit_price,
                total_amount=line_total,
                received_quantity=0.0,
            )
            db.add(po_item)

        await db.commit()
        query = (
            select(PurchaseOrder)
            .options(selectinload(PurchaseOrder.items), selectinload(PurchaseOrder.supplier))
            .where(PurchaseOrder.id == po.id)
        )
        res = await db.execute(query)
        return res.scalar_one()

    @staticmethod
    async def list_purchase_orders(db: AsyncSession, branch_id: str) -> List[PurchaseOrder]:
        query = (
            select(PurchaseOrder)
            .options(selectinload(PurchaseOrder.items), selectinload(PurchaseOrder.supplier))
            .where(PurchaseOrder.branch_id == branch_id, PurchaseOrder.is_deleted == False)
            .order_by(PurchaseOrder.created_at.desc())
        )
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def process_goods_receipt(db: AsyncSession, data: GrnCreate, user_id: Optional[str] = None) -> GoodsReceiptNote:
        """Process GRN, update received items on PO, and post intake to stock ledger."""
        po_query = (
            select(PurchaseOrder)
            .options(selectinload(PurchaseOrder.items))
            .where(PurchaseOrder.id == data.purchase_order_id)
        )
        po_res = await db.execute(po_query)
        po = po_res.scalar_one_or_none()
        if not po:
            raise NotFoundException("PurchaseOrder", data.purchase_order_id)

        grn = GoodsReceiptNote(
            purchase_order_id=po.id,
            branch_id=data.branch_id,
            warehouse_id=data.warehouse_id,
            grn_number=ProcurementService._generate_grn_number(),
            received_by_id=user_id,
            total_received_value=po.total_amount,
            supplier_invoice_number=data.supplier_invoice_number,
            status="VERIFIED",
        )
        db.add(grn)

        # Update PO item quantities and write to stock ledger
        for item in po.items:
            item.received_quantity = item.quantity
            await InventoryService.record_movement(
                db=db,
                warehouse_id=data.warehouse_id,
                ingredient_id=item.ingredient_id,
                movement_type="PURCHASE_RECEIPT",
                quantity_change=item.quantity,
                unit_cost=item.unit_price,
                reference_type="GRN",
                reference_id=grn.grn_number,
                recorded_by_id=user_id,
                notes=f"Goods intake from PO {po.po_number}",
            )

        po.status = "COMPLETED"
        await db.commit()
        await db.refresh(grn)
        return grn
