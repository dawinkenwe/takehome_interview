from datetime import date

from app.models.flight import Flight
from app.models.itinerary import (
    Itinerary,
    ItinerarySegment,
)
from app.services.flight_data import FlightDataService


class FlightSearchService:
    def __init__(self, flight_data: FlightDataService):
        self.flight_data = flight_data

    def search_direct(
        self,
        origin: str,
        destination: str,
        travel_date: date,
    ) -> list[Itinerary]:

        flights = [
            flight
            for flight in self.flight_data.flights
            if (
                flight.origin == origin
                and flight.destination == destination
                and flight.departureTime.date() == travel_date
            )
        ]

        return [
            self._flight_to_itinerary(flight)
            for flight in flights
        ]

    def _flight_to_itinerary(
        self,
        flight: Flight,
    ) -> Itinerary:

        duration = (
            flight.arrivalTime - flight.departureTime
        )

        segment = ItinerarySegment(
            flight_number=flight.flightNumber,
            airline=flight.airline,
            origin=flight.origin,
            destination=flight.destination,
            departure_time=flight.departureTime.isoformat(),
            arrival_time=flight.arrivalTime.isoformat(),
        )

        return Itinerary(
            segments=[segment],
            layovers=[],
            total_duration_minutes=int(
                duration.total_seconds() / 60
            ),
            total_price=flight.price,
        )