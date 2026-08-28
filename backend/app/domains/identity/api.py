from typing import List, Optional
from fastapi import APIRouter, Depends, Header, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission, require_superadmin
from app.domains.identity.models import User
from app.domains.identity.schemas import (
    LoginRequest,
    PermissionResponse,
    RefreshTokenRequest,
    RoleCreate,
    RoleResponse,
    TokenResponse,
    UserCreate,
    UserResponse,
    UserUpdate,
)
from app.domains.identity.services import IdentityService

router = APIRouter(prefix="/auth", tags=["Identity & Authentication"])


@router.post("/login", response_model=TokenResponse)
async def login(
    login_data: LoginRequest,
    request: Request,
    db: AsyncSession = Depends(get_db),
):
    """Authenticate user credentials and return signed access & refresh JWT tokens."""
    client_ip = request.client.host if request.client else None
    user_agent = request.headers.get("User-Agent")
    access_token, refresh_token, user = await IdentityService.authenticate_user(
        db, login_data, ip_address=client_ip, user_agent=user_agent
    )
    from app.core.config import settings
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        user=UserResponse.model_validate(user),
    )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(
    refresh_data: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db),
):
    """Rotate refresh token and issue a fresh access token."""
    access_token, refresh_token, user = await IdentityService.refresh_access_token(
        db, refresh_data.refresh_token
    )
    from app.core.config import settings
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        user=UserResponse.model_validate(user),
    )


@router.get("/me", response_model=UserResponse)
async def get_my_profile(current_user: User = Depends(get_current_user)):
    """Retrieve the currently authenticated user's profile and active roles."""
    return UserResponse.model_validate(current_user)


# Users Management Router
users_router = APIRouter(prefix="/users", tags=["Users Management"])


@users_router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    current_user: User = Depends(require_permission("user.manage")),
    db: AsyncSession = Depends(get_db),
):
    """Create a new user with assigned roles (Requires 'user.manage' permission)."""
    # Enforce org isolation for non-superadmins
    if not current_user.is_superadmin:
        user_data.organization_id = current_user.organization_id

    created_user = await IdentityService.create_user(db, user_data, created_by_id=current_user.id)
    return UserResponse.model_validate(created_user)


@users_router.get("", response_model=List[UserResponse])
async def list_users(
    current_user: User = Depends(require_permission("user.view")),
    db: AsyncSession = Depends(get_db),
):
    """List users within the caller's organization."""
    org_id = None if current_user.is_superadmin else current_user.organization_id
    users = await IdentityService.list_users(db, org_id=org_id)
    return [UserResponse.model_validate(u) for u in users]


# Roles & Permissions Router
roles_router = APIRouter(prefix="/roles", tags=["RBAC & Roles"])


@roles_router.post("", response_model=RoleResponse, status_code=status.HTTP_201_CREATED)
async def create_role(
    role_data: RoleCreate,
    current_user: User = Depends(require_permission("role.manage")),
    db: AsyncSession = Depends(get_db),
):
    """Create a new role with specific permission codes."""
    if not current_user.is_superadmin:
        role_data.organization_id = current_user.organization_id
    role = await IdentityService.create_role(db, role_data)
    return RoleResponse.model_validate(role)


@roles_router.get("", response_model=List[RoleResponse])
async def list_roles(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all available roles."""
    org_id = None if current_user.is_superadmin else current_user.organization_id
    roles = await IdentityService.list_roles(db, org_id=org_id)
    return [RoleResponse.model_validate(r) for r in roles]


@roles_router.get("/permissions", response_model=List[PermissionResponse])
async def list_permissions(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all system permission definitions."""
    perms = await IdentityService.list_permissions(db)
    return [PermissionResponse.model_validate(p) for p in perms]
