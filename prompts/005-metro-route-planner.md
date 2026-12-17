# 005 · LINEWORK — Transit route planner

## Client brief
A fictional city needs an elegant offline transit map that calculates routes instead of drawing arbitrary lines. Show routes clearly with station labels and different DASH OR LINE patterns, never color alone. Give riders both a map and an understandable textual itinerary.

## Fixed inputs
The transit network is undirected. Each segment lists traversal time in minutes:
A: Foundry–Canal 4, Canal–Museum 3, Museum–Union 5, Union–Grove 4.
B: Terminal–Museum 6, Museum–Market 4, Market–Civic 3, Civic–Harbor 4.
C: Foundry–Market 7, Market–Depot 3, Depot–Grove 6, Grove–Harbor 5.
Switching from one line to another at a shared station adds exactly 3 minutes. Starting a line carries no transfer penalty. The timetable is an educational model, not a real service. Default origin Foundry, destination Harbor. A network segment can be marked closed by the user; routing must recalculate around closures when a path exists.

## Required deliverable
Create zoomable/pannable diagram or accessible route map, start/destination controls with searchable stations, shortest-time routing accounting for line-specific transfer state, segment closure toggles, clear fastest itinerary with platform changes and total minutes, empty/no-route states, plus reset. Use real path computation rather than predefined special-case answers.

## Monochrome art direction
Make a clear monochrome transit map where each line has a distinct dash, double-stroke, pattern and label system instead of color. Strive for accurate route geometry and elegant contrast; arrows and interchange markings remain legible in grayscale.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
Foundry to Harbor must select C Foundry–Market (7) then transfer to B (3) then B Market–Civic (3) and Civic–Harbor (4): 17 minutes total. Close Market–Civic and verify the route recomputes; reopen and recover 17. Ask for a same-station trip and an impossible route after enough closures. Test keyboard selection and zoom reset.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**005__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "005-metro-route-planner"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
