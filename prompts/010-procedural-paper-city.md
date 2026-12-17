# 010 · FOLDCITY — Procedural 3D urban model

## Client brief
Build an interactive abstract urban model for a fictional architecture education exhibit. It is a three-dimensional planning sandbox, not a static poster or a product configurator. Use native browser technology only: WebGL/WebGL2, Canvas projections or CSS 3D, with convincing depth, correct picking and orbit controls. Avoid imported 3D models.

## Fixed inputs
A city block is a 6×6 integer grid at coordinates x,y=0…5. Every cell initially has a tower with height H(x,y)=1+((3x+5y) mod 7), except (0,0) and (5,5), which are parks with H=0. Unit footprint is 1×1; unit height is visually consistent. There are exactly 34 initial buildings and 2 parks. Buildings are abstract paper-like grey masses, with visible grid and ground plane. A sun-angle control ranges 0–180 degrees, default 45; shadow orientation and length should change meaningfully. User modifications may add/remove a building or set height 1–7. Preserve seeded layout for reset. No external geometry/shader libraries or remote calls.

## Required deliverable
Implement real-time rotatable/zoomable view, touch camera, picking/highlight of individual cells, inspector of x/y/height, add/remove and height editing with immediate geometry updates, day-angle slider with changing shadows, screenshot export and reset. Show a credible, gracefully styled non-WebGL fallback if the chosen rendering path is unavailable. Honor reduced motion and keep scene controls usable on small screens.

## Monochrome art direction
Use the materials of a monochrome paper architectural model: neutral building masses, black cut edges, soft gray occlusion, layered shadows, grid texture and disciplined labels. No blue sky, warm sun lighting or rainbow height legend.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
Initial count 34 buildings and 2 parks; H(1,0)=4 and H(0,1)=6. Select (1,0), set height 7 and verify visible height/inspector. Turn (0,0) into height 3: count becomes 35 buildings/1 park; reset restores 34/2. Orbit, zoom and change sun from 45 to 150 with visible shadow change; export a nonempty image.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**010__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "010-procedural-paper-city"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
