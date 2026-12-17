*This project has been created as part of the 42 curriculum by <login1>.*

# Data Quest: Mastering Python Collections

## Description

**Data Quest** is the third module of the 42 Python curriculum, focused on mastering Python's core data structures and collection-processing techniques in a gaming analytics context. Building on syntax (Module 00), Object-Oriented Programming (Module 01), and exception handling (Module 02), this project explores how choosing the right data container impacts both clarity and performance.

The project is divided into seven progressive exercises:

* **ex0 (`ft_command_quest.py`):** Introduction to lists by parsing and displaying command-line arguments via `sys.argv`.
* **ex1 (`ft_score_analytics.py`):** Storing and analyzing player scores with lists while gracefully discarding invalid inputs using `try`/`except`.
* **ex2 (`ft_coordinate_system.py`):** Using immutable tuples to represent 3D player coordinates and calculate Euclidean distances with `math.sqrt()`.
* **ex3 (`ft_achievement_tracker.py`):** Using sets and set operations (`union`, `intersection`, `difference`) to analyze unique, common, and missing achievements across players.
* **ex4 (`ft_inventory_system.py`):** Building an RPG inventory system with dictionaries, parsing `item:quantity` arguments, and computing percentages and abundance stats.
* **ex5 (`ft_data_stream.py`):** Implementing memory-efficient data streams using generators (`yield`) and `typing.Generator` to produce and consume game events on demand.
* **ex6 (`ft_data_alchemist.py`):** Using list and dictionary comprehensions to transform, filter, and analyze player names and scores concisely.

## Instructions

### Prerequisites

* **Python 3.10+**
* **Optional linters/checkers:** `flake8` (PEP 8 style compliance) and `mypy` (static type checking).

### Installation & Setup

1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd <repository_directory>
   ```
2. Navigate to the module directory if applicable.

### Execution

Each exercise is located in its own directory and can be executed directly with Python 3:

```bash
# Exercise 0: Command Quest
python3 ex0/ft_command_quest.py hello world 42

# Exercise 1: Score Cruncher
python3 ex1/ft_score_analytics.py 1500 2300 1800 2100 1950

# Exercise 2: Position Tracker (interactive)
python3 ex2/ft_coordinate_system.py

# Exercise 3: Achievement Hunter
python3 ex3/ft_achievement_tracker.py

# Exercise 4: Inventory Master
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2 armor:3 helmet:1

# Exercise 5: Stream Wizard
python3 ex5/ft_data_stream.py

# Exercise 6: Data Alchemist
python3 ex6/ft_data_alchemist.py
```

### Code Quality Verification

To verify adherence to coding standards and type annotations:

```bash
flake8 .
mypy .
```

## Resources

### Classic References

* [Official Python 3 Documentation – Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
* [Official Python 3 Documentation – Generators](https://docs.python.org/3/tutorial/classes.html#generators)
* [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
* [Mypy Static Type Checker Documentation](https://mypy.readthedocs.io/)

### AI Usage Disclosure

In accordance with the **42 AI Guidelines**, Artificial Intelligence tools were used responsibly during this project as a learning aid—specifically to:

* Clarify time-complexity differences and ideal use cases for lists, tuples, sets, and dictionaries.
* Review generator typing (`typing.Generator`) and comprehension syntax.
* Assist in structuring and formatting this `README.md` documentation.

All code logic, data structure choices, and test cases were written, tested, and verified manually to ensure full understanding.