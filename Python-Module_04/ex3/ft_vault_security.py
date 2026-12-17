def secure_archive(name: str, action: str = "r",
                   message: str | None = None) -> tuple[bool, str]:
    if action != "w" and action != "r":
        return (False, "Invalid action")
    if action == "r":
        try:
            with open(name, "r", encoding="utf-8") as data:
                content = data.read()
                return (True, content)
        except (OSError, UnicodeError) as e:
            return (False, f"{e}")
    if message is None:
        return (False, 'No content to write')
    try:
        with open(name, "w", encoding="utf-8") as data:
            data.write(message)
            return (True, message)
    except (OSError, UnicodeError) as e:
        return (False, f"{e}")


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")
    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))
    print("\nUsing 'secure_archive' to read from a regular file:")
    print(secure_archive("notas.txt"))
    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("notas.txt", "w",
                         "Content successfully written to file"))
