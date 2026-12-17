import math


def get_player_pos() -> tuple[float, float, float]:
    value: str = input("Enter new coordinates as floats in format 'x,y,z': ")
    parts: list[str] = value.split(",")
    try:
        x_str, y_str, z_str = parts
    except ValueError:
        print("Invalid syntax")
        return get_player_pos()
    temporal_list: list[float] = []
    for number in parts:
        try:
            temp = float(number)
            temporal_list.append(temp)
        except ValueError as e:
            print(f"Error on parameter '{number}': {e}")
    try:
        x_float, y_float, z_float = temporal_list
    except ValueError:
        return get_player_pos()
    first: tuple[float, float, float] = (temporal_list[0], temporal_list[1],
                                         temporal_list[2])
    return first


def main() -> None:
    first: tuple[float, float, float]
    second: tuple[float, float, float]
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    first = get_player_pos()
    print(f"Got a first tuple: {first}")
    print(f"It includes: X={first[0]}, Y={first[1]}, Z={first[2]}")
    distance = round(
        math.sqrt(
            (0.0 - first[0])**2
            + (0.0 - first[1])**2
            + (0.0 - first[2])**2), 4)
    print(f"Distance to center: {distance}")
    print("\nGet a second set of coordinates")
    second = get_player_pos()
    distance2 = round(
        math.sqrt(
            (second[0] - first[0])**2
            + (second[1] - first[1])**2
            + (second[2] - first[2])**2), 4)
    print(f"Distance between the sets of coordinates: {distance2}")


if __name__ == "__main__":
    main()
