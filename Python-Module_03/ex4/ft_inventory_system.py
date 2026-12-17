import sys


def ft_inventory_system(args: list[str]) -> None:
    inventory = {}
    print("=== Inventory System Analysis ===")
    for word in args:
        division = word.split(":")
        if len(division) == 2:
            try:
                value = int(division[1])
                if division[0] not in inventory:
                    inventory.update({division[0]: value})
                else:
                    print(f"Redundant item '{division[0]}' - discarding")
            except ValueError as e:
                print(f"Quantity error for '{division[0]}': {e}")
        else:
            print(f"Error - invalid parameter '{division[0]}'")
    print(f"Got inventory {inventory}")
    print(f"Item list: {list(dict.keys(inventory))}")
    print(f"Total quantity of the {len(inventory)} items: "
          f"{sum(dict.values(inventory))}")
    total = sum(dict.values(inventory))
    if len(inventory) > 0:
        for word in list(dict.keys(inventory)):
            print(f"Item {word} represents "
                  f"{round(inventory[word] / total * 100, 1)}%")
        most_abundant = list(dict.keys(inventory))[0]
        least_abundant = list(dict.keys(inventory))[0]
        for word in list(dict.keys(inventory)):
            if inventory[word] > inventory[most_abundant]:
                most_abundant = word
            if inventory[word] < inventory[least_abundant]:
                least_abundant = word
        print(f"Item most abundant: {most_abundant} with "
              f"quantity {inventory[most_abundant]}")
        print(f"Item least abundant: {least_abundant} with "
              f"quantity {inventory[least_abundant]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system(sys.argv[1:])
