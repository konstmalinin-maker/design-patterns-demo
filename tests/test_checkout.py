from decimal import Decimal
from unittest.mock import Mock

import pytest

from patterns.behavioral.observer import OrderEvents, OrderPaid
from patterns.behavioral.strategy import DeliveryCalculator, ExpressShipping, StandardShipping
from patterns.creational.payment_factory import CashPaymentCreator, StripePaymentCreator
from patterns.structural.adapter import StripeAPI
from src.checkout import Checkout


def test_order_uses_factory_adapter_strategy_and_observer():
    sdk = Mock(spec=StripeAPI)
    sdk.charge.return_value = "accepted"
    events = OrderEvents()
    received = []
    events.subscribe(received.append)
    delivery = DeliveryCalculator(StandardShipping())
    checkout = Checkout(StripePaymentCreator(lambda: sdk), delivery, events)
    receipt = checkout.place_order("A-1", Decimal("499.99"), 2, 10)
    assert receipt.shipping == Decimal(400)
    assert receipt.amount == Decimal("899.99")
    assert receipt.message == "accepted"
    sdk.charge.assert_called_once_with(89999, "RUB")
    assert received == [OrderPaid("A-1", Decimal("899.99"))]

    delivery.set_strategy(ExpressShipping())
    second = checkout.place_order("A-2", Decimal("499.99"), 2, 10)
    assert second.shipping == Decimal(900)
    assert second.amount == Decimal("1399.99")
    assert received[-1].order_id == "A-2"


def test_cash_checkout_and_invalid_order():
    checkout = Checkout(
        CashPaymentCreator(), DeliveryCalculator(StandardShipping()), OrderEvents(),
    )
    receipt = checkout.place_order("B", Decimal(500), 0, 0)
    assert receipt.message == "Наложенный платёж: 700.00 RUB при получении"
    with pytest.raises(ValueError, match="Стоимость"):
        checkout.place_order("B", Decimal(0), 0, 0)
    with pytest.raises(ValueError, match="Вес и расстояние"):
        checkout.place_order("B", Decimal(500), -1, 0)
