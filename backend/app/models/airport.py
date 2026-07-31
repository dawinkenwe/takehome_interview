from pydantic import BaseModel

class Airport(BaseModel):
    code: str
    name: str
    city: str
    country: str
    timezone: str