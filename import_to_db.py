"""Import devices_clean.csv into a new SQLite database (devices.db).

Run:  python import_to_db.py
(You can also do this in DB Browser for SQLite: File > Import > Table from CSV.)
"""
import csv
import os
import sqlite3

DB_FILE = "devices.db"
CSV_FILE = "devices_clean.csv"

# Start fresh each run so the script can be repeated safely.
if os.path.exists(DB_FILE):
    os.remove(DB_FILE)

conn = sqlite3.connect(DB_FILE)
conn.execute(
    """
    CREATE TABLE devices (
        device_id   TEXT PRIMARY KEY,   -- PRIMARY KEY blocks repeated IDs
        device_type TEXT NOT NULL,
        status      TEXT NOT NULL,      -- NOT NULL blocks missing values
        assigned_to TEXT NOT NULL
    )
    """
)

with open(CSV_FILE, newline="") as f:
    rows = [(r["device_id"], r["device_type"], r["status"], r["assigned_to"])
            for r in csv.DictReader(f)]

conn.executemany("INSERT INTO devices VALUES (?, ?, ?, ?)", rows)
conn.commit()
print(f"Imported {len(rows)} rows into {DB_FILE}")
conn.close()
