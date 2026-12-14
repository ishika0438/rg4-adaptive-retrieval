# Hindi / Tamil questions

Target: 500 translated + 200 native-written questions.

Files to create (small enough to commit):
- `translated_hi.jsonl`, `translated_ta.jsonl`  (translated from English benchmark questions)
- `native_hi.jsonl`, `native_ta.jsonl`          (written natively)

Extra field for every record: `"origin": "translated" | "native"`, and for translated
ones `"source_id"` (the English question it came from). Keeping native and translated
separate is required for the analysis promised in the report.

Record in DATA_CARD.md: who translated, who reviewed, the guidelines used, and the
licence of the source questions.
