"""Core functions for recording and summarizing study sessions."""

import json
from collections import defaultdict
from datetime import date
from pathlib import Path


DEFAULT_DATA_FILE = Path("study_sessions.json")


def validate_session(subject, session_date, duration_minutes):
    """Validate session fields and return normalized values."""
    clean_subject = subject.strip() if isinstance(subject, str) else ""
    if not clean_subject:
        raise ValueError("Subject must not be empty.")

    if isinstance(session_date, date):
        clean_date = session_date.isoformat()
    elif isinstance(session_date, str):
        try:
            clean_date = date.fromisoformat(session_date.strip()).isoformat()
        except ValueError as exc:
            raise ValueError("Date must use YYYY-MM-DD format.") from exc
    else:
        raise ValueError("Date must use YYYY-MM-DD format.")

    if isinstance(duration_minutes, bool) or not isinstance(duration_minutes, int):
        raise ValueError("Duration must be a whole number of minutes.")
    if duration_minutes <= 0:
        raise ValueError("Duration must be greater than zero.")

    return {
        "subject": clean_subject,
        "date": clean_date,
        "duration_minutes": duration_minutes,
    }


def add_session(sessions, subject, session_date, duration_minutes):
    """Append a validated session and return it."""
    session = validate_session(subject, session_date, duration_minutes)
    sessions.append(session)
    return session


def load_sessions(file_path=DEFAULT_DATA_FILE):
    """Load sessions from a JSON file; a missing file means no saved sessions."""
    path = Path(file_path)
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as exc:
        raise ValueError(f"The data file contains invalid JSON: {path}") from exc

    if not isinstance(data, list):
        raise ValueError("The data file must contain a JSON list.")

    validated = []
    for item in data:
        if not isinstance(item, dict):
            raise ValueError("Each saved session must be a JSON object.")
        try:
            validated.append(
                validate_session(
                    item.get("subject"), item.get("date"), item.get("duration_minutes")
                )
            )
        except ValueError as exc:
            raise ValueError(f"Invalid saved session: {exc}") from exc
    return validated


def save_sessions(sessions, file_path=DEFAULT_DATA_FILE):
    """Validate and save sessions as readable UTF-8 JSON."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    validated = [
        validate_session(
            item.get("subject"), item.get("date"), item.get("duration_minutes")
        )
        for item in sessions
    ]
    with path.open("w", encoding="utf-8") as file:
        json.dump(validated, file, ensure_ascii=False, indent=4)
        file.write("\n")


def summarize_sessions(sessions):
    """Return session count, total minutes, and totals grouped by subject."""
    totals = defaultdict(int)
    total_minutes = 0
    for item in sessions:
        session = validate_session(
            item.get("subject"), item.get("date"), item.get("duration_minutes")
        )
        totals[session["subject"]] += session["duration_minutes"]
        total_minutes += session["duration_minutes"]
    return {
        "session_count": len(sessions),
        "total_minutes": total_minutes,
        "by_subject": dict(sorted(totals.items(), key=lambda pair: pair[0].casefold())),
    }


def format_duration(minutes):
    """Format minutes as hours and minutes for display."""
    hours, remaining_minutes = divmod(minutes, 60)
    if hours and remaining_minutes:
        return f"{hours}h {remaining_minutes}m"
    if hours:
        return f"{hours}h"
    return f"{remaining_minutes}m"
