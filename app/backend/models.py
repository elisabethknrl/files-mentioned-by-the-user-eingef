from datetime import date
from enum import Enum

from pydantic import BaseModel, Field


class BookingType(str, Enum):
    income = "Einnahme"
    expense = "Ausgabe"


class BookingCreate(BaseModel):
    booking_date: date
    amount: float = Field(gt=0, description="Positive amount in EUR")
    category: str = Field(min_length=2, max_length=80)
    booking_type: BookingType
    description: str = Field(min_length=2, max_length=200)


class Booking(BookingCreate):
    id: int


class PeriodRequest(BaseModel):
    start_date: date | None = None
    end_date: date


class ProfitLossSummary(BaseModel):
    start_date: date | None
    end_date: date
    income: float
    expenses: float
    profit: float
    by_category: dict[str, float]


class ForecastResult(BaseModel):
    months_used: int
    expected_income: float
    expected_expenses: float
    expected_profit: float
    message: str

