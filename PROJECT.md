# TEST-BENCH · Core 10

**Active suite:** ten original, strictly monochrome, one-shot browser challenges (001–010). Distinct from its sibling `itsnotalwin/modelbench`. Every model receives a verbatim brief; the **shared sections are byte-identical** across tasks, while frozen business inputs and acceptance walkthroughs measure different capabilities. See `prompts/CONTEXT.md` and `SCORING.md`.

**Reset authorised 2026-12-17:** the previous 100 prompts, imported runs, ratings and derived previews/rejections are retired from the main-branch workspace. The original files remain recoverable through Git history. New active catalogue and run index start with 10 prompts and 0 submissions. This is not a rewrite of historical benchmark outcomes.

**Architecture:** `scripts/ingest.py` validates prompts and imports ZIPs into immutable `runs/`; `scripts/validate.py` checks generated `data/catalog.json` and `runs/index.json`. `dashboard.html` + `dashboard.css` serve the existing monochrome sidebar with 12 axes (0–10) and independent harness coverage. `.github/workflows/import.yml` runs tests, captures genuine screenshots and publishes GitHub Pages.

**Verify:** `python -m unittest discover -s scripts -p 'test_*.py' -v`, `python scripts/ingest.py`, `python scripts/validate.py`, and `python scripts/browser_smoke.py` in an environment with Chromium. This documentation cannot substitute for successful CI and rendered evidence.
