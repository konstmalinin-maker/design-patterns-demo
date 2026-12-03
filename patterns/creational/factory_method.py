"""Factory Method: choose the concrete product without changing delivery code."""
from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import ClassVar


class Notification(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> str:
        """Return the transport's simulated delivery status."""


class EmailNotification(Notification):
    def send(self, recipient: str, message: str) -> str:
        return f"[EMAIL] Кому: {recipient} | {message}"


class SMSNotification(Notification):
    def send(self, recipient: str, message: str) -> str:
        return f"[SMS] Кому: {recipient} | {message}"


class PushNotification(Notification):
    def send(self, recipient: str, message: str) -> str:
        return f"[PUSH] Кому: {recipient} | {message}"


class NotificationCreator(ABC):
    @abstractmethod
    def create_notification(self) -> Notification:
        """Factory method overridden by each concrete creator."""

    def notify(self, recipient: str, message: str) -> str:
        # This shared workflow is independent of the chosen product class.
        return self.create_notification().send(recipient, message)


class EmailCreator(NotificationCreator):
    def create_notification(self) -> Notification:
        return EmailNotification()


class SMSCreator(NotificationCreator):
    def create_notification(self) -> Notification:
        return SMSNotification()


class PushCreator(NotificationCreator):
    def create_notification(self) -> Notification:
        return PushNotification()


class NotificationFactory:
    """Registry for runtime selection of a concrete Factory Method creator."""
    _registry: ClassVar[dict[str, Callable[[], NotificationCreator]]] = {
        "email": EmailCreator, "sms": SMSCreator, "push": PushCreator,
    }

    @classmethod
    def register(cls, type_name: str, creator: Callable[[], NotificationCreator]) -> None:
        cls._registry[type_name] = creator

    @classmethod
    def creator_for(cls, type_name: str) -> NotificationCreator:
        try:
            creator = cls._registry[type_name]
        except KeyError:
            raise ValueError(f"Неизвестный тип уведомления: {type_name}") from None
        return creator()

    @classmethod
    def create(cls, type_name: str) -> Notification:
        return cls.creator_for(type_name).create_notification()
