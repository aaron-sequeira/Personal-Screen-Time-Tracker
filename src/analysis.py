"""Pandas analysis of the screen-time table: statistics, comparisons and correlations."""

import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_FILE = PROJECT_ROOT / "database" / "screen_time.db"


def load_data() -> pd.DataFrame:
    """Load screen-time records from SQLite into pandas."""

    conn = sqlite3.connect(DB_FILE)

    df = pd.read_sql_query(
        "SELECT * FROM screen_time ORDER BY date",
        conn
    )

    conn.close()

    return df


def basic_statistics(df: pd.DataFrame) -> None:
    """Display general statistics about screen time."""

    print("\n===== BASIC STATISTICS =====")

    print("Total recorded days:", len(df))

    print(
        "Average screen time:",
        round(df["screen_time_min"].mean(), 2),
        "minutes"
    )

    print(
        "Average active time:",
        round(df["active_time_min"].mean(), 2),
        "minutes"
    )

    print(
        "Average app switches:",
        round(df["app_switches"].mean(), 2)
    )

    print(
        "Average health score:",
        round(df["health_score"].mean(), 2)
    )


def compare_day_types(df: pd.DataFrame) -> None:
    """Compare screen time on weekdays and weekends."""

    print("\n===== WEEKDAY VS WEEKEND =====")

    comparison = df.groupby("day_type")["screen_time_min"].agg(
        ["mean", "min", "max", "count"]
    )

    print(comparison.round(2))


def highest_lowest_days(df: pd.DataFrame) -> None:
    """Find the days with the highest and lowest screen time."""

    print("\n===== HIGHEST AND LOWEST SCREEN TIME =====")

    highest = df.loc[df["screen_time_min"].idxmax()]
    lowest = df.loc[df["screen_time_min"].idxmin()]

    print(
        "Highest:",
        highest["date"],
        "-",
        highest["screen_time_min"],
        "minutes"
    )

    print(
        "Lowest:",
        lowest["date"],
        "-",
        lowest["screen_time_min"],
        "minutes"
    )


def app_switch_analysis(df: pd.DataFrame) -> None:
    """Examine the relationship between app switches and screen time."""

    print("\n===== APP SWITCH ANALYSIS =====")

    correlation = df["app_switches"].corr(
        df["screen_time_min"]
    )

    print("Correlation:", round(correlation, 3))

    if pd.isna(correlation):
        print("Correlation could not be calculated.")
    elif correlation > 0:
        print("The relationship is positive.")
    elif correlation < 0:
        print("The relationship is negative.")
    else:
        print("There is no linear correlation.")


def late_night_analysis(df: pd.DataFrame) -> None:
    """Compare screen time for late-night and non-late-night days."""

    print("\n===== LATE NIGHT USAGE =====")

    comparison = df.groupby("late_night_usage")[
        "screen_time_min"
    ].mean()

    print(comparison.round(2))


def main() -> None:
    """Run every step of this script in order."""

    df = load_data()

    if df.empty:
        print("No records found in the database.")
        return

    basic_statistics(df)
    compare_day_types(df)
    highest_lowest_days(df)
    app_switch_analysis(df)
    late_night_analysis(df)


if __name__ == "__main__":
    main()
