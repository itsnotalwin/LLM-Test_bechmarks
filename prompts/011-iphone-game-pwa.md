# 011 · OPEN PLAY — Creator's Choice iPhone 16 PWA Game

## Client brief
Invent and build the best original game YOU want to play on an iPhone 16. You choose its distinctive name, genre, mechanics, fiction, rules, goal, scoring and game feel; do not clone existing intellectual property or rework the other ten benchmark themes. Prioritize a compelling core loop and intentional creative direction over sheer feature count. This challenge tests free invention AND genuine iOS Home Screen PWA engineering. Deliver a complete game, not a static prototype or an install-looking webpage.

## Fixed inputs
Target a standard **iPhone 16**, portrait first, with a comfortably touch-controlled experience using iOS Safari and its Add to Home Screen flow. The player must understand what to do and start playing in under thirty seconds. Implement a real skill- or decision-based loop, meaningful progression/difficulty, a reachable success or failure state, restart, a pause/resume path for real-time play, an honest score or progress measure, local persistent best score/progress, sound toggle, and responsible background/visibility handling. Avoid fake screens or unimplemented buttons. No mandatory sign-in, backend or payments.

**The installed game must be a real offline-capable PWA.** Package the following exact ROOT filenames next to index.html and meta.json: `manifest.webmanifest`, `sw.js`, `icon-192.png` (real 192×192 PNG), `icon-512.png` (real 512×512 PNG), and `apple-touch-icon.png` (real 180×180 PNG). The manifest must give the invented game's name and short_name, `start_url: "./index.html"`, `scope: "./"`, `display: "standalone"`, grayscale `theme_color` and `background_color`, and icons identifying both PNG sizes. HTML must link the manifest and apple-touch-icon, include `viewport-fit=cover`, and register the service worker under the game's current relative folder on HTTPS/localhost. Version caches by app, cache all critical code/art/icons on the first successful online visit, serve cached assets on subsequent offline use and avoid intercepting outside the game's folder. Use no absolute-root paths (`/`), remote CDNs, external fonts, package installers or external assets. The game must run when deployed in a nested GitHub Pages directory, not only at a domain root.

**iPhone experience:** Honor Dynamic Island/notch and Home indicator with `env(safe-area-inset-*)`, flexible `100dvh` with fallback and reliably usable finger-sized controls. Support a portrait-first layout without browser viewport jumps; provide landscape usability or an accessible rotation message. Audio starts only after a user gesture; touch gameplay must not require hover/keyboard. Supply concise in-game instructions: Safari Share → Add to Home Screen, then launch the icon. Do not misrepresent iOS as having a programmatic install popup. All PWA icons and browser chrome colors must be monochrome. Do not claim to have tested on a physical iPhone unless actually done.

## Required deliverable
A polished, original, fully playable game of your own choosing, with a proper title and onboarding, responsive iPhone controls, an engaging mechanic, clear play-state feedback, a completed win/lose/round loop, restart, locally saved best score and sound settings, offline play after first load, and a finished standalone PWA experience. Include the full relative-scope web app manifest, genuinely working caching service worker and three valid PNG icons with original black-and-white artwork. The same game must work as a normal webpage as well as from its installed iPhone Home Screen icon. Assets must be created by you in code or stored locally.

## Monochrome art direction
You choose the visual personality to suit YOUR game's idea: graphic silhouettes, moving ink, type, depth, patterns, contrasting shapes, unusual composition or anything convincingly original. The one non-negotiable aesthetic is strict black, white and neutral gray in every rendered frame, all menus, browser theme colors and all three icons. No colorful sprites, loot glows, damage flashes, status highlights, gradients or UI accents.

## Creative ownership
You make the creative decisions: layout, hierarchy, interaction vocabulary, typographic personality, visual metaphor, original code-drawn artwork and the supporting copy. Do not borrow an existing site's appearance. Use every supplied fixed fact exactly; invent no conflicting data, fake endorsements or nonexistent external capabilities. The task must feel like a finished product, not a wireframe or a gallery of disconnected mock screens. This is an independent benchmark: do not reference scoring criteria or evaluation in the user-facing experience.

