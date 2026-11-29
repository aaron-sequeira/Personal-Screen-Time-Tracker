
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
ScreenTimeTracker/
├── data/
│   └── screen_time.csv
├── database/
│   └── screen_time.db
├── charts/
├── src/
│   ├── database.py
│   ├── test_database.py
│   ├── queries.sql
│   ├── analysis.py
│   ├── visualisation.py
│   └── app.py
├── screenshots/
├── README.md
├── requirements.txt
└── .gitignore
```

## 5. Data Collection

The dataset contains daily observations of computer usage.

The collected variables include:

- Date
- Device
- Screen time
- Active time
- Deep work
- App switches
- Breaks
- Longest session
- Health score
- Late-night usage
- Day type
- Focus rating

The data collection method and supporting evidence are documented in the project.

## 6. Data Dictionary

| Column | Description |
|---|---|
| date | Date of observation |
| device | Device being tracked |
| screen_time_min | Total screen time in minutes |
| active_time_min | Active usage in minutes |
| deep_work_min | Deep work duration in minutes |
| app_switches | Number of app switches |
| breaks | Number of breaks |
| longest_session_min | Longest continuous session in minutes |
| health_score | Recorded health score |
| late_night_usage | Whether late-night usage occurred |
| day_type | Weekday or weekend |
| focus_rating | Personal focus rating, if recorded |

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

### Weekday vs Weekend

[Write your findings after analysing the results.]

### App Switches

[Write your findings after analysing the correlation.]

### Health Score

[Write your findings based on the chart and analysis.]

### Late-Night Usage

[Write your findings based on the comparison.]

## 11. Interactive Application

The project includes a command-line application that allows users to:

- View all records
- View average screen time
- Compare weekdays and weekends
- Find the highest screen-time day
- Open visualisations
- Search records by date
- Add new records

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

[Write about what you learned during the project, challenges you encountered and what you would improve in the future.]

## 15. Installation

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
python src/visualisation.py
```

Run the interactive application:

```bash
python src/app.py
```
