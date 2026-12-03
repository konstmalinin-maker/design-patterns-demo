"""Factory Method for checkout: subclasses decide how to create a processor."""
from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Protocol


class Payment(Protocol):
    def pay(self, amount: Decimal) -> str:
        """Return a receipt for the charged amount."""


class PaymentCreator(ABC):
    @abstractmethod
    def create_payment(self) -> Payment:
        """Return the chosen payment product, not a provider SDK."""
