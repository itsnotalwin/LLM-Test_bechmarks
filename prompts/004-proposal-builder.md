# 004 · PROPOSE — Freelance estimate composer

## Client brief
Build a local-first proposal and estimate tool for an independent creative contractor. The goal is to produce a clear, defensible proposal without a backend or an external invoice service. Art direction may feel like a typeset document or a premium desktop tool, but the pricing logic must be correct and inspectable.

## Fixed inputs
Currency ZAR. Service catalogue: Discovery workshop R850 per unit; Brand concept R1,600 per unit; Product photo day R2,200 per unit; Copy-edit pass R450 per unit; Monthly support R1,200 per month. Each selected line has quantity 1–5. Monthly support is recurring and must not be included in the one-time subtotal.
Apply a 10% discount on ONE-TIME subtotal only when three or more DISTINCT one-time service types are selected. VAT is 15% after discount. Upfront deposit is 30% of the ONE-TIME total including VAT, rounded to cents. Monthly total includes VAT but no deposit. Reference client: fictional Moss Works; initial proposal has Discovery ×1, Brand concept ×1, Copy-edit ×1, no support. Proposal statuses are Draft, Sent, Accepted. All dates and totals are local simulations.

## Required deliverable
Provide editable proposal details, selectable line items with quantity controls, accurate itemized totals and tax, discount explanation, deposit and recurring amounts, saved proposals, status progression and a printable client-facing summary using print CSS. Include local persistence, validation, import/export as JSON and clear confirmation on destructive edits.

## Monochrome art direction
Use a beautifully typeset monochrome financial-document language: black rules, aligned figures, shades of gray for hierarchy, concise explanatory typography and exceptional print design. Warnings, totals and status must not rely on colored labels.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
The initial three distinct lines total R2,900 before discount; discount R290; after discount R2,610; VAT R391.50; once-off total R3,001.50; deposit R900.45. Add monthly support ×2: recurring total R2,760 with VAT. Reload and check saved state; export then reimport, and print without application controls.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**004__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "004-proposal-builder"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
