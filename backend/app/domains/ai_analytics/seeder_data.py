"""
AI Demand Forecasting & Yield Analytics - Enterprise Sample Data & Mock Fixtures
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Dict, Any


class AiAnalyticsSeedData:
    """Provides standard enterprise pre-configured seed catalog for AI Demand Forecasting & Yield Analytics."""

    DEMO_ENTITIES: List[Dict[str, Any]] = [
        {
            "code": "AI_ANA-FLAGSHIP-01",
            "name": "Standard Flagship AI Demand Forecasting & Yield Analytics Profile",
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
            "code": "AI_ANA-EXPRESS-02",
            "name": "Quick-Service Express AI Demand Forecasting & Yield Analytics Config",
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
            "code": "AI_ANA-CENTRAL-03",
            "name": "Central Commissary AI Demand Forecasting & Yield Analytics Master",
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
