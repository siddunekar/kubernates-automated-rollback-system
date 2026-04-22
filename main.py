from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from datetime import datetime
import os

app = FastAPI()

bookings = []

@app.get("/", response_class=HTMLResponse)
def serve_frontend():
    html_path = os.path.join(os.path.dirname(__file__), "index.html")
    with open(html_path, "r", encoding="utf-8") as f:
        return f.read()

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/version")
def version():
    return {"version": "v1", "release": "stable"}

@app.post("/book")
def book_booking():
    booking_id = len(bookings) + 1
    booking = {
        "id": booking_id,
        "destination": "Sample Trip",
        "passenger": "User",
        "time": datetime.now().isoformat()
    }
    bookings.append(booking)
    return {"success": True, "booking_id": booking_id}

@app.get("/bookings")
def list_bookings():
    return {"total": len(bookings), "bookings": bookings}