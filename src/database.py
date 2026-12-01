"""Create the SQLite database and load the validated CSV rows into it."""

import sqlite3
import csv
from pathlib import Path

# Find the project root folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

CSV_FILE = PROJECT_ROOT / "data" / "daily_screen_time_extracted.csv"
DB_FILE = PROJECT_ROOT / "database" / "screen_time.db"


def create_database() -> None:
    """Create the database and screen_time table."""

    DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS screen_time (
            date TEXT PRIMARY KEY,
            device TEXT NOT NULL,
            screen_time_min INTEGER NOT NULL,
            active_time_min INTEGER NOT NULL,
            deep_work_min INTEGER NOT NULL,
            app_switches INTEGER NOT NULL,
            breaks INTEGER NOT NULL,
            longest_session_min INTEGER NOT NULL,
            health_score INTEGER NOT NULL,
            late_night_usage TEXT NOT NULL,
            day_type TEXT NOT NULL,
            focus_rating INTEGER
        )
    """)

    conn.commit()
    conn.close()

    print("Database and table created successfully!")


def validate_record(row: dict[str, str]) -> bool:
    """Check if a CSV record contains valid values."""

    try:
        # Validate date format
        from datetime import datetime
        datetime.strptime(row["date"], "%Y-%m-%d")

        # Validate numeric fields
        numeric_fields = [
            "screen_time_min",
            "active_time_min",
            "deep_work_min",
            "app_switches",
            "breaks",
            "longest_session_min",
            "health_score"
        ]

        for field in numeric_fields:
            value = int(row[field])

            if value < 0:
                return False

        if int(row["health_score"]) > 100:
            return False

        if row["late_night_usage"] not in ["Yes", "No"]:
            return False

        if row["day_type"] not in ["Weekday", "Weekend"]:
            return False

        if row["focus_rating"] != "":
            focus = int(row["focus_rating"])

            if focus < 1 or focus > 10:
                return False

        return True

    except (ValueError, KeyError):
        return False


def load_csv() -> None:
    """Load valid CSV records into the database."""

    if not CSV_FILE.exists():
        print("CSV file not found:", CSV_FILE)
        return

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    inserted = 0
    skipped = 0

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:

            if not validate_record(row):
                print("Invalid record skipped:", row)
                skipped += 1
                continue

            try:
                cursor.execute("""
                    INSERT OR IGNORE INTO screen_time VALUES (
                        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
                    )
                """, (
                    row["date"],
                    row["device"],
                    int(row["screen_time_min"]),
                    int(row["active_time_min"]),
                    int(row["deep_work_min"]),
                    int(row["app_switches"]),
                    int(row["breaks"]),
                    int(row["longest_session_min"]),
                    int(row["health_score"]),
                    row["late_night_usage"],
                    row["day_type"],
                    int(row["focus_rating"])
                    if row["focus_rating"] != "" else None
                ))

                if cursor.rowcount == 1:
                    inserted += 1
                else:
                    skipped += 1

            except sqlite3.Error as error:
                print("Database error:", error)
                skipped += 1

    conn.commit()
    conn.close()

    print(f"Records inserted: {inserted}")
    print(f"Records skipped: {skipped}")


if __name__ == "__main__":
    create_database()
    load_csv()
