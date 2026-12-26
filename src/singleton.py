"""Singleton pattern: only one NotificationManager ever exists."""

from typing import Optional

from src.factory import NotificationFactory
from src.observer import NotificationPublisher, Observer


class NotificationManager:
    """Single shared entry point that connects the factory and publisher."""

    _instance: Optional["NotificationManager"] = None

    def __new__(cls) -> "NotificationManager":
        if cls._instance is None:
            instance = super().__new__(cls)
            instance._publisher = NotificationPublisher()
            cls._instance = instance
        return cls._instance

    def subscribe(self, observer: Observer) -> None:
        self._publisher.subscribe(observer)

    def unsubscribe(self, observer: Observer) -> None:
        self._publisher.unsubscribe(observer)

    def send(self, kind: str, message: str) -> int:
        notification = NotificationFactory.create(kind, message)
        return self._publisher.publish(notification)

    def reset(self) -> None:
        """Remove all subscribers (useful between demos and tests)."""
        self._publisher.clear()
