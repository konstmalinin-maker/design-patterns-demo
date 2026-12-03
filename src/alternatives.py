"""Conditional equivalents for the primary Factory Method, Adapter and Strategy."""
from decimal import ROUND_HALF_UP, Decimal

from patterns.structural.adapter import ChargeAPI


def notify(kind: str, recipient: str, message: str) -> str:
    if kind == "email":
        prefix = "EMAIL"
    elif kind == "sms":
        prefix = "SMS"
    elif kind == "push":
        prefix = "PUSH"
    else:
        raise ValueError(f"Неизвестный тип уведомления: {kind}")
    return f"[{prefix}] Кому: {recipient} | {message}"


def pay(amount: Decimal | float, sdk: ChargeAPI) -> str:
    price = Decimal(str(amount))
    if not price.is_finite() or price <= 0:
        raise ValueError("Сумма должна быть конечной и положительной")
    cents = int((price * 100).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    if cents == 0:
        raise ValueError("Сумма после округления меньше копейки")
    # The caller knows the SDK interface and performs the conversion directly.
    return sdk.charge(cents, "RUB")


def ship(kind: str, weight_kg: float, distance_km: float) -> float:
    if kind == "standard":
        return 200 + weight_kg * 50 + distance_km * 10
    if kind == "express":
        return 500 + weight_kg * 100 + distance_km * 20
    if kind == "pickup":
        return 0.0
    raise ValueError(f"Неизвестная доставка: {kind}")