## Runtime, design and accessibility
One self-contained, dependency-free browser project using HTML, CSS and JavaScript with a root index.html and only relative local assets if genuinely necessary. No server, signup, build step, network requests, remote fonts, CDNs, API keys, stock image downloads or external media. It must work offline from a static server and on GitHub Pages. All data/visuals/audio must be created in code or embedded locally. Interactions must be real, and any booking or transaction must be explicitly labeled a local simulation with no personal data transmitted.

Palette is STRICTLY MONOCHROME across the ENTIRE artifact: only pure black, pure white and neutral greys. No hue or tinted greys anywhere, including icons, logos, backgrounds, SVG/Canvas/WebGL, charts, game graphics, gradients, shadows, hover/focus/disabled/error/success states and browser theme color. Every RGB color must have equal channel values (R=G=B). All screens, animations, menus and exported images must stay grayscale. Treat monochrome as a creative design constraint: typography, composition, linework, texture, contrast, silhouettes, shape, motion and hierarchy must do the expressive work. Distinguish information without relying on color. Use semantic HTML and provide keyboard navigation, visible focus, screen-reader labels, touch-friendly controls, reduced-motion accommodations and helpful error/empty/loading states. Test at 390×844, 768×1024 and 1440×900, without horizontal clipping. Handle bad inputs, repeats, reset and refresh. Prefer capability over superficial effects.

## Acceptance walkthrough
On an HTTPS static host (including a nested project path) confirm that the original invented gameplay starts within 30 seconds, has responsive touch controls, a real win/lose or completion loop, restart, persistent score and sound controls. Test 393×852 as an iPhone 16-like viewport, plus 390×844, 768×1024 and 1440×900: check for safe-area clipping and scroll/resize bugs. Inspect valid real PNGs in 192×192, 512×512 and 180×180 sizes and correct relative manifest + service worker URLs, `standalone` mode and relative scope. On a physical iPhone 16 in Safari, use Share → Add to Home Screen, open its icon and confirm standalone UI rather than a browser shortcut. Load it once online, switch to Airplane Mode and fully relaunch the Home Screen app: an entire playable round must still work. Confirm persisted best score after close/reopen, handling of background/foreground, pause/resume, invalid/tap-spam inputs and audio unmute. Check every game state and all icon assets for monochrome purity. Desktop emulation verifies only some behavior; mark physical-iPhone installation NOT TESTED if no iPhone is available.
Run every step the available environment supports. Disclose what could not be tested; do not claim a screenshot, benchmark or browser test you did not perform.

## Submission contract — mandatory

Resolve the actual executing model name/version, harness and current UTC date from trustworthy environment information; do not ask the organiser and do not invent an identity. Normalize model and harness to lowercase slugs with letters, digits, dots and hyphens (replace other separators with hyphens). If the identity truly cannot be established, use "unknown". Date is YYYY-MM-DD UTC and version is always the integer 1.

Create exactly one project folder at the workspace root called:

**011__MODEL_SLUG__HARNESS_SLUG__RUN_DATE__v1**

Include root index.html and root meta.json. Keep all implementation in this single folder. No extra concepts, versions, screenshots, scores, reports, package managers, dependencies or build output. The model must not award itself scores. The root meta.json must include:

```json
{
  "schema_version": 1,
  "model": "MODEL_SLUG",
  "harness": "HARNESS_SLUG",
  "date": "RUN_DATE",
  "version": 1,
  "entry": "index.html",
  "prompt": "011-iphone-game-pwa"
}
```

Replace all identity tokens consistently. ZIP the single folder for upload. ZIP filename does not control routing; metadata does. Do not paste source code in chat. Report only the folder/ZIP path and an honest summary of checks performed versus untested behavior.
