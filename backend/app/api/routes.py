print("Loading routes.py")
from fastapi import APIRouter, Request

router = APIRouter()


@router.get("/flights")
def get_flights(request: Request):
    """
    Return all flights loaded from the dataset.
    """
    return request.app.state.flight_data.flights