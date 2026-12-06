"""Replay a deterministic outage and verify the persisted timeline."""
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from watch import record

SAMPLES = [(0, True), (5, False), (10, True), (15, False), (20, False), (25, False), (30, True)]


def replay(db):
    for ts, ok in SAMPLES:
        record(db, "checkout", ok, "HTTP 200" if ok else "HTTP 503", ts)
    with closing(sqlite3.connect(db)) as con:
        return con.execute("SELECT opened,closed FROM incidents").fetchall()


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        print(replay(Path(directory) / "demo.db"))
