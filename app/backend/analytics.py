from datetime import date

import pandas as pd


def bookings_to_frame(bookings: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(bookings)
    if df.empty:
        return pd.DataFrame(
            columns=["id", "booking_date", "amount", "category", "booking_type", "description"]
        )
    df["booking_date"] = pd.to_datetime(df["booking_date"])
    df["signed_amount"] = df.apply(
        lambda row: row["amount"] if row["booking_type"] == "Einnahme" else -row["amount"],
        axis=1,
    )
    return df


def profit_loss(bookings: list[dict], end_date: date, start_date: date | None = None) -> dict:
    df = bookings_to_frame(bookings)
    if df.empty:
        return _empty_pl(end_date, start_date)

    filtered = df[df["booking_date"] <= pd.Timestamp(end_date)]
    if start_date is not None:
        filtered = filtered[filtered["booking_date"] >= pd.Timestamp(start_date)]

    if filtered.empty:
        return _empty_pl(end_date, start_date)

    income = float(filtered.loc[filtered["booking_type"] == "Einnahme", "amount"].sum())
    expenses = float(filtered.loc[filtered["booking_type"] == "Ausgabe", "amount"].sum())
    by_category_series = filtered.groupby("category")["signed_amount"].sum().sort_values()

    return {
        "start_date": start_date,
        "end_date": end_date,
        "income": round(income, 2),
        "expenses": round(expenses, 2),
        "profit": round(income - expenses, 2),
        "by_category": {key: round(float(value), 2) for key, value in by_category_series.items()},
    }


def monthly_forecast(bookings: list[dict]) -> dict:
    df = bookings_to_frame(bookings)
    if df.empty:
        return _empty_forecast("Noch keine Daten fuer einen Forecast vorhanden.")

    df["month"] = df["booking_date"].dt.to_period("M")
    monthly = (
        df.groupby(["month", "booking_type"])["amount"]
        .sum()
        .unstack(fill_value=0)
        .sort_index()
        .tail(3)
    )
    months_used = int(len(monthly))
    if months_used == 0:
        return _empty_forecast("Noch keine Monatsdaten fuer einen Forecast vorhanden.")

    income = float(monthly.get("Einnahme", pd.Series(dtype=float)).mean())
    expenses = float(monthly.get("Ausgabe", pd.Series(dtype=float)).mean())
    return {
        "months_used": months_used,
        "expected_income": round(income, 2),
        "expected_expenses": round(expenses, 2),
        "expected_profit": round(income - expenses, 2),
        "message": "Forecast basiert auf dem Durchschnitt der letzten bis zu drei Monate.",
    }


def _empty_pl(end_date: date, start_date: date | None) -> dict:
    return {
        "start_date": start_date,
        "end_date": end_date,
        "income": 0.0,
        "expenses": 0.0,
        "profit": 0.0,
        "by_category": {},
    }


def _empty_forecast(message: str) -> dict:
    return {
        "months_used": 0,
        "expected_income": 0.0,
        "expected_expenses": 0.0,
        "expected_profit": 0.0,
        "message": message,
    }

