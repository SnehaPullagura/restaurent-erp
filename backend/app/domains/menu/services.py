from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import NotFoundException
from app.domains.menu.models import Menu, MenuCategory, MenuItem, MenuItemVariant, Modifier, ModifierGroup
from app.domains.menu.schemas import MenuCategoryCreate, MenuCreate, MenuItemCreate, ModifierGroupCreate


class MenuService:
    @staticmethod
    async def create_menu(db: AsyncSession, data: MenuCreate) -> Menu:
        menu = Menu(
            organization_id=data.organization_id,
            branch_id=data.branch_id,
            name=data.name,
            code=data.code,
            description=data.description,
            is_active=data.is_active,
        )
        db.add(menu)
        await db.commit()
        await db.refresh(menu)
        return menu

    @staticmethod
    async def list_menus(db: AsyncSession, org_id: str, branch_id: Optional[str] = None) -> List[Menu]:
        query = (
            select(Menu)
            .options(
                selectinload(Menu.categories)
                .selectinload(MenuCategory.items)
                .selectinload(MenuItem.variants),
                selectinload(Menu.categories)
                .selectinload(MenuCategory.items)
                .selectinload(MenuItem.modifier_groups)
                .selectinload(ModifierGroup.modifiers),
            )
            .where(Menu.organization_id == org_id, Menu.is_deleted == False)
        )
        if branch_id:
            query = query.where((Menu.branch_id == branch_id) | (Menu.branch_id == None))
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def create_category(db: AsyncSession, data: MenuCategoryCreate) -> MenuCategory:
        cat = MenuCategory(
            menu_id=data.menu_id,
            name=data.name,
            slug=data.slug,
            display_order=data.display_order,
            image_url=data.image_url,
            is_active=data.is_active,
        )
        db.add(cat)
        await db.commit()
        await db.refresh(cat)
        return cat

    @staticmethod
    async def create_menu_item(db: AsyncSession, data: MenuItemCreate) -> MenuItem:
        item = MenuItem(
            category_id=data.category_id,
            name=data.name,
            code=data.code,
            description=data.description,
            base_price=data.base_price,
            preparation_time_minutes=data.preparation_time_minutes,
            is_vegetarian=data.is_vegetarian,
            is_vegan=data.is_vegan,
            is_gluten_free=data.is_gluten_free,
            is_spicy=data.is_spicy,
            tax_rate_percentage=data.tax_rate_percentage,
            is_available=data.is_available,
            is_active=data.is_active,
        )
        db.add(item)
        await db.flush()

        if data.variants:
            for v in data.variants:
                variant = MenuItemVariant(
                    menu_item_id=item.id,
                    name=v.name,
                    price=v.price,
                    sku=v.sku,
                    is_default=v.is_default,
                    is_active=v.is_active,
                )
                db.add(variant)

        await db.commit()
        query = (
            select(MenuItem)
            .options(
                selectinload(MenuItem.variants),
                selectinload(MenuItem.modifier_groups).selectinload(ModifierGroup.modifiers),
            )
            .where(MenuItem.id == item.id)
        )
        res = await db.execute(query)
        return res.scalar_one()

    @staticmethod
    async def add_modifier_group(db: AsyncSession, data: ModifierGroupCreate) -> ModifierGroup:
        group = ModifierGroup(
            menu_item_id=data.menu_item_id,
            name=data.name,
            min_selection=data.min_selection,
            max_selection=data.max_selection,
            is_required=data.is_required,
        )
        db.add(group)
        await db.flush()

        if data.modifiers:
            for m in data.modifiers:
                mod = Modifier(
                    modifier_group_id=group.id,
                    name=m.name,
                    additional_price=m.additional_price,
                    is_default=m.is_default,
                    is_active=m.is_active,
                )
                db.add(mod)

        await db.commit()
        query = select(ModifierGroup).options(selectinload(ModifierGroup.modifiers)).where(ModifierGroup.id == group.id)
        res = await db.execute(query)
        return res.scalar_one()
