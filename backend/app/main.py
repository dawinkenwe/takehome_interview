from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI

from app.api.routes import router
from app.services.flight_data import FlightDataService

@asynccontextmanager
async def lifespan(app: FastAPI):
    service = FlightDataService()
    service.load(Path(__file__).parent.parent / "flights.json")

    app.state.flight_data = service
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(router)