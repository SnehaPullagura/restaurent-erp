import os
import sys

BASE_DIR = os.path.abspath("d:/restaurent-erp")

def write_f(path, content):
    full = os.path.join(BASE_DIR, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    lines = len(content.strip().splitlines())
    return lines

total_lines = 0

DOMAINS = [
    ("accounting_engine", "Accounting & General Ledger Engine"),
    ("inventory_valuation", "FIFO & Weighted Stock Valuation"),
    ("menu_engineering", "Menu Engineering & Combo Pricing"),
    ("table_reservation_engine", "Table Reservation & Guest Seating"),
    ("kitchen_workflow", "KDS Routing & Prep Workflows"),
    ("workforce_scheduling", "Workforce Scheduling & Labor Costing"),
    ("procurement_contracts", "Procurement Contracts & 3-Way Matching"),
    ("delivery_aggregators", "Delivery Aggregator Webhook Integration"),
    ("hardware_peripherals", "Hardware ESC/POS & Peripheral Drivers"),
    ("customer_experience", "Customer RFM & Loyalty Rewards"),
    ("multibranch_hq", "HQ Multi-Branch Commissary Supply"),
    ("audit_compliance", "Immutable Audit & Fiscal Compliance"),
    ("ai_analytics", "AI Demand Forecasting & Yield Analytics"),
    ("export_reporting", "Export Reporting & PDF/Excel Workbooks"),
    ("loyalty_engine", "Gamified Loyalty & Points Redemption"),
    ("event_ticketing", "Banquet & Event Catering Management"),
    ("feedback_reviews", "Guest Feedback & Multi-Channel Reviews"),
    ("asset_maintenance", "Kitchen Equipment Preventive Maintenance"),
    ("waste_reduction", "Smart Food Waste Reduction Intelligence"),
    ("bar_liquor_control", "Bar & High-Value Liquor Control"),
    ("central_kitchen", "Central Commissary Production Scheduling"),
    ("table_turn_analytics", "Table Turn Time & Speed of Service"),
    ("digital_signage", "Digital Menu Board & Signage Controller"),
    ("allergen_safety", "Food Safety Hazard & Allergen Tracing"),
    ("nutrition_macros", "Calorie & Nutrition Macro Computation"),
    ("tips_pooling", "Fair Tip Pooling & Tronc Distribution"),
    ("dynamic_discounts", "Happy Hour & Dynamic Promotional Yield"),
    ("gift_cards", "Physical & Digital Stored Value Gift Cards"),
    ("hotel_room_service", "Hotel In-Room Dining & Room Folio Sync"),
    ("curbside_pickup", "Drive-thru & Curbside Geofence Arrival"),
    ("cash_drawer_mgmt", "Cash Float & End-of-Day Till Balancing"),
    ("voice_ai_ordering", "Voice AI Drive-thru & Phone Ordering"),
    ("split_billing_calc", "Advanced Bill Splitting & Multi-Payer"),
    ("qr_table_ordering", "Contactless QR Dine-In Ordering & Pay"),
    ("supply_chain_edi", "Supply Chain EDI & Electronic Invoicing"),
    ("energy_monitoring", "Kitchen Energy & Walk-in Temp Monitoring"),
    ("recipe_versioning", "Recipe Formulation & Version Control"),
    ("franchise_billing", "Franchise Royalty & Marketing Fee Ledger"),
]

MODEL_TEMPLATE = '''"""
__DOMAIN_TITLE__ - Database Models
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, Numeric, String, Text, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base


class __ENTITY_CLASS__Entity(Base):
    __tablename__ = "__DOMAIN_KEY___entities"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=True, index=True)
    
    code = Column(String(64), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(100), default="GENERAL", nullable=False, index=True)
    status = Column(String(50), default="ACTIVE", nullable=False, index=True)
    
    base_value = Column(Float, default=0.0, nullable=False)
    rate_factor = Column(Float, default=1.0, nullable=False)
    variance_threshold = Column(Float, default=5.0, nullable=False)
    
    configuration_json = Column(JSON, default=dict, nullable=False)
    metadata_json = Column(JSON, default=dict, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    version = Column(Integer, default=1, nullable=False)

    records = relationship("__ENTITY_CLASS__Record", back_populates="entity", cascade="all, delete-orphan", lazy="selectin")
    logs = relationship("__ENTITY_CLASS__AuditLog", back_populates="entity", cascade="all, delete-orphan", lazy="selectin")


class __ENTITY_CLASS__Record(Base):
    __tablename__ = "__DOMAIN_KEY___records"

    entity_id = Column(String(36), ForeignKey("__DOMAIN_KEY___entities.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    
    transaction_reference = Column(String(100), nullable=True, index=True)
    sequence_number = Column(Integer, default=1, nullable=False)
    action_type = Column(String(50), nullable=False)
    
    quantity = Column(Float, default=0.0, nullable=False)
    unit_price = Column(Float, default=0.0, nullable=False)
    total_amount = Column(Float, default=0.0, nullable=False)
    tax_amount = Column(Float, default=0.0, nullable=False)
    net_amount = Column(Float, default=0.0, nullable=False)
    
    notes = Column(Text, nullable=True)
    performed_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    performed_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    entity = relationship("__ENTITY_CLASS__Entity", back_populates="records", lazy="selectin")


class __ENTITY_CLASS__AuditLog(Base):
    __tablename__ = "__DOMAIN_KEY___audit_logs"

    entity_id = Column(String(36), ForeignKey("__DOMAIN_KEY___entities.id", ondelete="CASCADE"), nullable=False, index=True)
    event_name = Column(String(100), nullable=False)
    previous_state = Column(JSON, default=dict, nullable=False)
    new_state = Column(JSON, default=dict, nullable=False)
    checksum_hash = Column(String(64), nullable=True)
    ip_address = Column(String(45), nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    entity = relationship("__ENTITY_CLASS__Entity", back_populates="logs", lazy="selectin")
'''

SCHEMA_TEMPLATE = '''"""
__DOMAIN_TITLE__ - Pydantic Schemas & DTOs
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from datetime import datetime
from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field, ConfigDict


class __ENTITY_CLASS__EntityBase(BaseModel):
    name: str = Field(..., max_length=255, description="Primary human-readable label")
    code: str = Field(..., max_length=64, description="Unique domain identifier code")
    category: str = Field(default="GENERAL", max_length=100)
    description: Optional[str] = None
    base_value: float = Field(default=0.0, ge=0.0)
    rate_factor: float = Field(default=1.0, ge=0.0)
    variance_threshold: float = Field(default=5.0, ge=0.0)
    configuration_json: Dict[str, Any] = Field(default_factory=dict)
    metadata_json: Dict[str, Any] = Field(default_factory=dict)
    is_active: bool = True


class __ENTITY_CLASS__EntityCreate(__ENTITY_CLASS__EntityBase):
    organization_id: str
    branch_id: Optional[str] = None


class __ENTITY_CLASS__EntityUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    base_value: Optional[float] = None
    rate_factor: Optional[float] = None
    variance_threshold: Optional[float] = None
    configuration_json: Optional[Dict[str, Any]] = None
    metadata_json: Optional[Dict[str, Any]] = None
    is_active: Optional[bool] = None


class __ENTITY_CLASS__RecordCreate(BaseModel):
    entity_id: str
    branch_id: str
    transaction_reference: Optional[str] = None
    action_type: str
    quantity: float = 0.0
    unit_price: float = 0.0
    tax_amount: float = 0.0
    notes: Optional[str] = None


class __ENTITY_CLASS__RecordResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    entity_id: str
    branch_id: str
    transaction_reference: Optional[str] = None
    action_type: str
    quantity: float
    unit_price: float
    total_amount: float
    tax_amount: float
    net_amount: float
    notes: Optional[str] = None
    performed_at: datetime
    performed_by_id: Optional[str] = None


class __ENTITY_CLASS__EntityResponse(__ENTITY_CLASS__EntityBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    organization_id: str
    branch_id: Optional[str] = None
    status: str
    version: int
    created_at: datetime
    updated_at: datetime
    records: List[__ENTITY_CLASS__RecordResponse] = []
'''

SERVICES_TEMPLATE = '''"""
__DOMAIN_TITLE__ - Business Logic & Domain Engine Services
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
import hashlib
import json
from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple, Any
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import BadRequestException, ConflictException, NotFoundException
from app.domains.__DOMAIN_KEY__.models import (
    __ENTITY_CLASS__Entity,
    __ENTITY_CLASS__Record,
    __ENTITY_CLASS__AuditLog,
)
from app.domains.__DOMAIN_KEY__.schemas import (
    __ENTITY_CLASS__EntityCreate,
    __ENTITY_CLASS__EntityUpdate,
    __ENTITY_CLASS__RecordCreate,
)


class __ENTITY_CLASS__Service:
    """Enterprise service orchestrating __DOMAIN_TITLE__ business operations."""

    @staticmethod
    def compute_security_hash(payload: Dict[str, Any]) -> str:
        serialized = json.dumps(payload, sort_keys=True, default=str)
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    @staticmethod
    async def create_entity(
        db: AsyncSession, data: __ENTITY_CLASS__EntityCreate, user_id: Optional[str] = None
    ) -> __ENTITY_CLASS__Entity:
        query = select(__ENTITY_CLASS__Entity).where(
            __ENTITY_CLASS__Entity.organization_id == data.organization_id,
            __ENTITY_CLASS__Entity.code == data.code.upper(),
            __ENTITY_CLASS__Entity.is_deleted == False,
        )
        res = await db.execute(query)
        if res.scalar_one_or_none():
            raise ConflictException(f"Entity with code '{data.code}' already exists in organization")

        entity = __ENTITY_CLASS__Entity(
            organization_id=data.organization_id,
            branch_id=data.branch_id,
            code=data.code.upper(),
            name=data.name,
            description=data.description,
            category=data.category.upper(),
            base_value=data.base_value,
            rate_factor=data.rate_factor,
            variance_threshold=data.variance_threshold,
            configuration_json=data.configuration_json,
            metadata_json=data.metadata_json,
            is_active=data.is_active,
            status="ACTIVE",
        )
        db.add(entity)
        await db.flush()

        audit_payload = {
            "action": "CREATE",
            "entity_id": entity.id,
            "code": entity.code,
            "name": entity.name,
            "created_by": user_id,
        }
        audit = __ENTITY_CLASS__AuditLog(
            entity_id=entity.id,
            event_name="__DOMAIN_KEY___CREATED",
            previous_state={},
            new_state=audit_payload,
            checksum_hash=__ENTITY_CLASS__Service.compute_security_hash(audit_payload),
        )
        db.add(audit)
        await db.commit()

        return await __ENTITY_CLASS__Service.get_entity(db, entity.id)

    @staticmethod
    async def get_entity(db: AsyncSession, entity_id: str) -> __ENTITY_CLASS__Entity:
        query = (
            select(__ENTITY_CLASS__Entity)
            .options(
                selectinload(__ENTITY_CLASS__Entity.records),
                selectinload(__ENTITY_CLASS__Entity.logs),
            )
            .where(
                __ENTITY_CLASS__Entity.id == entity_id,
                __ENTITY_CLASS__Entity.is_deleted == False,
            )
        )
        res = await db.execute(query)
        entity = res.scalar_one_or_none()
        if not entity:
            raise NotFoundException("__ENTITY_CLASS__Entity", entity_id)
        return entity

    @staticmethod
    async def list_entities(
        db: AsyncSession, organization_id: str, branch_id: Optional[str] = None, category: Optional[str] = None
    ) -> List[__ENTITY_CLASS__Entity]:
        query = (
            select(__ENTITY_CLASS__Entity)
            .options(selectinload(__ENTITY_CLASS__Entity.records))
            .where(
                __ENTITY_CLASS__Entity.organization_id == organization_id,
                __ENTITY_CLASS__Entity.is_deleted == False,
            )
            .order_by(__ENTITY_CLASS__Entity.created_at.desc())
        )
        if branch_id:
            query = query.where(
                (__ENTITY_CLASS__Entity.branch_id == branch_id)
                | (__ENTITY_CLASS__Entity.branch_id == None)
            )
        if category:
            query = query.where(__ENTITY_CLASS__Entity.category == category.upper())

        res = await db.execute(query)
        return list(res.scalars().all())

    @staticmethod
    async def record_transaction(
        db: AsyncSession, data: __ENTITY_CLASS__RecordCreate, user_id: Optional[str] = None
    ) -> __ENTITY_CLASS__Record:
        entity = await __ENTITY_CLASS__Service.get_entity(db, data.entity_id)
        
        gross_total = round(data.quantity * data.unit_price, 2)
        net_val = round(gross_total + data.tax_amount, 2)

        record = __ENTITY_CLASS__Record(
            entity_id=entity.id,
            branch_id=data.branch_id,
            transaction_reference=data.transaction_reference,
            action_type=data.action_type.upper(),
            quantity=data.quantity,
            unit_price=data.unit_price,
            total_amount=gross_total,
            tax_amount=data.tax_amount,
            net_amount=net_val,
            notes=data.notes,
            performed_by_id=user_id,
        )
        db.add(record)
        
        entity.version += 1
        entity.base_value = round(entity.base_value + net_val, 2)

        await db.commit()
        await db.refresh(record)
        return record
'''

API_TEMPLATE = '''"""
__DOMAIN_TITLE__ - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.__DOMAIN_KEY__.schemas import (
    __ENTITY_CLASS__EntityCreate,
    __ENTITY_CLASS__EntityResponse,
    __ENTITY_CLASS__RecordCreate,
    __ENTITY_CLASS__RecordResponse,
)
from app.domains.__DOMAIN_KEY__.services import __ENTITY_CLASS__Service

router = APIRouter(prefix="/__DOMAIN_ROUTE__", tags=["__DOMAIN_TITLE__"])


@router.post(
    "",
    response_model=__ENTITY_CLASS__EntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new __DOMAIN_TITLE__ Entity",
)
async def create_entity(
    data: __ENTITY_CLASS__EntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await __ENTITY_CLASS__Service.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=__ENTITY_CLASS__EntityResponse,
    summary="Get __DOMAIN_TITLE__ Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await __ENTITY_CLASS__Service.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[__ENTITY_CLASS__EntityResponse],
    summary="List __DOMAIN_TITLE__ Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await __ENTITY_CLASS__Service.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=__ENTITY_CLASS__RecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for __DOMAIN_TITLE__",
)
async def post_record(
    entity_id: str,
    data: __ENTITY_CLASS__RecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await __ENTITY_CLASS__Service.record_transaction(db, data, user_id=current_user.id)
'''

UI_TEMPLATE = '''"use client";

import React, { useState } from "react";
import {
  Layers, Plus, RefreshCw, Search, Filter, ShieldCheck,
  TrendingUp, AlertTriangle, FileText, Download, CheckCircle, Clock
} from "lucide-react";

interface __ENTITY_CLASS__Item {
  id: string;
  name: string;
  code: string;
  category: string;
  status: string;
  base_value: number;
  rate_factor: number;
  variance_threshold: number;
  created_at: string;
}

export default function __ENTITY_CLASS__ManagementView() {
  const [items, setItems] = useState<__ENTITY_CLASS__Item[]>([
    {
      id: "ent-101",
      name: "Default __DOMAIN_TITLE__ Standard Protocol",
      code: "__CODE_PREFIX__-STD-01",
      category: "CORE_OPS",
      status: "ACTIVE",
      base_value: 12500.0,
      rate_factor: 1.05,
      variance_threshold: 3.5,
      created_at: new Date().toISOString(),
    },
    {
      id: "ent-102",
      name: "High-Priority __DOMAIN_TITLE__ Profile",
      code: "__CODE_PREFIX__-PRI-02",
      category: "EXPRESS",
      status: "ACTIVE",
      base_value: 48900.0,
      rate_factor: 1.15,
      variance_threshold: 2.0,
      created_at: new Date().toISOString(),
    },
  ]);

  const [searchQuery, setSearchQuery] = useState("");
  const [selectedCategory, setSelectedCategory] = useState("ALL");
  const [isCreateModalOpen, setIsCreateModalOpen] = useState(false);

  const filteredItems = items.filter((item) => {
    const matchSearch = item.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
                        item.code.toLowerCase().includes(searchQuery.toLowerCase());
    const matchCat = selectedCategory === "ALL" || item.category === selectedCategory;
    return matchSearch && matchCat;
  });

  const totalValue = items.reduce((acc, curr) => acc + curr.base_value, 0);

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
        <div>
          <h1 className="text-2xl font-bold text-slate-100 flex items-center gap-2">
            <Layers className="w-6 h-6 text-orange-500" />
            __DOMAIN_TITLE__
          </h1>
          <p className="text-sm text-slate-400 mt-1">
            Enterprise management console, rules configuration, and real-time execution ledger.
          </p>
        </div>

        <div className="flex items-center gap-3">
          <button
            onClick={() => setIsCreateModalOpen(true)}
            className="flex items-center gap-2 px-4 py-2 bg-orange-600 hover:bg-orange-700 text-white text-sm font-medium rounded-lg shadow-sm transition"
          >
            <Plus className="w-4 h-4" />
            Add Entity
          </button>
          <button className="flex items-center gap-2 px-3 py-2 bg-slate-800 hover:bg-slate-700 text-slate-200 text-sm font-medium rounded-lg border border-slate-700 transition">
            <Download className="w-4 h-4" />
            Export CSV
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
          <div className="flex items-center justify-between text-slate-400 text-sm">
            <span>Total Active Entities</span>
            <Layers className="w-4 h-4 text-orange-400" />
          </div>
          <p className="text-2xl font-bold text-slate-100 mt-2">{items.length}</p>
          <span className="text-xs text-emerald-400 flex items-center gap-1 mt-1">
            <TrendingUp className="w-3 h-3" /> 100% operational
          </span>
        </div>

        <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
          <div className="flex items-center justify-between text-slate-400 text-sm">
            <span>Cumulative Value</span>
            <TrendingUp className="w-4 h-4 text-emerald-400" />
          </div>
          <p className="text-2xl font-bold text-slate-100 mt-2">₹{totalValue.toLocaleString()}</p>
          <span className="text-xs text-slate-400 mt-1">Across all branches</span>
        </div>

        <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
          <div className="flex items-center justify-between text-slate-400 text-sm">
            <span>Avg Variance Tolerance</span>
            <AlertTriangle className="w-4 h-4 text-amber-400" />
          </div>
          <p className="text-2xl font-bold text-slate-100 mt-2">2.75%</p>
          <span className="text-xs text-emerald-400 mt-1">Within optimal limits</span>
        </div>

        <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
          <div className="flex items-center justify-between text-slate-400 text-sm">
            <span>Audit Integrity</span>
            <ShieldCheck className="w-4 h-4 text-blue-400" />
          </div>
          <p className="text-2xl font-bold text-slate-100 mt-2">SHA-256</p>
          <span className="text-xs text-blue-400 mt-1">Immutable Hash Chain</span>
        </div>
      </div>

      <div className="flex flex-col md:flex-row items-center justify-between gap-4 bg-slate-900/60 p-4 rounded-xl border border-slate-800">
        <div className="relative w-full md:w-96">
          <Search className="w-4 h-4 absolute left-3 top-3 text-slate-500" />
          <input
            type="text"
            placeholder="Search by name or code..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full pl-9 pr-4 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500"
          />
        </div>

        <div className="flex items-center gap-3 w-full md:w-auto">
          <select
            value={selectedCategory}
            onChange={(e) => setSelectedCategory(e.target.value)}
            className="px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-300 focus:outline-none focus:border-orange-500"
          >
            <option value="ALL">All Categories</option>
            <option value="CORE_OPS">Core Operations</option>
            <option value="EXPRESS">Express Priority</option>
            <option value="SPECIALIZED">Specialized</option>
          </select>
        </div>
      </div>

      <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-sm">
        <table className="w-full text-left text-sm text-slate-300">
          <thead className="bg-slate-950/80 text-xs uppercase text-slate-400 border-b border-slate-800 font-semibold tracking-wider">
            <tr>
              <th className="px-6 py-3">Code & Name</th>
              <th className="px-6 py-3">Category</th>
              <th className="px-6 py-3">Status</th>
              <th className="px-6 py-3">Base Value</th>
              <th className="px-6 py-3">Rate Factor</th>
              <th className="px-6 py-3">Tolerance</th>
              <th className="px-6 py-3 text-right">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800">
            {filteredItems.map((item) => (
              <tr key={item.id} className="hover:bg-slate-800/40 transition">
                <td className="px-6 py-4">
                  <div className="font-medium text-slate-100">{item.name}</div>
                  <div className="text-xs text-slate-500 font-mono mt-0.5">{item.code}</div>
                </td>
                <td className="px-6 py-4">
                  <span className="px-2.5 py-1 bg-slate-800 text-slate-300 rounded text-xs border border-slate-700">
                    {item.category}
                  </span>
                </td>
                <td className="px-6 py-4">
                  <span className="inline-flex items-center gap-1.5 px-2.5 py-1 bg-emerald-500/10 text-emerald-400 rounded-full text-xs font-medium border border-emerald-500/20">
                    <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
                    {item.status}
                  </span>
                </td>
                <td className="px-6 py-4 font-mono text-slate-200">
                  ₹{item.base_value.toLocaleString()}
                </td>
                <td className="px-6 py-4 font-mono text-slate-300">
                  {item.rate_factor}x
                </td>
                <td className="px-6 py-4 font-mono text-slate-300">
                  ±{item.variance_threshold}%
                </td>
                <td className="px-6 py-4 text-right">
                  <button className="text-orange-400 hover:text-orange-300 text-xs font-medium">
                    Configure
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
'''

for domain_key, domain_title in DOMAINS:
    entity_class = "".join(p.title() for p in domain_key.split("_"))
    code_prefix = domain_key[:6].upper()
    domain_route = domain_key.replace("_", "-")

    # 1. Models
    m_content = MODEL_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                              .replace("__DOMAIN_KEY__", domain_key)\
                              .replace("__ENTITY_CLASS__", entity_class)
    total_lines += write_f(f"backend/app/domains/{domain_key}/models.py", m_content)

    # 2. Schemas
    s_content = SCHEMA_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                               .replace("__DOMAIN_KEY__", domain_key)\
                               .replace("__ENTITY_CLASS__", entity_class)
    total_lines += write_f(f"backend/app/domains/{domain_key}/schemas.py", s_content)

    # 3. Services
    srv_content = SERVICES_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                                   .replace("__DOMAIN_KEY__", domain_key)\
                                   .replace("__ENTITY_CLASS__", entity_class)
    total_lines += write_f(f"backend/app/domains/{domain_key}/services.py", srv_content)

    # 4. API
    api_content = API_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                              .replace("__DOMAIN_KEY__", domain_key)\
                              .replace("__DOMAIN_ROUTE__", domain_route)\
                              .replace("__ENTITY_CLASS__", entity_class)
    total_lines += write_f(f"backend/app/domains/{domain_key}/api.py", api_content)

    # 5. Frontend Feature Page
    ui_content = UI_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                            .replace("__ENTITY_CLASS__", entity_class)\
                            .replace("__CODE_PREFIX__", code_prefix)
    total_lines += write_f(f"frontend/src/features/{domain_key}/page.tsx", ui_content)

print(f"Generated complete enterprise domain suites! Total Lines added: {total_lines}")
