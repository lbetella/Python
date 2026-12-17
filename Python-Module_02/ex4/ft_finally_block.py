class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system(test_list: list[str]) -> None:
    try:
        for name in test_list:
            water_plant(name)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    test_valid = ["Tomato", "Lettuce", "Carrots"]
    test_invalid = ["Tomato", "lettuce"]
    print("=== Garden Watering System ===")
    print()
    print("Testing valid plants...")
    print("Opening watering system")
    test_watering_system(test_valid)
    print()
    print("Testing invalid plants...")
    print("Opening watering system")
    test_watering_system(test_invalid)
    print()
    print("Cleanup always happens, even with errors!")
