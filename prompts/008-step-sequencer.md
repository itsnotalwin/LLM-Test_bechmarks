# 008 · SIXTEEN — Browser drum instrument

## Client brief
Create a playable pattern-making instrument for a performer who wants to sketch beats during rehearsal. Sound must be synthesized using the Web Audio API on user interaction; no sample downloads, fake play buttons or prerecorded media. The interface should feel deliberately designed and usable with keyboard and touch.

## Fixed inputs
Four synth voices: Kick (low pitch envelope), Snare (noise plus short tone), Hat (brief filtered noise), Pulse (pitched two-oscillator tone). Pattern length 16 steps, numbered 1–16. Seed these active steps: Kick 1,5,9,13; Snare 5,13; Hat 1,3,5,7,9,11,13,15; Pulse 3,7,11,15. Default tempo 120 BPM with editable range 60–180 BPM. Swing range 0–40%, default 0%. Audio begins only after a click/key gesture. No data leaves the browser.

## Required deliverable
Build a compact pattern grid with play/stop, moving playhead, tempo, swing, per-track mute/solo and level controls, pattern editing, clear pattern, reset-to-seed, local persistence and downloadable/importable JSON pattern. Ensure accurate relative step timing, avoid audio-node leaks, show a clear state when browser audio is unavailable, and handle page visibility/pause.

## Monochrome art direction
Create a deliberate grayscale instrument design: a precise sixteen-column grid, strong type, inverted active beats, rhythmic progress motion and four clearly distinguishable voice symbols. Never use colored LEDs for playheads, tracks, mute or solo.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
At load, Kick has 4, Snare 2, Hat 8, Pulse 4 steps. At 120 BPM a 16-step loop of sixteenth notes lasts 2 seconds without swing. Mute Snare: its synth should not sound while others do. Toggle Kick step 2, pause and resume, change tempo, export JSON, reload and import; verify pattern and settings survive.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**008__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "008-step-sequencer"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
