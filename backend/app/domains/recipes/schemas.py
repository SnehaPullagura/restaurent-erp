from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


# Ingredient
class IngredientBase(BaseModel):
    name: str
    code: str
    primary_unit: str  # KG, GRAM, LITER, ML, PIECE
    standard_cost: float = 0.0
    reorder_level: float = 10.0
    is_active: bool = True


class IngredientCreate(IngredientBase):
    organization_id: str


class IngredientResponse(IngredientBase):
    id: str
    organization_id: str
    created_at: datetime

    class Config:
        from_attributes = True


# Recipe Item
class RecipeItemBase(BaseModel):
    ingredient_id: str
    quantity: float
    unit: str
    waste_percentage: float = 0.0
    unit_cost: float = 0.0


class RecipeItemCreate(RecipeItemBase):
    pass


class RecipeItemResponse(RecipeItemBase):
    id: str
    recipe_id: str
    ingredient: Optional[IngredientResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Recipe
class RecipeBase(BaseModel):
    name: str
    yield_quantity: float = 1.0
    yield_unit: str = "PORTION"
    preparation_instructions: Optional[str] = None
    waste_factor_percentage: float = 5.0
    is_active: bool = True


class RecipeCreate(RecipeBase):
    organization_id: str
    menu_item_id: str
    variant_id: Optional[str] = None
    items: List[RecipeItemCreate] = []


class RecipeCostSummary(BaseModel):
    recipe_id: str
    recipe_name: str
    menu_item_id: str
    selling_price: float
    total_cost: float
    gross_profit_amount: float
    food_cost_percentage: float
    contribution_margin_percentage: float


class RecipeResponse(RecipeBase):
    id: str
    organization_id: str
    menu_item_id: str
    variant_id: Optional[str] = None
    total_estimated_cost: float
    version: int
    items: List[RecipeItemResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True
