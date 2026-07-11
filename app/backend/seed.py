from datetime import date

from app.backend.models import BookingCreate, BookingType


SAMPLE_BOOKINGS = [
    BookingCreate(
        booking_date=date(2026, 1, 8),
        amount=4200,
        category="Umsatzerloese",
        booking_type=BookingType.income,
        description="Januar-Verkauf Online-Shop",
    ),
    BookingCreate(
        booking_date=date(2026, 1, 12),
        amount=950,
        category="Wareneinsatz",
        booking_type=BookingType.expense,
        description="Einkauf Handelswaren",
    ),
    BookingCreate(
        booking_date=date(2026, 1, 28),
        amount=480,
        category="Marketing",
        booking_type=BookingType.expense,
        description="Social-Media-Kampagne",
    ),
    BookingCreate(
        booking_date=date(2026, 2, 6),
        amount=5100,
        category="Umsatzerloese",
        booking_type=BookingType.income,
        description="Februar-Verkauf Online-Shop",
    ),
    BookingCreate(
        booking_date=date(2026, 2, 15),
        amount=1200,
        category="Wareneinsatz",
        booking_type=BookingType.expense,
        description="Nachbestellung Handelswaren",
    ),
    BookingCreate(
        booking_date=date(2026, 2, 24),
        amount=620,
        category="Software",
        booking_type=BookingType.expense,
        description="Buchhaltungs- und Shop-Tools",
    ),
    BookingCreate(
        booking_date=date(2026, 3, 5),
        amount=5600,
        category="Umsatzerloese",
        booking_type=BookingType.income,
        description="Maerz-Verkauf Online-Shop",
    ),
    BookingCreate(
        booking_date=date(2026, 3, 18),
        amount=1350,
        category="Wareneinsatz",
        booking_type=BookingType.expense,
        description="Einkauf Fruehjahrssortiment",
    ),
    BookingCreate(
        booking_date=date(2026, 3, 27),
        amount=700,
        category="Miete",
        booking_type=BookingType.expense,
        description="Lageranteil Maerz",
    ),
]

