"""Order workflow composes Factory Method, Adapter, Strategy and Observer."""
from collections.abc import Callable
from dataclasses import dataclass
from decimal import Decimal

from patterns.behavioral.observer import OrderEvents, OrderPaid
from patterns.behavioral.strategy import DeliveryCalculator
from patterns.creational.payment_factory import Payment, PaymentCreator
from patterns.structural.adapter import ChargeAPI, StripeAdapter


@dataclass(frozen=True)
class PaymentReceipt:
    amount: Decimal
    shipping: Decimal
    message: str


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


class Checkout:
    def __init__(self, payment: PaymentCreator, delivery: DeliveryCalculator, events: OrderEvents):
        self.payment = payment
        self.delivery = delivery
        self.events = events

    def place_order(
        self, order_id: str, subtotal: Decimal, weight_kg: float, distance_km: float,
    ) -> PaymentReceipt:
        if not subtotal.is_finite() or subtotal <= 0:
            raise ValueError("Стоимость товаров должна быть конечной и положительной")
        if weight_kg < 0 or distance_km < 0:
            raise ValueError("Вес и расстояние не могут быть отрицательными")
        shipping = Decimal(str(self.delivery.total(weight_kg, distance_km)))
        amount = subtotal + shipping
        message = self.payment.create_payment().pay(amount)
        self.events.publish(OrderPaid(order_id, amount))
        return PaymentReceipt(amount, shipping, message)
