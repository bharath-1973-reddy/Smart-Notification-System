"""Observer pattern: subscribers are told about every published notification."""

from abc import ABC, abstractmethod

from src.factory import Notification


class Observer(ABC):
    """Anything that wants to receive notifications."""

    @abstractmethod
    def update(self, notification: Notification) -> None:
        """Receive a published notification."""


class User(Observer):
    """A subscriber that prints and remembers what it receives."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.inbox: list[str] = []

    def update(self, notification: Notification) -> None:
        text = notification.format_for(self.name)
        self.inbox.append(text)
        print(text)


class NotificationPublisher:
    """The subject: keeps the subscriber list and notifies everyone."""

    def __init__(self) -> None:
        self._observers: list[Observer] = []

    def subscribe(self, observer: Observer) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def unsubscribe(self, observer: Observer) -> None:
        if observer not in self._observers:
            raise ValueError("This observer is not subscribed.")
        self._observers.remove(observer)

    def publish(self, notification: Notification) -> int:
        """Send to all subscribers and return how many received it."""
        receivers = list(self._observers)
        for observer in receivers:
            observer.update(notification)
        return len(receivers)

    def clear(self) -> None:
        self._observers.clear()
