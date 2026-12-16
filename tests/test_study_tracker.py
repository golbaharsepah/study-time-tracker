import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from study_tracker import (
    add_session,
    format_duration,
    load_sessions,
    save_sessions,
    summarize_sessions,
    validate_session,
)


class StudyTrackerTests(unittest.TestCase):
    def test_add_session_normalizes_subject_and_date(self):
        sessions = []
        session = add_session(sessions, "  Physics  ", "2026-12-17", 45)
        self.assertEqual(session, {
            "subject": "Physics", "date": "2026-12-17", "duration_minutes": 45
        })
        self.assertEqual(len(sessions), 1)

    def test_accepts_date_object(self):
        self.assertEqual(
            validate_session("Math", date(2026, 12, 17), 30)["date"],
            "2026-12-17",
        )

    def test_rejects_empty_subject(self):
        with self.assertRaises(ValueError):
            validate_session("  ", "2026-12-17", 30)

    def test_rejects_invalid_date(self):
        with self.assertRaises(ValueError):
            validate_session("Math", "17-12-2026", 30)

    def test_rejects_non_integer_duration(self):
        with self.assertRaises(ValueError):
            validate_session("Math", "2026-12-17", 30.5)

    def test_rejects_boolean_duration(self):
        with self.assertRaises(ValueError):
            validate_session("Math", "2026-12-17", True)

    def test_rejects_zero_duration(self):
        with self.assertRaises(ValueError):
            validate_session("Math", "2026-12-17", 0)

    def test_rejects_negative_duration(self):
        with self.assertRaises(ValueError):
            validate_session("Math", "2026-12-17", -10)

    def test_summary_totals_by_subject(self):
        sessions = [
            {"subject": "Math", "date": "2026-12-16", "duration_minutes": 75},
            {"subject": "Python", "date": "2026-12-16", "duration_minutes": 50},
            {"subject": "Math", "date": "2026-12-17", "duration_minutes": 40},
        ]
        self.assertEqual(summarize_sessions(sessions), {
            "session_count": 3,
            "total_minutes": 165,
            "by_subject": {"Math": 115, "Python": 50},
        })

    def test_empty_summary(self):
        self.assertEqual(summarize_sessions([]), {
            "session_count": 0, "total_minutes": 0, "by_subject": {}
        })

    def test_save_and_load_round_trip(self):
        sessions = [{"subject": "Chemistry", "date": "2026-12-17", "duration_minutes": 60}]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "nested" / "sessions.json"
            save_sessions(sessions, path)
            self.assertEqual(load_sessions(path), sessions)

    def test_missing_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(load_sessions(Path(folder) / "missing.json"), [])

    def test_invalid_json_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.json"
            path.write_text("{not valid", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_sessions(path)

    def test_json_root_must_be_a_list(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.json"
            path.write_text(json.dumps({"subject": "Math"}), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_sessions(path)

    def test_format_duration(self):
        self.assertEqual(format_duration(45), "45m")
        self.assertEqual(format_duration(60), "1h")
        self.assertEqual(format_duration(95), "1h 35m")
        self.assertEqual(format_duration(0), "0m")


if __name__ == "__main__":
    unittest.main()
