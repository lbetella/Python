from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(max_length=200, default=None)


def main() -> None:
    try:
        station = SpaceStation(
            station_id="ISS001", name="International Space Station",
            crew_size=6, power_level=85.5, oxygen_level=92.3,
            last_maintenance=datetime(2026, 12, 18))
        if station.is_operational:
            status: str = "Operational"
        else:
            status = "Not operative"
        print("Valid station created:")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        print(f"Status: {status}")
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])
    print("\n========================================")
    print("Expected validation error:")
    try:
        SpaceStation(
            station_id="IS203", name="International Space Station",
            crew_size=25, power_level=85.5, oxygen_level=92.3,
            last_maintenance=datetime(2026, 12, 18))
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    print("Space Station Data Validation\n"
          "========================================")
    main()
