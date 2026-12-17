# 009 · FLUXBORN — Magnetic swarm arcade

## Client brief
Create an original top-down arena survival game driven by magnetism and ricochets. It should be immediately fun, readable and strategic rather than a superficial copy of another game. Player movement matters, but attacks happen automatically, leaving attention for dodging, collecting energy and shaping the build.

## Fixed inputs
The player controls a moving magnetic core with WASD/arrows or a touch joystick. One active run lasts 6:00 game-time; pause and level-up selection must STOP the game clock. Start with 100 HP and one orbiting spark. Enemies spawn in waves every 30 seconds. Four distinguishable types: Drift pursues, Split divides into two weaker units, Anchor moves slowly but resists knockback, Blink periodically teleports. Bosses arrive at 3:00 and 5:00. Defeated enemies drop charge; every 10 charge triggers a choice of exactly three upgrades. Upgrade families: Orbit (add one spark, max 4), Reach (+20% radius, max 3 upgrades), Rebound (+1 ricochet, max 3 upgrades). A new run resets temporary upgrades. Track personal best survival time locally. Do not fabricate progress or victory states.

## Required deliverable
Ship a finished real-time 2D playable game with title/onboarding, pause/resume, balanced autoattacks and collisions, readable enemy tells, hit feedback, XP/charge pickups, three-choice upgrades, distinct bosses, defeat/victory/results screens, persistent best time, restart, sound toggle and responsive touch controls. Design original generated art and synthesized sounds. A URL `?seed=42` must produce a repeatable initial spawn sequence.

## Monochrome art direction
Invent striking monochrome arcade art with distinct enemy silhouettes, grayscale ink-like combat effects, transparent hazards and clear player priority. Health, charge, hit flashes and boss warnings must never introduce hue.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
Start a run, move diagonally, collect 10 charge and select an upgrade while enemies/game time freeze. Verify Orbit/Reach/Rebound affect actual combat behavior. Pause and resume without clock jump. Lose and restart; temporary upgrades reset but best time persists. Test both bosses and six-minute win, keyboard plus touch, and repeatability with `?seed=42`.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**009__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "009-magnetic-arena"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
