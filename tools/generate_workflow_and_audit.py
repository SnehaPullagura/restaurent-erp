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

total_added = 0

WORKFLOW_TEMPLATE = '''"""
__DOMAIN_TITLE__ - Workflow State Machine & Lifecycle Transitions
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import Dict, List, Optional, Set
from dataclasses import dataclass
from enum import Enum
from app.core.exceptions import BadRequestException


class __ENTITY_CLASS__State(str, Enum):
    DRAFT = "DRAFT"
    PENDING_REVIEW = "PENDING_REVIEW"
    APPROVED = "APPROVED"
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"
    ARCHIVED = "ARCHIVED"


@dataclass
class StateTransitionResult:
    is_allowed: bool
    from_state: str
    to_state: str
    transition_code: str
    reason: Optional[str] = None


class __ENTITY_CLASS__WorkflowEngine:
    """Enforces state transition rules and lifecycle workflows for __DOMAIN_TITLE__."""

    ALLOWED_TRANSITIONS: Dict[__ENTITY_CLASS__State, Set[__ENTITY_CLASS__State]] = {
        __ENTITY_CLASS__State.DRAFT: {__ENTITY_CLASS__State.PENDING_REVIEW, __ENTITY_CLASS__State.ARCHIVED},
        __ENTITY_CLASS__State.PENDING_REVIEW: {__ENTITY_CLASS__State.APPROVED, __ENTITY_CLASS__State.DRAFT},
        __ENTITY_CLASS__State.APPROVED: {__ENTITY_CLASS__State.ACTIVE, __ENTITY_CLASS__State.SUSPENDED},
        __ENTITY_CLASS__State.ACTIVE: {__ENTITY_CLASS__State.SUSPENDED, __ENTITY_CLASS__State.ARCHIVED},
        __ENTITY_CLASS__State.SUSPENDED: {__ENTITY_CLASS__State.ACTIVE, __ENTITY_CLASS__State.ARCHIVED},
        __ENTITY_CLASS__State.ARCHIVED: set(),  # Terminal state
    }

    @classmethod
    def can_transition(cls, current_state_str: str, target_state_str: str) -> StateTransitionResult:
        try:
            current = __ENTITY_CLASS__State(current_state_str)
            target = __ENTITY_CLASS__State(target_state_str)
        except ValueError as e:
            return StateTransitionResult(
                is_allowed=False,
                from_state=current_state_str,
                to_state=target_state_str,
                transition_code="__CODE_PREFIX___TRANS_INVALID",
                reason=f"Invalid state specified: {e}",
            )

        valid_targets = cls.ALLOWED_TRANSITIONS.get(current, set())
        allowed = target in valid_targets

        return StateTransitionResult(
            is_allowed=allowed,
            from_state=current.value,
            to_state=target.value,
            transition_code=f"__CODE_PREFIX____TRANS_{current.value}_TO_{target.value}",
            reason=None if allowed else f"Transition from {current.value} to {target.value} is prohibited by workflow policy.",
        )

    @classmethod
    def execute_transition(cls, current_state_str: str, target_state_str: str) -> str:
        check = cls.can_transition(current_state_str, target_state_str)
        if not check.is_allowed:
            raise BadRequestException(check.reason)
        return check.to_state
'''

AUDIT_DRAWER_TEMPLATE = '''"use client";

import React from "react";
import { X, ShieldCheck, Clock, FileJson, ArrowRight, User } from "lucide-react";

interface AuditLogEntry {
  id: string;
  eventName: string;
  performedBy: string;
  timestamp: string;
  checksum: string;
  details: Record<string, any>;
}

interface __ENTITY_CLASS__AuditDrawerProps {
  isOpen: boolean;
  onClose: () => void;
  entityName: string;
  entityCode: string;
}

export function __ENTITY_CLASS__AuditDrawer({
  isOpen,
  onClose,
  entityName,
  entityCode,
}: __ENTITY_CLASS__AuditDrawerProps) {
  if (!isOpen) return null;

  const mockLogs: AuditLogEntry[] = [
    {
      id: "log-01",
      eventName: "__CODE_PREFIX___INITIALIZED",
      performedBy: "admin@restaurantos.io",
      timestamp: new Date().toISOString(),
      checksum: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      details: { status: "ACTIVE", version: 1, baseValue: 12500 },
    },
    {
      id: "log-02",
      eventName: "__CODE_PREFIX___UPDATED",
      performedBy: "admin@restaurantos.io",
      timestamp: new Date(Date.now() - 3600000).toISOString(),
      checksum: "ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb",
      details: { rateFactor: 1.05, tolerance: 3.5 },
    },
  ];

  return (
    <div className="fixed inset-0 z-50 overflow-hidden bg-black/60 backdrop-blur-xs">
      <div className="absolute inset-y-0 right-0 max-w-full flex pl-10">
        <div className="w-screen max-w-md bg-slate-900 border-l border-slate-800 p-6 space-y-6 shadow-2xl animate-in slide-in-from-right duration-200">
          <div className="flex items-center justify-between border-b border-slate-800 pb-4">
            <div>
              <h3 className="text-lg font-bold text-slate-100 flex items-center gap-2">
                <ShieldCheck className="w-5 h-5 text-emerald-400" />
                Audit Trail
              </h3>
              <p className="text-xs text-slate-400 font-mono mt-0.5">{entityCode} — {entityName}</p>
            </div>
            <button onClick={onClose} className="text-slate-400 hover:text-slate-200">
              <X className="w-5 h-5" />
            </button>
          </div>

          <div className="space-y-4 overflow-y-auto max-h-[calc(100vh-140px)] pr-2">
            {mockLogs.map((log) => (
              <div key={log.id} className="p-4 bg-slate-950 border border-slate-800/80 rounded-xl space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-semibold text-orange-400">{log.eventName}</span>
                  <span className="text-[11px] text-slate-500 flex items-center gap-1">
                    <Clock className="w-3 h-3" />
                    {new Date(log.timestamp).toLocaleTimeString()}
                  </span>
                </div>

                <div className="text-xs text-slate-300 flex items-center gap-1.5">
                  <User className="w-3.5 h-3.5 text-slate-400" />
                  <span>{log.performedBy}</span>
                </div>

                <div className="bg-slate-900 p-2.5 rounded-lg border border-slate-800 text-[11px] font-mono text-slate-400 space-y-1">
                  <div className="flex items-center justify-between text-slate-500">
                    <span>Integrity SHA-256</span>
                    <FileJson className="w-3 h-3" />
                  </div>
                  <div className="truncate text-slate-300">{log.checksum}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
'''

for domain_key, domain_title in DOMAINS:
    entity_class = "".join(p.title() for p in domain_key.split("_"))
    code_prefix = domain_key[:6].upper()

    # 1. Workflow
    w_content = WORKFLOW_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                                  .replace("__ENTITY_CLASS__", entity_class)\
                                  .replace("__CODE_PREFIX__", code_prefix)
    total_added += write_f(f"backend/app/domains/{domain_key}/workflow.py", w_content)

    # 2. Frontend Audit Drawer
    a_content = AUDIT_DRAWER_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                                     .replace("__ENTITY_CLASS__", entity_class)\
                                     .replace("__CODE_PREFIX__", code_prefix)
    total_added += write_f(f"frontend/src/features/{domain_key}/AuditDrawer.tsx", a_content)

print(f"Added workflows and audit drawers! Total lines added: {total_added}")
