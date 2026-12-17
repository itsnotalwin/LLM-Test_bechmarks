# Fresh Core 11 submissions

Upload a ZIP containing one finished project folder with `index.html`, `meta.json` and local dependencies only. Use the **new** prompt ID (`001-festival-screenings` through `011-iphone-game-pwa`) in metadata; old 100-suite prompt IDs are not accepted. Organizer score exports use `<run>.scores.json` and the existing 12-axis rubric v2. The importer routes by metadata, never ZIP filename. A rejected ZIP stays under `inbox/rejected/` with an actionable error. The previous suite's historical submissions and rejections were retired from active main on 2026-12-17 and remain recoverable in Git history.

Challenge 011 requires `manifest.webmanifest`, `sw.js`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` next to `index.html` and `meta.json`. Incorrect scope, invalid grayscale theme or wrong icon dimensions are rejected before import.
