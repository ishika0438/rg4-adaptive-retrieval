# RG4: Retrieve Only When Needed (Adaptive Retrieval from Cheap Signals)

22AIE213 ML Capstone, Team 15. Author: Ishika Rana (CH.SC.U4AIE25021).

A lightweight router that picks **no / single-step / multi-step retrieval** per question
using cheap pre-generation signals (entity popularity, question type, language, ...),
evaluated on English, Hindi and Tamil QA with a latency-aware objective
`U = Accuracy - λ × latency` (latency includes feature extraction and router time).

> Status: **Phase 2: data and baselines** (see the checklist below).

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q                                   # should pass
python -m src.run --config configs/dummy_smoke.yaml --seed 42   # pipeline smoke test
```

## Reproducing results

Every reported number has a row in `results/REPRODUCTION.md` with the exact command.
Pattern (3 seeds + aggregate):

```bash
scripts/run_baseline.sh configs/<config>.yaml
```

Each run writes `results/.../<name>_seed<S>/routing.csv`
(`q_id, lang, strategy, correct, latency_s`), `per_question.jsonl` and `summary.json`
(which stores the command that produced it).

`correct` in routing.csv = exact match (0/1). F1 is in `per_question.jsonl`.

## Fixed protocol

Same generator, retriever, hardware and decoding settings for every method.
Adaptive-RAG's released splits are used unchanged. Test set is used once for final numbers;
λ is tuned on validation data only.

## Baseline checklist (Weeks 3-5)

- [ ] Data downloaded, `DATA_CARD.md` complete
- [ ] No-retrieval / single-step / multi-step reference runs
- [ ] Adaptive-RAG reproduced within ±2% (3 seeds)
- [ ] Second published baseline reproduced within ±2% (3 seeds)
- [ ] `results/REPRODUCTION.md` filled, tag `v0.1-baselines`

## Layout

See `configs/`, `src/baselines/`, `src/eval/`, `data/README.md`, `results/REPRODUCTION.md`.
`src/features/` and `src/router/` are empty until Phase 3.

## Licences

Code: MIT. Datasets keep their original licences, listed in `DATA_CARD.md`.
