# Data

Expected record format (one JSON object per line, `.jsonl`):

```json
{"id": "hotpotqa_0001", "question": "...", "answers": ["gold answer", "alias"], "lang": "en"}
```

- `id` becomes `q_id` in routing.csv.
- `lang` is one of `en`, `hi`, `ta`.
- `data/sample/` holds 4 toy questions for smoke tests only.
- `data/indic/` holds your Hindi/Tamil questions (see its README).
- `data/raw/` and `data/processed/` are git-ignored. Rebuild them with
  `scripts/download_data.sh` (fill in after reading the Adaptive-RAG repo).

Use Adaptive-RAG's released splits exactly as released. Do not re-split.
