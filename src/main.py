"""Run the demo with: python -m src.main"""

from src.factory import UnsupportedNotificationTypeError
from src.observer import User
from src.singleton import NotificationManager


def main() -> None:
    print("=== Singleton ===")
    manager = NotificationManager()
    other_manager = NotificationManager()
    print(f"Same instance: {manager is other_manager}")
    manager.reset()

    asha, ravi, meena = User("Asha"), User("Ravi"), User("Meena")
    for user in (asha, ravi, meena):
        manager.subscribe(user)

    print("\n=== Factory + Observer ===")
    for kind, message in (
        ("email", "Your report is ready."),
        ("sms", "Your OTP is 4821."),
        ("push", "New update available."),
    ):
        count = manager.send(kind, message)
        print(f"Delivered to {count} subscribers\n")

    print("=== Unsubscribe Ravi ===")
    other_manager.unsubscribe(ravi)
    count = manager.send("email", "Meeting at 10 AM.")
    print(f"Delivered to {count} subscribers")

    print("\n=== Error handling ===")
    try:
        manager.send("fax", "Hello")
    except UnsupportedNotificationTypeError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
