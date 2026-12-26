# Smart Notification Management System

## Introduction
A small Python console application that sends Email, SMS and Push notifications to subscribers. It is a Day 1, Task 2 internship assignment on design patterns. Sending is simulated: messages are printed, nothing is really delivered.

## Problem Statement
An application that sends many kinds of notifications can become messy if every part creates its own objects and keeps its own list of users. This project solves that with three design patterns.

## Objectives
- Keep one shared notification manager.
- Create notification objects in one place.
- Deliver each notification to all subscribers.

## Design Patterns Used
| Pattern | Where | What it does |
|---|---|---|
| Singleton | `NotificationManager` in `src/singleton.py` | `__new__` returns the same object every time, so all callers share one subscriber list. |
| Factory | `NotificationFactory` in `src/factory.py` | Turns `"email"`, `"sms"` or `"push"` into the right object. The caller never names the classes. |
| Observer | `NotificationPublisher` and `User` in `src/observer.py` | The publisher calls `update()` on every subscriber. Users can subscribe or unsubscribe. |

**Flow:** `main` → `NotificationManager.send()` → factory creates the notification → publisher sends it to each user.

Note: this Singleton is meant for a single-threaded program. A multithreaded one would need a lock.

## Technology Used
Python 3 and its built-in `abc`, `typing` and `unittest` modules.

## Project Structure
```
Design-Patterns-Demo/
├── src/
│   ├── __init__.py
│   ├── singleton.py
│   ├── factory.py
│   ├── observer.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   └── test_patterns.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Prerequisites
Python 3.9 or newer, and Git for uploading to GitHub.

## Installation
Unzip the project and open a terminal inside the `Design-Patterns-Demo` folder. There is nothing to install.

## Run the Application
```
python -m src.main
```
On macOS or Linux, use `python3` if `python` is not found.

## Run the Tests
```
python -m unittest discover -s tests -t . -v
```
All 9 tests should pass.

## Expected Output
```
=== Singleton ===
Same instance: True

=== Factory + Observer ===
[EMAIL] To Asha: Your report is ready.
[EMAIL] To Ravi: Your report is ready.
[EMAIL] To Meena: Your report is ready.
Delivered to 3 subscribers

[SMS] To Asha: Your OTP is 4821.
[SMS] To Ravi: Your OTP is 4821.
[SMS] To Meena: Your OTP is 4821.
Delivered to 3 subscribers

[PUSH] To Asha: New update available.
[PUSH] To Ravi: New update available.
[PUSH] To Meena: New update available.
Delivered to 3 subscribers

=== Unsubscribe Ravi ===
[EMAIL] To Asha: Meeting at 10 AM.
[EMAIL] To Meena: Meeting at 10 AM.
Delivered to 2 subscribers

=== Error handling ===
Error: Unsupported type 'fax'. Choose from: email, sms, push.
```

## Upload to GitHub
Create an empty repository named `Design-Patterns-Demo` on GitHub (do not add a README there). Then run these commands, replacing `YOUR-USERNAME`:
```
git init
git add .
git commit -m "Add Smart Notification Management System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Design-Patterns-Demo.git
git push -u origin main
```
