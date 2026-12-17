from abc import ABC, abstractmethod
from typing import Any
import typing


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


class DataStream:
    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for item in stream:
            for proc in self.processors:
                if proc.validate(item):
                    proc.ingest(item)
                    break
            else:
                print("DataStream error - Can't process element "
                      f"in stream: {item}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self.processors:
            print("No processor found, no data")
        else:
            for proc in self.processors:
                rest: int = len(proc.data)
                total: int = proc.rank + 1 + rest
                name: str = type(proc).__name__.replace(
                    "Processor", " Processor")
                print(f"{name}: total {total} items processed, "
                      f"remaining {rest} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...")
    test = DataStream()
    test.print_processors_stats()
    print("\nRegistering Numeric Processor")
    num_proc = NumericProcessor()
    test.register_processor(num_proc)
    test_list: list[Any] = [
        'Hello world', [3.14, -1, 2.71],
        [{'log_level': 'WARNING', 'log_message':
            'Telnet access! Use ssh instead'},
         {'log_level': 'INFO', 'log_message':
             'User wil is connected'}], 42, ['Hi', 'five']
    ]
    print(f"\nSend first batch of data on stream: {test_list}")
    test.process_stream(test_list)
    test.print_processors_stats()
    print("\nRegistering other data processors")
    text_proc = TextProcessor()
    log_proc = LogProcessor()
    test.register_processor(text_proc)
    test.register_processor(log_proc)
    print("Send the same batch again")
    test.process_stream(test_list)
    test.print_processors_stats()
    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    for _ in range(0, 3):
        num_proc.output()
    for _ in range(0, 2):
        text_proc.output()
    for _ in range(0, 1):
        log_proc.output()
    test.print_processors_stats()
