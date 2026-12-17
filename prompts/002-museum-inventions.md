# 002 · UNBUILT — Museum of impossible objects

## Client brief
Create a digital museum for a fictional collection of ambitious inventions that never reached production. The object studies must feel like a curated exhibition rather than a generic card grid. No photography is supplied: communicate form using original diagrams, cutaways, annotations or technical illustrations drawn in the browser.

## Fixed inputs
The collection contains exactly six archive objects; preserve all names, years, inventors and materials:
1907 Tide Clock — Mira Sato — brass — a clock that predicts harbor currents.
1921 Rain Organ — Ellis Noor — wood — a keyboard translating rainfall into harmony.
1938 Kinetic Loom — Ruth Vale — steel — a loom that traces footsteps in fabric.
1956 Cloud Printer — K. Ndlovu — acetate — a device attempting to record the shape of wind.
1974 Echo Lens — S. Morel — glass — an optical instrument visualizing the last sound heard.
1989 Signal Garden — Del Arin — copper — an installation turning radio noise into growth patterns.
The six instruments are invented; do not present them as historical facts. Group them into eras 1900–1939, 1940–1979, and 1980–1999. The archive's mission statement is “A catalogue of futures that almost arrived.”

## Required deliverable
Produce an immersive exhibition introduction, searchable/filterable archive, individually inspectable object pages or panels, unique detailed schematic for every object, chronology, interpretive labels and a two-object comparison view that accurately exposes year, inventor, material and function. Make all meaningful objects discoverable by keyboard and touch; support back/forward navigation.

## Monochrome art direction
Design a museum-grade black-ink archive using six original, individually recognizable schematic drawings, gray annotation lines, elegant labels, sectional views and delicate editorial hierarchy. No cyan blueprints, colored paper effects or stock art.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
Filter the archive to 1940–1979 and obtain exactly Cloud Printer and Echo Lens. Compare Tide Clock and Signal Garden: years 1907/1989 and brass/copper must be correct. Search for “loom”, open its drawing, navigate away and back, and test narrow viewport without clipped annotations.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**002__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "002-museum-inventions"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
