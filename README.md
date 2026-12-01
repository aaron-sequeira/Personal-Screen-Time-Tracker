
# Screen Time Tracker

## 1. Project Overview

The Screen Time Tracker is a Python project that records and analyses daily computer usage. The aim of this project is to explore my screen-time habits and identify patterns in how I use my computer.

The project uses Python, SQLite, Pandas and Matplotlib to store, analyse and visualise the collected data.

## 2. Research Questions

This project aims to answer the following questions:

- Do I spend more time on my computer during weekends compared to weekdays?
- Is there a relationship between the number of app switches and screen time?
- Is there a relationship between screen time and my health score?
- Does late-night usage coincide with different screen-time patterns?

## 3. Technologies Used

- Python
- SQLite
- Pandas
- Matplotlib
- CSV

## 4. Project Structure

```text
DataCentricProgramming/
├── data/
│   └── daily_screen_time_extracted.csv   # the dataset (committed daily)
├── database/
│   └── screen_time.db                    # SQLite database built from the CSV
├── charts/                               # PNG charts made by visualization.py
├── screenshots/                          # screenshots of the app running
├── src/
│   ├── database.py       # creates the table, validates and loads the CSV
│   ├── queries.sql       # example SQL queries
│   ├── analysis.py       # pandas analysis
│   ├── visualization.py  # matplotlib charts
│   ├── main.py           # the app (Tkinter GUI)
│   └── tests.py          # checks the database loaded correctly
├── README.md
├── requirements.txt
└── .gitignore
```

## 5. Data Collection

The data is recorded by a screen-time tracker that I wrote myself (TODO: link to its code/repo).
TODO: explain in 3–4 sentences how the tracker measures usage, when each day's row is
created, and how the row gets into `data/daily_screen_time_extracted.csv`.

Recording period: 2026-10-24 to 2026-11-26 (34 days, one row per day).

### Photos of data collection

TODO: add photos, e.g. `![Tracker running](photos/tracker.jpg)`

## 6. Data Dictionary

| Column | Type | Units / Allowed values | How it is measured |
|---|---|---|---|
| date | TEXT (YYYY-MM-DD) | date | Calendar day the row covers |
| device | TEXT | e.g. `Computer` | Device the tracker runs on |
| screen_time_min | INTEGER | minutes, ≥ 0 | TODO: how the tracker counts screen time |
| active_time_min | INTEGER | minutes, ≥ 0, ≤ screen time | TODO: what counts as "active" |
| deep_work_min | INTEGER | minutes, ≥ 0 | TODO: what counts as deep work (0 on every day so far, explain why) |
| app_switches | INTEGER | count, ≥ 0 | TODO: what counts as one switch |
| breaks | INTEGER | count, ≥ 0 | TODO: how long idle before it counts as a break |
| longest_session_min | INTEGER | minutes, ≥ 0 | Longest unbroken session of use |
| health_score | INTEGER | 0–100 | TODO: how the score is calculated |
| late_night_usage | TEXT | `Yes` / `No` | TODO: time cut-off for "late night" |
| day_type | TEXT | `Weekday` / `Weekend` | Derived from the date (Sat/Sun = Weekend) |
| focus_rating | INTEGER (nullable) | 1–10 | My own rating of my focus that day; blank if not recorded |

## 7. Database

The data is stored in an SQLite database.

The database is created and populated using Python. Data validation is performed before inserting records.

SQL queries are used to retrieve, filter, sort and aggregate the stored data.

## 8. Data Analysis

Pandas is used to analyse the dataset.

The analysis includes:

- Average screen time
- Average active time
- Average app switches
- Average health score
- Weekday and weekend comparisons
- Highest and lowest screen-time days
- App-switch correlation
- Late-night usage comparisons

## 9. Visualisations

Matplotlib is used to create the following visualisations:

- Daily screen-time line chart
- Weekday and weekend comparison
- App switches versus screen time scatter plot
- Screen time versus health score scatter plot

The charts are stored in the charts folder.

## 10. Findings

Numbers below are from the 34 recorded days. TODO: add your own interpretation under each one.

### Weekday vs Weekend

Weekdays averaged **557 min** (24 days) and weekends **537 min** (10 days), only a 20-minute difference.

![Weekday vs weekend](charts/weekday_weekend.png)

### App Switches

App switches and screen time have a moderate positive correlation (**r = 0.54**). Days with more screen time also had more switching.

![App switches vs screen time](charts/app_switches.png)

### Health Score

Screen time and health score have a strong negative correlation (**r = -0.67**). More screen time went with a lower score.

![Screen time vs health score](charts/health_score.png)

### Late-Night Usage

28 of 34 days had late-night usage. Those days averaged **572 min** of screen time and a health score of **63.1**. The 6 days without it averaged **450 min** and **84.2**.

### Overall

Average screen time was **551 min (~9.2 h)** a day. The highest day was 2026-11-08 and the lowest was 2026-11-22.

![Daily screen time](charts/daily_screen_time.png)

## 11. Interactive Application

The app (`src/main.py`) is a Tkinter GUI that lets users:

- Browse all records in a table
- Filter by day type and late-night usage, with a live summary (days, average screen time, average health score, highest day)
- Draw any of the four charts from the filtered data
- Add a new row through a form. The date defaults to today, the day type is worked out from the date, and the form uses the same validation as the CSV loader.
- Delete a selected row (after asking for confirmation)

Bad input, such as an invalid date, out-of-range values or a date that already has a record, shows an error message instead of crashing.

TODO: add a screenshot of the GUI here.

### Screenshots

![Menu](screenshots/Screenshot%202026-11-27%20232312.png)
![Screenshot](screenshots/Screenshot%202026-11-27%20232509.png)
![Screenshot](screenshots/Screenshot%202026-11-27%20232640.png)
![Screenshot](screenshots/Screenshot%202026-11-27%20232652.png)
![Screenshot](screenshots/Screenshot%202026-11-27%20233050.png)
![Screenshot](screenshots/Screenshot%202026-11-27%20233100.png)
![Screenshot](screenshots/Screenshot%202026-11-27%20233107.png)

## 12. Validation

The project validates input data before inserting it into the database.

Validation includes checking:

- Date format
- Numeric values
- Negative values
- Health score range
- Late-night usage values
- Focus rating range
- Duplicate dates

## 13. Limitations

The dataset represents a limited observation period and may not reflect long-term screen-time habits.

Some variables may have limitations in their measurement or interpretation. Correlation between variables does not necessarily indicate causation.

## 14. Reflection

TODO: write this yourself. Cover:
- Was the data collection useful? Did the tracker work?
- Gaps and catch-up commits (e.g. no commits 2026-10-30 to 2026-11-07, data added late on 2026-11-26) and why
- Why `deep_work_min` is always 0 and `focus_rating` was never filled in
- Outliers (e.g. 2026-11-22 at 264 min)
- What you would change next time

## 15. What I Wrote vs What I Borrowed

TODO: list what you wrote yourself, and link any tutorials, docs or code you used
(e.g. pandas / matplotlib / sqlite3 documentation). Mention AI use per the Category 2 rules.

## 16. Installation

Clone the repository and install the required dependencies.

```bash
pip install -r requirements.txt
```

Run the database setup:

```bash
python src/database.py
```

Run the analysis:

```bash
python src/analysis.py
```

Run the visualisations:

```bash
python src/visualization.py
```

Run the app (Tkinter GUI):

```bash
python src/main.py
```
