def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    test: list[str] = light_spell_allowed_ingredients()
    for name in ingredients.split():
        new_name: str = name.strip(" ,.").lower()
        if new_name in test:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
