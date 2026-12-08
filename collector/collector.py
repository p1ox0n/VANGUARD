"""Runs osquery queries on a timer and saves results to the database.

Usage:
    python -m collector.collector --once   # one cycle, then exit
    python -m collector.collector          # run until Ctrl+C
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time

import yaml

from database import db


def load_config(path="config/settings.yaml"):
    with open(path) as f:
        return yaml.safe_load(f)


def run_query(sql):
    """Run one SQL query through osqueryi and return a list of row dicts."""
    result = subprocess.run(
        ["osqueryi", "--json", sql],
        capture_output=True, text=True, timeout=30,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "osquery failed")
    return json.loads(result.stdout or "[]")


def collect_once(conn, queries):
    for name, sql in queries.items():
        try:
            rows = run_query(sql)
            db.save_snapshot(conn, name, rows)
            print(f"[ok]   {name}: {len(rows)} rows")
        except Exception as e:  # keep going if one query fails
            print(f"[fail] {name}: {e}")


def main():
    parser = argparse.ArgumentParser(description="VANGUARD collector")
    parser.add_argument("--once", action="store_true", help="run one cycle and exit")
    parser.add_argument("--config", default="config/settings.yaml")
    args = parser.parse_args()

    if shutil.which("osqueryi") is None:
        sys.exit("osqueryi not found. Install osquery first: https://osquery.io/downloads")

    cfg = load_config(args.config)["collector"]
    conn = db.connect(cfg["database_path"])

    print("VANGUARD collector started. Press Ctrl+C to stop.")
    try:
        while True:
            collect_once(conn, cfg["queries"])
            if args.once:
                break
            time.sleep(cfg["interval_seconds"])
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
