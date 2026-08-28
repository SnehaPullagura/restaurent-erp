from typing import List, Optional
from fastapi import Depends, Header, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.database import get_db
from app.core.exceptions import ForbiddenException, UnauthorizedException
from app.core.security import decode_token
from app.domains.identity.models import Permission, Role, User, UserRole

bearer_scheme = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(bearer_scheme),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Validate bearer token and retrieve current user with roles and permissions."""
    if not credentials:
        raise UnauthorizedException("Authentication token is required")

    try:
        payload = decode_token(credentials.credentials)
    except Exception:
        raise UnauthorizedException("Invalid or expired authentication token")

    if payload.get("type") != "access":
        raise UnauthorizedException("Invalid token type. Access token required.")

    user_id: Optional[str] = payload.get("sub")
    if not user_id:
        raise UnauthorizedException("Token payload missing subject identifier")

    query = (
        select(User)
        .options(
            selectinload(User.roles).selectinload(Role.permissions),
        )
        .where(User.id == user_id, User.is_deleted == False)
    )
    result = await db.execute(query)
    user = result.scalar_one_or_none()

    if not user:
        raise UnauthorizedException("User account not found")

    if not user.is_active:
        raise ForbiddenException("User account is deactivated")

    return user


def require_superadmin(current_user: User = Depends(get_current_user)) -> User:
    """Ensure that the authenticated user has superadmin privileges."""
    if not current_user.is_superadmin:
        raise ForbiddenException("Superadmin privileges required")
    return current_user


def require_permission(required_perm: str):
    """Dependency factory checking whether the current user has the specified permission."""

    async def permission_checker(
        current_user: User = Depends(get_current_user),
    ) -> User:
        if current_user.is_superadmin:
            return current_user

        # Collect user's permission codes across all assigned roles
        user_perms = set()
        for role in current_user.roles:
            for perm in role.permissions:
                user_perms.add(perm.code)

        if required_perm not in user_perms:
            raise ForbiddenException(required_permission=required_perm)

        return current_user

    return permission_checker


def get_current_branch_id(
    x_branch_id: Optional[str] = Header(None, alias="X-Branch-ID"),
    current_user: User = Depends(get_current_user),
) -> Optional[str]:
    """Retrieve and validate the branch ID from header or user default branch."""
    branch_id = x_branch_id or current_user.default_branch_id
    return branch_id
