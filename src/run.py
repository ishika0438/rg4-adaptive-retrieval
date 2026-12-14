"""Run one (config, seed) experiment.

    python -m src.run --config configs/dummy_smoke.yaml --seed 42

Outputs in <output_root>/<name>_seed<seed>/ :
    routing.csv        q_id, lang, strategy, correct, latency_s   (required schema)
    per_question.jsonl prediction, EM, F1, retrieval_calls
    summary.json       mean EM/F1, calls/question, latency, plus the exact command
"""
import argparse
import json
import shlex
import sys
from pathlib import Path

import yaml
from tqdm import tqdm

from src.baselines import REGISTRY
from src.eval.metrics import exact_match, f1_score
from src.eval.routing_log import RoutingLogger, timer
from src.utils.seed import set_seed


def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    cfg = yaml.safe_load(open(args.config, encoding="utf-8"))
    set_seed(args.seed)
    data = load_jsonl(cfg["dataset_path"])
    strategy = REGISTRY[cfg["strategy"]](cfg, args.seed)

    out = Path(cfg["output_root"]) / f"{cfg['name']}_seed{args.seed}"
    out.mkdir(parents=True, exist_ok=True)

    ems, f1s, calls, lats = [], [], [], []
    with RoutingLogger(out / "routing.csv") as log, open(
        out / "per_question.jsonl", "w", encoding="utf-8"
    ) as pq:
        for ex in tqdm(data, desc=cfg["name"]):
            lang = ex.get("lang", "en")
            with timer() as t:  # end-to-end: features + router + retrieval + generation
                res = strategy.answer(ex["question"], lang)
            em = exact_match(res.prediction, ex["answers"])
            f1 = f1_score(res.prediction, ex["answers"])
            log.log(ex["id"], lang, res.strategy, em, t["s"])
            pq.write(json.dumps({"q_id": ex["id"], "pred": res.prediction, "em": em,
                                 "f1": f1, "retrieval_calls": res.retrieval_calls},
                                ensure_ascii=False) + "\n")
            ems.append(em); f1s.append(f1); calls.append(res.retrieval_calls); lats.append(t["s"])

    n = max(len(ems), 1)
    summary = {
        "name": cfg["name"], "strategy": cfg["strategy"], "dataset": cfg.get("dataset_name"),
        "seed": args.seed, "n": len(ems),
        "EM": sum(ems) / n, "F1": sum(f1s) / n,
        "retrieval_calls_per_q": sum(calls) / n, "latency_s_mean": sum(lats) / n,
        "command": "python " + " ".join(shlex.quote(a) for a in ["-m", "src.run"] + sys.argv[1:]),
    }
    json.dump(summary, open(out / "summary.json", "w"), indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
