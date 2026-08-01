from datetime import date

from app.services.flight_search import FlightSearchService


def test_direct_flight(flight_data):

    service = FlightSearchService(
        flight_data
    )

    results = service.search(
        "JFK",
        "LAX",
        date(2024, 3, 15),
    )

    assert len(results) > 0

    assert results[0].segments[0].flight_number == "SP101"


def test_one_stop_connection(flight_data):

    service = FlightSearchService(
        flight_data
    )

    results = service.search(
        "JFK",
        "LAX",
        date(2024, 3, 15),
    )

    connecting = [
        itinerary
        for itinerary in results
        if len(itinerary.segments) == 2
    ]

    assert len(connecting) == 1

    assert (
        connecting[0]
        .segments[0]
        .flight_number
        == "SP102"
    )

    assert (
        connecting[0]
        .layovers[0]
        == 90
    )