# Contributing to Nightshift

Nightshift is one HTML file, a build script and a test harness. Two rules keep it that way:

- **The game stays one self-contained file.** No build step for the game, no framework, no bundler, no npm. Art, sound and code go inside `nightshift.html`.
- **It stays offline.** No network calls, no analytics, no permissions. A change that adds one will not be merged.

## Before you change anything

The game is `nightshift.html`: plain ES5-style JavaScript (`var` throughout, no arrow functions) drawing to one 2D canvas, all inside a single IIFE. It is long, so use the `/* ===== section ===== */` banners to find your way around.

## Tests

The harness is the only test suite.

```
python3 tools/mksim.py nightshift.html
bash tools/run.sh play win levels boss boss2 newtypes death sound soak perf perf2 persistA persistB
```

Each mode prints `PASS` or `FAIL` and a JSON line. A mode fails if it logged any JavaScript error, so a silent console error fails the run even when the game still looks fine on screen. Run the full list before sending a change to the game loop; `play`, `win` and `boss` at least for a small one.

For a one-off bug, add a probe to `tools/probes/` the way the existing ones are written, and keep it. It costs nothing and the next person gets the regression test.

## Debug hooks

Open the file with `?debug=1` to get `window.NIGHT` (the live game state), `NIGHT_UPDATE(dt)`, `NIGHT_STEP(dt)` and `NIGHT_FNS` (spawn, build a wave, press a button, draw). `?shot=<screen>` stages a screen for a screenshot: `bash tools/shot.sh nightshift.html play out.png 360 640`.

## Art

Five of the ten levels have painted backgrounds in `MAPDATA`, as base64 JPEGs. The other five fall back to the procedural arenas. If you can paint, those five are the most useful thing to send: put a data URI in the level's `bg` in `MAPS` and it is used, with no other change.

## Bug reports

Say the level, the device or browser, and what you did. If the console shows an error, paste it: the game is meant to log nothing.

## Licence

Contributions are accepted under the MIT licence in [LICENSE](LICENSE).
