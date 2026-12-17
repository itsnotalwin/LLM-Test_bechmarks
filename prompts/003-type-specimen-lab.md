# 003 · OFFSET — Experimental type foundry

## Client brief
A small experimental type foundry needs a striking interactive specimen website where typography is the artwork. Build a believable design narrative and a hands-on typography playground. Do not pretend to ship licensed font files: the specimen systems are conceptual and can be constructed with standard system font families and CSS/SVG.

## Fixed inputs
Foundry: OFFSET / Editions 01. Three conceptual collections:
• Axis / sans / geometric, restrained, designed for signage.
• Warden / serif / high-contrast editorial, designed for longform publishing.
• Register / mono / technical, designed for data.
Default specimen text: “The shape of a future.”
Presets: “Sphinx of black quartz, judge my vow.”; “0123456789 / @#&%”; “Quiet systems, loud ideas.”
Allowed sizes: 24–144 px, default 72. Letter spacing: –2 to +6 px, default 0. Line height: 1.0–1.8, default 1.2. All three specimen collections must be selectable. The built artifact may not require external fonts or network requests.

## Required deliverable
Build a visually sophisticated foundry home, three clearly distinct specimen treatments, live editable specimen text, working family switcher, size/tracking/leading controls, preset buttons, desktop/mobile previews, reset and downloadable vector SVG of the current specimen. Export must reflect the selected text, family, size and spacing. Demonstrate typographic hierarchy using only monochrome design.

## Monochrome art direction
Let pure black, white and neutral gray typography do all the work: dramatic type scale, weight, precise letter spacing, stark grids, oversize specimen crops and measured motion. No ornamental color, gradient tint or external font required.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
Choose Register, set text to “Sphinx of black quartz, judge my vow.”, size 96 and tracking +3; verify preview changes. Export SVG and inspect it for that text and its styling. Reset and verify Axis/72/0/1.2 defaults. Confirm all controls remain operable at phone width.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**003__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "003-type-specimen-lab"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
