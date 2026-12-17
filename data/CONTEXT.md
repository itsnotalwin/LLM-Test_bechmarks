# Public benchmark data — Core 10

`data/catalog.json` is generated from exactly ten Markdown briefs, 001–010. It must match their full text and identifier; `scripts/ingest.py` rejects drift in the shared prompt contracts. `data/rubric.json` keeps the existing 12 organizer-scored criteria (0–10, half-point increments). Old `data/prompts.json` was historical dead data and was retired in the approved fresh reset. Active run index is `runs/index.json`, initially empty.
