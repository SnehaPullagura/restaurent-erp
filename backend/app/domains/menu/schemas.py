from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


# Modifiers
class ModifierBase(BaseModel):
    name: str
    additional_price: float = 0.0
    is_default: bool = False
    is_active: bool = True


class ModifierCreate(ModifierBase):
    pass


class ModifierResponse(ModifierBase):
    id: str
    modifier_group_id: str
    created_at: datetime

    class Config:
        from_attributes = True


# Modifier Group
class ModifierGroupBase(BaseModel):
    name: str
    min_selection: int = 0
    max_selection: int = 1
    is_required: bool = False


class ModifierGroupCreate(ModifierGroupBase):
    menu_item_id: str
    modifiers: List[ModifierCreate] = []


class ModifierGroupResponse(ModifierGroupBase):
    id: str
    menu_item_id: str
    modifiers: List[ModifierResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


# Variants
class VariantBase(BaseModel):
    name: str
    price: float
    sku: Optional[str] = None
    is_default: bool = False
    is_active: bool = True


class VariantCreate(VariantBase):
    pass


class VariantResponse(VariantBase):
    id: str
    menu_item_id: str
    created_at: datetime

    class Config:
        from_attributes = True


# Menu Item
class MenuItemBase(BaseModel):
    name: str
    code: str
    description: Optional[str] = None
    base_price: float
    preparation_time_minutes: int = 15
    is_vegetarian: bool = False
    is_vegan: bool = False
    is_gluten_free: bool = False
    is_spicy: bool = False
    tax_rate_percentage: float = 5.0
    is_available: bool = True
    is_active: bool = True


class MenuItemCreate(MenuItemBase):
    category_id: str
    variants: List[VariantCreate] = []


class MenuItemResponse(MenuItemBase):
    id: str
    category_id: str
    variants: List[VariantResponse] = []
    modifier_groups: List[ModifierGroupResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


# Menu Category
class MenuCategoryBase(BaseModel):
    name: str
    slug: str
    display_order: int = 0
    image_url: Optional[str] = None
    is_active: bool = True


class MenuCategoryCreate(MenuCategoryBase):
    menu_id: str


class MenuCategoryResponse(MenuCategoryBase):
    id: str
    menu_id: str
    items: List[MenuItemResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


# Menu
class MenuBase(BaseModel):
    name: str
    code: str
    description: Optional[str] = None
    is_active: bool = True


class MenuCreate(MenuBase):
    organization_id: str
    branch_id: Optional[str] = None


class MenuResponse(MenuBase):
    id: str
    organization_id: str
    branch_id: Optional[str] = None
    version: int
    categories: List[MenuCategoryResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True
