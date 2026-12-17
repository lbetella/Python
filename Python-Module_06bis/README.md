*This project has been created as part of the 42 curriculum by <login1>.*

# Code Nexus: Abstract Architecture, from Data Streams to Battle Strategies

## Description

**Code Nexus** (Module 06bis) dives into object-oriented architecture and software design patterns in Python. Using a futuristic data-stream and combat-sandbox theme, the project progresses from foundational abstraction and polymorphism to enterprise-grade patterns such as structural typing (`Protocol`), abstract factories, capability interfaces, and interchangeable strategies.

The project consists of five exercises:

* **ex0 (`data_processor.py`):** Defines an abstract base class `DataProcessor(ABC)` with abstract methods (`validate`, `ingest`) and a concrete `output` method. Implements three specialized processors: `NumericProcessor`, `TextProcessor`, and `LogProcessor`.
* **ex1 (`data_stream.py`):** Introduces `DataStream`, which registers any `DataProcessor` and polymorphically routes mixed data streams to the appropriate processor while tracking processing statistics.
* **ex2 (`data_pipeline.py`):** Extends the pipeline with an `ExportPlugin(Protocol)` interface for duck-typed output plugins, implementing CSV and JSON exporters without relying on strict inheritance.
* **ex3 (`ex3/`, `battle.py`, `capacitor.py`):** Implements the **Abstract Factory** pattern (`CreatureFactory`, `FlameFactory`, `TransformCreatureFactory`) alongside a separate capability interface (`TransformCapability(ABC)`) so entities (`Shiftling`, `Morphagon`) can opt into transformations without polluting the base `Creature` hierarchy. Only factories are exposed by the `ex3` package.
* **ex4 (`ex4/`, `tournament.py`):** Implements the **Strategy** pattern (`BattleStrategy(ABC)`, `NormalStrategy`, `AggressiveStrategy`) to decouple combat behavior from entity families, validating capabilities dynamically via `isinstance` and aborting cleanly on invalid pairings.

## Project Structure

```text
.
├── data_processor.py
├── data_stream.py
├── data_pipeline.py
├── battle.py
├── capacitor.py
├── tournament.py
├── ex3/
│   ├── __init__.py
│   └── ... (creature, capability, and factory modules)
└── ex4/
    ├── __init__.py
    └── ... (battle strategy modules)
```

## Instructions

### Prerequisites

* **Python 3.10+**
* **Standard library only** (`abc` and `typing` — no external libraries allowed)
* **Optional linters/checkers:** `flake8` (PEP 8 compliance) and `mypy` (static type checking)

### Installation & Setup

1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd <repository_directory>
   ```

### Execution

Run each script directly from the root of the repository:

```bash
# Exercises 0–2: Abstract Data Processing Pipeline
python3 data_processor.py
python3 data_stream.py
python3 data_pipeline.py

# Exercise 3: Entity Factories and Capabilities
python3 battle.py
python3 capacitor.py

# Exercise 4: Abstract Strategy & Tournament
python3 tournament.py
```

### Code Quality Verification

```bash
flake8 .
mypy .
```

> **Note:** In `data_processor.py`, testing invalid data ingestion without prior validation is expected to trigger a `mypy` warning on purpose.

## Resources

### Classic References

* [Official Python 3 Documentation – `abc` (Abstract Base Classes)](https://docs.python.org/3/library/abc.html)
* [Official Python 3 Documentation – `typing.Protocol` (Structural Subtyping)](https://docs.python.org/3/library/typing.html#typing.Protocol)
* [PEP 544 – Protocols: Structural subtyping (static duck typing)](https://peps.python.org/pep-0544/)
* [Refactoring.Guru – Abstract Factory Pattern](https://refactoring.guru/design-patterns/abstract-factory)
* [Refactoring.Guru – Strategy Pattern](https://refactoring.guru/design-patterns/strategy)
* [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
* [Mypy Static Type Checker Documentation](https://mypy.readthedocs.io/)

### AI Usage Disclosure

In accordance with the **42 AI Guidelines**, Artificial Intelligence tools were used responsibly during this project as a learning aid—specifically to:

* Compare `abc.ABC` (nominal typing) versus `typing.Protocol` (structural typing / duck typing) for plugin architectures.
* Review the separation of capabilities from base class hierarchies and the trade-offs of the Abstract Factory and Strategy patterns.
* Assist in structuring and formatting this `README.md` documentation.

All code, class hierarchies, design patterns, and tests were written, executed, and verified manually to ensure full understanding.