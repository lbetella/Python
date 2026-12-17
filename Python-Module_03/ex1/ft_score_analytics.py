import sys


def main(args: list[str]) -> None:
    scores: list[int] = []
    print("=== Player Score Analytics ===")
    for arguments in args:
        try:
            score = int(arguments)
            scores = scores + [score]
        except ValueError:
            print(f"Invalid parameters: '{arguments}'")
    if len(args) == 0 or len(scores) == 0:
        print("No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")
        return
    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {sum(scores)}")
    print(f"Average score: {sum(scores)/len(scores)}")
    print(f"High score: {max(scores)}")
    print(f"Low scores: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}")


if __name__ == "__main__":
    main(sys.argv[1:])
