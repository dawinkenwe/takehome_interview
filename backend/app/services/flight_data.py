from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from app.models.airport import Airport
from app.models.flight import Flight

class FlightDataService:
    def __init__(self):
        self.airports: dict[str, Airport] = {}
        self.flights: dict[str, Flight] = {}

        self.flights_by_origin = defaultdict(list)
        self.flights_by_destination = defaultdict(list)

    def load(self, path: Path):
        path = Path(path)

        if not path.exists():
            raise FileNotFoundError(f"Flight dataset not found: {path}")

        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)

        for airport_data in data.get("airports", []):
            airport = Airport(**airport_data)
            self.airports[airport.code] = airport

        for flight_data in data.get("flights", []):
            flight = Flight(**flight_data)
            self.flights[flight.flightNumber] = flight

            self.flights_by_origin[flight.origin].append(flight)
            self.flights_by_destination[flight.destination].append(flight)


    def get_airport(self, code: str) -> Airport | None:
        return self.airports.get(code.upper())

    def get_departing_flights(self, airport_code: str) -> list[Flight]:
        return self.flights_by_origin.get(airport_code.upper(), [])

    def get_arriving_flights(self, airport_code: str) -> list[Flight]:
        return self.flights_by_destination.get(airport_code.upper(), [])

    def has_airport(
        self,
        code: str,
    ) -> bool:
        return self.get_airport(code) is not None