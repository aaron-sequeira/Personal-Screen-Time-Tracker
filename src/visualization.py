"""Matplotlib charts of the screen-time data, saved to the charts/ folder."""

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_FILE = PROJECT_ROOT / "database" / "screen_time.db"
CHARTS_DIR = PROJECT_ROOT / "charts"

CHARTS_DIR.mkdir(parents=True, exist_ok=True)


def load_data() -> pd.DataFrame:
    """Load screen-time records from SQLite into a DataFrame with parsed dates."""
    conn = sqlite3.connect(DB_FILE)

    df = pd.read_sql_query(
        "SELECT * FROM screen_time ORDER BY date",
        conn
    )

    conn.close()

    df["date"] = pd.to_datetime(df["date"])

    return df


def daily_screen_time(df: pd.DataFrame) -> None:
    """Line chart of screen time over time."""
    plt.figure(figsize=(12, 6))

    plt.plot(
        df["date"],
        df["screen_time_min"],
        marker="o"
    )

    plt.title("Daily Screen Time")
    plt.xlabel("Date")
    plt.ylabel("Screen Time (minutes)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(CHARTS_DIR / "daily_screen_time.png")
    plt.show()


def weekday_weekend(df: pd.DataFrame) -> None:
    """Bar chart of average screen time on weekdays vs weekends."""
    average = df.groupby("day_type")["screen_time_min"].mean()

    plt.figure(figsize=(8, 5))

    average.plot(kind="bar")

    plt.title("Average Screen Time: Weekday vs Weekend")
    plt.xlabel("Day Type")
    plt.ylabel("Average Screen Time (minutes)")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(CHARTS_DIR / "weekday_weekend.png")
    plt.show()


def app_switches_chart(df: pd.DataFrame) -> None:
    """Scatter plot of app switches against screen time."""
    plt.figure(figsize=(8, 5))

    plt.scatter(
        df["app_switches"],
        df["screen_time_min"]
    )

    plt.title("App Switches vs Screen Time")
    plt.xlabel("Number of App Switches")
    plt.ylabel("Screen Time (minutes)")
    plt.tight_layout()

    plt.savefig(CHARTS_DIR / "app_switches.png")
    plt.show()


def health_score_chart(df: pd.DataFrame) -> None:
    """Scatter plot of screen time against health score."""
    plt.figure(figsize=(8, 5))

    plt.scatter(
        df["screen_time_min"],
        df["health_score"]
    )

    plt.title("Screen Time vs Health Score")
    plt.xlabel("Screen Time (minutes)")
    plt.ylabel("Health Score")
    plt.tight_layout()

    plt.savefig(CHARTS_DIR / "health_score.png")
    plt.show()


def main() -> None:
    """Run every step of this script in order."""
    df = load_data()

    if df.empty:
        print("No data found.")
        return

    daily_screen_time(df)
    weekday_weekend(df)
    app_switches_chart(df)
    health_score_chart(df)

    print("All charts created successfully!")


if __name__ == "__main__":
    main()
