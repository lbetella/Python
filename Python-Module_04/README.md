*This project has been created as part of the 42 curriculum by <login1>.*

# Data Archivist: Digital Preservation in the Cyber Archives

## Description

**Data Archivist** is the fourth module of the 42 Python curriculum, focused on mastering file I/O operations, standard data streams, and safe resource management. Set in the futuristic Cyber Archives, this project builds resilient scripts capable of recovering, transforming, and securely preserving digital records while gracefully handling file-related errors.

The project consists of four progressive exercises:

* **ex0 (`ft_ancient_text.py`):** Reading and displaying file contents from a command-line argument using `open()`, `read()`, and `close()`, while handling errors such as nonexistent or inaccessible files.
* **ex1 (`ft_archive_creation.py`):** Extending file recovery by transforming each line (appending `#`), displaying the result, and optionally writing the new content to a user-specified file.
* **ex2 (`ft_stream_management.py`):** Managing the three standard I/O channels directly—routing error messages to `sys.stderr`, writing prompts to `sys.stdout` (with `flush()`), and reading user input via `sys.stdin.readline()` instead of `input()`.
* **ex3 (`ft_vault_security.py`):** Using Python's context manager (`with` statement) to implement a `secure_archive()` function that safely performs read/write operations and returns a `(bool, str)` status tuple, preventing resource leaks even when errors occur.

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

Each exercise resides in its own directory and can be executed directly with Python 3:

```bash
# Exercise 0: Ancient Text Recovery
python3 ex0/ft_ancient_text.py ancient_fragment.txt

# Exercise 1: Archive Creation (interactive)
python3 ex1/ft_archive_creation.py ancient_fragment.txt

# Exercise 2: Stream Management (interactive)
python3 ex2/ft_stream_management.py ancient_fragment.txt

# Exercise 3: Vault Security
python3 ex3/ft_vault_security.py
```

### Code Quality Verification

To verify adherence to coding standards and type annotations:

```bash
flake8 .
mypy .
```

## Resources

### Classic References

* [Official Python 3 Documentation – Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
* [Official Python 3 Documentation – `sys` Standard Streams](https://docs.python.org/3/library/sys.html#sys.stdin)
* [Official Python 3 Documentation – The `with` Statement](https://docs.python.org/3/reference/compound_stmts.html#the-with-statement)
* [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
* [Mypy Static Type Checker Documentation](https://mypy.readthedocs.io/)

### AI Usage Disclosure

In accordance with the **42 AI Guidelines**, Artificial Intelligence tools were used responsibly during this project as a learning aid—specifically to:

* Clarify the differences between `input()`/`print()` and direct manipulation of `sys.stdin`, `sys.stdout`, and `sys.stderr`.
* Review the `typing.IO` annotations and the benefits of context managers (`with`) over manual `close()` calls.
* Assist in structuring and formatting this `README.md` documentation.

All file-handling logic, error cases, and test scenarios were written, executed, and verified manually to ensure complete understanding.