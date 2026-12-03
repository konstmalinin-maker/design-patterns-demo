from unittest.mock import Mock

import pytest

from patterns.behavioral.strategy import (
    DeliveryCalculator,
    ExpressShipping,
    PickupShipping,
    ShippingStrategy,
    StandardShipping,
)


@pytest.mark.parametrize(("strategy", "weight", "distance", "expected"), [
    (StandardShipping, 2, 10, 400),
    (ExpressShipping, 2, 10, 900),
    (PickupShipping, 2, 10, 0),
    (StandardShipping, 0, 0, 200),
    (ExpressShipping, 0, 0, 500),
    (StandardShipping, 2.5, 1, 335),
    (ExpressShipping, 2.5, 1, 770),
])
def test_calculates_prices(strategy, weight, distance, expected):
    assert DeliveryCalculator(strategy()).total(weight, distance) == expected


def test_switches_strategy_at_runtime():
    calculator = DeliveryCalculator(StandardShipping())
    assert calculator.total(1, 1) == 260
    calculator.set_strategy(ExpressShipping())
    assert calculator.total(1, 1) == 620
    calculator.set_strategy(PickupShipping())
    assert calculator.total(1, 1) == 0


def test_forwards_inputs_and_returns_strategy_result():
    strategy = Mock(spec=ShippingStrategy)
    strategy.calculate.return_value = 55
    assert DeliveryCalculator(strategy).total(3, 5) == 55
    strategy.calculate.assert_called_once_with(3, 5)
