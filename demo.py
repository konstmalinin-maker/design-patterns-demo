"""CLI: choose the operation without network requests or real payments."""
import argparse
from decimal import Decimal, InvalidOperation

from patterns.behavioral.observer import OrderEvents
from patterns.behavioral.strategy import (
    DeliveryCalculator,
    ExpressShipping,
    PickupShipping,
    StandardShipping,
)
from patterns.creational.factory_method import NotificationFactory
from patterns.creational.payment_factory import CashPaymentCreator, StripePaymentCreator
from patterns.structural.adapter import StripeAPI
from src.checkout import Checkout

SHIPPING = {"standard": StandardShipping, "express": ExpressShipping, "pickup": PickupShipping}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Демонстрация паттернов GoF")
    command = parser.add_subparsers(dest="command", required=True)
    notification = command.add_parser("notify", help="создать уведомление")
    notification.add_argument("type")
    notification.add_argument("recipient")
    notification.add_argument("message")
    for name in ("shipping", "checkout"):
        operation = command.add_parser(name)
        operation.add_argument("method", choices=SHIPPING)
        operation.add_argument("weight_kg", type=float)
        operation.add_argument("distance_km", type=float)
        if name == "checkout":
            operation.add_argument("subtotal", type=Decimal)
            operation.add_argument("--payment", choices=["stripe", "cash"], default="stripe")
    try:
        args = parser.parse_args(argv)
        if args.command == "notify":
            print(NotificationFactory.creator_for(args.type).notify(args.recipient, args.message))
            return 0
        delivery = DeliveryCalculator(SHIPPING[args.method]())
        if args.command == "shipping":
            if args.weight_kg < 0 or args.distance_km < 0:
                raise ValueError("Вес и расстояние не могут быть отрицательными")
            print(f"Доставка: {delivery.total(args.weight_kg, args.distance_km):.2f} RUB")
            return 0
        creator = StripePaymentCreator(StripeAPI) if args.payment == "stripe" else CashPaymentCreator()
        result = Checkout(creator, delivery, OrderEvents()).place_order(
            "demo", args.subtotal, args.weight_kg, args.distance_km,
        )
        print(f"Доставка: {result.shipping:.2f} RUB; всего: {result.amount:.2f} RUB")
        print(result.message)
        return 0
    except (ValueError, InvalidOperation) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
