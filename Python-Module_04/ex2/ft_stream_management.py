import sys
import typing


def saving(name: str, changed: str) -> bool:
    print(f"Saving data to '{name}'")
    file: typing.IO[str]
    try:
        file = open(name, "w", encoding="utf-8")
    except OSError as e:
        print(f"[STDERR] Error opening file '{name}': {e}", file=sys.stderr)
        return False
    try:
        file.write(changed)
    except (OSError, UnicodeError) as e:
        print(f"[STDERR] Error writing to '{name}': {e}", file=sys.stderr)
        return False
    finally:
        file.close()
    print(f"Data saved in file '{name}'.")
    return True


def opening(arg: str) -> typing.Optional[str]:
    text: typing.IO[str]
    try:
        text = open(arg, "r", encoding="utf-8")
    except OSError as e:
        print(f"[STDERR] Error opening file '{arg}': {e}", file=sys.stderr)
        return None
    try:
        content: str = text.read()
        print("---\n")
        if content.endswith("\n"):
            print(content, end="")
        else:
            print(content)
    except (UnicodeError, OSError) as e:
        print(f"[STDERR] Error reading file '{arg}': {e}", file=sys.stderr)
        return None
    finally:
        text.close()
    print(f"\n---\nFile '{arg}' closed.")
    return content


def transform(text: str) -> str:
    temp: list[str] = text.splitlines(True)
    changed: list[str] = []
    for line in temp:
        if line.endswith("\n"):
            changed.append(line.rstrip("\n") + "#\n")
        else:
            changed.append(line + "#")
    final_text: str = "".join(changed)
    return final_text


def main(args: list[str]) -> None:
    if len(args) != 1:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{args[0]}'")
    content: typing.Optional[str] = opening(args[0])
    if content is None:
        return
    changed: str = transform(content)
    if changed.endswith("\n"):
        print(f"\nTransform data:\n---\n\n{changed}", end="")
    else:
        print(f"\nTransform data:\n---\n\n{changed}")
    name: str = ""
    try:
        print("\n---\nEnter new file name (or empty): ", end="", flush=True)
        name = sys.stdin.readline().rstrip("\n")
    except (KeyboardInterrupt):
        print("\n[STDERR] Not saving data.", file=sys.stderr)
        return
    if name:
        saving(name, changed)
    else:
        print("Not saving data.")


if __name__ == "__main__":
    main(sys.argv[1:])
