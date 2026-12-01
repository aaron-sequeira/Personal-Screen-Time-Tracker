"""Screen Time Tracker app (Tkinter GUI): browse, filter, chart, add and delete records."""

import sqlite3
import tempfile
import tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import messagebox, ttk

import pandas as pd

import visualization
from database import DB_FILE, validate_record

# Filtered charts from the GUI go to a temp folder, so they never overwrite
# the full-data charts in charts/ that the README shows.
visualization.CHARTS_DIR = Path(tempfile.gettempdir())

COLUMNS = [
    "date", "device", "screen_time_min", "active_time_min", "deep_work_min",
    "app_switches", "breaks", "longest_session_min", "health_score",
    "late_night_usage", "day_type", "focus_rating",
]


def load_df() -> pd.DataFrame:
    """Load every record from SQLite into a DataFrame."""
    with sqlite3.connect(DB_FILE) as conn:
        return pd.read_sql_query("SELECT * FROM screen_time ORDER BY date", conn)


class App(tk.Tk):
    """Main window: filters on top, a table of records, then a summary and buttons."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Screen Time Tracker")
        self.geometry("1150x550")

        # Filter bar
        bar = ttk.Frame(self, padding=8)
        bar.pack(fill="x")
        self.day_type = tk.StringVar(value="All")
        self.late_night = tk.StringVar(value="All")
        ttk.Label(bar, text="Day type:").pack(side="left")
        ttk.Combobox(bar, textvariable=self.day_type, values=["All", "Weekday", "Weekend"],
                     state="readonly", width=10).pack(side="left", padx=4)
        ttk.Label(bar, text="Late night:").pack(side="left", padx=(12, 0))
        ttk.Combobox(bar, textvariable=self.late_night, values=["All", "Yes", "No"],
                     state="readonly", width=6).pack(side="left", padx=4)
        ttk.Button(bar, text="Apply filter", command=self.refresh).pack(side="left", padx=8)

        # Records table
        self.tree = ttk.Treeview(self, columns=COLUMNS, show="headings")
        for col in COLUMNS:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=90, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=8)

        # Summary of whatever is currently filtered
        self.summary = ttk.Label(self, padding=8, font=("Segoe UI", 10, "bold"))
        self.summary.pack(fill="x")

        # Action buttons
        buttons = ttk.Frame(self, padding=8)
        buttons.pack(fill="x")
        for text, cmd in [
            ("Add today's row", self.add_row),
            ("Delete selected", self.delete_row),
            ("Chart: daily screen time", lambda: self.chart(visualization.daily_screen_time)),
            ("Chart: weekday vs weekend", lambda: self.chart(visualization.weekday_weekend)),
            ("Chart: app switches", lambda: self.chart(visualization.app_switches_chart)),
            ("Chart: health score", lambda: self.chart(visualization.health_score_chart)),
        ]:
            ttk.Button(buttons, text=text, command=cmd).pack(side="left", padx=4)

        self.refresh()

    def filtered(self) -> pd.DataFrame:
        """Return the records matching the current filter choices."""
        df = load_df()
        if self.day_type.get() != "All":
            df = df[df["day_type"] == self.day_type.get()]
        if self.late_night.get() != "All":
            df = df[df["late_night_usage"] == self.late_night.get()]
        return df

    def refresh(self) -> None:
        """Reload the table and summary from the database."""
        df = self.filtered()
        self.tree.delete(*self.tree.get_children())
        for row in df.itertuples(index=False):
            self.tree.insert("", "end", values=["" if pd.isna(v) else v for v in row])

        if df.empty:
            self.summary.config(text="No records match this filter.")
            return
        top = df.loc[df["screen_time_min"].idxmax()]
        self.summary.config(text=(
            f"{len(df)} days  |  avg screen time {df['screen_time_min'].mean():.0f} min  |  "
            f"avg health score {df['health_score'].mean():.1f}  |  "
            f"highest: {top['date']} ({top['screen_time_min']} min)"
        ))

    def chart(self, chart_func) -> None:
        """Draw one chart from visualization.py using the filtered data."""
        df = self.filtered()
        if df.empty:
            messagebox.showinfo("No data", "No records match this filter.")
            return
        chart_func(df.assign(date=pd.to_datetime(df["date"])))

    def delete_row(self) -> None:
        """Delete the selected record after asking for confirmation."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Delete", "Select a row first.")
            return
        date = self.tree.item(selected[0])["values"][0]
        if messagebox.askyesno("Delete", f"Delete the record for {date}?"):
            with sqlite3.connect(DB_FILE) as conn:
                conn.execute("DELETE FROM screen_time WHERE date = ?", (date,))
            self.refresh()

    def add_row(self) -> None:
        """Open a form to add a new record, validated with database.validate_record."""
        form = tk.Toplevel(self)
        form.title("Add record")
        entries: dict[str, tk.Entry] = {}
        # day_type is worked out from the date, so it is not asked for
        for i, col in enumerate(c for c in COLUMNS if c != "day_type"):
            ttk.Label(form, text=col).grid(row=i, column=0, sticky="w", padx=8, pady=2)
            entry = ttk.Entry(form)
            entry.grid(row=i, column=1, padx=8, pady=2)
            entries[col] = entry
        entries["date"].insert(0, datetime.now().strftime("%Y-%m-%d"))
        entries["device"].insert(0, "Computer")

        def save() -> None:
            row = {col: e.get().strip() for col, e in entries.items()}
            row["late_night_usage"] = row["late_night_usage"].capitalize()
            try:
                weekend = datetime.strptime(row["date"], "%Y-%m-%d").weekday() >= 5
            except ValueError:
                messagebox.showerror("Invalid", "Date must be YYYY-MM-DD.", parent=form)
                return
            row["day_type"] = "Weekend" if weekend else "Weekday"

            if not row["device"] or not validate_record(row):
                messagebox.showerror("Invalid", (
                    "Check your values:\n- numbers must be whole and not negative\n"
                    "- health score 0-100\n- late night Yes/No\n- focus rating 1-10 or blank"
                ), parent=form)
                return

            values = [row[c] if row[c] != "" else None for c in COLUMNS]
            try:
                with sqlite3.connect(DB_FILE) as conn:
                    conn.execute(f"INSERT INTO screen_time VALUES ({','.join('?' * len(COLUMNS))})", values)
            except sqlite3.IntegrityError:
                messagebox.showerror("Duplicate", f"A record for {row['date']} already exists.", parent=form)
                return
            form.destroy()
            self.refresh()

        ttk.Button(form, text="Save", command=save).grid(row=len(entries), column=0, columnspan=2, pady=8)


if __name__ == "__main__":
    App().mainloop()
