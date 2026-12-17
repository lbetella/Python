import random


if __name__ == "__main__":
    players = ["Alice", "bob", "Charlie",
               "dylan", "Emma", "Gregory",
               "john", "kevin", "Liam"]
    print("=== Game Data Alchemist ===")
    print(f"\nInitial list of players: {players}")
    upp_players = [name.capitalize() for name in players]
    print(f"New list with all names capitalized : {upp_players}")
    already_upp = [name for name in players if name[0].isupper()]
    print(f"New list of capitalized names only: {already_upp}")
    score_dict = {name: random.randint(1, 1000) for name in upp_players}
    print(f"\nScore dict: {score_dict}")
    average = round(sum(dict.values(score_dict)) / len(score_dict), 2)
    print(f"Score average is {average}")
    high_scores = {name: value
                   for name, value in score_dict.items()
                   if value > average}
    print(f"High scores: {high_scores}")
