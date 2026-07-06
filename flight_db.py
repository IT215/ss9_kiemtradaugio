from pydantic import BaseModel, Field
from datetime import datetime
flights_db = [
    {"id": 1, "flight_number": "VN-213", "destination": "Da Nang", "available_seats": 45, "status": "scheduled", "created_at": "2026-07-01T06:00:00Z"},
    {"id": 2, "flight_number": "VJ-122", "destination": "Phu Quoc", "available_seats": 12, "status": "scheduled", "created_at": "2026-07-01T07:30:00Z"}
]

class FlightModel(BaseModel):
    fligh_number: str = Field(..., min_length=5)
    destination: str = Field(..., min_length= 1)
    available_seats : int = Field(..., ge= 1)
    status: str = Field(...)
    created_at: datetime
    
