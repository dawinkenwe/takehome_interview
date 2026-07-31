from datetime import timedelta
from pydantic import BaseModel

from app.models.flight import Flight


class ItinerarySegment(BaseModel):
    flight_number: str
    airline: str
    origin: str
    destination: str
    departure_time: str
    arrival_time: str


class Itinerary(BaseModel):
    segments: list[ItinerarySegment]
    layovers: list[int]
    total_duration_minutes: int
    total_price: float


class SearchResponse(BaseModel):
    origin: str
    destination: str
    date: str
    itineraries: list[Itinerary]