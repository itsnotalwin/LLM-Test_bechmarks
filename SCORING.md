# Detailed scoring rubric (v2)

Every axis is scored from **0 to 10** in 0.5 increments. Overall score is the arithmetic mean of all 12 axes (equal weight), rounded to two decimals. Complete all axes to rank; partial scores are not published as completed. Legacy five-by-two scorecards remain readable and exportable but are excluded from v2 leaderboard averages. Retest to replace them deliberately.

| Criterion | Evidence |
|---|---|
| Brief adherence | Every explicit constraint and deliverable is met. |
| Feature completeness | Required interactions and features are implemented end-to-end. |
| Correctness & reliability | Results are correct; edge cases and errors are handled; no crashes. |
| Visual craft | Typography, layout, hierarchy, contrast and composition feel intentional. |
| Originality & concept | Distinctive, coherent creative direction; not a generic template. |
| UX & interaction | Clear navigation, controls, feedback and understandable workflows. |
| Responsive behavior | Works at narrow and wide viewports without clipping or overflow. |
| Accessibility | Keyboard, focus, semantics, labels, contrast and reduced motion. |
| Performance | Loading speed, frame pacing, latency and resource usage under testing. |
| Motion & feedback | Animation, transitions, game feel and feedback enhance the experience; restraint when appropriate. |
| Depth & refinement | Content, mechanics, edge cases and finishing details show sustained attention. |
| Engineering & portability | Readable maintainable code, relative assets, no broken dependencies or build requirements. |

Anchors: 0 = absent or fundamentally broken; 5 = adequate with meaningful shortcomings; 10 = exceptional and demonstrably meets the criterion. Evaluate each run against its own brief with the same browser, viewport and test conditions. For minimalist/static tasks, score appropriate restraint rather than rewarding unnecessary motion. Record observed failures, device, and measurements in notes. Do not reward invented performance metrics.

The shared machine-readable contract is `data/rubric.json`. Exported scores have `rubric_version: 2`, `axes` keyed by the 12 IDs, and `notes`. Legacy `subs` arrays remain accepted.

## Core 10 fair-comparison protocol (2026-12-17 reset)

There are exactly ten **distinct** tasks, not duplicates of ModelBench's camera/architecture/freight/store/finance/taskboard/graphics/watch/lantern/ocean challenges. Each task has fixed data, one reproducible acceptance walkthrough, and the same verbatim creative/runtime/submission clauses. Every model gets that task's *entire exact prompt* with no per-model editing. All challenge outputs are monochrome; dashboard remains monochrome.

**Test setup:** use one fresh context per model/challenge, one shot, fixed version 1. Match available model settings, tools, time and token budget as closely as possible and record any unavoidable differences. Test actual shipped code at 390×844, 768×1024 and 1440×900, including keyboard, touch, refresh, invalid input, and the task's acceptance walkthrough. Record pass/fail/not-tested for each acceptance step with evidence; do not treat untested behavior as a pass.

**Consistent grading:** retain the existing twelve axes, 0–10 at 0.5 increments, with unweighted means. Suggested calibration on each axis: 0 broken/absent; 2 mostly missing; 5 usable but clearly limited; 8 strong and evidenced; 10 exceptional, fully evidenced. Grade working behavior before polish, avoid unmeasured FPS claims and do not punish appropriate restraint in minimalist tasks.

**Valid leaderboards:** compare the same challenge across models first. For aggregate rankings compare only models that have fully scored the **same ten prompts**; otherwise report a shared-challenge subset and coverage, not a misleading universal winner. Harness remains a separate dimension. Previous runs/ratings are recoverable in Git history, but are not present in active Core 10 and must not leak into new rankings.
