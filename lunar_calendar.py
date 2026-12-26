"""Thai lunar date calculations."""

from datetime import date
from typing import Any, Dict

from pythaidate import CsDate, to_julianday


THAI_WEEKDAYS = (
    "วันจันทร์",
    "วันอังคาร",
    "วันพุธ",
    "วันพฤหัสบดี",
    "วันศุกร์",
    "วันเสาร์",
    "วันอาทิตย์",
)
CALENDAR_EPOCH = date(638, 3, 22)


def calculate_thai_lunar_date(solar_date: date) -> Dict[str, Any]:
    """Return Thai lunisolar fields; month 88 denotes the second eighth month."""
    if not isinstance(solar_date, date):
        raise TypeError("solar_date must be a datetime.date")
    if solar_date < CALENDAR_EPOCH:
        raise ValueError("Dates before 0638-03-22 are not supported")

    lunar_date = CsDate.fromjulianday(
        to_julianday(solar_date.year, solar_date.month, solar_date.day)
    )
    is_leap_month = lunar_date.month_raw == 88
    lunar_month = 8 if is_leap_month else lunar_date.month

    return {
        "lunar_year": solar_date.year + 543,
        "lunar_month": lunar_month,
        "lunar_day": lunar_date.day,
        "lunar_month_name": (
            f"เดือน {lunar_month} หลัง" if is_leap_month else f"เดือน {lunar_month}"
        ),
        "day_name": THAI_WEEKDAYS[solar_date.weekday()],
        "zodiac_year": lunar_date.yearnaksatr.replace("ปี", "", 1),
        "is_leap_month": is_leap_month,
    }
