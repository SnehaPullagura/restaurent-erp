import logging
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.security import get_password_hash
from app.domains.identity.models import Permission, Role, RolePermission, User, UserRole
from app.domains.organizations.models import Branch, Brand, Organization

logger = logging.getLogger("restaurantos.seeder")

SYSTEM_PERMISSIONS = [
    # Identity & Org
    {"code": "org.view", "name": "View Organization Details", "module": "Organization"},
    {"code": "org.manage", "name": "Manage Organization Settings", "module": "Organization"},
    {"code": "branch.view", "name": "View Branches", "module": "Organization"},
    {"code": "branch.manage", "name": "Manage Branch Outlets", "module": "Organization"},
    {"code": "user.view", "name": "View Users", "module": "Identity"},
    {"code": "user.manage", "name": "Create and Manage Users", "module": "Identity"},
    {"code": "role.manage", "name": "Manage Roles and Permissions", "module": "Identity"},
    
    # Floor & Menu
    {"code": "table.view", "name": "View Tables and Floor Plans", "module": "Tables"},
    {"code": "table.manage", "name": "Manage Tables and Layouts", "module": "Tables"},
    {"code": "menu.view", "name": "View Menu Items", "module": "Menu"},
    {"code": "menu.manage", "name": "Create and Edit Menu Items", "module": "Menu"},
    {"code": "recipe.view", "name": "View Recipes and BOM", "module": "Recipes"},
    {"code": "recipe.manage", "name": "Manage Recipes and Costing", "module": "Recipes"},
    
    # POS & Kitchen
    {"code": "pos.access", "name": "Access Point of Sale Terminal", "module": "POS"},
    {"code": "order.create", "name": "Create Orders", "module": "Orders"},
    {"code": "order.update", "name": "Update Orders", "module": "Orders"},
    {"code": "order.cancel", "name": "Cancel Orders", "module": "Orders"},
    {"code": "order.discount", "name": "Apply Discounts to Orders", "module": "Orders"},
    {"code": "kot.view", "name": "View Kitchen Display System", "module": "Kitchen"},
    {"code": "kot.bump", "name": "Bump and Update Kitchen Orders", "module": "Kitchen"},
    
    # Inventory & Procurement
    {"code": "inventory.view", "name": "View Inventory Balances", "module": "Inventory"},
    {"code": "inventory.adjust", "name": "Adjust Stock and Record Wastage", "module": "Inventory"},
    {"code": "inventory.transfer", "name": "Transfer Stock Between Warehouses", "module": "Inventory"},
    {"code": "purchase.create", "name": "Create Purchase Requests and POs", "module": "Procurement"},
    {"code": "purchase.approve", "name": "Approve Purchase Requests", "module": "Procurement"},
    {"code": "supplier.manage", "name": "Manage Suppliers and Agreements", "module": "Suppliers"},
    
    # CRM & HR
    {"code": "customer.view", "name": "View Customer CRM & Loyalty", "module": "CRM"},
    {"code": "customer.manage", "name": "Manage Customer Profiles", "module": "CRM"},
    {"code": "employee.manage", "name": "Manage Employees and Roster", "module": "HR"},
    {"code": "attendance.manage", "name": "Manage Attendance and Clock-ins", "module": "HR"},
    {"code": "payroll.run", "name": "Execute Payroll Runs", "module": "Payroll"},
    
    # Finance & AI
    {"code": "finance.view", "name": "View Financial Ledgers and P&L", "module": "Finance"},
    {"code": "journal.post", "name": "Create Manual Journal Entries", "module": "Finance"},
    {"code": "reports.view", "name": "View BI Reports and Analytics", "module": "Analytics"},
    {"code": "ai.query", "name": "Query AI Restaurant Assistant", "module": "AI"},
]


