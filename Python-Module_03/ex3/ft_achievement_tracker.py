import random


achievements = ['Crafting Genius', 'Strategist', 'World Savior',
                'Speed Runner', 'Survivor', 'Master Explorer',
                'Treasure Hunter', 'Unstoppable', 'First Steps',
                'Collector Supreme', 'Untouchable', 'Sharp Mind',
                'Boss Slayer']


def gen_player_achievements() -> set[str]:
    number = random.randrange(1, len(achievements))
    name = set(random.sample(achievements, number))
    return name


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    print(f"\nPlayer Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print(f"\nAll distinct achievements: {alice.union(bob, charlie, dylan)}")
    player_intersection = alice.intersection(bob, charlie, dylan)
    print(f"\nCommon achievements: {player_intersection}")
    print(f"\nOnly Alice has: {alice.difference(bob, charlie, dylan)} ")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)} ")
    print(f"Only Charlie has: {charlie.difference(bob, alice, dylan)} ")
    print(f"Only Dylan has: {dylan.difference(bob, charlie, alice)} ")
    achievements2 = set(achievements)
    print(f"\nAlice is missing: {achievements2.difference(alice)}")
    print(f"Bob is missing: {achievements2.difference(bob)}")
    print(f"Charlie is missing: {achievements2.difference(charlie)}")
    print(f"Dylan is missing: {achievements2.difference(dylan)}")
