from sqlalchemy import Boolean, Column, ForeignKey, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Organization(Base):
    """Top-level enterprise tenant representing the restaurant enterprise."""

    __tablename__ = "organizations"

    name = Column(String(150), nullable=False, index=True)
    legal_name = Column(String(200), nullable=True)
    tax_identifier = Column(String(50), nullable=True)  # GSTIN / VAT / EIN
    currency = Column(String(3), default="INR", nullable=False)
    timezone = Column(String(50), default="Asia/Kolkata", nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(50), nullable=True)
    address = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    brands = relationship("Brand", back_populates="organization", cascade="all, delete-orphan", lazy="selectin")
    branches = relationship("Branch", back_populates="organization", cascade="all, delete-orphan", lazy="selectin")


class Brand(Base):
    """Concept / sub-brand under an organization."""

    __tablename__ = "brands"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    code = Column(String(50), nullable=True, index=True)
    logo_url = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    organization = relationship("Organization", back_populates="brands", lazy="selectin")
    branches = relationship("Branch", back_populates="brand", cascade="all, delete-orphan", lazy="selectin")


class Branch(Base):
    """Physical restaurant branch or outlet."""

    __tablename__ = "branches"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    brand_id = Column(String(36), ForeignKey("brands.id", ondelete="SET NULL"), nullable=True, index=True)

    name = Column(String(150), nullable=False, index=True)
    code = Column(String(50), nullable=False, index=True)
    address = Column(String(255), nullable=True)
    address_line_1 = Column(String(255), nullable=True)
    address_line_2 = Column(String(255), nullable=True)
    city = Column(String(100), nullable=False)
    state = Column(String(100), nullable=True)
    postal_code = Column(String(20), nullable=True)
    country = Column(String(100), default="India", nullable=False)
    phone = Column(String(50), nullable=True)
    email = Column(String(255), nullable=True)
    opening_time = Column(String(20), nullable=True)
    closing_time = Column(String(20), nullable=True)
    fssai_license = Column(String(50), nullable=True)
    gstin = Column(String(50), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    organization = relationship("Organization", back_populates="branches", lazy="selectin")
    brand = relationship("Brand", back_populates="branches", lazy="selectin")
    departments = relationship("Department", back_populates="branch", cascade="all, delete-orphan", lazy="selectin")


class Department(Base):
    """Operational department within a branch."""

    __tablename__ = "departments"

    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    code = Column(String(50), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    branch = relationship("Branch", back_populates="departments", lazy="selectin")
