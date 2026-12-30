import sqlite3
from pathlib import Path

DB_PATH = Path("sorts.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    algorithm TEXT NOT NULL,
    input TEXT NOT NULL,
    output TEXT NOT NULL
)
"""

def _connect(path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db(path=DB_PATH):
    conn = _connect(path)
    conn.execute(SCHEMA)
    conn.commit()
    conn.close()

def save_run(algorithm, input_numbers, output_numbers, path=DB_PATH):
    conn = _connect(path)
    conn.execute(
        "INSERT INTO runs (algorithm, input, output) VALUES (?, ?, ?)",
        (algorithm,
         " ".join(str(n) for n in input_numbers),
         " ".join(str(n) for n in output_numbers)),
    )
    conn.commit()
    conn.close()

def get_runs(limit=10, path=DB_PATH):
    conn = _connect(path)
    rows = conn.execute(
        "SELECT created_at, algorithm, input, output FROM runs ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]