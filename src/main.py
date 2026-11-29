
import sqlite3
import pandas as pd
import subprocess
import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_FILE = PROJECT_ROOT / "database" / "screen_time.db"
CHARTS_DIR = PROJECT_ROOT / "charts"


def connect_database():
    return sqlite3.connect(DB_FILE)


def view_records():
    conn = connect_database()

    df = pd.read_sql_query(
        "SELECT * FROM screen_time ORDER BY date",
        conn
    )

    conn.close()

    print("\n===== ALL SCREEN TIME RECORDS =====")
    print(df.to_string(index=False))


def average_screen_time():
    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT AVG(screen_time_min)
        FROM screen_time
    """)

    result = cursor.fetchone()[0]
    conn.close()

    print("\nAverage screen time:", round(result, 2), "minutes")


def compare_days():
    conn = connect_database()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT day_type, AVG(screen_time_min)
        FROM screen_time
        GROUP BY day_type
    """)

    print("\n===== WEEKDAY VS WEEKEND =====")

    for row in cursor.fetchall():
        print(row[0], ":", round(row[1], 2), "minutes")

    conn.close()


def highest_screen_time():
    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT date, screen_time_min
        FROM screen_time
        ORDER BY screen_time_min DESC
        LIMIT 1
    """)

    result = cursor.fetchone()
    conn.close()

    if result:
        print(
            "\nHighest screen time:",
            result[0],
            "-",
            result[1],
            "minutes"
        )
    else:
        print("No records found.")


def search_date():
    date_input = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date_input, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return

    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM screen_time
        WHERE date = ?
    """, (date_input,))

    result = cursor.fetchone()
    conn.close()

    if result:
        print("\nRecord found:")
        print(result)
    else:
        print("No record found for this date.")


def view_charts():
    chart_files = [
        "daily_screen_time.png",
        "weekday_weekend.png",
        "app_switches.png",
        "health_score.png"
    ]

    print("\nOpening charts...")

    for chart in chart_files:
        path = CHARTS_DIR / chart

        if path.exists():
            if sys.platform == "win32":
                import os
                os.startfile(path)
            elif sys.platform == "darwin":
                subprocess.run(["open", str(path)])
            else:
                subprocess.run(["xdg-open", str(path)])
        else:
            print("Chart not found:", chart)


def add_record():
    print("\n===== ADD NEW RECORD =====")

    date = input("Date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return

    device = input("Device: ").strip()

    try:
        screen_time = int(input("Screen time (minutes): "))
        active_time = int(input("Active time (minutes): "))
        deep_work = int(input("Deep work (minutes): "))
        app_switches = int(input("App switches: "))
        breaks = int(input("Number of breaks: "))
        longest_session = int(input("Longest session (minutes): "))
        health_score = int(input("Health score (0-100): "))

        late_night = input("Late night usage (Yes/No): ").strip().capitalize()
        focus_input = input("Focus rating (1-10, leave blank if unavailable): ").strip()

        focus_rating = int(focus_input) if focus_input else None

        if not device:
            raise ValueError("Device cannot be empty.")

        if min(screen_time, active_time, deep_work,
               app_switches, breaks, longest_session) < 0:
            raise ValueError("Numeric values cannot be negative.")

        if active_time > screen_time or deep_work > screen_time:
            raise ValueError("Active and deep work time cannot exceed screen time.")

        if longest_session > screen_time:
            raise ValueError("Longest session cannot exceed screen time.")

        if not 0 <= health_score <= 100:
            raise ValueError("Health score must be between 0 and 100.")

        if late_night not in ["Yes", "No"]:
            raise ValueError("Enter Yes or No.")

        if focus_rating is not None and not 1 <= focus_rating <= 10:
            raise ValueError("Focus rating must be between 1 and 10.")

        day_type = (
            "Weekend"
            if datetime.strptime(date, "%Y-%m-%d").weekday() >= 5
            else "Weekday"
        )

        conn = connect_database()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO screen_time VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
        """, (
            date, device, screen_time, active_time,
            deep_work, app_switches, breaks,
            longest_session, health_score,
            late_night, day_type, focus_rating
        ))

        conn.commit()
        conn.close()

        print("Record added successfully!")

    except ValueError as error:
        print("Invalid input:", error)

    except sqlite3.IntegrityError:
        print("A record for this date already exists.")


def main():

    while True:

        print("\n================================")
        print("       SCREEN TIME TRACKER")
        print("================================")
        print("1. View all records")
        print("2. View average screen time")
        print("3. Compare weekdays and weekends")
        print("4. Find highest screen-time day")
        print("5. View charts")
        print("6. Search records by date")
        print("7. Add a new record")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            view_records()

        elif choice == "2":
            average_screen_time()

        elif choice == "3":
            compare_days()

        elif choice == "4":
            highest_screen_time()

        elif choice == "5":
            view_charts()

        elif choice == "6":
            search_date()

        elif choice == "7":
            add_record()

        elif choice == "8":
            print("Thank you for using Screen Time Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
