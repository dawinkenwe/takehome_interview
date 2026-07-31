from pydantic import BaseModel
from datetime import datetime


class Flight(BaseModel):
    flightNumber: str
    airline: str
    origin: str
    destination: str
    departureTime: datetime
    arrivalTime: datetime
    price: float
    aircraft: str