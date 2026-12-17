# 001 · BLACK FRAME — Independent film festival

## Client brief
An independent three-night film festival needs a complete public site that helps visitors understand its identity, discover screenings and reserve a seat. Invent a confident editorial identity and write compelling, specific programme copy. The organiser is a fictional community cinema; there are no provided stills or photographs.

## Fixed inputs
Venue: North Quay Cinema. Programme dates: 17–19 April 2027. Screens are Vault (24 seats) and Roof (18 seats). The six screenings below are immutable; the final number is CURRENTLY AVAILABLE seats, not capacity.
• 17 Apr, 18:00 — Afterimage — Vault — 92 min — 10 available.
• 17 Apr, 20:30 — Outer Hours — Roof — 81 min — 0 available.
• 18 Apr, 18:30 — Third Shift — Vault — 104 min — 7 available.
• 18 Apr, 21:00 — Cut to Static — Roof — 72 min — 4 available.
• 19 Apr, 17:00 — Blue Notation — Roof — 95 min — 5 available.
• 19 Apr, 20:00 — Late Index — Vault — 88 min — 2 available.
Tickets cost £12 standard or £8 student. An order carries one £1.50 booking fee; four seats maximum per order. All booking is a clearly marked browser-only simulation. These data are frozen and must not be replaced with invented dates, titles or prices.

## Required deliverable
Design programme browsing by date, accessible screening detail, rich original poster or title artwork made in code, an honest sold-out state and a working seat/ticket selector with calculated total. Include a validated name/email checkout simulation and a confirmation reference; prevent booking beyond availability and retain the last simulated confirmation after reload. Every screen must be directly reachable without dead controls.

## Monochrome art direction
Create a distinctive monochrome film festival identity through large typographic film titles, deep-black poster compositions, gray halftones and cinematic negative space. Screenings, availability and sold-out states must read immediately through labels and contrast, never green/red badges.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
Filter to 17 April and confirm Outer Hours cannot be booked. Choose two standard and one student ticket for Third Shift: subtotal £32, plus £1.50 fee, total £33.50. Attempt five tickets and exceed a sold-out screening: both must be prevented. Submit an invalid email and then a valid one, verify confirmation and reload.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**001__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "001-festival-screenings"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
