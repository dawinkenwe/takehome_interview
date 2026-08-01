from pydantic import BaseModel

from app.models.itinerary import Itinerary


class SearchResponse(BaseModel):
    origin: str
    destination: str
    date: str
    itineraries: list[Itinerary]