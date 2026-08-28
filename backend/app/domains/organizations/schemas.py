from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr


# Department
class DepartmentBase(BaseModel):
    name: str
    description: Optional[str] = None


class DepartmentCreate(DepartmentBase):
    branch_id: str


class DepartmentResponse(DepartmentBase):
    id: str
    branch_id: str
    created_at: datetime

    class Config:
        from_attributes = True


# Branch
class BranchBase(BaseModel):
    name: str
    code: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postal_code: Optional[str] = None
    country: str = "India"
    opening_time: Optional[str] = "10:00"
    closing_time: Optional[str] = "23:00"
    is_active: bool = True


class BranchCreate(BranchBase):
    organization_id: Optional[str] = None
    brand_id: Optional[str] = None


class BranchUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postal_code: Optional[str] = None
    opening_time: Optional[str] = None
    closing_time: Optional[str] = None
    is_active: Optional[bool] = None


class BranchResponse(BranchBase):
    id: str
    organization_id: str
    brand_id: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Brand
class BrandBase(BaseModel):
    name: str
    logo_url: Optional[str] = None
    description: Optional[str] = None


class BrandCreate(BrandBase):
    organization_id: Optional[str] = None


class BrandResponse(BrandBase):
    id: str
    organization_id: str
    branches: List[BranchResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


# Organization
class OrganizationBase(BaseModel):
    name: str
    legal_name: Optional[str] = None
    tax_identifier: Optional[str] = None
    currency: str = "INR"
    timezone: str = "Asia/Kolkata"
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    is_active: bool = True


class OrganizationCreate(OrganizationBase):
    pass


class OrganizationResponse(OrganizationBase):
    id: str
    brands: List[BrandResponse] = []
    branches: List[BranchResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True
