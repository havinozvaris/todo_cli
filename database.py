import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "todo.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL ,
            details TEXT,
            priority TEXT,
            est_minutes INTEGER ,
            suggested_time TEXT,
            is_done INTEGER DEFAULT 0,
            created_at TEXT DEFAULT (datetime('now'))
          )
""")
        conn.commit()
        