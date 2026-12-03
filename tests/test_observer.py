from decimal import Decimal

from patterns.behavioral.observer import OrderEvents, OrderPaid


def test_subscription_and_unsubscription():
    event = OrderPaid("order-1", Decimal("1150"))
    primary, secondary = [], []
    subject = OrderEvents()
    subject.subscribe(primary.append)
    subject.subscribe(primary.append)
    subject.subscribe(secondary.append)
    subject.publish(event)
    subject.unsubscribe(secondary.append)
    subject.unsubscribe(secondary.append)
    subject.publish(event)
    assert primary == [event, event]
    assert secondary == [event]
    assert event.order_id == "order-1"
    assert event.amount == Decimal("1150")


def test_changes_apply_on_next_notification():
    subject = OrderEvents()
    event = OrderPaid("order-2", Decimal("100.01"))
    current, added = [], []

    def update_subscriptions(received):
        current.append(received)
        subject.subscribe(added.append)
        subject.unsubscribe(update_subscriptions)

    subject.subscribe(update_subscriptions)
    subject.publish(event)
    assert current == [event]
    assert added == []
    subject.publish(event)
    assert current == [event]
    assert added == [event]
