import io
import unittest
from contextlib import redirect_stdout

from src.factory import (
    EmailNotification,
    NotificationFactory,
    PushNotification,
    SMSNotification,
    UnsupportedNotificationTypeError,
)
from src.main import main
from src.observer import NotificationPublisher, User
from src.singleton import NotificationManager


class SingletonTests(unittest.TestCase):
    def test_same_instance(self) -> None:
        self.assertIs(NotificationManager(), NotificationManager())


class FactoryTests(unittest.TestCase):
    def test_creates_correct_types(self) -> None:
        cases = {
            "email": EmailNotification,
            "SMS": SMSNotification,
            "push": PushNotification,
        }
        for kind, expected in cases.items():
            with self.subTest(kind=kind):
                result = NotificationFactory.create(kind, "Hi")
                self.assertIsInstance(result, expected)

    def test_unsupported_type(self) -> None:
        with self.assertRaises(UnsupportedNotificationTypeError):
            NotificationFactory.create("fax", "Hi")

    def test_empty_message(self) -> None:
        with self.assertRaises(ValueError):
            NotificationFactory.create("email", "   ")


class ObserverTests(unittest.TestCase):
    def setUp(self) -> None:
        self.publisher = NotificationPublisher()
        self.users = [User("A"), User("B")]
        self.note = NotificationFactory.create("push", "Hi")

    def publish(self) -> int:
        with redirect_stdout(io.StringIO()):
            return self.publisher.publish(self.note)

    def test_subscribe(self) -> None:
        self.publisher.subscribe(self.users[0])
        self.publisher.subscribe(self.users[0])
        self.assertEqual(self.publish(), 1)

    def test_unsubscribe(self) -> None:
        self.publisher.subscribe(self.users[0])
        self.publisher.unsubscribe(self.users[0])
        self.assertEqual(self.publish(), 0)
        self.assertEqual(self.users[0].inbox, [])

    def test_unsubscribe_unknown(self) -> None:
        with self.assertRaises(ValueError):
            self.publisher.unsubscribe(self.users[0])

    def test_all_subscribers_receive(self) -> None:
        for user in self.users:
            self.publisher.subscribe(user)
        self.assertEqual(self.publish(), 2)
        for user in self.users:
            self.assertEqual(user.inbox, [f"[PUSH] To {user.name}: Hi"])


class IntegrationTests(unittest.TestCase):
    def test_application(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            main()
        text = output.getvalue()
        self.assertIn("Same instance: True", text)
        self.assertIn("Delivered to 2 subscribers", text)
        self.assertNotIn("[EMAIL] To Ravi: Meeting", text)


if __name__ == "__main__":
    unittest.main()
