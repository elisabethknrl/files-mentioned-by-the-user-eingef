from datetime import date

from fastapi import FastAPI

from app.backend.analytics import monthly_forecast, profit_loss
from app.backend.database import create_booking, init_database, list_bookings, seed_bookings
from app.backend.models import Booking, BookingCreate, ForecastResult, ProfitLossSummary
from app.backend.seed import SAMPLE_BOOKINGS

app = FastAPI(title="ABV Buchungssystem API")


@app.on_event("startup")
def startup() -> None:
    init_database()
    seed_bookings(SAMPLE_BOOKINGS)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/bookings", response_model=Booking)
def add_booking(booking: BookingCreate) -> dict:
    return create_booking(booking)


@app.get("/bookings", response_model=list[Booking])
def get_bookings() -> list[dict]:
    return list_bookings()


@app.get("/analysis/profit-loss", response_model=ProfitLossSummary)
def get_profit_loss(end_date: date, start_date: date | None = None) -> dict:
    return profit_loss(list_bookings(), end_date=end_date, start_date=start_date)


@app.get("/analysis/forecast", response_model=ForecastResult)
def get_forecast() -> dict:
    return monthly_forecast(list_bookings())

