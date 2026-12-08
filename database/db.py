"""Creates the SQLite database and saves/reads collected snapshots."""
import json
import sqlite3
import time


def connect(path):
    conn = sqlite3.connect(path)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS snapshots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ts REAL NOT NULL,
            query_name TEXT NOT NULL,
            row_count INTEGER NOT NULL,
            data TEXT NOT NULL
        )"""
    )
    conn.execute("CREATE INDEX IF NOT EXISTS idx_name_ts ON snapshots(query_name, ts)")
    conn.commit()
    return conn


def save_snapshot(conn, query_name, rows):
    conn.execute(
        "INSERT INTO snapshots (ts, query_name, row_count, data) VALUES (?, ?, ?, ?)",
        (time.time(), query_name, len(rows), json.dumps(rows)),
    )
    conn.commit()


def latest_snapshot(conn, query_name):
    row = conn.execute(
        "SELECT ts, data FROM snapshots WHERE query_name = ? ORDER BY ts DESC LIMIT 1",
        (query_name,),
    ).fetchone()
    if row is None:
        return None
    return row[0], json.loads(row[1])
