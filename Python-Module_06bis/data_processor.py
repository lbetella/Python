from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.data: list[str] = []
        self.rank: int = -1

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.data:
            raise ValueError("No data to output.")
        temp = self.data.pop(0)
        self.rank += 1
        return (self.rank, temp)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            if not data:
                return False
            else:
                return all(isinstance(number, (int, float))
                           and not isinstance(number, bool) for number in data)
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if self.validate(data):
            if isinstance(data, (int, float)):
                self.data.append(str(data))
            else:
                for number in data:
                    self.data.append(str(number))
        else:
            raise ValueError("Improper numeric data")


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        elif isinstance(data, list):
            if not data:
                return False
            else:
                return all(isinstance(word, str) for word in data)
        else:
            return False

    def ingest(self, data: str | list[str]) -> None:
        if self.validate(data):
            if isinstance(data, str):
                self.data.append(data)
            else:
                for word in data:
                    self.data.append(word)
        else:
            raise ValueError("Improper text data")


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        good_log: set[str] = {"log_level", "log_message"}
        if isinstance(data, dict):
            if data.keys() != good_log:
                return False
            return all(isinstance(value, str) for value in data.values())
        if isinstance(data, list):
            if not data:
                return False
            return all(isinstance(item, dict) and
                       self.validate(item) for item in data)
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if self.validate(data):
            if isinstance(data, dict):
                first = data["log_level"]
                second = data["log_message"]
                self.data.append(f"{first}: {second}")
            else:
                for item in data:
                    first = item["log_level"]
                    second = item["log_message"]
                    self.data.append(f"{first}: {second}")
        else:
            raise ValueError("Improper log data")


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    test_number = NumericProcessor()
    print(f" Trying to validate input '42': {test_number.validate(42)}")
    print(f" Trying to validate input 'Hello'"
          f": {test_number.validate('Hello')}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        test_number.ingest("foo")
    except ValueError as e:
        print(f" Got exception: {e}")
    numeric_list: list[int | float] = [1, 2, 3, 4, 5]
    print(f" Processing data: {numeric_list}")
    test_number.ingest(numeric_list)
    print(" Extracting 3 values...")
    for _ in range(0, 3):
        output = test_number.output()
        print(f" Numeric value {output[0]}: {output[1]}")
    print("\nTesting Text Processor...")
    test_text = TextProcessor()
    print(f" Trying to validate input '42': {test_text.validate(42)}")
    text_list: list[str] = ['Hello', 'Nexus', 'World']
    print(f" Processing data: {text_list}")
    test_text.ingest(text_list)
    print(" Extracting 1 value...")
    for _ in range(0, 1):
        output = test_text.output()
        print(f" Text value {output[0]}: {output[1]}")
    print("\nTesting Log Processor...")
    test_log = LogProcessor()
    print(f" Trying to validate input 'Hello': {test_log.validate('Hello')}")
    dict_list: list[dict[str, str]] = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
    print(f" Processing data: {dict_list}")
    print(" Extracting 2 values...")
    test_log.ingest(dict_list)
    for _ in range(0, 2):
        output = test_log.output()
        print(f" Log entry {output[0]}: {output[1]}")
