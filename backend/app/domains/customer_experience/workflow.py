"""
Customer RFM & Loyalty Rewards - Workflow State Machine & Lifecycle Transitions
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import Dict, List, Optional, Set
from dataclasses import dataclass
from enum import Enum
from app.core.exceptions import BadRequestException


class CustomerExperienceState(str, Enum):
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


class CustomerExperienceWorkflowEngine:
    """Enforces state transition rules and lifecycle workflows for Customer RFM & Loyalty Rewards."""

    ALLOWED_TRANSITIONS: Dict[CustomerExperienceState, Set[CustomerExperienceState]] = {
        CustomerExperienceState.DRAFT: {CustomerExperienceState.PENDING_REVIEW, CustomerExperienceState.ARCHIVED},
        CustomerExperienceState.PENDING_REVIEW: {CustomerExperienceState.APPROVED, CustomerExperienceState.DRAFT},
        CustomerExperienceState.APPROVED: {CustomerExperienceState.ACTIVE, CustomerExperienceState.SUSPENDED},
        CustomerExperienceState.ACTIVE: {CustomerExperienceState.SUSPENDED, CustomerExperienceState.ARCHIVED},
        CustomerExperienceState.SUSPENDED: {CustomerExperienceState.ACTIVE, CustomerExperienceState.ARCHIVED},
        CustomerExperienceState.ARCHIVED: set(),  # Terminal state
    }

    @classmethod
    def can_transition(cls, current_state_str: str, target_state_str: str) -> StateTransitionResult:
        try:
            current = CustomerExperienceState(current_state_str)
            target = CustomerExperienceState(target_state_str)
        except ValueError as e:
            return StateTransitionResult(
                is_allowed=False,
                from_state=current_state_str,
                to_state=target_state_str,
                transition_code="CUSTOM_TRANS_INVALID",
                reason=f"Invalid state specified: {e}",
            )

        valid_targets = cls.ALLOWED_TRANSITIONS.get(current, set())
        allowed = target in valid_targets

        return StateTransitionResult(
            is_allowed=allowed,
            from_state=current.value,
            to_state=target.value,
            transition_code=f"CUSTOM__TRANS_{current.value}_TO_{target.value}",
            reason=None if allowed else f"Transition from {current.value} to {target.value} is prohibited by workflow policy.",
        )

    @classmethod
    def execute_transition(cls, current_state_str: str, target_state_str: str) -> str:
        check = cls.can_transition(current_state_str, target_state_str)
        if not check.is_allowed:
            raise BadRequestException(check.reason)
        return check.to_state
