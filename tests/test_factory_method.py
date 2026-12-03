import pytest

from patterns.creational.factory_method import (
    EmailNotification,
    Notification,
    NotificationCreator,
    NotificationFactory,
    PushNotification,
    SMSNotification,
)


@pytest.mark.parametrize(("key", "product", "prefix"), [
    ("email", EmailNotification, "EMAIL"), ("sms", SMSNotification, "SMS"),
    ("push", PushNotification, "PUSH"),
])
def test_products(key, product, prefix):
    item = NotificationFactory.create(key)
    assert type(item) is product
    assert item.send("Анна", "Заказ принят") == f"[{prefix}] Кому: Анна | Заказ принят"
    assert NotificationFactory.create(key) is not item
    assert NotificationFactory.creator_for(key).notify("Анна", "Привет") == (
        f"[{prefix}] Кому: Анна | Привет"
    )


@pytest.mark.parametrize("key", ["telegram", "EMAIL", ""])
def test_unknown_type(key):
    with pytest.raises(ValueError) as caught:
        NotificationFactory.create(key)
    assert str(caught.value) == f"Неизвестный тип уведомления: {key}"
    assert caught.value.__cause__ is None


def test_new_product_and_creator_without_changes(monkeypatch):
    class TelegramNotification(Notification):
        def send(self, recipient, message):
            return f"[TG] {recipient} | {message}"

    class TelegramCreator(NotificationCreator):
        def create_notification(self):
            return TelegramNotification()

    monkeypatch.setattr(NotificationFactory, "_registry", NotificationFactory._registry.copy())
    NotificationFactory.register("telegram", TelegramCreator)
    assert type(NotificationFactory.creator_for("telegram")) is TelegramCreator
    assert type(NotificationFactory.create("telegram")) is TelegramNotification
    assert NotificationFactory.creator_for("telegram").notify("user", "test") == "[TG] user | test"
