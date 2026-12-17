import sys
import typing


def main(args: list[str]) -> None:
    if len(args) != 1:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{args[0]}'")
    text: typing.IO[str]
    try:
        text = open(args[0], "r", encoding="utf-8")
    except OSError as e:
        print(f"Error opening file '{args[0]}': {e}")
        return
    try:
        content: str = text.read()
        if content.endswith("\n"):
            print(f"---\n\n{content}", end="")
        else:
            print(content)
    except (OSError, UnicodeError) as e:
        print(f"Error reading file '{args[0]}': {e}")
        return
    finally:
        text.close()
    print(f"\n---\nFile '{args[0]}' closed.")


if __name__ == "__main__":
    main(sys.argv[1:])
