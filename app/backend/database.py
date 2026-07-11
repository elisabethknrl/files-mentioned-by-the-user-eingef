import sqlite3
from collections.abc import Iterable
from pathlib import Path

from app.backend.models import BookingCreate

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "bookings.db"


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                booking_date TEXT NOT NULL,
                amount REAL NOT NULL CHECK (amount > 0),
                category TEXT NOT NULL,
                booking_type TEXT NOT NULL CHECK (booking_type IN ('Einnahme', 'Ausgabe')),
                description TEXT NOT NULL
            )
            """
        )


def create_booking(booking: BookingCreate) -> dict:
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO bookings (booking_date, amount, category, booking_type, description)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                booking.booking_date.isoformat(),
                booking.amount,
                booking.category.strip(),
                booking.booking_type.value,
                booking.description.strip(),
            ),
        )
        row = conn.execute(
            "SELECT * FROM bookings WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()
    return dict(row)


def list_bookings() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM bookings ORDER BY booking_date DESC, id DESC"
        ).fetchall()
    return [dict(row) for row in rows]


def seed_bookings(bookings: Iterable[BookingCreate]) -> int:
    init_database()
    with get_connection() as conn:
        existing = conn.execute("SELECT COUNT(*) AS count FROM bookings").fetchone()["count"]
        if existing:
            return 0
        conn.executemany(
            """
            INSERT INTO bookings (booking_date, amount, category, booking_type, description)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (
                    booking.booking_date.isoformat(),
                    booking.amount,
                    booking.category,
                    booking.booking_type.value,
                    booking.description,
                )
                for booking in bookings
            ],
        )
        return conn.total_changes

