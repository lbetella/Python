import elements
from alchemy import elements as new_elements


def healing_potion() -> str:
    return ("Healing potion brewed with "
            f"'{new_elements.create_earth()}' and "
            f"'{new_elements.create_air()}'")


def strength_potion() -> str:
    return ("Strength potion brewed with "
            f"'{elements.create_fire()}' and '{elements.create_water()}'")
