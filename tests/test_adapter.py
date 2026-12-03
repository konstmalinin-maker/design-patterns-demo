from decimal import Decimal
from unittest.mock import Mock, call

import pytest

from patterns.structural.adapter import PaymentProcessor, StripeAdapter, StripeAPI


def test_implements_the_target_interface():
    adapter = StripeAdapter(StripeAPI())
    assert isinstance(adapter, PaymentProcessor)
    assert adapter.pay(100) == "Stripe: списано 10000 RUB"


@pytest.mark.parametrize(("price", "cents"), [
    (1500.50, 150050), (0.29, 29), (1.005, 101),
    (Decimal("1.004"), 100), (Decimal("0.005"), 1),
])
def test_converts_to_minor_units(price, cents):
    sdk = Mock(spec=StripeAPI)
    sdk.charge.return_value = "fake-payment"
    assert StripeAdapter(sdk).pay(price) == "fake-payment"
    sdk.charge.assert_called_once_with(cents, "RUB")


@pytest.mark.parametrize("price", [0, -1, float("nan"), float("inf")])
def test_rejects_bad_price_without_charging(price):
    sdk = Mock(spec=StripeAPI)
    with pytest.raises(ValueError, match="^Сумма должна быть конечной и положительной$"):
        StripeAdapter(sdk).pay(price)
    sdk.charge.assert_not_called()


def test_rejects_amount_rounding_below_a_kopeck():
    sdk = Mock(spec=StripeAPI)
    with pytest.raises(ValueError, match="^Сумма после округления меньше копейки$"):
        StripeAdapter(sdk).pay(Decimal("0.004"))
    sdk.charge.assert_not_called()


def test_multiple_payments_are_independent():
    sdk = Mock(spec=StripeAPI)
    adapter = StripeAdapter(sdk)
    for amount in (100, 200, 300):
        adapter.pay(amount)
    assert sdk.charge.call_args_list == [call(10000, "RUB"), call(20000, "RUB"), call(30000, "RUB")]
