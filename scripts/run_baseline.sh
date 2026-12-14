#!/usr/bin/env bash
# Usage: scripts/run_baseline.sh configs/<file>.yaml
# Runs the same config with 3 seeds and writes results/<output_root>/<name>_seed<S>/
set -euo pipefail
CONFIG="$1"
for SEED in 42 43 44; do
  python -m src.run --config "$CONFIG" --seed "$SEED"
done
python -m src.eval.aggregate --config "$CONFIG"
