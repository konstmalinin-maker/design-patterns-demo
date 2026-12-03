"""Factory Method for checkout: subclasses decide how to create a processor."""
from abc import ABC, abstractmethod
from collections.abc import Callable
from decimal import Decimal
from typing import Protocol

from patterns.structural.adapter import ChargeAPI, StripeAdapter


class Payment(Protocol):
    def pay(self, amount: Decimal) -> str:
        """Return a receipt for the charged amount."""


class PaymentCreator(ABC):
    @abstractmethod
    def create_payment(self) -> Payment:
        """Return the chosen payment product, not a provider SDK."""


class StripePaymentCreator(PaymentCreator):
    def __init__(self, sdk_factory: Callable[[], ChargeAPI]):
        self.sdk_factory = sdk_factory

    def create_payment(self) -> Payment:
        return StripeAdapter(self.sdk_factory())


class CashOnDelivery:
    def pay(self, amount: Decimal) -> str:
        return f"Наложенный платёж: {amount:.2f} RUB при получении"


class CashPaymentCreator(PaymentCreator):
    def create_payment(self) -> Payment:
        return CashOnDelivery()
