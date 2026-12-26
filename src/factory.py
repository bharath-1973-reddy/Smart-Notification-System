"""Factory pattern: create notification objects from a type name."""

from abc import ABC, abstractmethod


class UnsupportedNotificationTypeError(ValueError):
    """Raised when the factory does not know the requested type."""


class Notification(ABC):
    """Common interface for all notifications."""

    def __init__(self, message: str) -> None:
        if not message.strip():
            raise ValueError("Message cannot be empty.")
        self.message = message

    @abstractmethod
    def format_for(self, recipient: str) -> str:
        """Return the text delivered to one recipient (simulated)."""


class EmailNotification(Notification):
    def format_for(self, recipient: str) -> str:
        return f"[EMAIL] To {recipient}: {self.message}"


class SMSNotification(Notification):
    def format_for(self, recipient: str) -> str:
        return f"[SMS] To {recipient}: {self.message}"


class PushNotification(Notification):
    def format_for(self, recipient: str) -> str:
        return f"[PUSH] To {recipient}: {self.message}"


class NotificationFactory:
    """Creates notifications so callers never use the classes directly."""

    _types: dict[str, type[Notification]] = {
        "email": EmailNotification,
        "sms": SMSNotification,
        "push": PushNotification,
    }

    @classmethod
    def create(cls, kind: str, message: str) -> Notification:
        notification_class = cls._types.get(kind.strip().lower())
        if notification_class is None:
            supported = ", ".join(cls._types)
            raise UnsupportedNotificationTypeError(
                f"Unsupported type '{kind}'. Choose from: {supported}."
            )
        return notification_class(message)