async def seed_initial_data(db: AsyncSession) -> None:
    """Seed system permissions, roles, and initial superadmin account."""
    logger.info("Checking initial system seed data...")

    # 1. Seed Permissions
    permission_map = {}
    for p_data in SYSTEM_PERMISSIONS:
        stmt = select(Permission).where(Permission.code == p_data["code"])
        res = await db.execute(stmt)
        perm = res.scalar_one_or_none()
        if not perm:
            perm = Permission(**p_data)
            db.add(perm)
            await db.flush()
        permission_map[p_data["code"]] = perm

    # 2. Seed Default Roles
    roles_def = [
        ("Superadmin", "superadmin", "Full system administrator with unrestricted privileges", list(permission_map.values())),
        ("Branch Manager", "branch-manager", "Full outlet management privileges", list(permission_map.values())),
        ("Cashier", "cashier", "POS terminal operator and cashier", [
            permission_map["pos.access"], permission_map["order.create"], permission_map["order.update"],
            permission_map["table.view"], permission_map["menu.view"], permission_map["customer.view"]
        ]),
        ("Kitchen Chef", "kitchen-chef", "Kitchen display and KOT preparation", [
            permission_map["kot.view"], permission_map["kot.bump"], permission_map["recipe.view"]
        ]),
        ("Inventory Manager", "inventory-manager", "Controls stock movements, receiving, and wastage", [
            permission_map["inventory.view"], permission_map["inventory.adjust"], permission_map["inventory.transfer"],
            permission_map["purchase.create"], permission_map["supplier.manage"], permission_map["recipe.view"]
        ]),
    ]

    for role_name, slug, desc, perms in roles_def:
        stmt = select(Role).where(Role.slug == slug)
        res = await db.execute(stmt)
        role = res.scalar_one_or_none()
        if not role:
            role = Role(name=role_name, slug=slug, description=desc, is_system=True)
            db.add(role)
            await db.flush()
            for p in perms:
                db.add(RolePermission(role_id=role.id, permission_id=p.id))

    # 3. Seed Default Organization & Branch
    org_stmt = select(Organization).where(Organization.name == settings.FIRST_ORG_NAME)
    org_res = await db.execute(org_stmt)
    org = org_res.scalar_one_or_none()
    if not org:
        org = Organization(
            name=settings.FIRST_ORG_NAME,
            legal_name=f"{settings.FIRST_ORG_NAME} Private Limited",
            tax_identifier="27AAAAA0000A1Z5",
            currency="INR",
            timezone="Asia/Kolkata",
            email="contact@globalflavors.io",
        )
        db.add(org)
        await db.flush()

        branch = Branch(
            organization_id=org.id,
            name=settings.FIRST_BRANCH_NAME,
            code="FLAGSHIP-01",
            address="100 Commercial Boulevard, Tech Quarter",
            city="Bengaluru",
            state="Karnataka",
            postal_code="560001",
            country="India",
        )
        db.add(branch)
        await db.flush()

    # 4. Seed Superadmin User
    admin_stmt = select(User).where(User.email == settings.FIRST_SUPERADMIN_EMAIL)
    admin_res = await db.execute(admin_stmt)
    admin_user = admin_res.scalar_one_or_none()
    if not admin_user:
        admin_user = User(
            email=settings.FIRST_SUPERADMIN_EMAIL,
            hashed_password=get_password_hash(settings.FIRST_SUPERADMIN_PASSWORD),
            first_name=settings.FIRST_SUPERADMIN_FIRST_NAME,
            last_name=settings.FIRST_SUPERADMIN_LAST_NAME,
            is_active=True,
            is_superadmin=True,
            organization_id=org.id if org else None,
        )
        db.add(admin_user)
        await db.flush()

        super_role_stmt = select(Role).where(Role.slug == "superadmin")
        super_role_res = await db.execute(super_role_stmt)
        super_role = super_role_res.scalar_one_or_none()
        if super_role:
            db.add(UserRole(user_id=admin_user.id, role_id=super_role.id))

    await db.commit()
    logger.info("System seed check completed successfully.")
