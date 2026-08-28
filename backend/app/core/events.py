import asyncio
import logging
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable, Coroutine, Dict, List, Type

logger = logging.getLogger("restaurantos.events")


@dataclass
class DomainEvent:
    """Base class for all domain events across the modular monolith."""

    event_id: str = field(default_factory=lambda: str(__import__("uuid").uuid4()))
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    @property
    def event_name(self) -> str:
        return self.__class__.__name__


EventHandler = Callable[[DomainEvent], Coroutine[Any, Any, None]]


class DomainEventBus:
    """In-process asynchronous event bus for decoupled domain communication."""

    def __init__(self) -> None:
        self._subscribers: Dict[Type[DomainEvent], List[EventHandler]] = {}

    def subscribe(self, event_type: Type[DomainEvent], handler: EventHandler) -> None:
        """Register an async event handler for a domain event type."""
        if event_type not in self._subscribers:
            self._subscribers[event_type] = []
        self._subscribers[event_type].append(handler)
        logger.info(f"Subscribed handler '{handler.__name__}' to event '{event_type.__name__}'")

    async def publish(self, event: DomainEvent) -> None:
        """Broadcast an event to all registered async handlers."""
        event_type = type(event)
        handlers = self._subscribers.get(event_type, [])
        logger.info(f"Publishing domain event: {event.event_name} to {len(handlers)} handlers")

        tasks = []
        for handler in handlers:
            tasks.append(asyncio.create_task(self._safe_execute(handler, event)))

        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)

    async def _safe_execute(self, handler: EventHandler, event: DomainEvent) -> None:
        try:
            await handler(event)
        except Exception as exc:
            logger.error(
                f"Error in event handler '{handler.__name__}' for event '{event.event_name}': {exc}",
                exc_info=True,
            )


# Global event bus singleton
event_bus = DomainEventBus()
