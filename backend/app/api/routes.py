from datetime import date

from fastapi import APIRouter, Request, Query

from app.models.itinerary import SearchResponse
from app.services.flight_search import FlightSearchService


router = APIRouter()


@router.get("/search", response_model=SearchResponse)
def search_flights(
    request: Request,
    origin: str = Query(..., min_length=3, max_length=3),
    destination: str = Query(..., min_length=3, max_length=3),
    date: date = Query(...),
):
    search_service = FlightSearchService(
        request.app.state.flight_data
    )

    itineraries = search_service.search_direct(
        origin.upper(),
        destination.upper(),
        date,
    )

    return SearchResponse(
        origin=origin.upper(),
        destination=destination.upper(),
        date=str(date),
        itineraries=itineraries,
    )