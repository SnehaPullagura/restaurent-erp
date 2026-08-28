from sqlalchemy import Boolean, Column, Float, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Menu(Base):
    __tablename__ = "menus"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="SET NULL"), nullable=True, index=True)
    name = Column(String(150), nullable=False)
    code = Column(String(50), nullable=False)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    version = Column(Integer, default=1, nullable=False)

    categories = relationship("MenuCategory", back_populates="menu", cascade="all, delete-orphan", lazy="selectin")


class MenuCategory(Base):
    __tablename__ = "menu_categories"

    menu_id = Column(String(36), ForeignKey("menus.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    slug = Column(String(100), nullable=False)
    display_order = Column(Integer, default=0, nullable=False)
    image_url = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    menu = relationship("Menu", back_populates="categories", lazy="selectin")
    items = relationship("MenuItem", back_populates="category", cascade="all, delete-orphan", lazy="selectin")


class MenuItem(Base):
    __tablename__ = "menu_items"

    category_id = Column(String(36), ForeignKey("menu_categories.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(150), nullable=False, index=True)
    code = Column(String(50), nullable=False, index=True)
    description = Column(Text, nullable=True)
    base_price = Column(Float, nullable=False)  # Base Selling Price
    preparation_time_minutes = Column(Integer, default=15, nullable=False)
    
    # Dietary & Allergen flags
    is_vegetarian = Column(Boolean, default=False, nullable=False)
    is_vegan = Column(Boolean, default=False, nullable=False)
    is_gluten_free = Column(Boolean, default=False, nullable=False)
    is_spicy = Column(Boolean, default=False, nullable=False)
    
    tax_rate_percentage = Column(Float, default=5.0, nullable=False)  # 5% GST
    is_available = Column(Boolean, default=True, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    category = relationship("MenuCategory", back_populates="items", lazy="selectin")
    variants = relationship("MenuItemVariant", back_populates="menu_item", cascade="all, delete-orphan", lazy="selectin")
    modifier_groups = relationship("ModifierGroup", back_populates="menu_item", cascade="all, delete-orphan", lazy="selectin")


class MenuItemVariant(Base):
    __tablename__ = "menu_item_variants"

    menu_item_id = Column(String(36), ForeignKey("menu_items.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)  # E.g. Half / Full / Regular / Large
    price = Column(Float, nullable=False)
    sku = Column(String(50), nullable=True)
    is_default = Column(Boolean, default=False, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    menu_item = relationship("MenuItem", back_populates="variants", lazy="selectin")


class ModifierGroup(Base):
    __tablename__ = "modifier_groups"

    menu_item_id = Column(String(36), ForeignKey("menu_items.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)  # E.g. "Choose Crust", "Add Extra Cheese"
    min_selection = Column(Integer, default=0, nullable=False)
    max_selection = Column(Integer, default=1, nullable=False)
    is_required = Column(Boolean, default=False, nullable=False)

    menu_item = relationship("MenuItem", back_populates="modifier_groups", lazy="selectin")
    modifiers = relationship("Modifier", back_populates="modifier_group", cascade="all, delete-orphan", lazy="selectin")


class Modifier(Base):
    __tablename__ = "modifiers"

    modifier_group_id = Column(String(36), ForeignKey("modifier_groups.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    additional_price = Column(Float, default=0.0, nullable=False)
    is_default = Column(Boolean, default=False, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    modifier_group = relationship("ModifierGroup", back_populates="modifiers", lazy="selectin")
