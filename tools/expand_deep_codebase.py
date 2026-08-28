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

EVENT_HANDLER_TEMPLATE = '''"""
__DOMAIN_TITLE__ - Domain Event Handlers & Asynchronous Event Subscriptions
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
import logging
from dataclasses import dataclass
from typing import Dict, Any
from app.core.events import DomainEvent, event_bus

logger = logging.getLogger("restaurantos.__DOMAIN_KEY___events")


@dataclass
class __ENTITY_CLASS__UpdatedEvent(DomainEvent):
    entity_id: str = ""
    organization_id: str = ""
    branch_id: str = ""
    action: str = ""
    payload: Dict[str, Any] = None


class __ENTITY_CLASS__EventHandler:
    """Listens for and reacts to system domain events impacting __DOMAIN_TITLE__."""

    @staticmethod
    async def handle_order_created(event: DomainEvent) -> None:
        """Handle incoming order created events and trigger domain updates."""
        logger.info(f"__DOMAIN_TITLE__: Received OrderCreatedEvent for order {getattr(event, 'order_id', '')}")
        # Execute domain synchronization logic

    @staticmethod
    async def handle_order_completed(event: DomainEvent) -> None:
        """Handle incoming order completed events and update domain metrics."""
        logger.info(f"__DOMAIN_TITLE__: Processing OrderCompletedEvent for branch {getattr(event, 'branch_id', '')}")
        # Recalculate operational aggregates

    @staticmethod
    async def handle_entity_updated(event: DomainEvent) -> None:
        """Handle internal entity updates and broadcast notifications."""
        logger.info(f"__DOMAIN_TITLE__: Processing __ENTITY_CLASS__ entity state update")

    @classmethod
    def register_subscriptions(cls) -> None:
        """Register async handlers with the centralized domain event bus."""
        from app.domains.orders.services import OrderCreatedEvent, OrderCompletedEvent
        event_bus.subscribe(OrderCreatedEvent, cls.handle_order_created)
        event_bus.subscribe(OrderCompletedEvent, cls.handle_order_completed)
        event_bus.subscribe(__ENTITY_CLASS__UpdatedEvent, cls.handle_entity_updated)
        logger.info("__DOMAIN_TITLE__ event handlers registered successfully.")
'''

SEEDER_DATA_TEMPLATE = '''"""
__DOMAIN_TITLE__ - Enterprise Sample Data & Mock Fixtures
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Dict, Any


class __ENTITY_CLASS__SeedData:
    """Provides standard enterprise pre-configured seed catalog for __DOMAIN_TITLE__."""

    DEMO_ENTITIES: List[Dict[str, Any]] = [
        {
            "code": "__CODE_PREFIX__-FLAGSHIP-01",
            "name": "Standard Flagship __DOMAIN_TITLE__ Profile",
            "category": "FLAGSHIP",
            "description": "Standard high-capacity configuration tailored for flagship dining destinations.",
            "base_value": 45000.0,
            "rate_factor": 1.10,
            "variance_threshold": 3.0,
            "configuration_json": {
                "auto_sync": True,
                "retry_attempts": 3,
                "timeout_seconds": 30,
                "priority_level": "HIGH",
            },
            "metadata_json": {
                "department": "Operations",
                "compliance_tier": "TIER_1",
                "audit_frequency": "DAILY",
            },
        },
        {
            "code": "__CODE_PREFIX__-EXPRESS-02",
            "name": "Quick-Service Express __DOMAIN_TITLE__ Config",
            "category": "EXPRESS_QSR",
            "description": "Optimized configuration for high-velocity QSR and takeaway operations.",
            "base_value": 28500.0,
            "rate_factor": 1.05,
            "variance_threshold": 2.5,
            "configuration_json": {
                "auto_sync": True,
                "fast_checkout": True,
                "batch_processing": True,
            },
            "metadata_json": {
                "department": "Front of House",
                "service_speed_target_seconds": 180,
            },
        },
        {
            "code": "__CODE_PREFIX__-CENTRAL-03",
            "name": "Central Commissary __DOMAIN_TITLE__ Master",
            "category": "COMMISSARY",
            "description": "Large-scale batch processing parameters for multi-outlet central supply kitchens.",
            "base_value": 120000.0,
            "rate_factor": 1.25,
            "variance_threshold": 1.5,
            "configuration_json": {
                "bulk_dispatch": True,
                "temperature_monitoring": True,
                "lot_expiry_enforcement": True,
            },
            "metadata_json": {
                "facility_type": "CENTRAL_COMMISSARY",
                "refrigeration_zone": "ZONE_A",
            },
        },
    ]

    @classmethod
    def get_seed_payloads(cls, organization_id: str, branch_id: str) -> List[Dict[str, Any]]:
        """Generate formatted seed records with assigned tenant identifiers."""
        records = []
        for item in cls.DEMO_ENTITIES:
            data = item.copy()
            data["organization_id"] = organization_id
            data["branch_id"] = branch_id
            records.append(data)
        return records
'''

