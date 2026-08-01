from datetime import datetime
from zoneinfo import ZoneInfo


def localize_datetime(
    value: datetime,
    timezone: str,
) -> datetime:
    """
    Convert a naive datetime from the dataset into
    a timezone-aware datetime.
    """
    return value.replace(
        tzinfo=ZoneInfo(timezone)
    )


def calculate_duration_minutes(
    departure_time: datetime,
    departure_timezone: str,
    arrival_time: datetime,
    arrival_timezone: str,
) -> int:
    """
    Calculate elapsed time between two local airport times.
    """

    departure = localize_datetime(
        departure_time,
        departure_timezone,
    )

    arrival = localize_datetime(
        arrival_time,
        arrival_timezone,
    )

    duration = arrival - departure

    return int(
        duration.total_seconds() / 60
    )

def calculate_layover_minutes(
    arrival_time: datetime,
    departure_time: datetime,
) -> int:
    duration = departure_time - arrival_time

    return int(duration.total_seconds() / 60)