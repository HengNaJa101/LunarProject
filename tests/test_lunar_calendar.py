import unittest
from datetime import date

from lunar_calendar import calculate_thai_lunar_date


class ThaiLunarDateTests(unittest.TestCase):
    def test_matches_reference_calendar_dates(self):
        """Check published calendar dates, including a leap month."""
        cases = (
            (date(2024, 1, 1), 1, 20, False),
            (date(2024, 1, 11), 2, 1, False),
            (date(2024, 11, 1), 12, 1, False),
            (date(2024, 11, 8), 12, 8, False),
            (date(2024, 11, 15), 12, 15, False),
            (date(2024, 11, 23), 12, 23, False),
            (date(2024, 11, 30), 12, 30, False),
            (date(2023, 8, 1), 8, 15, True),
            (date(2025, 7, 10), 8, 15, False),
        )

        for solar_date, month, day, is_leap_month in cases:
            with self.subTest(solar_date=solar_date):
                result = calculate_thai_lunar_date(solar_date)
                self.assertEqual(result["lunar_month"], month)
                self.assertEqual(result["lunar_day"], day)
                self.assertEqual(result["is_leap_month"], is_leap_month)

    def test_names_and_buddhist_year(self):
        result = calculate_thai_lunar_date(date(2024, 11, 15))

        self.assertEqual(result["lunar_year"], 2567)
        self.assertEqual(result["lunar_month_name"], "เดือน 12")
        self.assertEqual(result["day_name"], "วันศุกร์")
        self.assertEqual(result["zodiac_year"], "มะโรง")

    def test_marks_second_eighth_month(self):
        result = calculate_thai_lunar_date(date(2023, 8, 1))

        self.assertEqual(result["lunar_month_name"], "เดือน 8 หลัง")

    def test_rejects_dates_before_calendar_epoch(self):
        with self.assertRaises(ValueError):
            calculate_thai_lunar_date(date(638, 3, 21))


if __name__ == "__main__":
    unittest.main()
