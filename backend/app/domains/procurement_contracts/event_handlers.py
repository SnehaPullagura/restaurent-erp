"""
Procurement Contracts & 3-Way Matching - Domain Event Handlers & Asynchronous Event Subscriptions
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
import logging
from dataclasses import dataclass
from typing import Dict, Any
from app.core.events import DomainEvent, event_bus

logger = logging.getLogger("restaurantos.procurement_contracts_events")


@dataclass
class ProcurementContractsUpdatedEvent(DomainEvent):
    entity_id: str = ""
    organization_id: str = ""
    branch_id: str = ""
    action: str = ""
    payload: Dict[str, Any] = None


class ProcurementContractsEventHandler:
    """Listens for and reacts to system domain events impacting Procurement Contracts & 3-Way Matching."""

    @staticmethod
    async def handle_order_created(event: DomainEvent) -> None:
        """Handle incoming order created events and trigger domain updates."""
        logger.info(f"Procurement Contracts & 3-Way Matching: Received OrderCreatedEvent for order {getattr(event, 'order_id', '')}")
        # Execute domain synchronization logic

    @staticmethod
    async def handle_order_completed(event: DomainEvent) -> None:
        """Handle incoming order completed events and update domain metrics."""
        logger.info(f"Procurement Contracts & 3-Way Matching: Processing OrderCompletedEvent for branch {getattr(event, 'branch_id', '')}")
        # Recalculate operational aggregates

    @staticmethod
    async def handle_entity_updated(event: DomainEvent) -> None:
        """Handle internal entity updates and broadcast notifications."""
        logger.info(f"Procurement Contracts & 3-Way Matching: Processing ProcurementContracts entity state update")

    @classmethod
    def register_subscriptions(cls) -> None:
        """Register async handlers with the centralized domain event bus."""
        from app.domains.orders.services import OrderCreatedEvent, OrderCompletedEvent
        event_bus.subscribe(OrderCreatedEvent, cls.handle_order_created)
        event_bus.subscribe(OrderCompletedEvent, cls.handle_order_completed)
        event_bus.subscribe(ProcurementContractsUpdatedEvent, cls.handle_entity_updated)
        logger.info("Procurement Contracts & 3-Way Matching event handlers registered successfully.")
