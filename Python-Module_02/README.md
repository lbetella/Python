*This project has been created as part of the 42 curriculum by lbetella.*

# Garden Guardian: Data Engineering for Smart Agriculture

## Description

**Garden Guardian** is the second module of the 42 Python curriculum, focused on defensive programming, fault tolerance, and exception handling. Building on the foundations of Python syntax (Module 00) and Object-Oriented Programming (Module 01), this project challenges you to build resilient data pipelines for smart agriculture systems that never crash when encountering unexpected inputs or sensor anomalies.

The project is divided into five progressive exercises:
- **ex0 (`ft_first_exception.py`):** Basic agricultural data validation and catching conversion errors (`try`/`except`) when parsing temperature readings.
- **ex1 (`ft_raise_exception.py`):** Data validation pipeline that enforces safe temperature boundaries ($0^\circ\text{C}$ to $40^\circ\text{C}$) by explicitly raising exceptions for extreme values.
- **ex2 (`ft_different_errors.py`):** Demonstrating and handling multiple built-in exception types (`ValueError`, `ZeroDivisionError`, `FileNotFoundError`, `TypeError`) both individually and within a single `try` block.
- **ex3 (`ft_custom_errors.py`):** Designing custom exception hierarchies (`GardenError`, `PlantError`, `WaterError`) using class inheritance to create domain-specific alerts.
- **ex4 (`ft_finally_block.py`):** Ensuring proper resource cleanup in an irrigation system using the `finally` block so resources are always closed, even when errors occur.

## Instructions

### Prerequisites
- **Python 3.10+**
- **Optional linters/checkers:** `flake8` (PEP 8 style compliance) and `mypy` (static type checking).

### Installation & Setup
1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd <repository_directory>
   ```
2. Navigate to the module directory if applicable.

### Execution
Each exercise is self-contained inside its own directory and can be executed directly with Python 3:

```bash
# Exercise 0: Agricultural Data Validation
python3 ex0/ft_first_exception.py

# Exercise 1: Agricultural Data Validation Pipeline
python3 ex1/ft_raise_exception.py

# Exercise 2: Different Types of Problems
python3 ex2/ft_different_errors.py

# Exercise 3: Making Your Own Error Types
python3 ex3/ft_custom_errors.py

# Exercise 4: Finally Block - Always Clean Up
python3 ex4/ft_finally_block.py
```

### Code Quality Verification
To verify adherence to project standards:
```bash
flake8 .
mypy .
```
*(Note: In `ex2/ft_different_errors.py`, `mypy` will intentionally report a type error on the line that deliberately triggers a `TypeError` for demonstration purposes.)*

## Resources

### Classic References
- [Official Python 3 Documentation – Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python Built-in Exceptions](https://docs.python.org/3/library/exceptions.html)
- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [Mypy Static Type Checker Documentation](https://mypy.readthedocs.io/)

### AI Usage Disclosure
In accordance with the **42 AI Guidelines**, Artificial Intelligence tools were used responsibly during this project as a learning aid—specifically to:
- Clarify the hierarchy of Python built-in exceptions and best practices for custom exception inheritance.
- Review edge cases for `try`/`except`/`finally` control flow and type annotations.
- Assist in structuring and formatting this `README.md` documentation.

All code logic, exception handling mechanisms, and test cases were written, tested, and verified manually to ensure full understanding.
