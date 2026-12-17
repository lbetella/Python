import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players = ["alice", "bob", "charlie", "dylan"]
    actions = ["run", "eat", "sleep", "grab",
               "move", "climb", "swim", "release"]
    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(
    new_list: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while new_list:
        now = random.choice(new_list)
        print(f"Got event from list: {now}")
        new_list.remove(now)
        print(f"Remains in list: {new_list}")
        yield now


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    start = gen_event()
    for number in range(0, 1000):
        pair = next(start)
        print(f"Event {number}: Player {pair[0]} did action {pair[1]}")
    new_list = []
    for number in range(0, 10):
        pair = next(start)
        new_list.append(pair)
    print(f"Built list of 10 events: {new_list}")
    start = consume_event(new_list)
    for item in start:
        pass
