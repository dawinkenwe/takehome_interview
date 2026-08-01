from datetime import date
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app
from app.services.flight_data import FlightDataService


def setup_test_data():

    service = FlightDataService()

    service.load(
        Path(__file__).parent
        / "fixtures"
        / "test_flights.json"
    )

    app.state.flight_data = service


def test_search_endpoint_returns_itineraries():

    setup_test_data()

    client = TestClient(app)

    response = client.get(
        "/search",
        params={
            "origin": "JFK",
            "destination": "LAX",
            "date": "2024-03-15",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["origin"] == "JFK"
    assert body["destination"] == "LAX"

    assert len(body["itineraries"]) > 0


def test_search_rejects_unknown_airport():

    setup_test_data()

    client = TestClient(app)

    response = client.get(
        "/search",
        params={
            "origin": "XXX",
            "destination": "LAX",
            "date": "2024-03-15",
        },
    )

    assert response.status_code == 400

    assert (
        response.json()["detail"]
        == "Unknown origin airport: XXX"
    )


def test_search_returns_empty_results():

    setup_test_data()

    client = TestClient(app)

    response = client.get(
        "/search",
        params={
            "origin": "JFK",
            "destination": "LHR",
            "date": "2024-03-15",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["itineraries"] == []