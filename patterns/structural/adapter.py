"""Adapter: bridge the application payment interface to a simulated SDK."""
from abc import ABC, abstractmethod
from decimal import ROUND_HALF_UP, Decimal
from typing import Protocol


class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self, amount: Decimal | float | int) -> str:
        """Pay an amount in rubles."""


class ChargeAPI(Protocol):
    def charge(self, amount_cents: int, currency: str) -> str:
        """Charge in minor currency units."""


class StripeAPI:
    """Local simulation; this class does not contact Stripe or transfer money."""

    def charge(self, amount_cents: int, currency: str) -> str:
        return f"Stripe: списано {amount_cents} {currency}"


class StripeAdapter(PaymentProcessor):
    def __init__(self, stripe: ChargeAPI):
        self.stripe = stripe

    def pay(self, amount: Decimal | float | int) -> str:
        price = Decimal(str(amount))
        if not price.is_finite() or price <= 0:
            raise ValueError("Сумма должна быть конечной и положительной")
        # Work in decimal, not binary float; round half a kopeck up.
        cents = int((price * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
        if cents == 0:
            raise ValueError("Сумма после округления меньше копейки")
        return self.stripe.charge(cents, "RUB")
