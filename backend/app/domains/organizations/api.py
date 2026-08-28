from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission, require_superadmin
from app.domains.identity.models import User
from app.domains.organizations.schemas import (
    BranchCreate,
    BranchResponse,
    BrandCreate,
    BrandResponse,
    OrganizationCreate,
    OrganizationResponse,
)
from app.domains.organizations.services import OrganizationService

router = APIRouter(prefix="/organizations", tags=["Organizations & Branches"])


@router.post("", response_model=OrganizationResponse, status_code=status.HTTP_201_CREATED)
async def create_organization(
    data: OrganizationCreate,
    current_user: User = Depends(require_superadmin),
    db: AsyncSession = Depends(get_db),
):
    """Create a new restaurant enterprise organization (Superadmin only)."""
    org = await OrganizationService.create_organization(db, data)
    return OrganizationResponse.model_validate(org)


@router.get("", response_model=List[OrganizationResponse])
async def list_organizations(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List organizations."""
    if current_user.is_superadmin:
        orgs = await OrganizationService.list_organizations(db)
    else:
        if not current_user.organization_id:
            return []
        org = await OrganizationService.get_organization(db, current_user.organization_id)
        orgs = [org]
    return [OrganizationResponse.model_validate(o) for o in orgs]


@router.get("/{org_id}", response_model=OrganizationResponse)
async def get_organization(
    org_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get organization details."""
    org = await OrganizationService.get_organization(db, org_id)
    return OrganizationResponse.model_validate(org)


@router.post("/{org_id}/branches", response_model=BranchResponse, status_code=status.HTTP_201_CREATED)
async def create_branch(
    org_id: str,
    data: BranchCreate,
    current_user: User = Depends(require_permission("branch.manage")),
    db: AsyncSession = Depends(get_db),
):
    """Create a new branch outlet within the organization."""
    branch = await OrganizationService.create_branch(db, org_id, data)
    return BranchResponse.model_validate(branch)


@router.get("/{org_id}/branches", response_model=List[BranchResponse])
async def list_branches(
    org_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all branches in an organization."""
    branches = await OrganizationService.list_branches(db, org_id)
    return [BranchResponse.model_validate(b) for b in branches]