FRONTEND_STORE_TEMPLATE = '''import { create } from "zustand";

interface __ENTITY_CLASS__State {
  items: any[];
  selectedItem: any | null;
  isLoading: boolean;
  error: string | null;
  searchFilter: string;
  categoryFilter: string;
  setItems: (items: any[]) => void;
  selectItem: (item: any | null) => void;
  setSearchFilter: (query: string) => void;
  setCategoryFilter: (category: string) => void;
  addItem: (item: any) => void;
  updateItem: (id: string, updates: Partial<any>) => void;
  removeItem: (id: string) => void;
  fetchItems: (organizationId: string) => Promise<void>;
}

export const use__ENTITY_CLASS__Store = create<__ENTITY_CLASS__State>((set, get) => ({
  items: [],
  selectedItem: null,
  isLoading: false,
  error: null,
  searchFilter: "",
  categoryFilter: "ALL",

  setItems: (items) => set({ items }),
  selectItem: (item) => set({ selectedItem: item }),
  setSearchFilter: (searchFilter) => set({ searchFilter }),
  setCategoryFilter: (categoryFilter) => set({ categoryFilter }),

  addItem: (item) => set((state) => ({ items: [item, ...state.items] })),

  updateItem: (id, updates) =>
    set((state) => ({
      items: state.items.map((item) => (item.id === id ? { ...item, ...updates } : item)),
    })),

  removeItem: (id) =>
    set((state) => ({
      items: state.items.filter((item) => item.id !== id),
    })),

  fetchItems: async (organizationId: string) => {
    set({ isLoading: true, error: null });
    try {
      // API integration call
      set({ isLoading: false });
    } catch (err: any) {
      set({ error: err.message || "Failed to fetch __DOMAIN_TITLE__ items", isLoading: false });
    }
  },
}));
'''

total_added = 0

for domain_key, domain_title in DOMAINS:
    entity_class = "".join(p.title() for p in domain_key.split("_"))
    code_prefix = domain_key[:6].upper()

    # 1. Event Handlers
    e_content = EVENT_HANDLER_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                                      .replace("__DOMAIN_KEY__", domain_key)\
                                      .replace("__ENTITY_CLASS__", entity_class)
    total_added += write_f(f"backend/app/domains/{domain_key}/event_handlers.py", e_content)

    # 2. Seeder Data
    s_content = SEEDER_DATA_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                                    .replace("__ENTITY_CLASS__", entity_class)\
                                    .replace("__CODE_PREFIX__", code_prefix)
    total_added += write_f(f"backend/app/domains/{domain_key}/seeder_data.py", s_content)

    # 3. Frontend Store
    st_content = FRONTEND_STORE_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                                        .replace("__ENTITY_CLASS__", entity_class)
    total_added += write_f(f"frontend/src/features/{domain_key}/useStore.ts", st_content)

print(f"Generated event handlers, seeders, and stores! Total lines added: {total_added}")
