# Study Time Tracker

A small Python command-line application for recording study sessions and reviewing how much time is spent on each subject. Sessions are saved locally in a JSON file so they are still available the next time the program runs.

## Features

- Record a subject, study date, and duration in whole minutes.
- Use today's date by pressing Enter at the date prompt.
- View all saved sessions.
- See total study time and totals grouped by subject.
- Validate subjects, ISO dates, and positive durations.
- Store data persistently in a readable JSON file.

## Requirements

- Python 3.8 or newer
- No third-party packages

## Run the application

```bash
python main.py
```

Choose an option from the menu. When adding a session, enter a subject, a date in `YYYY-MM-DD` format (or press Enter for today), and a duration in whole minutes.

The application creates `study_sessions.json` in the current working directory when the first session is saved. This file is the personal data store and is intentionally excluded from version control.

## Example summary

Using the records in `sample_data.json` as an example:

```text
Sessions recorded: 3
Total study time: 2h 45m
Time by subject:
- Mathematics: 1h 55m
- Python: 50m
```

To try the sample records, copy `sample_data.json` to `study_sessions.json` in the project directory, then run the application. The sample file itself is never changed by the program.

## Run tests

```bash
python -m unittest discover -s tests -v
```

The tests use temporary files and do not modify your personal study-session data.

## Project structure

```text
study-time-tracker/
├── main.py
├── study_tracker.py
├── sample_data.json
├── tests/
│   └── test_study_tracker.py
├── README.md
└── .gitignore
```

## How data is stored

Each saved session is a JSON object with three fields:

```json
{
    "subject": "Mathematics",
    "date": "2026-12-17",
    "duration_minutes": 45
}
```

The file contains a list of these objects. JSON is human-readable and supported by Python's built-in `json` module. Keep your `study_sessions.json` file private if it contains personal study information; it is ignored by Git.

## Concepts practiced

Python functions, lists, dictionaries, `datetime.date`, JSON file input/output, validation, exceptions, modules, and unit testing.

## Limitations

- Duration is entered as a whole number of minutes; seconds and fractional minutes are not supported.
- Sessions are summarized by subject, not by week or month.
- This is a local command-line program; it does not synchronize data between devices.
- It does not include editing or deleting previously saved sessions.

## Possible improvements

- Add weekly and monthly summaries.
- Support editing and deleting a session.
- Export summaries to CSV.
- Add a graphical interface in a later project.

## License

No license has been selected yet.
