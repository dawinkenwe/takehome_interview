from app.models.itinerary import SearchResponse

from fastapi import APIRouter, Request, Query

router = APIRouter()


@router.get("/flights")
def get_flights(request: Request):
    """
    Return all flights loaded from the dataset.
    """
    return request.app.state.flight_data.flights

@router.get("/search", response_model=SearchResponse)
def search_flights(
    request: Request,
    origin: str = Query(..., min_length=3, max_length=3),
    destination: str = Query(..., min_length=3, max_length=3),
    date: str = Query(...)
):
    return SearchResponse(
        origin=origin.upper(),
        destination=destination.upper(),
        date=date,
        itineraries=[]
    )