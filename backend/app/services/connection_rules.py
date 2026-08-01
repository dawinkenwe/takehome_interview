from app.services.time_utils import (
    calculate_layover_minutes,
)


MIN_DOMESTIC = 45
MIN_INTERNATIONAL = 90
MAX_LAYOVER = 360


def is_valid_connection(
    arriving_flight,
    departing_flight,
    arriving_airport,
    departing_airport,
):
    """
    Determines whether two flights can connect.
    """

    # Rule:
    # No airport changes
    if (
        arriving_flight.destination
        != departing_flight.origin
    ):
        return False


    layover_minutes = (
        calculate_layover_minutes(
            arriving_flight.arrivalTime,
            departing_flight.departureTime,
        )
    )


    # Flight order problem
    if layover_minutes < 0:
        return False


    # Maximum layover
    if layover_minutes > MAX_LAYOVER:
        return False


    same_country = (
        arriving_airport.country
        == departing_airport.country
    )


    minimum = (
        MIN_DOMESTIC
        if same_country
        else MIN_INTERNATIONAL
    )


    return layover_minutes >= minimum