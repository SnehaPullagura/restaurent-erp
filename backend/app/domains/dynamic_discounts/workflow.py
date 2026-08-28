"""
Happy Hour & Dynamic Promotional Yield - Workflow State Machine & Lifecycle Transitions
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import Dict, List, Optional, Set
from dataclasses import dataclass
from enum import Enum
from app.core.exceptions import BadRequestException


class DynamicDiscountsState(str, Enum):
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


class DynamicDiscountsWorkflowEngine:
    """Enforces state transition rules and lifecycle workflows for Happy Hour & Dynamic Promotional Yield."""

    ALLOWED_TRANSITIONS: Dict[DynamicDiscountsState, Set[DynamicDiscountsState]] = {
        DynamicDiscountsState.DRAFT: {DynamicDiscountsState.PENDING_REVIEW, DynamicDiscountsState.ARCHIVED},
        DynamicDiscountsState.PENDING_REVIEW: {DynamicDiscountsState.APPROVED, DynamicDiscountsState.DRAFT},
        DynamicDiscountsState.APPROVED: {DynamicDiscountsState.ACTIVE, DynamicDiscountsState.SUSPENDED},
        DynamicDiscountsState.ACTIVE: {DynamicDiscountsState.SUSPENDED, DynamicDiscountsState.ARCHIVED},
        DynamicDiscountsState.SUSPENDED: {DynamicDiscountsState.ACTIVE, DynamicDiscountsState.ARCHIVED},
        DynamicDiscountsState.ARCHIVED: set(),  # Terminal state
    }

    @classmethod
    def can_transition(cls, current_state_str: str, target_state_str: str) -> StateTransitionResult:
        try:
            current = DynamicDiscountsState(current_state_str)
            target = DynamicDiscountsState(target_state_str)
        except ValueError as e:
            return StateTransitionResult(
                is_allowed=False,
                from_state=current_state_str,
                to_state=target_state_str,
                transition_code="DYNAMI_TRANS_INVALID",
                reason=f"Invalid state specified: {e}",
            )

        valid_targets = cls.ALLOWED_TRANSITIONS.get(current, set())
        allowed = target in valid_targets

        return StateTransitionResult(
            is_allowed=allowed,
            from_state=current.value,
            to_state=target.value,
            transition_code=f"DYNAMI__TRANS_{current.value}_TO_{target.value}",
            reason=None if allowed else f"Transition from {current.value} to {target.value} is prohibited by workflow policy.",
        )

    @classmethod
    def execute_transition(cls, current_state_str: str, target_state_str: str) -> str:
        check = cls.can_transition(current_state_str, target_state_str)
        if not check.is_allowed:
            raise BadRequestException(check.reason)
        return check.to_state
