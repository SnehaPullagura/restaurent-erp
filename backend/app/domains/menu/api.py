from typing import List, Optional
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.identity.models import User
from app.domains.menu.schemas import (
    MenuCategoryCreate,
    MenuCategoryResponse,
    MenuCreate,
    MenuItemCreate,
    MenuItemResponse,
    MenuResponse,
    ModifierGroupCreate,
    ModifierGroupResponse,
)
from app.domains.menu.services import MenuService

router = APIRouter(prefix="/menu", tags=["Menu Management"])


@router.post("", response_model=MenuResponse, status_code=status.HTTP_201_CREATED)
async def create_menu(
    data: MenuCreate,
    current_user: User = Depends(require_permission("menu.manage")),
    db: AsyncSession = Depends(get_db),
):
    menu = await MenuService.create_menu(db, data)
    return MenuResponse.model_validate(menu)


@router.get("", response_model=List[MenuResponse])
async def list_menus(
    org_id: str,
    branch_id: Optional[str] = None,
    current_user: User = Depends(require_permission("menu.view")),
    db: AsyncSession = Depends(get_db),
):
    menus = await MenuService.list_menus(db, org_id=org_id, branch_id=branch_id)
    return [MenuResponse.model_validate(m) for m in menus]


@router.post("/categories", response_model=MenuCategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(
    data: MenuCategoryCreate,
    current_user: User = Depends(require_permission("menu.manage")),
    db: AsyncSession = Depends(get_db),
):
    category = await MenuService.create_category(db, data)
    return MenuCategoryResponse.model_validate(category)


@router.post("/items", response_model=MenuItemResponse, status_code=status.HTTP_201_CREATED)
async def create_menu_item(
    data: MenuItemCreate,
    current_user: User = Depends(require_permission("menu.manage")),
    db: AsyncSession = Depends(get_db),
):
    item = await MenuService.create_menu_item(db, data)
    return MenuItemResponse.model_validate(item)


@router.post("/modifiers", response_model=ModifierGroupResponse, status_code=status.HTTP_201_CREATED)
async def add_modifier_group(
    data: ModifierGroupCreate,
    current_user: User = Depends(require_permission("menu.manage")),
    db: AsyncSession = Depends(get_db),
):
    group = await MenuService.add_modifier_group(db, data)
    return ModifierGroupResponse.model_validate(group)
