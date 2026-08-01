from datetime import date

from fastapi import APIRouter, Request, HTTPException

from app.models.itinerary import SearchResponse
from app.services.flight_search import FlightSearchService


router = APIRouter()


@router.get("/search", response_model=SearchResponse)
def search_flights(
    request: Request,
    origin: str,
    destination: str,
    date: date,
):
    origin = origin.upper()
    destination = destination.upper()

    flight_data = request.app.state.flight_data

    if not flight_data.has_airport(origin):
        raise HTTPException(
            status_code=400,
            detail=f"Unknown origin airport: {origin}",
        )

    if not flight_data.has_airport(destination):
        raise HTTPException(
            status_code=400,
            detail=f"Unknown destination airport: {destination}",
        )
    
    service = FlightSearchService(
        request.app.state.flight_data
    )

    itineraries = service.search(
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

@router.get("/debug/routes")
def debug_routes(request: Request):

    service = FlightSearchService(
        request.app.state.flight_data
    )

    routes = service.find_paths(
        "JFK",
        "LAX",
        date(2024,3,15)
    )

    return [
        [
            f.flightNumber
            for f in route
        ]
        for route in routes
    ]