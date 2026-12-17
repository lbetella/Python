from .dark_spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingredients: str) -> str:
    allowed: list[str] = dark_spell_allowed_ingredients()
    for word in ingredients.split():
        new: str = word.strip(" ,.").lower()
        if new in allowed:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
