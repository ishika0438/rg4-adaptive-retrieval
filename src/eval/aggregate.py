"""Mean ± std over seeds for one config.  python -m src.eval.aggregate --config X.yaml"""
import argparse
import glob
import json
from pathlib import Path

import numpy as np
import yaml


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    args = ap.parse_args()
    cfg = yaml.safe_load(open(args.config, encoding="utf-8"))
    runs = [json.load(open(p)) for p in sorted(glob.glob(
        str(Path(cfg["output_root"]) / f"{cfg['name']}_seed*" / "summary.json")))]
    if not runs:
        raise SystemExit("no runs found")
    agg = {"name": cfg["name"], "n_seeds": len(runs), "seeds": [r["seed"] for r in runs]}
    for k in ["EM", "F1", "retrieval_calls_per_q", "latency_s_mean"]:
        v = np.array([r[k] for r in runs])
        agg[k] = {"mean": float(v.mean()), "std": float(v.std(ddof=0))}
    out = Path(cfg["output_root"]) / f"{cfg['name']}_aggregate.json"
    json.dump(agg, open(out, "w"), indent=2)
    print(json.dumps(agg, indent=2))


if __name__ == "__main__":
    main()
