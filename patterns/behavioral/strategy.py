"""Strategy: switch among independent, stateless delivery algorithms."""
from abc import ABC, abstractmethod


class ShippingStrategy(ABC):
    @abstractmethod
    def calculate(self, weight_kg: float, distance_km: float) -> float:
        """Return delivery cost in rubles."""


class StandardShipping(ShippingStrategy):
    def calculate(self, weight_kg: float, distance_km: float) -> float:
        return 200 + weight_kg * 50 + distance_km * 10


class ExpressShipping(ShippingStrategy):
    def calculate(self, weight_kg: float, distance_km: float) -> float:
        return 500 + weight_kg * 100 + distance_km * 20


class PickupShipping(ShippingStrategy):
    def calculate(self, weight_kg: float, distance_km: float) -> float:
        return 0.0


class DeliveryCalculator:
    def __init__(self, strategy: ShippingStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: ShippingStrategy) -> None:
        self.strategy = strategy

    def total(self, weight_kg: float, distance_km: float) -> float:
        return self.strategy.calculate(weight_kg, distance_km)
