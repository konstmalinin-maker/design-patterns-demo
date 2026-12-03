# Design Patterns Demo
[Русский](README.md) · [Architecture decisions in Russian](docs/decisions.md) · [Measurements](docs/metrics.md)

![Design-pattern CI](https://github.com/konstmalinin-maker/design-patterns-demo/actions/workflows/ci.yml/badge.svg)

Software Engineering practical 10 demonstrates the three GoF categories, separate feature branches, tests, and an integrated order flow. The SDK and notifications are local simulations: no network requests, credentials, or money transfers.

| Pattern | Problem solved | When to use it | When to avoid it |
|---|---|---|---|
| Factory Method (creational) | The common notification workflow does not depend on Email, SMS or Push product classes. Concrete creators override the factory method; a registry selects the creator. | Channels are regularly added and evolve independently. | A single stable product or a short constructor suffices. |
| Adapter (structural) | Business code calls `pay(amount)` while a demo provider accepts `charge(cents, currency)`. The adapter converts rubles to kopecks and passes the currency. | Independent components expose incompatible contracts. | The interfaces are already compatible. |
| Strategy (behavioral) | Standard, express and pickup algorithms can be replaced at runtime without changing the order workflow. | Algorithms are interchangeable and evolve independently. | One fixed, short algorithm is enough. |
| Observer (behavioral) | The checkout publishes an event without knowing the implementations of its subscribers. | Several independent components react to the same event. | A direct call to one stable consumer is clearer. |

**SOLID:** Factory Method supports OCP and DIP, Adapter isolates conversion from checkout (SRP) and hides the external API (DIP), and Strategy isolates behavior (SRP) and allows extension without changing the context (OCP). Observer decouples the event publisher from subscribers.

## Run (Python 3.10+)
```bash
python -m pip install -r requirements.txt
python demo.py notify email anna@example.test "Order accepted"
python demo.py shipping express 2 10
python demo.py checkout standard 2 10 499.99
python demo.py checkout pickup 2 10 499.99 --payment cash
ruff check .
python -m pytest tests/ -v --cov=patterns --cov-fail-under=90
```
The integration test checks an order priced at RUB 899.99 using standard delivery, sends 89,999 kopecks to the simulated SDK, and verifies the event for a subscriber. The same checkout switches to express shipping without altering payment logic.

## Additional work
- **A:** Observer with subscription, removal and subscription-during-notification tests.
- **B:** Checkout integrates Factory Method, Adapter, Strategy and Observer.
- **C:** Equivalent conditionals and measured LOC, worst callable complexity and line coverage.
- **D:** GitHub Actions lints and tests on Python 3.10 and 3.12 with a 90% coverage gate.
- **E:** CLI for notifications, shipping and checkout, tested through its actual executable entry point.
- **F:** This English version and the linked Russian version are equivalent.
- **G:** Mutation testing measures whether assertions detect changes, beyond just executing lines.
```bash
python -m pip install -r requirements-mutation.txt
mutmut run --max-children 4
mutmut results --all true
```
