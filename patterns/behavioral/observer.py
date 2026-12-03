"""Observer: order events can have multiple independent subscribers."""
from collections.abc import Callable
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class OrderPaid:
    order_id: str
    amount: Decimal


class OrderEvents:
    def __init__(self):
        self._observers: list[Callable[[OrderPaid], None]] = []

    def subscribe(self, observer: Callable[[OrderPaid], None]) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def unsubscribe(self, observer: Callable[[OrderPaid], None]) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def publish(self, event: OrderPaid) -> None:
        # Copy to support subscription changes during notification safely.
        for observer in tuple(self._observers):
            observer(event)
