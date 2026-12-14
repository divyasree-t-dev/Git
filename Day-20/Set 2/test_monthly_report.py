import unittest
from datetime import date
from healthcare.discharge import Discharge
from healthcare.monthly_report import generate_monthly_discharge_summary

class MonthlyDischargeReportTests(unittest.TestCase):
    def setUp(self):
        self.records = [
            Discharge("D001", "PAT-001", "Cardiology", date(2026, 11, 3), 4),
            Discharge("D002", "PAT-002", "Neurology", date(2026, 11, 8), 6),
            Discharge("D003", "PAT-003", "Cardiology", date(2026, 12, 1), 3),
        ]

    def test_monthly_totals_include_only_selected_month(self):
        result = generate_monthly_discharge_summary(self.records, 2026, 11)
        self.assertEqual(result["total_discharges"], 2)
        self.assertEqual(result["period"], "2026-11")

    def test_average_length_of_stay(self):
        result = generate_monthly_discharge_summary(self.records, 2026, 11)
        self.assertEqual(result["average_length_of_stay_days"], 5.0)

    def test_department_totals(self):
        result = generate_monthly_discharge_summary(self.records, 2026, 11)
        self.assertEqual(result["department_totals"], {"Cardiology": 1, "Neurology": 1})

    def test_empty_month_returns_zero_summary(self):
        result = generate_monthly_discharge_summary(self.records, 2026, 10)
        self.assertEqual(result["total_discharges"], 0)
        self.assertEqual(result["average_length_of_stay_days"], 0)

    def test_invalid_month_is_rejected(self):
        with self.assertRaises(ValueError):
            generate_monthly_discharge_summary(self.records, 2026, 13)

    def test_negative_stay_is_rejected(self):
        with self.assertRaises(ValueError):
            Discharge("D004", "PAT-004", "Surgery", date(2026, 11, 9), -1)

if __name__ == "__main__":
    unittest.main()
