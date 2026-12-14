# Baseline reproduction (target: within ±2% of published numbers)

| Method | Dataset | Metric | Paper | Mine (mean ± std, 3 seeds) | Diff | Within ±2%? | Command | Commit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Adaptive-RAG | HotpotQA | EM/F1 | TODO | TODO | TODO | TODO | `scripts/run_baseline.sh configs/...` | TODO |

## If a number is off by more than 2%

Record the suspected cause (retriever, generator version, prompt, subset size,
decoding) and what you changed or asked your guide.
