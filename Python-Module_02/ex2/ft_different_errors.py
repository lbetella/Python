def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        5 / 0
    elif operation_number == 2:
        open("/no/file")
    elif operation_number == 3:
        "abc" + 5
    else:
        return


def test_error_types() -> None:
    tests = [0, 1, 2, 3, 4]
    print("===  Garden Error Types Demo ===")
    for number in tests:
        try:
            print(f"Testing operation {number}...")
            garden_operations(number)
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")
        else:
            print("Operation completed succesfully")
    print()
    print("All error types tested succesfully!")


if __name__ == "__main__":
    test_error_types()
