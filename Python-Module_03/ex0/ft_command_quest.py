import sys


def main(args: list[str]) -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if len(args) == 0:
        print("No arguments provided!")
        print("Total arguments: 1")
    else:
        print(f"Arguments received: {len(args)}")
        nbr = 1
        for arguments in args:
            print(f"Argument {nbr}: {arguments}")
            nbr += 1
        print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main(sys.argv[1:])
