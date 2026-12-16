"""Interactive command-line interface for the Study Time Tracker."""

from datetime import date

from study_tracker import (
    DEFAULT_DATA_FILE,
    add_session,
    format_duration,
    load_sessions,
    save_sessions,
    summarize_sessions,
)


def show_sessions(sessions):
    if not sessions:
        print("No study sessions have been recorded yet.")
        return
    print("\nRecorded study sessions")
    for number, session in enumerate(sessions, start=1):
        print(
            f"{number}. {session['date']} | {session['subject']} | "
            f"{format_duration(session['duration_minutes'])}"
        )


def show_summary(sessions):
    summary = summarize_sessions(sessions)
    print("\nStudy summary")
    print(f"Sessions recorded: {summary['session_count']}")
    print(f"Total study time: {format_duration(summary['total_minutes'])}")
    if summary["by_subject"]:
        print("Time by subject:")
        for subject, minutes in summary["by_subject"].items():
            print(f"- {subject}: {format_duration(minutes)}")
    else:
        print("No subject totals yet.")


def main():
    try:
        sessions = load_sessions()
    except ValueError as error:
        print(f"Could not load saved sessions: {error}")
        return

    print("Study Time Tracker")
    while True:
        print("\n1. Add a study session")
        print("2. View all sessions")
        print("3. View study summary")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            subject = input("Subject: ")
            session_date = input(
                f"Date (YYYY-MM-DD, press Enter for {date.today().isoformat()}): "
            ).strip()
            if not session_date:
                session_date = date.today().isoformat()
            duration_text = input("Duration in whole minutes: ").strip()
            try:
                duration = int(duration_text)
                add_session(sessions, subject, session_date, duration)
                save_sessions(sessions)
                print("Study session saved.")
            except ValueError as error:
                print(f"Could not add session: {error}")
            except OSError as error:
                print(f"Could not save the data file: {error}")
                sessions.pop()
        elif choice == "2":
            show_sessions(sessions)
        elif choice == "3":
            show_summary(sessions)
        elif choice == "4":
            print("Goodbye! Your saved sessions are kept in", DEFAULT_DATA_FILE)
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
