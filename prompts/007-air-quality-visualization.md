# 007 · PARTICULATE — Urban air lab

## Client brief
Build an analytical public exhibit explaining air-quality trends in a fictional city. The goal is interpretability, accurate filtering and meaningful visualization—not stock dashboard widgets. Label all measurements simulated and do not present them as real health or safety advice.

## Fixed inputs
Generate exactly 240 data points: 60 days numbered d=1…60, four districts North, South, East and West indexed k=0…3. Date for day 1 is 1 June 2026; each subsequent day increments by one calendar day. Simulated PM2.5 concentration in µg/m³: value(d,k)=8+3k+2(d mod 7)+(d mod 13==0 ? 15 : 0). Mark value strictly >25 as Elevated, otherwise Typical. Use inclusive date filters and arithmetic mean of visible rows, not averages of already rounded values. Never call a network API. Selected series and export must derive from the exact same filtered data.

## Required deliverable
Create a responsive visual narrative, district toggles, inclusive date range, interactive time-series chart, distribution or calendar view, accessible table, calculated minimum/maximum/mean, explainable Elevated classification and CSV download containing precisely the visible rows. Tooltips and keyboard access must reveal values without relying on visual hue. Keep the exhibit monochrome, using line patterns and contrast for districts.

## Monochrome art direction
Treat the data as a grayscale editorial exhibit with unique line styles, hatching, direct labels and meaningful visual rhythm. Maps, tooltips, high-value markers and chart selections must be comprehensible in pure black, white and neutral gray.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
Unfiltered data must have 240 records and 4 districts. North day 1 equals 10; West day 13 equals 8+9+12+15=44. Filter to North and 1–7 June: exactly 7 records; export seven rows plus header. Confirm table, line chart, summary and CSV agree, with no missing days at mobile width.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**007__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "007-air-quality-visualization"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
