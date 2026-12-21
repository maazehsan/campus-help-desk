# Campus Computer Lab Help Desk

CS-117 Introduction to ICT open-ended lab, Class 2K26-CS16.

## What is in this repository

| File | Purpose |
|------|---------|
| `index.html`, `style.css` | One-page help desk website |
| `devices_raw.csv` | Original messy starter data |
| `devices_clean.csv` | Cleaned data (see `report.md` for decisions) |
| `import_to_db.py`, `devices.db` | Script and SQLite database built from the clean CSV |
| `queries.sql` | Three SQL queries for lab staff |
| `backup_estimator.py` | Backup size / time estimator (with copies + low-space warning) |
| `report.md` | Lab report |

## How to run

**Website**
```
python -m http.server 8000
```
Open http://localhost:8000 in a browser.

**Database** (rebuilds `devices.db`, then open it in DB Browser for SQLite and run `queries.sql`)
```
python import_to_db.py
```

**Backup estimator**
```
python backup_estimator.py
```

## Author
Maaz Ehsan
Qalam ID: 610568