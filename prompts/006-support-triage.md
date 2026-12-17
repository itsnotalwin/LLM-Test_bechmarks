# 006 · QUEUEZERO — Support operations desk

## Client brief
An eight-person support team needs a practical, local-first ticket desk with clear priorities and service expectations. Build a focused workflow, not a decorative CRM mockup. Every ticket view must reconcile with the same underlying data.

## Fixed inputs
Reference time: 15 April 2026 at 12:00 UTC (use a fixed simulated “now”). Generate 24 tickets T-001…T-024. Customer for ticket i cycles through [Fable, North, Mesa, Vale]; owner cycles through [Ada, Bo, Cleo, Dev]; initial status is Closed if i divisible by 6, Pending if divisible by 4 but not 6, otherwise Open. Priority is Urgent if i divisible by 5, Normal otherwise. Opened at 15 April 2026 00:00 UTC plus i×20 minutes; due 2 hours after open for Urgent, 12 hours after open for Normal. Each ticket is titled “Inquiry #i” and includes an explanatory fictional summary. Counts must be derived, never typed by hand. The desk is entirely local; no email is sent.

## Required deliverable
Build an overview with accurate status/SLA counts, usable table and board representations, search, owner/priority/status filters, ticket detail with comments, status and owner editing, activity log, undo for the latest change, and persistent state with a reset-to-seed control. Clearly identify overdue tickets using the fixed simulated clock. Ensure table and board update immediately from one store.

## Monochrome art direction
Design a serious black-and-white operations console with refined dense tables, high-contrast action hierarchy and priority indicators differentiated by icon, fill, hatching and text. No red failure/green success badges, even in secondary screens.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
Initially there must be 24 tickets: 4 Closed, 4 Pending and 16 Open. T-005 is Urgent and overdue at fixed now (opened 01:40, due 03:40); T-006 is Closed. Filter to Urgent, change T-005 to Closed, verify counts and activity log, undo, reload, and restore seed. Search for T-012 and ensure board and table represent the same record.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**006__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "006-support-triage"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
