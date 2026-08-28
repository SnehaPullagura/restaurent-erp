from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.identity.models import User
from app.domains.recipes.schemas import (
    IngredientCreate,
    IngredientResponse,
    RecipeCostSummary,
    RecipeCreate,
    RecipeResponse,
)
from app.domains.recipes.services import RecipeService

router = APIRouter(prefix="/recipes", tags=["Recipe & BOM Management"])


@router.post("/ingredients", response_model=IngredientResponse, status_code=status.HTTP_201_CREATED)
async def create_ingredient(
    data: IngredientCreate,
    current_user: User = Depends(require_permission("recipe.manage")),
    db: AsyncSession = Depends(get_db),
):
    ing = await RecipeService.create_ingredient(db, data)
    return IngredientResponse.model_validate(ing)


@router.get("/ingredients", response_model=List[IngredientResponse])
async def list_ingredients(
    org_id: str,
    current_user: User = Depends(require_permission("recipe.view")),
    db: AsyncSession = Depends(get_db),
):
    ings = await RecipeService.list_ingredients(db, org_id)
    return [IngredientResponse.model_validate(i) for i in ings]


@router.post("", response_model=RecipeResponse, status_code=status.HTTP_201_CREATED)
async def create_recipe(
    data: RecipeCreate,
    current_user: User = Depends(require_permission("recipe.manage")),
    db: AsyncSession = Depends(get_db),
):
    recipe = await RecipeService.create_recipe(db, data)
    return RecipeResponse.model_validate(recipe)


@router.get("", response_model=List[RecipeResponse])
async def list_recipes(
    org_id: str,
    current_user: User = Depends(require_permission("recipe.view")),
    db: AsyncSession = Depends(get_db),
):
    recipes = await RecipeService.list_recipes(db, org_id)
    return [RecipeResponse.model_validate(r) for r in recipes]


@router.get("/{recipe_id}/cost", response_model=RecipeCostSummary)
async def get_recipe_cost(
    recipe_id: str,
    current_user: User = Depends(require_permission("recipe.view")),
    db: AsyncSession = Depends(get_db),
):
    summary = await RecipeService.get_recipe_cost_summary(db, recipe_id)
    return summary
