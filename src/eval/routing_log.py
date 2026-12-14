"""Writes routing.csv in the exact schema required by the problem statement:
q_id, lang, strategy, correct, latency_s
"""
import csv
import time
from contextlib import contextmanager
from pathlib import Path

COLUMNS = ["q_id", "lang", "strategy", "correct", "latency_s"]


@contextmanager
def timer():
    """Usage:  with timer() as t: ...;  then t['s'] holds elapsed seconds.
    Wrap feature extraction + router + retrieval + generation, so router
    overhead is counted (the report promises end-to-end latency)."""
    box = {}
    start = time.perf_counter()
    try:
        yield box
    finally:
        box["s"] = time.perf_counter() - start


class RoutingLogger:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._f = open(self.path, "w", newline="", encoding="utf-8")
        self._w = csv.writer(self._f)
        self._w.writerow(COLUMNS)

    def log(self, q_id, lang, strategy, correct, latency_s):
        self._w.writerow([q_id, lang, strategy, int(correct), f"{latency_s:.6f}"])

    def close(self):
        self._f.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
