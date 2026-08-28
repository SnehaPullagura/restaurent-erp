from datetime import datetime, timezone
from typing import List, Optional, Tuple
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.config import settings
from app.core.exceptions import BadRequestException, ConflictException, NotFoundException, UnauthorizedException
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    get_password_hash,
    verify_password,
)
from app.domains.identity.models import AuditLog, Permission, Role, User, UserRole, UserSession
from app.domains.identity.schemas import LoginRequest, RoleCreate, UserCreate, UserUpdate


class IdentityService:
    @staticmethod
    async def authenticate_user(
        db: AsyncSession, login_data: LoginRequest, ip_address: Optional[str] = None, user_agent: Optional[str] = None
    ) -> Tuple[str, str, User]:
        """Authenticate user with email and password and issue tokens."""
        query = (
            select(User)
            .options(
                selectinload(User.roles).selectinload(Role.permissions),
            )
            .where(User.email == login_data.email.lower(), User.is_deleted == False)
        )
        result = await db.execute(query)
        user = result.scalar_one_or_none()

        if not user or not verify_password(login_data.password, user.hashed_password):
            raise UnauthorizedException("Invalid email or password")

        if not user.is_active:
            raise UnauthorizedException("User account is deactivated")

        # Create access & refresh tokens
        access_token = create_access_token(
            subject=user.id,
            extra_claims={"org_id": user.organization_id, "is_superadmin": user.is_superadmin},
        )
        refresh_token = create_refresh_token(subject=user.id)
        refresh_payload = decode_token(refresh_token)

        # Store session
        expires_at = datetime.fromtimestamp(refresh_payload["exp"], tz=timezone.utc)
        session_record = UserSession(
            user_id=user.id,
            refresh_token_jti=refresh_payload["jti"],
            ip_address=ip_address,
            user_agent=user_agent,
            expires_at=expires_at,
        )
        db.add(session_record)
        await db.commit()
        await db.refresh(user)

        return access_token, refresh_token, user

    @staticmethod
    async def refresh_access_token(
        db: AsyncSession, refresh_token_str: str
    ) -> Tuple[str, str, User]:
        """Validate refresh token, rotate tokens, and return updated pair."""
        try:
            payload = decode_token(refresh_token_str)
        except Exception:
            raise UnauthorizedException("Invalid refresh token")

        if payload.get("type") != "refresh":
            raise UnauthorizedException("Token is not a refresh token")

        jti = payload.get("jti")
        user_id = payload.get("sub")

        # Verify active session
        session_query = select(UserSession).where(
            UserSession.refresh_token_jti == jti,
            UserSession.user_id == user_id,
            UserSession.is_revoked == False,
        )
        session_res = await db.execute(session_query)
        session = session_res.scalar_one_or_none()

        if not session:
            raise UnauthorizedException("Refresh token session expired or revoked")

        exp_time = session.expires_at
        if exp_time.tzinfo is None:
            exp_time = exp_time.replace(tzinfo=timezone.utc)
        if exp_time < datetime.now(timezone.utc):
            raise UnauthorizedException("Refresh token session expired or revoked")

        # Revoke old session (Rotation)
        session.is_revoked = True

        # Load user
        user_query = (
            select(User)
            .options(selectinload(User.roles).selectinload(Role.permissions))
            .where(User.id == user_id, User.is_deleted == False)
        )
        user_res = await db.execute(user_query)
        user = user_res.scalar_one_or_none()

        if not user or not user.is_active:
            raise UnauthorizedException("User account no longer active")

        # Issue new token pair
        new_access = create_access_token(
            subject=user.id,
            extra_claims={"org_id": user.organization_id, "is_superadmin": user.is_superadmin},
        )
        new_refresh = create_refresh_token(subject=user.id)
        new_payload = decode_token(new_refresh)

        new_session = UserSession(
            user_id=user.id,
            refresh_token_jti=new_payload["jti"],
            ip_address=session.ip_address,
            user_agent=session.user_agent,
            expires_at=datetime.fromtimestamp(new_payload["exp"], tz=timezone.utc),
        )
        db.add(new_session)
        await db.commit()

        return new_access, new_refresh, user

    @staticmethod
    async def create_user(db: AsyncSession, user_data: UserCreate, created_by_id: Optional[str] = None) -> User:
        """Create a new user with hashed password and role assignments."""
        existing = await db.execute(select(User).where(User.email == user_data.email.lower()))
        if existing.scalar_one_or_none():
            raise ConflictException(f"User with email '{user_data.email}' already exists")

        new_user = User(
            email=user_data.email.lower(),
            hashed_password=get_password_hash(user_data.password),
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            phone=user_data.phone,
            is_active=user_data.is_active,
            organization_id=user_data.organization_id,
            default_branch_id=user_data.default_branch_id,
        )
        db.add(new_user)
        await db.flush()

        # Assign roles
        if user_data.role_ids:
            for r_id in user_data.role_ids:
                db.add(UserRole(user_id=new_user.id, role_id=r_id))

        await db.commit()

        # Re-fetch user with relationships
        query = (
            select(User)
            .options(selectinload(User.roles).selectinload(Role.permissions))
            .where(User.id == new_user.id)
        )
        result = await db.execute(query)
        return result.scalar_one()

    @staticmethod
    async def list_users(db: AsyncSession, org_id: Optional[str] = None) -> List[User]:
        """List users filtered by organization."""
        query = (
            select(User)
            .options(selectinload(User.roles).selectinload(Role.permissions))
            .where(User.is_deleted == False)
        )
        if org_id:
            query = query.where(User.organization_id == org_id)

        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def create_role(db: AsyncSession, role_data: RoleCreate) -> Role:
        """Create a new RBAC role with assigned permissions."""
        role = Role(
            name=role_data.name,
            slug=role_data.slug.lower(),
            description=role_data.description,
            organization_id=role_data.organization_id,
        )
        db.add(role)
        await db.flush()

        if role_data.permission_ids:
            from app.domains.identity.models import RolePermission
            for p_id in role_data.permission_ids:
                db.add(RolePermission(role_id=role.id, permission_id=p_id))

        await db.commit()
        query = select(Role).options(selectinload(Role.permissions)).where(Role.id == role.id)
        result = await db.execute(query)
        return result.scalar_one()

    @staticmethod
    async def list_roles(db: AsyncSession, org_id: Optional[str] = None) -> List[Role]:
        """List roles."""
        query = select(Role).options(selectinload(Role.permissions))
        if org_id:
            query = query.where((Role.organization_id == org_id) | (Role.organization_id == None))
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def list_permissions(db: AsyncSession) -> List[Permission]:
        """List all system permissions."""
        result = await db.execute(select(Permission).order_by(Permission.module, Permission.code))
        return list(result.scalars().all())
