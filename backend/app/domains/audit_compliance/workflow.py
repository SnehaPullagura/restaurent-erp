"""
Immutable Audit & Fiscal Compliance - Workflow State Machine & Lifecycle Transitions
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import Dict, List, Optional, Set
from dataclasses import dataclass
from enum import Enum
from app.core.exceptions import BadRequestException


class AuditComplianceState(str, Enum):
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


class AuditComplianceWorkflowEngine:
    """Enforces state transition rules and lifecycle workflows for Immutable Audit & Fiscal Compliance."""

    ALLOWED_TRANSITIONS: Dict[AuditComplianceState, Set[AuditComplianceState]] = {
        AuditComplianceState.DRAFT: {AuditComplianceState.PENDING_REVIEW, AuditComplianceState.ARCHIVED},
        AuditComplianceState.PENDING_REVIEW: {AuditComplianceState.APPROVED, AuditComplianceState.DRAFT},
        AuditComplianceState.APPROVED: {AuditComplianceState.ACTIVE, AuditComplianceState.SUSPENDED},
        AuditComplianceState.ACTIVE: {AuditComplianceState.SUSPENDED, AuditComplianceState.ARCHIVED},
        AuditComplianceState.SUSPENDED: {AuditComplianceState.ACTIVE, AuditComplianceState.ARCHIVED},
        AuditComplianceState.ARCHIVED: set(),  # Terminal state
    }

    @classmethod
    def can_transition(cls, current_state_str: str, target_state_str: str) -> StateTransitionResult:
        try:
            current = AuditComplianceState(current_state_str)
            target = AuditComplianceState(target_state_str)
        except ValueError as e:
            return StateTransitionResult(
                is_allowed=False,
                from_state=current_state_str,
                to_state=target_state_str,
                transition_code="AUDIT__TRANS_INVALID",
                reason=f"Invalid state specified: {e}",
            )

        valid_targets = cls.ALLOWED_TRANSITIONS.get(current, set())
        allowed = target in valid_targets

        return StateTransitionResult(
            is_allowed=allowed,
            from_state=current.value,
            to_state=target.value,
            transition_code=f"AUDIT___TRANS_{current.value}_TO_{target.value}",
            reason=None if allowed else f"Transition from {current.value} to {target.value} is prohibited by workflow policy.",
        )

    @classmethod
    def execute_transition(cls, current_state_str: str, target_state_str: str) -> str:
        check = cls.can_transition(current_state_str, target_state_str)
        if not check.is_allowed:
            raise BadRequestException(check.reason)
        return check.to_state
