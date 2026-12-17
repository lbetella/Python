def input_temperature(temp_str: str) -> int:
    temp = (int(temp_str))
    if temp > 40:
        raise ValueError(f"{temp}ºC is too hot for plants (man 40ºC)")
    elif temp < 0:
        raise ValueError(f"{temp}ºC is too cold for plants (min 0ºC)")
    else:
        return (temp)


def test_temperature() -> None:
    valid_input = "25"
    invalid_input = "abc"
    print("=== Garden Temperature Checker ===")
    print()
    print(f"Input data is '{valid_input}'")
    temp = input_temperature(valid_input)
    print(f"Temperature is now {temp}ºC")
    print()
    print(f"Input data is '{invalid_input}'")
    try:
        temp = input_temperature(invalid_input)
        print(f"Temperature is now {temp}")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print()
    invalid_input_hot = "100"
    invalid_input_cold = "-50"
    print(f"Input data is '{invalid_input_hot}'")
    try:
        temp = input_temperature(invalid_input_hot)
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print()
    print(f"Input data is '{invalid_input_cold}'")
    try:
        temp = input_temperature(invalid_input_cold)
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
