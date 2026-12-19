*This project has been created as part of the 42 curriculum by <login1>.*

# Cosmic Data: Discover Pydantic Models & Validation

## Description

**Cosmic Data** (Module 09) introduces data validation and schema enforcement in Python using **Pydantic v2**. Set in the Cosmic Data Observatory, the project progresses from basic model creation and field constraints to custom business-rule validation and nested model hierarchies for space missions, alien contact logs, and crew management.

The project consists of three exercises:

* **ex0 (`space_station.py`):** Introduces `BaseModel` and `Field` constraints by defining a `SpaceStation` model that validates station IDs, names, crew sizes, power/oxygen levels, maintenance timestamps, operational status, and optional notes.
* **ex1 (`alien_contact.py`):** Implements an `AlienContact` model with a `ContactType` enum and custom cross-field validation via `@model_validator(mode='after')` to enforce business rules (ID prefix checks, verified physical contacts, minimum witnesses for telepathic contacts, and messages for strong signals).
* **ex2 (`space_crew.py`):** Combines `CrewMember` and `SpaceMission` using nested Pydantic models and a `Rank` enum, enforcing mission safety rules (ID prefix, leadership requirements, experience ratios for long missions, and active crew status).

## Project Structure

```text
.
├── ex0/
│   └── space_station.py
├── ex1/
│   └── alien_contact.py
└── ex2/
    └── space_crew.py
```

## Instructions

### Prerequisites

* **Python 3.10+**
* **Pydantic 2.x** (installed via `pip` inside a virtual environment)
* **Optional linters/checkers:** `flake8` (PEP 8 compliance) and `mypy` (static type checking)

### Installation & Setup

1. Clone the repository and enter the directory:
   ```bash
   git clone <repository_url>
   cd <repository_directory>
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Unix/macOS
   # venv\Scripts\activate   # On Windows
   ```

3. Install Pydantic v2:
   ```bash
   pip install "pydantic>=2.0"
   ```

### Execution

Run each exercise script directly from the root of the repository:

```bash
python3 ex0/space_station.py
python3 ex1/alien_contact.py
python3 ex2/space_crew.py
```

### Code Quality Verification

```bash
flake8 .
mypy .
```

## Resources

### Classic References

* [Pydantic v2 Official Documentation](https://docs.pydantic.dev/latest/)
* [Pydantic Models & `Field` Guide](https://docs.pydantic.dev/latest/concepts/fields/)
* [Pydantic Validators (`@model_validator`)](https://docs.pydantic.dev/latest/concepts/validators/)
* [Python `enum` Documentation](https://docs.python.org/3/library/enum.html)
* [Python `datetime` Documentation](https://docs.python.org/3/library/datetime.html)
* [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
* [Mypy Static Type Checker Documentation](https://mypy.readthedocs.io/)

### AI Usage Disclosure

In accordance with the **42 AI Guidelines**, Artificial Intelligence tools were used responsibly during this project as a learning aid—specifically to:

* Clarify differences between Pydantic v1 (`@validator`) and v2 (`@model_validator(mode='after')`) syntax.
* Review edge cases for nested model validation and `Field` constraints.
* Assist in structuring and formatting this `README.md` documentation.

All models, validation logic, and demonstration scripts were written, tested, and verified manually to ensure full understanding.