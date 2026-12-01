"""Quick check that the database loaded: prints the row count and key columns."""

import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_FILE = PROJECT_ROOT / "database" / "screen_time.db"


def test_database() -> None:
    """Print the record count and each day's screen time and health score."""

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # Count total records
    cursor.execute("SELECT COUNT(*) FROM screen_time")
    total = cursor.fetchone()[0]

    print("Total records:", total)

    # Display all records
    cursor.execute("""
        SELECT date, screen_time_min, health_score
        FROM screen_time
        ORDER BY date
    """)

    print("\nScreen time records:")

    for record in cursor.fetchall():
        print(record)

    conn.close()


if __name__ == "__main__":
    test_database()
