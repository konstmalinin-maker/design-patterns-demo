from decimal import Decimal

import pytest

from patterns.behavioral.strategy import ExpressShipping, PickupShipping, StandardShipping
from patterns.creational.factory_method import NotificationFactory
from patterns.structural.adapter import StripeAdapter, StripeAPI
from src.alternatives import notify, pay, ship


@pytest.mark.parametrize("kind", ["email", "sms", "push"])
def test_notification_equivalence(kind):
    assert notify(kind, "a", "m") == NotificationFactory.create(kind).send("a", "m")


def test_unknown_notification():
    with pytest.raises(ValueError, match="Неизвестный тип"):
        notify("invalid", "a", "m")


@pytest.mark.parametrize("price", [0.29, Decimal("1.005"), 100])
def test_payment_equivalence(price):
    sdk = StripeAPI()
    assert pay(price, sdk) == StripeAdapter(sdk).pay(price)


@pytest.mark.parametrize("price", [0, Decimal("0.004"), float("inf")])
def test_invalid_alternative_payments(price):
    with pytest.raises(ValueError):
        pay(price, StripeAPI())


@pytest.mark.parametrize(("kind", "strategy"), [
    ("standard", StandardShipping), ("express", ExpressShipping), ("pickup", PickupShipping),
])
def test_shipping_equivalence(kind, strategy):
    assert ship(kind, 2, 10) == strategy().calculate(2, 10)


def test_unknown_shipping():
    with pytest.raises(ValueError, match="Неизвестная доставка"):
        ship("invalid", 2, 10)
