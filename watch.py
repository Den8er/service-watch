"""Single-target HTTP monitor with durable incident history."""
import argparse
import sqlite3
import time
from contextlib import closing
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


def record(db, target, ok, detail, timestamp, threshold=2):
    if threshold < 1:
        raise ValueError("threshold must be positive")
    with closing(sqlite3.connect(db)) as con, con:
        con.execute("CREATE TABLE IF NOT EXISTS checks(id INTEGER PRIMARY KEY, target TEXT, ts REAL, ok INT, detail TEXT)")
        con.execute("CREATE TABLE IF NOT EXISTS incidents(id INTEGER PRIMARY KEY, target TEXT, opened REAL, closed REAL)")
        con.execute("INSERT INTO checks(target,ts,ok,detail) VALUES(?,?,?,?)", (target, timestamp, ok, detail))
        active = con.execute("SELECT id FROM incidents WHERE target=? AND closed IS NULL", (target,)).fetchone()
        if ok and active:
            con.execute("UPDATE incidents SET closed=? WHERE id=?", (timestamp, active[0]))
        elif not ok and not active:
            recent = con.execute("SELECT ok,ts FROM checks WHERE target=? ORDER BY id DESC LIMIT ?", (target, threshold)).fetchall()
            if len(recent) == threshold and not any(row[0] for row in recent):
                con.execute("INSERT INTO incidents(target,opened) VALUES(?,?)", (target, recent[-1][1]))


def probe(url):
    try:
        with urlopen(url, timeout=3) as response:
            return 200 <= response.status < 400, f"HTTP {response.status}"
    except (HTTPError, URLError, TimeoutError, OSError) as error:
        return False, str(error)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--database", default="watch.db")
    parser.add_argument("--interval", default=5, type=float)
    args = parser.parse_args()
    if args.interval <= 0 or not args.url.startswith(("http://", "https://")):
        parser.error("Expected HTTP(S) URL and positive interval")
    while True:
        ok, detail = probe(args.url)
        ts = time.time()
        record(args.database, args.url, ok, detail, ts)
        print(datetime.fromtimestamp(ts, timezone.utc).isoformat(), detail, flush=True)
        time.sleep(args.interval)
