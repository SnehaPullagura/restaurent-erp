from sqlalchemy import Boolean, Column, ForeignKey, String, Text, Time
from sqlalchemy.orm import relationship
from app.core.database import Base


class Organization(Base):
    __tablename__ = "organizations"

    name = Column(String(150), nullable=False, index=True)
    legal_name = Column(String(200), nullable=True)
    tax_identifier = Column(String(50), nullable=True)  # GSTIN / VAT / EIN
    currency = Column(String(10), default="INR", nullable=False)
    timezone = Column(String(50), default="Asia/Kolkata", nullable=False)
    phone = Column(String(30), nullable=True)
    email = Column(String(255), nullable=True)
    address = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    # Relationships
    brands = relationship("Brand", back_populates="organization", cascade="all, delete-orphan")
    branches = relationship("Branch", back_populates="organization", cascade="all, delete-orphan")


class Brand(Base):
    __tablename__ = "brands"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    logo_url = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)

    organization = relationship("Organization", back_populates="brands")
    branches = relationship("Branch", back_populates="brand")


class Branch(Base):
    __tablename__ = "branches"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    brand_id = Column(String(36), ForeignKey("brands.id", ondelete="SET NULL"), nullable=True, index=True)
    name = Column(String(150), nullable=False, index=True)
    code = Column(String(30), nullable=False, index=True)  # E.g., OUTLET-01
    phone = Column(String(30), nullable=True)
    email = Column(String(255), nullable=True)
    address = Column(Text, nullable=True)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    postal_code = Column(String(20), nullable=True)
    country = Column(String(100), default="India", nullable=False)
    opening_time = Column(String(10), default="10:00", nullable=True)
    closing_time = Column(String(10), default="23:00", nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    organization = relationship("Organization", back_populates="branches")
    brand = relationship("Brand", back_populates="branches")
    departments = relationship("Department", back_populates="branch", cascade="all, delete-orphan")


class Department(Base):
    __tablename__ = "departments"

    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String(255), nullable=True)

    branch = relationship("Branch", back_populates="departments")
