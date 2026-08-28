from sqlalchemy import Boolean, Column, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Ingredient(Base):
    __tablename__ = "ingredients"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(150), nullable=False, index=True)
    code = Column(String(50), nullable=False, index=True)
    primary_unit = Column(String(20), nullable=False)  # KG, GRAM, LITER, ML, PIECE
    standard_cost = Column(Float, default=0.0, nullable=False)  # Current average cost per unit
    reorder_level = Column(Float, default=10.0, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)


class Recipe(Base):
    __tablename__ = "recipes"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    menu_item_id = Column(String(36), ForeignKey("menu_items.id", ondelete="CASCADE"), nullable=False, index=True)
    variant_id = Column(String(36), ForeignKey("menu_item_variants.id", ondelete="SET NULL"), nullable=True, index=True)
    name = Column(String(150), nullable=False)
    yield_quantity = Column(Float, default=1.0, nullable=False)  # E.g. 1 portion
    yield_unit = Column(String(20), default="PORTION", nullable=False)
    preparation_instructions = Column(Text, nullable=True)
    waste_factor_percentage = Column(Float, default=5.0, nullable=False)  # 5% average prep waste
    total_estimated_cost = Column(Float, default=0.0, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    version = Column(Integer, default=1, nullable=False)

    items = relationship("RecipeItem", back_populates="recipe", cascade="all, delete-orphan", lazy="selectin")


class RecipeItem(Base):
    __tablename__ = "recipe_items"

    recipe_id = Column(String(36), ForeignKey("recipes.id", ondelete="CASCADE"), nullable=False, index=True)
    ingredient_id = Column(String(36), ForeignKey("ingredients.id", ondelete="RESTRICT"), nullable=False, index=True)
    quantity = Column(Float, nullable=False)
    unit = Column(String(20), nullable=False)  # e.g., GRAM, ML, PIECE
    waste_percentage = Column(Float, default=0.0, nullable=False)
    unit_cost = Column(Float, default=0.0, nullable=False)  # Snapshot of unit cost at recipe creation

    recipe = relationship("Recipe", back_populates="items", lazy="selectin")
    ingredient = relationship("Ingredient", lazy="selectin")
