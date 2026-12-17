import elements
from .. import elements as new
from .. import potions


def lead_to_gold() -> str:
    return ("Recipe transmuting Lead to Gold: brew "
            f"'{new.create_air()}' and '{potions.strength_potion()}' "
            f"mixed with '{elements.create_fire()}'")
