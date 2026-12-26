"""Unit Tests theo cấu trúc AAA (Arrange - Act - Assert) và nguyên tắc FIRST (Chương 4 - INF84333)."""
import unittest
from services.cinema_service import (
    calculate_booking_totals,
    check_showtime_overlap,
    get_seat_price,
    validate_seat_booking,
)


class TestCinemaService(unittest.TestCase):
    def test_seat_pricing_standard_vip_couple(self):
        # Arrange
        base_price = 50000

        # Act
        std = get_seat_price("A1", base_price)
        vip = get_seat_price("D2", base_price)
        couple = get_seat_price("E5", base_price)

        # Assert
        self.assertEqual(std, 50000)
        self.assertEqual(vip, 70000)
        self.assertEqual(couple, 110000)

    def test_booking_total_with_gold_member_discount(self):
        # Arrange
        seats = ["A1", "A2"]
        combos = {"CB1": 1}
        gold_points = 250

        # Act
        result = calculate_booking_totals(seats, 50000, combos, customer_points=gold_points)

        # Assert
        self.assertEqual(result["ticket_total"], 100000)
        self.assertEqual(result["combo_total"], 65000)
        self.assertEqual(result["discount"], 10000)
        self.assertEqual(result["grand_total"], 155000)
        self.assertEqual(result["points_earned"], 15)

    def test_showtime_overlap_detected_within_cleaning_buffer(self):
        # Arrange
        durations = {"M1": 120}
        existing = [{"id": "ST1", "movie_id": "M1", "room_id": "P1", "show_date": "2026-12-23", "start_time": "09:00"}]
        candidate = {"movie_id": "M1", "room_id": "P1", "show_date": "2026-12-23", "start_time": "11:00"}

        # Act
        conflict, reason = check_showtime_overlap(existing, durations, candidate)

        # Assert
        self.assertTrue(conflict)
        self.assertIn("P1", reason)

    def test_showtime_allowed_after_cleaning_buffer(self):
        # Arrange
        durations = {"M1": 120}
        existing = [{"id": "ST1", "movie_id": "M1", "room_id": "P1", "show_date": "2026-12-23", "start_time": "09:00"}]
        candidate = {"movie_id": "M1", "room_id": "P1", "show_date": "2026-12-23", "start_time": "11:20"}

        # Act
        conflict, reason = check_showtime_overlap(existing, durations, candidate)

        # Assert
        self.assertFalse(conflict)
        self.assertEqual(reason, "")

    def test_validate_seat_booking_blocks_already_sold_seat(self):
        # Arrange
        sold = ["A1", "B3"]
        requested = ["A1", "C2"]

        # Act
        ok, error = validate_seat_booking(requested, sold)

        # Assert
        self.assertFalse(ok)
        self.assertIn("A1", error)

    def test_validate_seat_booking_rejects_empty_list(self):
        # Arrange & Act
        ok, error = validate_seat_booking([], ["A1"])

        # Assert
        self.assertFalse(ok)
        self.assertTrue(len(error) > 0)


if __name__ == "__main__":
    unittest.main()
