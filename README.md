# ABV Buchungssystem

Kleines Buchungssystem fuer das Semesterprojekt im Modul **ABV Programmieren fuer Wirtschaftswissenschaftler\*innen**.

## Gruppenmitglieder

- Viktoria Elisabeth Celine Knierell

## Was die Anwendung macht

Die Anwendung erfasst Einnahmen und Ausgaben, speichert sie dauerhaft in einer SQLite-Datenbank und zeigt die gespeicherten Buchungen im Frontend an. Aus den Buchungen wird eine Gewinn- und Verlustrechnung fuer einen frei waehlbaren Zeitraum berechnet und visualisiert.

## Projektaufbau

- `app/backend/main.py`: FastAPI-App mit API-Endpunkten
- `app/backend/database.py`: SQLite-Anbindung und Speicherung
- `app/backend/models.py`: Pydantic-Modelle fuer Validierung und Typpruefung
- `app/backend/analytics.py`: Auswertungen mit Pandas
- `app/frontend/streamlit_app.py`: Streamlit-Frontend
- `app/data/bookings.db`: lokale SQLite-Datenbank, wird beim Start automatisch angelegt

Das Frontend greift nicht direkt auf die Datenbank zu. Alle Daten werden strukturiert ueber die FastAPI-Schnittstelle uebergeben.

## Kreative Erweiterung

Als kreative Erweiterung enthaelt die Anwendung einen Monatsforecast. Er berechnet aus den letzten bis zu drei Monaten die erwarteten Einnahmen, Ausgaben und das erwartete Ergebnis fuer den naechsten Monat. Dadurch wird aus den vorhandenen Buchungen eine einfache betriebswirtschaftliche Planung abgeleitet.

## Lokal starten

Voraussetzung: Python 3.11 oder neuer und `uv`.

```bash
uv sync
```

Backend starten:

```bash
uv run uvicorn app.backend.main:app --reload
```

Frontend in einem zweiten Terminal starten:

```bash
uv run streamlit run app/frontend/streamlit_app.py
```

Danach ist das Frontend normalerweise unter `http://localhost:8501` erreichbar. Die API-Dokumentation von FastAPI ist unter `http://127.0.0.1:8000/docs` erreichbar.

## API-Endpunkte

- `GET /health`: einfacher Statuscheck
- `GET /bookings`: alle Buchungen abrufen
- `POST /bookings`: neue Buchung speichern
- `GET /analysis/profit-loss`: GuV-Auswertung berechnen
- `GET /analysis/forecast`: Monatsforecast berechnen

## KI-Nutzung

Bei der Erstellung dieses Projekts wurde OpenAI Codex verwendet. Codex wurde eingesetzt fuer:

- die Projektstruktur,
- Code fuer FastAPI, Streamlit, SQLite, Pydantic, Pandas und Matplotlib,
- die README-Struktur,
- Beispielbuchungen fuer die Demonstration,
- Formulierungen zur Dokumentation der kreativen Erweiterung.

Die fachliche Auswahl der Projektidee, die Anpassung an die Aufgabenstellung und die finale Pruefung muessen von den Gruppenmitgliedern nachvollzogen und eigenstaendig verantwortet werden.

