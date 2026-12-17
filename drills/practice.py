import json
import sqlite3
from collections import Counter
from pathlib import Path


def failures(lines):
    counts = Counter()
    rejected = 0
    for line in lines:
        try:
            item = json.loads(line)
            name, status = item["service"], item["status"]
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Missing name")
            if type(status) is not int or not 100 <= status <= 599:
                raise ValueError("Bad status")
        except (TypeError, ValueError, KeyError):
            rejected += 1
            continue
        if status >= 500:
            counts[name.strip()] += 1
    return dict(counts), rejected


def latest(rows):
    query = Path(__file__).with_name("latest.sql").read_text(encoding="utf-8")
    db = sqlite3.connect(":memory:")
    try:
        db.execute(
            "CREATE TABLE runs(id INTEGER PRIMARY KEY, pipeline TEXT, started_at INT, status TEXT)"
        )
        db.executemany("INSERT INTO runs VALUES (?,?,?,?)", rows)
        return [row[0] for row in db.execute(query)]
    finally:
        db.close()


if __name__ == "__main__":
    print(
        failures(
            [
                '{"service":"api","status":502}',
                '{"service":"api","status":200}',
                '{"service":"web","status":503}',
                "bad-json",
                '{"service":"api","status":500}',
            ]
        )
    )
    print(
        latest(
            [
                (1, "load", 10, "failed"),
                (2, "load", 11, "success"),
                (3, "embed", 12, "success"),
                (4, "embed", 12, "failed"),
            ]
        )
    )
