"""
Drive-thru & Curbside Geofence Arrival - Domain Event Handlers & Asynchronous Event Subscriptions
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
import logging
from dataclasses import dataclass
from typing import Dict, Any
from app.core.events import DomainEvent, event_bus

logger = logging.getLogger("restaurantos.curbside_pickup_events")


@dataclass
class CurbsidePickupUpdatedEvent(DomainEvent):
    entity_id: str = ""
    organization_id: str = ""
    branch_id: str = ""
    action: str = ""
    payload: Dict[str, Any] = None


class CurbsidePickupEventHandler:
    """Listens for and reacts to system domain events impacting Drive-thru & Curbside Geofence Arrival."""

    @staticmethod
    async def handle_order_created(event: DomainEvent) -> None:
        """Handle incoming order created events and trigger domain updates."""
        logger.info(f"Drive-thru & Curbside Geofence Arrival: Received OrderCreatedEvent for order {getattr(event, 'order_id', '')}")
        # Execute domain synchronization logic

    @staticmethod
    async def handle_order_completed(event: DomainEvent) -> None:
        """Handle incoming order completed events and update domain metrics."""
        logger.info(f"Drive-thru & Curbside Geofence Arrival: Processing OrderCompletedEvent for branch {getattr(event, 'branch_id', '')}")
        # Recalculate operational aggregates

    @staticmethod
    async def handle_entity_updated(event: DomainEvent) -> None:
        """Handle internal entity updates and broadcast notifications."""
        logger.info(f"Drive-thru & Curbside Geofence Arrival: Processing CurbsidePickup entity state update")

    @classmethod
    def register_subscriptions(cls) -> None:
        """Register async handlers with the centralized domain event bus."""
        from app.domains.orders.services import OrderCreatedEvent, OrderCompletedEvent
        event_bus.subscribe(OrderCreatedEvent, cls.handle_order_created)
        event_bus.subscribe(OrderCompletedEvent, cls.handle_order_completed)
        event_bus.subscribe(CurbsidePickupUpdatedEvent, cls.handle_entity_updated)
        logger.info("Drive-thru & Curbside Geofence Arrival event handlers registered successfully.")
