import csv
import subprocess
import sys

from src.eval.metrics import exact_match, f1_score, normalize
from src.eval.routing_log import COLUMNS


def test_normalize_keeps_indic_text():
    assert normalize("नई दिल्ली!") == "नई दिल्ली"
    assert normalize("The  Eiffel Tower.") == "eiffel tower"


def test_em_f1():
    assert exact_match("New Delhi", ["new delhi"]) == 1.0
    assert exact_match("Mumbai", ["new delhi"]) == 0.0
    assert 0 < f1_score("new delhi india", ["new delhi"]) < 1


def test_smoke_run_writes_required_schema(tmp_path):
    cfg = tmp_path / "c.yaml"
    cfg.write_text(f"name: t\nstrategy: dummy\ndataset_path: data/sample/sample.jsonl\n"
                   f"dataset_name: sample\noutput_root: {tmp_path}/out\n")
    subprocess.run([sys.executable, "-m", "src.run", "--config", str(cfg), "--seed", "1"],
                   check=True, capture_output=True)
    rows = list(csv.reader(open(tmp_path / "out" / "t_seed1" / "routing.csv", encoding="utf-8")))
    assert rows[0] == COLUMNS
    assert len(rows) == 5  # header + 4 sample questions
