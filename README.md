# TEST-BENCH — Core 11

A **separate** benchmark from [ModelBench](https://github.com/itsnotalwin/modelbench). The previous 100-prompt TEST-BENCH suite has been retired from active `main`. This clean 2026-12-17 reset uses eleven **original** challenges, with shared black/white/grey constraints and comparable prompt structure. Historical 100-prompt source, imported builds, rejected archives, screenshots and scorecards remain recoverable in repository Git history—not the active dashboard.

## Eleven canonical challenges

| ID | Title | Field |
| --- | --- | --- |
| 001 | BLACK FRAME — Independent film festival | Website / booking simulation |
| 002 | UNBUILT — Museum of impossible objects | Editorial experience |
| 003 | OFFSET — Experimental type foundry | Typography / creative web |
| 004 | PROPOSE — Freelance estimate composer | Productivity / business logic |
| 005 | LINEWORK — Transit route planner | Graph algorithms / UX |
| 006 | QUEUEZERO — Support operations desk | SaaS / state management |
| 007 | PARTICULATE — Urban air lab | Data visualization / correctness |
| 008 | SIXTEEN — Browser drum instrument | Web Audio / timing |
| 009 | FLUXBORN — Magnetic swarm arcade | 2D game design / simulation |
| 010 | FOLDCITY — Procedural 3D urban model | 3D / interaction |
| 011 | OPEN PLAY — Creator's Choice iPhone 16 PWA Game | Original game / installable iOS PWA |

All prompts are independent, with immutable fixed inputs and explicit acceptance walkthroughs. Every AI model receives the **exact same complete prompt** for each challenge. Shared creative, runtime, accessibility and metadata clauses are identical across all eleven. Each challenge now has its own **monochrome art direction**, and all eleven enforce strict grayscale in every state, asset and graphic. All submitted experiences must be strictly monochrome; the existing monochrome dashboard visual system is unchanged. No challenge reuses the sibling ModelBench tasks.

## Submitting a run

1. Open the **Challenges** page, copy the complete brief and give it unchanged to a model in a fresh context. Run one attempt. Record its actual model, harness and environment.
2. Make exactly one project folder named `001__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1` (replace 001 with the correct number, all identity tokens as specified in the brief). Include `index.html` and `meta.json` with the exact new `prompt` ID. No build step or external assets; #011 additionally requires local manifest, service worker and three PNG icons.
3. ZIP that one folder. Upload it to [inbox](https://github.com/itsnotalwin/LLM-Test_bechmarks/upload/main/inbox). Files are routed by meta.json, never ZIP name. Reject old IDs and duplicate outputs. Invalid archives stay rejected with diagnostics.

Example `meta.json` (replace identity and date tokens honestly):
```json
{"schema_version":1,"model":"MODEL_SLUG","harness":"HARNESS_SLUG","date":"RUN_DATE","version":1,"entry":"index.html","prompt":"001-festival-screenings"}
```

New run data starts empty; there are no inherited or pre-scored results. The importer maintains immutable projects grouped by model + harness + UTC date + version. The independent harness filters, comparison workspaces, and original build previews remain available.

## Scoring and fairness

The existing **12-axis 0–10** evaluator remains intact, with half-point increments. Read [SCORING.md](SCORING.md) for criteria, anchors, fixed browser sizes and pass/fail walkthrough evidence. Only fully scored runs rank. Compare models within an identical challenge, and do not interpret a global leaderboard as an even playing field when different models have different prompt coverage. Organizer scores are never supplied by a model. `data/rubric.json` remains the single scoring contract.

Fresh suite local drafts and bookmarks use new browser storage keys; old suite data is not silently carried forward. No old saved rating affects these challenges.

## Runtime and validation

The user-facing site is static `dashboard.html` + `dashboard.css` deployed by GitHub Actions. Newly accepted builds are shown via isolated on-demand previews, with actual browser-generated thumbnails stored under `previews/`. The workflows use read-only, network-disabled browser capture for untrusted project code. Full-window original build links are for trusted submissions.

```sh
python -m unittest discover -s scripts -p 'test_*.py' -v
python scripts/ingest.py
python scripts/validate.py
python scripts/browser_smoke.py  # requires Playwright Chromium
```

Import automation also creates the live dashboard's authentic desktop and mobile screenshots (`SCREENSHOT.png`, `SCREENSHOT-MOBILE.png`) and the browser evidence artifact. A successful workflow is needed before claiming the published suite has been verified.

Historical materials can be recovered from the Git revision immediately before the Core 10 migration if required; they are intentionally not active now.

## 011 · Original iPhone 16 installable game

The model chooses **any** original game concept and mechanics, but the output must genuinely install from iPhone 16 Safari via Share → Add to Home Screen and work as a standalone offline game after its first successful cached load. Root files: `index.html`, `meta.json`, `manifest.webmanifest`, `sw.js`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png`. Use relative `./` paths and service-worker scope so installed apps work from repository subdirectories. Every screen, icon and browser theme color stays monochrome; target touch and iPhone safe areas.

The importer checks PWA packaging and icon PNG headers/dimensions, grayscale manifest colors, relative manifest scope and a basic service-worker structure. **Structural validation does not prove real iPhone installability, cache correctness or offline gameplay.** Those are manual acceptance tests on a physical iPhone 16; record untested checks as such. Existing 12 scoring axes (0–10) are unchanged.

GitHub now names this repository `itsnotalwin/LLM-Test_bechmarks`; the earlier `itsnotalwin/TEST-BENCH` link redirects here. This Core 11 extension is additive and does not delete accepted runs, scores, or bookmarks.
