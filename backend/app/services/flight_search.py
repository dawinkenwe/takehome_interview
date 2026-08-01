from datetime import date
from collections import deque

from app.models.flight import Flight
from app.models.itinerary import (
    Itinerary,
    ItinerarySegment,
)
from app.services.time_utils import (
    calculate_duration_minutes,
    calculate_layover_minutes,
)
from app.services.flight_data import FlightDataService

from app.services.connection_rules import (
    is_valid_connection,
) 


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

    def find_paths(
        self,
        origin: str,
        destination: str,
        travel_date: date
    ):
        results = []

        queue = deque()

        for flight in self.flight_data.get_departing_flights(origin):
            if flight.departureTime.date() == travel_date:
                queue.append([flight])

        while queue:
            path = queue.popleft()
            last_flight = path[-1]

            if (last_flight.destination == destination):
                results.append(path)
            elif len(path) < 3:
                last_airport = self.flight_data.get_airport(last_flight.destination)

                for next_flight in self.flight_data.get_departing_flights(last_flight.destination):
                    next_airport = self.flight_data.get_airport(next_flight.destination)
                    visited_airports = {
                        flight.origin
                        for flight in path
                    }
                    visited_airports.add(last_flight.destination)
                    if is_valid_connection(last_flight, next_flight, last_airport, next_airport) and next_flight.destination not in visited_airports:
                        queue.append(path + [next_flight])

        return results

    def build_itinerary(
        self,
        flights,
    ) -> Itinerary:

        segments = [
            ItinerarySegment(
                flight_number=flight.flightNumber,
                airline=flight.airline,
                origin=flight.origin,
                destination=flight.destination,
                departure_time=flight.departureTime.isoformat(),
                arrival_time=flight.arrivalTime.isoformat(),
            )
            for flight in flights
        ]


        layovers = []

        for previous, current in zip(
            flights,
            flights[1:],
        ):
            layovers.append(
                calculate_layover_minutes(
                    previous.arrivalTime,
                    current.departureTime,
                )
            )


        first = flights[0]
        last = flights[-1]


        origin_airport = (
            self.flight_data.get_airport(
                first.origin
            )
        )

        destination_airport = (
            self.flight_data.get_airport(
                last.destination
            )
        )


        total_duration = (
            calculate_duration_minutes(
                first.departureTime,
                origin_airport.timezone,
                last.arrivalTime,
                destination_airport.timezone,
            )
        )


        return Itinerary(
            segments=segments,
            layovers=layovers,
            total_duration_minutes=total_duration,
            total_price=sum(
                flight.price
                for flight in flights
            ),
        )

    def search(
        self,
        origin,
        destination,
        travel_date,
    ):

        paths = self.find_paths(
            origin,
            destination,
            travel_date,
        )

        itineraries = [
            self.build_itinerary(path)
            for path in paths
        ]

        return sorted(
            itineraries,
            key=lambda itinerary: itinerary.total_duration_minutes
        )

