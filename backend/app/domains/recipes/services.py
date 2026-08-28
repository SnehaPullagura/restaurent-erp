from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import NotFoundException
from app.domains.menu.models import MenuItem
from app.domains.recipes.models import Ingredient, Recipe, RecipeItem
from app.domains.recipes.schemas import IngredientCreate, RecipeCostSummary, RecipeCreate


class RecipeService:
    @staticmethod
    async def create_ingredient(db: AsyncSession, data: IngredientCreate) -> Ingredient:
        ingredient = Ingredient(
            organization_id=data.organization_id,
            name=data.name,
            code=data.code.upper(),
            primary_unit=data.primary_unit.upper(),
            standard_cost=data.standard_cost,
            reorder_level=data.reorder_level,
            is_active=data.is_active,
        )
        db.add(ingredient)
        await db.commit()
        await db.refresh(ingredient)
        return ingredient

    @staticmethod
    async def list_ingredients(db: AsyncSession, org_id: str) -> List[Ingredient]:
        query = select(Ingredient).where(Ingredient.organization_id == org_id, Ingredient.is_deleted == False)
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def create_recipe(db: AsyncSession, data: RecipeCreate) -> Recipe:
        # Calculate total recipe cost from ingredient unit costs
        total_calc_cost = 0.0
        recipe = Recipe(
            organization_id=data.organization_id,
            menu_item_id=data.menu_item_id,
            variant_id=data.variant_id,
            name=data.name,
            yield_quantity=data.yield_quantity,
            yield_unit=data.yield_unit,
            preparation_instructions=data.preparation_instructions,
            waste_factor_percentage=data.waste_factor_percentage,
            is_active=data.is_active,
        )
        db.add(recipe)
        await db.flush()

        for item_data in data.items:
            # Fetch ingredient to get current standard cost if unit_cost is not provided
            ing_stmt = select(Ingredient).where(Ingredient.id == item_data.ingredient_id)
            ing_res = await db.execute(ing_stmt)
            ing = ing_res.scalar_one_or_none()
            unit_cost = item_data.unit_cost if item_data.unit_cost > 0 else (ing.standard_cost if ing else 0.0)

            line_cost = (item_data.quantity * unit_cost) * (1.0 + (item_data.waste_percentage / 100.0))
            total_calc_cost += line_cost

            recipe_item = RecipeItem(
                recipe_id=recipe.id,
                ingredient_id=item_data.ingredient_id,
                quantity=item_data.quantity,
                unit=item_data.unit.upper(),
                waste_percentage=item_data.waste_percentage,
                unit_cost=unit_cost,
            )
            db.add(recipe_item)

        # Apply overall recipe waste factor
        final_unit_cost = (total_calc_cost * (1.0 + (data.waste_factor_percentage / 100.0))) / max(1.0, data.yield_quantity)
        recipe.total_estimated_cost = round(final_unit_cost, 2)

        await db.commit()
        query = select(Recipe).options(selectinload(Recipe.items).selectinload(RecipeItem.ingredient)).where(Recipe.id == recipe.id)
        result = await db.execute(query)
        return result.scalar_one()

    @staticmethod
    async def get_recipe_cost_summary(db: AsyncSession, recipe_id: str) -> RecipeCostSummary:
        query = select(Recipe).options(selectinload(Recipe.items)).where(Recipe.id == recipe_id)
        res = await db.execute(query)
        recipe = res.scalar_one_or_none()
        if not recipe:
            raise NotFoundException("Recipe", recipe_id)

        menu_query = select(MenuItem).where(MenuItem.id == recipe.menu_item_id)
        menu_res = await db.execute(menu_query)
        menu_item = menu_res.scalar_one_or_none()

        selling_price = menu_item.base_price if menu_item else 100.0
        total_cost = recipe.total_estimated_cost
        gross_profit = max(0.0, selling_price - total_cost)
        food_cost_pct = (total_cost / selling_price * 100.0) if selling_price > 0 else 0.0
        margin_pct = (gross_profit / selling_price * 100.0) if selling_price > 0 else 0.0

        return RecipeCostSummary(
            recipe_id=recipe.id,
            recipe_name=recipe.name,
            menu_item_id=recipe.menu_item_id,
            selling_price=round(selling_price, 2),
            total_cost=round(total_cost, 2),
            gross_profit_amount=round(gross_profit, 2),
            food_cost_percentage=round(food_cost_pct, 2),
            contribution_margin_percentage=round(margin_pct, 2),
        )

    @staticmethod
    async def list_recipes(db: AsyncSession, org_id: str) -> List[Recipe]:
        query = (
            select(Recipe)
            .options(selectinload(Recipe.items).selectinload(RecipeItem.ingredient))
            .where(Recipe.organization_id == org_id, Recipe.is_deleted == False)
        )
        result = await db.execute(query)
        return list(result.scalars().all())
