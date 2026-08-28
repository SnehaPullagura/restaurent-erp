from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import ConflictException, NotFoundException
from app.domains.organizations.models import Branch, Brand, Department, Organization
from app.domains.organizations.schemas import BranchCreate, BranchUpdate, BrandCreate, DepartmentCreate, OrganizationCreate


class OrganizationService:
    @staticmethod
    async def create_organization(db: AsyncSession, data: OrganizationCreate) -> Organization:
        """Create a top-level restaurant enterprise organization."""
        org = Organization(
            name=data.name,
            legal_name=data.legal_name,
            tax_identifier=data.tax_identifier,
            currency=data.currency,
            timezone=data.timezone,
            phone=data.phone,
            email=data.email,
            address=data.address,
            is_active=data.is_active,
        )
        db.add(org)
        await db.commit()
        await db.refresh(org)
        return org

    @staticmethod
    async def get_organization(db: AsyncSession, org_id: str) -> Organization:
        """Retrieve organization by ID with brands and branches."""
        query = (
            select(Organization)
            .options(
                selectinload(Organization.brands),
                selectinload(Organization.branches),
            )
            .where(Organization.id == org_id, Organization.is_deleted == False)
        )
        result = await db.execute(query)
        org = result.scalar_one_or_none()
        if not org:
            raise NotFoundException("Organization", org_id)
        return org

    @staticmethod
    async def list_organizations(db: AsyncSession) -> List[Organization]:
        """List all registered organizations."""
        query = (
            select(Organization)
            .options(
                selectinload(Organization.brands),
                selectinload(Organization.branches),
            )
            .where(Organization.is_deleted == False)
        )
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def create_brand(db: AsyncSession, org_id: str, data: BrandCreate) -> Brand:
        """Create a restaurant brand within an organization."""
        brand = Brand(
            organization_id=org_id,
            name=data.name,
            logo_url=data.logo_url,
            description=data.description,
        )
        db.add(brand)
        await db.commit()
        await db.refresh(brand)
        return brand

    @staticmethod
    async def create_branch(db: AsyncSession, org_id: str, data: BranchCreate) -> Branch:
        """Create a physical restaurant branch / outlet."""
        # Check unique branch code
        existing = await db.execute(
            select(Branch).where(
                Branch.organization_id == org_id,
                Branch.code == data.code.upper(),
                Branch.is_deleted == False,
            )
        )
        if existing.scalar_one_or_none():
            raise ConflictException(f"Branch with code '{data.code}' already exists in this organization")

        branch = Branch(
            organization_id=org_id,
            brand_id=data.brand_id,
            name=data.name,
            code=data.code.upper(),
            phone=data.phone,
            email=data.email,
            address=data.address,
            city=data.city,
            state=data.state,
            postal_code=data.postal_code,
            country=data.country,
            opening_time=data.opening_time,
            closing_time=data.closing_time,
            is_active=data.is_active,
        )
        db.add(branch)
        await db.commit()
        await db.refresh(branch)
        return branch

    @staticmethod
    async def list_branches(db: AsyncSession, org_id: str) -> List[Branch]:
        """List all branches belonging to an organization."""
        query = select(Branch).where(Branch.organization_id == org_id, Branch.is_deleted == False)
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def get_branch(db: AsyncSession, branch_id: str) -> Branch:
        """Get branch details by ID."""
        query = select(Branch).where(Branch.id == branch_id, Branch.is_deleted == False)
        result = await db.execute(query)
        branch = result.scalar_one_or_none()
        if not branch:
            raise NotFoundException("Branch", branch_id)
        return branch
