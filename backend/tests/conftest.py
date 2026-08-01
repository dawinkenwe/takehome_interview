from pathlib import Path

import pytest

from app.services.flight_data import FlightDataService


@pytest.fixture
def flight_data():

    service = FlightDataService()

    service.load(
        Path(__file__).parent
        / "fixtures"
        / "test_flights.json"
    )

    return service