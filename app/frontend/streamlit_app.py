from datetime import date

import matplotlib.pyplot as plt
import pandas as pd
import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="ABV Buchungssystem", page_icon="EUR", layout="wide")


def api_get(path: str, params: dict | None = None):
    response = requests.get(f"{API_URL}{path}", params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def api_post(path: str, payload: dict):
    response = requests.post(f"{API_URL}{path}", json=payload, timeout=10)
    response.raise_for_status()
    return response.json()


def load_bookings() -> pd.DataFrame:
    data = api_get("/bookings")
    df = pd.DataFrame(data)
    if df.empty:
        return pd.DataFrame(
            columns=["id", "booking_date", "amount", "category", "booking_type", "description"]
        )
    df["booking_date"] = pd.to_datetime(df["booking_date"]).dt.date
    return df


st.title("Buchungssystem")
st.caption("Einnahmen, Ausgaben, GuV-Auswertung und Forecast")

try:
    api_get("/health")
except requests.RequestException:
    st.error("Das Backend ist nicht erreichbar. Bitte zuerst FastAPI starten.")
    st.stop()

tab_booking, tab_overview, tab_analysis, tab_forecast = st.tabs(
    ["Buchung erfassen", "Buchungen", "GuV", "Forecast"]
)

with tab_booking:
    st.subheader("Neue Buchung")
    with st.form("booking_form", clear_on_submit=True):
        col_date, col_type, col_amount = st.columns(3)
        booking_date = col_date.date_input("Buchungsdatum", value=date.today())
        booking_type = col_type.selectbox("Buchungstyp", ["Einnahme", "Ausgabe"])
        amount = col_amount.number_input("Betrag in EUR", min_value=0.01, step=10.0)
        category = st.text_input("Kategorie oder Konto", placeholder="z.B. Marketing")
        description = st.text_input("Beschreibung", placeholder="z.B. Online-Anzeige Mai")
        submitted = st.form_submit_button("Buchung speichern", type="primary")

    if submitted:
        payload = {
            "booking_date": booking_date.isoformat(),
            "amount": amount,
            "category": category,
            "booking_type": booking_type,
            "description": description,
        }
        try:
            api_post("/bookings", payload)
            st.success("Buchung gespeichert.")
        except requests.HTTPError as exc:
            st.error(f"Die Buchung konnte nicht gespeichert werden: {exc.response.text}")

with tab_overview:
    st.subheader("Gespeicherte Buchungen")
    bookings_df = load_bookings()
    st.dataframe(bookings_df, width="stretch", hide_index=True)

with tab_analysis:
    st.subheader("Gewinn- und Verlustrechnung")
    col_start, col_end = st.columns(2)
    use_start = col_start.checkbox("Startdatum verwenden", value=False)
    start_date = col_start.date_input("Startdatum", value=date(2026, 1, 1), disabled=not use_start)
    end_date = col_end.date_input("Enddatum", value=date.today())

    params = {"end_date": end_date.isoformat()}
    if use_start:
        params["start_date"] = start_date.isoformat()
    summary = api_get("/analysis/profit-loss", params=params)

    metric_income, metric_expenses, metric_profit = st.columns(3)
    metric_income.metric("Einnahmen", f"{summary['income']:,.2f} EUR")
    metric_expenses.metric("Ausgaben", f"{summary['expenses']:,.2f} EUR")
    metric_profit.metric("Ergebnis", f"{summary['profit']:,.2f} EUR")

    category_data = summary["by_category"]
    if category_data:
        fig, ax = plt.subplots(figsize=(8, 4))
        categories = list(category_data.keys())
        values = list(category_data.values())
        colors = ["#2E8B57" if value >= 0 else "#B23A48" for value in values]
        ax.barh(categories, values, color=colors)
        ax.axvline(0, color="#333333", linewidth=0.8)
        ax.set_xlabel("Saldo in EUR")
        ax.set_title("Saldo nach Kategorie")
        st.pyplot(fig)
    else:
        st.info("Fuer diesen Zeitraum liegen noch keine Buchungen vor.")

with tab_forecast:
    st.subheader("Kreative Erweiterung: Monatsforecast")
    forecast = api_get("/analysis/forecast")
    col_income, col_expenses, col_profit = st.columns(3)
    col_income.metric("Erwartete Einnahmen", f"{forecast['expected_income']:,.2f} EUR")
    col_expenses.metric("Erwartete Ausgaben", f"{forecast['expected_expenses']:,.2f} EUR")
    col_profit.metric("Erwartetes Ergebnis", f"{forecast['expected_profit']:,.2f} EUR")
    st.caption(f"{forecast['message']} Verwendete Monate: {forecast['months_used']}")
