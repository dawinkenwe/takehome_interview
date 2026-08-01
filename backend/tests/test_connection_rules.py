from app.services.connection_rules import (
    is_valid_connection,
)


def test_rejects_airport_change():

    class Flight:
        pass

    arriving = Flight()
    departing = Flight()

    arriving.destination = "JFK"
    departing.origin = "LGA"

    assert (
        is_valid_connection(
            arriving,
            departing,
            None,
            None,
        )
        is False
    )