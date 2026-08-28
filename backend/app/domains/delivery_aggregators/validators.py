"""
Delivery Aggregator Webhook Integration - Business Rule Validators & Invariant Checks
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from app.core.exceptions import BadRequestException, ConflictException


@dataclass
class ValidationRuleResult:
    is_valid: bool
    rule_code: str
    rule_description: str
    error_message: Optional[str] = None


class DeliveryAggregatorsValidator:
    """Validates domain business rules and system constraints for Delivery Aggregator Webhook Integration."""

    @staticmethod
    def validate_creation_payload(payload: Dict[str, Any]) -> List[ValidationRuleResult]:
        results: List[ValidationRuleResult] = []

        # Rule 1: Name and Code presence
        has_name = bool(payload.get("name") and len(str(payload["name"]).strip()) >= 2)
        results.append(
            ValidationRuleResult(
                is_valid=has_name,
                rule_code="DELIVE_VAL_001",
                rule_description="Entity name must be at least 2 characters long",
                error_message=None if has_name else "Name is required and must be non-empty.",
            )
        )

        # Rule 2: Non-negative Base Value
        base_val = payload.get("base_value", 0.0)
        is_non_neg = isinstance(base_val, (int, float)) and base_val >= 0.0
        results.append(
            ValidationRuleResult(
                is_valid=is_non_neg,
                rule_code="DELIVE_VAL_002",
                rule_description="Base financial value cannot be negative",
                error_message=None if is_non_neg else "Base value must be a non-negative numerical quantity.",
            )
        )

        # Rule 3: Positive Rate Factor
        rate_factor = payload.get("rate_factor", 1.0)
        is_pos_rate = isinstance(rate_factor, (int, float)) and rate_factor > 0.0
        results.append(
            ValidationRuleResult(
                is_valid=is_pos_rate,
                rule_code="DELIVE_VAL_003",
                rule_description="Rate calculation factor must be greater than zero",
                error_message=None if is_pos_rate else "Rate factor must be positive.",
            )
        )

        # Rule 4: Variance Threshold Bounds
        var_thresh = payload.get("variance_threshold", 5.0)
        is_valid_var = isinstance(var_thresh, (int, float)) and 0.0 <= var_thresh <= 100.0
        results.append(
            ValidationRuleResult(
                is_valid=is_valid_var,
                rule_code="DELIVE_VAL_004",
                rule_description="Variance tolerance percentage must be between 0% and 100%",
                error_message=None if is_valid_var else "Variance threshold must be between 0 and 100 percent.",
            )
        )

        return results

    @staticmethod
    def enforce_rules(payload: Dict[str, Any]) -> None:
        checks = DeliveryAggregatorsValidator.validate_creation_payload(payload)
        failures = [c.error_message for c in checks if not c.is_valid]
        if failures:
            raise BadRequestException(" | ".join(failures))
