from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from flight_db import flights_db, FlightModel
from datetime import time, datetime

app = FastAPI()

#==================GET=======================

@app.get("/flights",status_code=status.HTTP_200_OK, tags=["Flights"])
def get_flights(status: str = None):
    result = [flight for flight in flights_db if
              flight["status"] == status.strip().lower()]
    if not result:
        raise HTTPException(
            status = 404,
            detail= "Danh sách trống"
        )
    return {
        "status": "success",
        "message": "Lấy thành công danh sách chuyến bay!",
        "data": result
    }


#=========================POST=============================
@app.post("/flights",status = status.HTTP_201_CREATED, tags = ["Flights"])
def post_flight (flight: FlightModel):
    for flight_created in flights_db:
        if flight_created["flight_number"] == flight.fligh_number:
            raise HTTPException(
                status = 400,
                detail = "So chuyen bay khong the bi trung!"
            )
        result = {
            "id" : len(flights_db) + 1,
            "flight_number": flight.fligh_number,
            "destination": flight.destination,
            "availible_seats": flight.available_seats,
            "status": "scheduled",
            "created_at": datetime.now().isoformat()
        }
        
        flights_db.append(result)
    
#=====================DELETE===============================
@app.delete("/flights/{flight_id}", status_code = status.HTTP_200_OK, tags = ["Flights"]):
def delete_flight(flight_id : int):
    for flight, index in enumerate(flights_db) :
        if flight["id"] == flight_id:
            flights_db.remove(index)
            return {
                "status": "success",
                "message": f"Da xoa thanh cong chuyen bay co id {flight['id']}",
                "data": flight
            }