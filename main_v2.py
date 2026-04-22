from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from datetime import datetime
import os
import random

app = FastAPI()

bookings = []

class BookingRequest(BaseModel):
    destination: str
    passenger_name: str
    from_location: str = None
    to_location: str = None
    departure_date: str = None
    return_date: str = None
    fare: int = None

@app.get("/", response_class=HTMLResponse)
def serve_frontend():
    html_path = os.path.join(os.path.dirname(__file__), "index.html")
    with open(html_path, "r", encoding="utf-8") as f:
        return f.read()

@app.get("/health")
def health():
    # v2 fails 70% of the time
    if random.random() < 0.7:
        return {"status": "unhealthy"}, 500
    return {"status": "healthy"}

@app.get("/version")
def version():
    return {"version": "v2", "release": "unstable"}

@app.post("/book")
def book_booking(request: BookingRequest):
    # v2 randomly fails bookings
    if random.random() < 0.6:
        return {"success": False, "error": "Booking service unavailable"}, 500
    booking_id = len(bookings) + 1
    booking = {
        "id": booking_id,
        "destination": request.destination,
        "passenger": request.passenger_name,
        "time": datetime.now().isoformat()
    }
    bookings.append(booking)
    return {"success": True, "booking_id": booking_id}

@app.get("/bookings")
def list_bookings():
    return {"total": len(bookings), "bookings": bookings}