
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

The data comes from **Daily**, a Windows screen-time tracker I built myself: https://github.com/aaron-sequeira/Daily (Electron + TypeScript, everything stored locally on my PC).

Daily runs in the background and records which app/window is in front, in roughly one-minute buckets that note whether there was keyboard or mouse input. From these buckets it works out each day's statistics (screen time, active time, app switches, breaks, health score and so on, see the data dictionary for how each is calculated, with the source files in the Daily repo). Every day it also writes a text report using a small on-device AI model. **The numbers in my CSV are the tracker's own measured statistics shown on the report's stat cards and Health check, not text written by the AI model.**

I copy each day's numbers **by hand** from Daily's report screen into `data/daily_screen_time_extracted.csv`, commit it, and `src/database.py` then loads the CSV into SQLite.

Recording period: 2026-10-24 to 2026-11-26 (34 days, one row per day).

### Photos of data collection

Daily's Today screen, where the day's tracking is shown live:

![Daily Today screen](screenshots/Screenshot%202026-11-27%20233050.png)

Daily's daily report for 26-11-2026. The stat cards and Health check on this screen are where I read each day's numbers from (screen time, active time, deep work, app switches, breaks, health score):

![Daily report screen](screenshots/Screenshot%202026-11-27%20233100.png)

Daily's weekly insights screen:

![Daily weekly insights](screenshots/Screenshot%202026-11-27%20233107.png)

The CSV that I fill in by hand, one row per day:

![The CSV file](screenshots/Screenshot%202026-11-27%20232509.png)

## 6. Data Dictionary

| Column | Type | Units / Allowed values | How it is measured |
|---|---|---|---|
| date | TEXT (YYYY-MM-DD) | date | Calendar day the row covers |
| device | TEXT | e.g. `Computer` | Device the tracker runs on |
| screen_time_min | INTEGER | minutes, ≥ 0 | Time an app window was in front, minus the Windows lock screen and any stretch of 10+ minutes with no keyboard/mouse input (`dayPieces` in `day/today.ts`) |
| active_time_min | INTEGER | minutes, ≥ 0, ≤ screen time | Time in the one-minute buckets that had keyboard or mouse input (`isActiveSample` in `day/time.ts`) |
| deep_work_min | INTEGER | minutes, ≥ 0 | Time in an unbroken work/learning episode of 25+ minutes with a low distraction score (`deepWorkSec` in `report/episodes.ts`). It needs Daily's optional on-device text classifier, which I did not turn on, so it is always 0. |
| app_switches | INTEGER | count, ≥ 0 | Times I moved to a different app. Consecutive sessions of the same app don't count (`switchesBetween` in `coach/activity.ts`) |
| breaks | INTEGER | count, ≥ 0 | Count of rest periods of 2+ minutes with no input (`computeHealth` in `day/health.ts`), plus any break-reminder screens I completed |
| longest_session_min | INTEGER | minutes, ≥ 0 | Longest stretch of use without a 2+ minute break (`longestStretchSec` in `day/health.ts`) |
| health_score | INTEGER | 0–100 | Daily's own formula: 100 − 5 per missed break (one is expected every 50 min active) − 10 per hour of unbroken use beyond 1 h − 15 if any late-night use − up to 20 for going over my daily goal (420 min), limited to 0–100 (`day/health.ts`) |
| late_night_usage | TEXT | `Yes` / `No` | `Yes` if I had any active use between 23:00 (my wind-down time) and 05:00 (`isLateNight` in `day/time.ts`) |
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

Numbers below are from the 34 recorded days.

### Weekday vs Weekend

Weekdays averaged **557 min** (24 days) and weekends **537 min** (10 days), only a 20-minute difference.

![Weekday vs weekend](charts/weekday_weekend.png)

**What this means:** 
it means the time spent on weekdays is more than the weekends 

### App Switches

App switches and screen time have a moderate positive correlation (**r = 0.54**). Days with more screen time also had more switching.

![App switches vs screen time](charts/app_switches.png)

**What this means:** 
The lesser switches i make from app to app reduces my screen time, with the outlier being the one with the most app switches 2026-11-11 (1226 switches)

### Health Score

Screen time and health score have a strong negative correlation (**r = -0.67**). More screen time went with a lower score.

![Screen time vs health score](charts/health_score.png)

**What this means:** 
It means that i have been more on the medium side with not having too much screen time that affects my health but also having days where it does take a toll on my health, main causes of this is lack of drinking water or exercising.

### Late-Night Usage

28 of 34 days had late-night usage. Those days averaged **572 min** of screen time and a health score of **63.1**. The 6 days without it averaged **450 min** and **84.2**.

**What this means:**
This means that i have been doing more late night usage which tanked my health score by 21 percent, it also means that im healther when i dont spend late nights on my pc.

### Overall

Average screen time was **551 min (~9.2 h)** a day. The highest day was 2026-11-08 and the lowest was 2026-11-22.

![Daily screen time](charts/daily_screen_time.png)

**What this means / what surprised me / limits of the data:**
This means that my current lifestyle is not healthy and needs to change, it surprised me that i have averaged 9.2 h a day which might be because i leave my computer on while im outside which could have resulted in the app counting it as screentime this also limits the apps capabilities where it does not know if im actually on the pc or not.

## 11. Interactive Application

The app (`src/main.py`) is a Tkinter GUI that lets users:

- Browse all records in a table
- Filter by day type and late-night usage, with a live summary (days, average screen time, average health score, highest day)
- Draw any of the four charts from the filtered data
- Add a new row through a form. The date defaults to today, the day type is worked out from the date, and the form uses the same validation as the CSV loader.
- Delete a selected row (after asking for confirmation)

Bad input, such as an invalid date, out-of-range values or a date that already has a record, shows an error message instead of crashing.

![Screen Time Tracker GUI](screenshots/Screenshot%202026-12-01%20221249.png)

### Loading and checking the database

`database.py` and `tests.py` loading the 34 rows into SQLite (34 inserted, 0 skipped):

![Loading the database](screenshots/Screenshot%202026-11-27%20232652.png)

The same table also viewed in pgAdmin while I was checking the data:

![pgAdmin view of the table](screenshots/Screenshot%202026-11-27%20232312.png)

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

- Was the data collection useful? Did the tracker work?
The data collection was useful as it showed me how much screen time i had and what i could do to improve but mostly it was used to get real data from myself, it worked by creating a report everyday using a local ai model called qwen 3.5 8B which could only activate after my pc had free memory, meanwhile the data is being collected by the app using scripts running in the background.
- Gaps and catch-up commits (e.g. no commits 2026-10-30 to 2026-11-07, data added late on 2026-11-26) and why
So the gaps in commits is the result of me forgetting to commit on time but since the report is being created everyday i just added the data from those reports and commited it.
- Why `deep_work_min` is always 0 and `focus_rating` was never filled in
deep_work_min and focus_rating were colums included in the report but it seems that there is a bug during report generations that made it so that its either null or 0, i have added this to show that improvements can be made in data gathering.

- What you would change next time
I would improve the data collection process and automate it by making it add the data into the database so that i dont need to manually insert it.

## 15. What I Wrote vs What I Borrowed

I wrote the visuallizations, analysis and database scripts, I made ai write the GUI for the menu as writing gui's can be time heavy and take too long to design. It also wrote the readme structure to make it look better on github.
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
