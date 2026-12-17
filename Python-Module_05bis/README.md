*This project has been created as part of the 42 curriculum by <login1>.*

# The Codex: Packages, Environments and the Alchemist's Toolchain

## Description

**The Codex** (Module 05bis) explores Python's ecosystem fundamentals: isolating workspaces with virtual environments, managing external dependencies with `pip` and `Poetry`, handling secrets safely via environment variables (`.env`), and structuring scalable Python packages. Using an alchemical laboratory theme, the project progresses from environment setup to advanced import mechanics—including package interfaces (`__init__.py`), absolute vs. relative imports, and resolving circular dependencies.

The project consists of five exercises:

* **ex0 (`construct.py`, `loading.py`, `requirements.txt`, `pyproject.toml`):** Detecting whether Python is running inside a virtual environment, reporting environment paths, and declaring/verifying external dependencies (`pandas`, `numpy`) with both `pip` and `Poetry`.
* **ex1 (`oracle.py`, `requirements.txt`, `.env.example`, `.gitignore`):** Loading configuration and secrets from environment variables and a `.env` file using `python-dotenv`, distinguishing between development and production modes, and ensuring sensitive files are excluded from Git.
* **ex2 (`elements.py`, `alchemy/__init__.py`, `alchemy/elements.py`, `ft_alembic_0.py`, `ft_alembic_1.py`):** Building a Python package and using `__init__.py` to control its public interface (exposing `create_air` while keeping `create_earth` unexposed at the package level).
* **ex3 (`alchemy/potions.py`, `alchemy/transmutation/`, `ft_distillation_0.py`, `ft_transmutation_0.py`):** Importing across modules and subpackages while combining absolute and relative imports.
* **ex4 (`alchemy/grimoire/`, `ft_kaboom_0.py`, `ft_kaboom_1.py`):** Contrasting a working mutual dependency (`light_spellbook.py` / `light_validator.py`) against a deliberate circular import failure (`dark_spellbook.py` / `dark_validator.py`).

## Project Structure

```text
.
├── ex0/
│   ├── construct.py
│   ├── loading.py
│   ├── pyproject.toml
│   └── requirements.txt
├── ex1/
│   ├── .env.example
│   ├── .gitignore
│   ├── oracle.py
│   └── requirements.txt
├── alchemy/
│   ├── __init__.py
│   ├── elements.py
│   ├── potions.py
│   ├── transmutation/
│   │   ├── __init__.py
│   │   └── recipes.py
│   └── grimoire/
│       ├── __init__.py
│       ├── dark_spellbook.py
│       ├── dark_validator.py
│       ├── light_spellbook.py
│       └── light_validator.py
├── elements.py
├── ft_alembic_0.py
├── ft_alembic_1.py
├── ft_distillation_0.py
├── ft_transmutation_0.py
├── ft_kaboom_0.py
└── ft_kaboom_1.py
```

## Instructions

### Prerequisites

* **Python 3.10+**
* **Package managers:** `pip` and `Poetry` (for Exercise 0)
* **Optional linters/checkers:** `flake8` (PEP 8 compliance) and `mypy` (static type checking)

### Installation & Setup

1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd <repository_directory>
   ```

2. Create and activate a virtual environment (do not commit it):
   ```bash
   python3 -m venv lab_env
   source lab_env/bin/activate   # On Unix/macOS
   # lab_env\Scripts\activate    # On Windows
   ```

### Execution

#### Exercise 0: The Sealed Laboratory
```bash
# Check environment detection (outside or inside venv)
python3 ex0/construct.py

# Install reagents with pip and verify
pip install -r ex0/requirements.txt
python3 ex0/loading.py

# Or install and run with Poetry
poetry install
poetry run python ex0/loading.py
```

#### Exercise 1: The Oracle
```bash
pip install -r ex1/requirements.txt
cp ex1/.env.example ex1/.env
# Edit ex1/.env with your local settings
python3 ex1/oracle.py

# Override configuration via environment variables
MATRIX_MODE=production API_KEY=secret123 python3 ex1/oracle.py
```

#### Exercises 2–4: Packages, Imports & Circular Dependencies
Run these scripts from the root of the repository (no external libraries required):
```bash
python3 ft_alembic_0.py
python3 ft_alembic_1.py        # Demonstrates AttributeError for unexposed create_earth
python3 ft_distillation_0.py
python3 ft_transmutation_0.py
python3 ft_kaboom_0.py         # Light grimoire (works)
python3 ft_kaboom_1.py         # Dark grimoire (deliberate circular ImportError)
```

### Code Quality Verification

```bash
flake8 .
mypy .
```

> **Note:** Intentional errors are expected when checking `ft_alembic_1.py` (calling unexposed `alchemy.create_earth()`) and running `ft_kaboom_1.py` (demonstrating a circular import).

## Resources

### Classic References

* [Official Python 3 Documentation – Virtual Environments and Packages (`venv`)](https://docs.python.org/3/tutorial/venv.html)
* [Official Python 3 Documentation – Modules and Packages](https://docs.python.org/3/tutorial/modules.html)
* [Official Python 3 Documentation – The Import System](https://docs.python.org/3/reference/import.html)
* [Poetry Documentation](https://python-poetry.org/docs/)
* [python-dotenv Documentation](https://saurabh-kumar.com/python-dotenv/)
* [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
* [Mypy Static Type Checker Documentation](https://mypy.readthedocs.io/)

### AI Usage Disclosure

In accordance with the **42 AI Guidelines**, Artificial Intelligence tools were used responsibly during this project as a learning aid—specifically to:

* Clarify the differences between `pip` (`requirements.txt`) and `Poetry` (`pyproject.toml` / `poetry.lock`).
* Review how `__init__.py` controls package-level imports and how Python resolves absolute vs. relative imports and circular dependencies.
* Assist in structuring and formatting this `README.md` documentation.

All code, configuration files, and import tests were written, executed, and verified manually to ensure full understanding.