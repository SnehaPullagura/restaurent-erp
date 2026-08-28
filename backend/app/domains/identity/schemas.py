from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field


# Permissions
class PermissionBase(BaseModel):
    code: str
    name: str
    module: str
    description: Optional[str] = None


class PermissionResponse(PermissionBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True


# Roles
class RoleBase(BaseModel):
    name: str
    slug: str
    description: Optional[str] = None


class RoleCreate(RoleBase):
    permission_ids: List[str] = []
    organization_id: Optional[str] = None


class RoleResponse(RoleBase):
    id: str
    is_system: bool
    organization_id: Optional[str] = None
    permissions: List[PermissionResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


# Users
class UserBase(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str
    phone: Optional[str] = None
    is_active: bool = True
    organization_id: Optional[str] = None
    default_branch_id: Optional[str] = None


class UserCreate(UserBase):
    password: str = Field(..., min_length=8)
    role_ids: List[str] = []


class UserUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    is_active: Optional[bool] = None
    default_branch_id: Optional[str] = None
    role_ids: Optional[List[str]] = None


class UserResponse(UserBase):
    id: str
    is_superadmin: bool
    roles: List[RoleResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


# Authentication
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RefreshTokenRequest(BaseModel):
    refresh_token: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str = Field(..., min_length=8)
