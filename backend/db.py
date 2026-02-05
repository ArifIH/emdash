import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "app.db"

def get_conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()

    # tabel minimal untuk pondasi
    cur.execute("""
    CREATE TABLE IF NOT EXISTS uploads (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        division TEXT NOT NULL,
        period_type TEXT NOT NULL,       -- daily/weekly/monthly
        period_date TEXT NOT NULL,       -- YYYY-MM-DD (atau YYYY-MM untuk bulanan)
        filename TEXT NOT NULL,
        uploaded_at TEXT NOT NULL        -- ISO timestamp
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS kpis (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        division TEXT NOT NULL,          -- QC/DM/SE/ALL/...
        indicator TEXT NOT NULL,         -- nama KPI
        target REAL,
        actual REAL,
        unit TEXT,
        period_type TEXT NOT NULL,       -- daily/weekly/monthly
        period_date TEXT NOT NULL,       -- YYYY-MM-DD / YYYY-Www / YYYY-MM
        status TEXT                      -- green/yellow/red (opsional)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS milestones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        division TEXT NOT NULL,
        title TEXT NOT NULL,
        progress INTEGER NOT NULL,       -- 0-100
        due_date TEXT,                   -- YYYY-MM-DD
        note TEXT
    )
    """)

    conn.commit()
    conn.close()