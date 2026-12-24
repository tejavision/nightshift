# Nightshift

**A 2D side-view survival shooter you can play in the next ten seconds.** One self-contained HTML file in the browser, or an Android app. Ten levels, waves of enemies, two boss fights, no install, no sign-up, no network calls, works offline.

[**▶ Play Nightshift in your browser**](https://tejavision.github.io/nightshift/) - one click, nothing to install.

Laptop: A/D or arrows to move, W or Space to fly, mouse to aim, click to fire. Phone: left thumb moves, right thumb aims and fires.

![Nightshift, level 3: Back Alleys](docs/screen-gameplay.png)

*Level 3, Back Alleys. Every screenshot here is a frame from the game itself, not a mockup.*

It is **one self-contained HTML file** (`nightshift.html`, ~620 KB) drawn on a canvas, wrapped in a single-WebView Android app. There is no Unity, no Gradle and no Android Studio in the build path. All of the art, the map backgrounds, the sound synthesis and the game code live inside that one file; the map art is embedded as base64, so there are no loose asset files to lose.

Package name `com.divinestudio.nightshift`. minSdk 24, targetSdk 36, portrait, fullscreen, zero permissions, no network calls, no analytics. Progress saves to localStorage.

This is the first Play Store game from Divine Studio. It is in internal testing on Google Play, not a public release yet.

## Run it

**[Play it in your browser](https://tejavision.github.io/nightshift/)** - the same file, hosted. Nothing to install and nothing to build.

To run the file yourself:

1. Download `nightshift.html`: open it on GitHub, press **Raw**, and save the page.
2. Open the saved file in Chrome, Edge or Firefox. It runs straight from `file://`, with no server and no dependencies.
3. Start with **Play**. On a laptop, the arrow keys or A/D move, W or Space flies, the mouse aims, a click fires.

Prefer it on a phone as an app? The latest QA build is attached to the [Releases page](https://github.com/tejavision/nightshift/releases). It is dev-signed, so Android warns about an unknown developer and it will not install over another build of the same package. Do not uninstall the Play build to try it: uninstalling wipes your local saves. The release notes say what is in it and what is not.

## Controls

- Phone: left thumb moves (push up to fly), right thumb aims and fires. Pause is the chip in the top right; the pause screen has a sound toggle.
- Laptop: A/D or arrows to move, W/Space to fly, mouse to aim, click to fire, R to reload, P or Esc to pause, Enter to start or continue.
- Android back button pauses a live run instead of closing the app.

## Build

Requirements: a Linux machine with `curl`, `unzip`, `zip`, and a JDK handled by the script itself. No Android SDK needed beforehand.

```
bash build-apk.sh                      # nightshift.html -> out/Nightshift-0.4-qa-v16.apk
bash build-apk.sh game.html 17 0.4.1   # html, versionCode, versionName
```

What it does, in order: downloads a JDK 17 and the Android command line tools into `./.toolchain` on first run (about 640 MB, one time), generates a local dev signing key at `./nightshift-dev.jks` if there is none, compiles the 30-line `MainActivity`, dexes it, links the APK with `aapt2`, aligns it, signs it with `apksigner`, and verifies the signature. Output lands in `./out/`.

**No signing key is in this repository.** A fresh build signs itself with a dev key generated on your machine, so an APK you build here will not install over the QA build already on a phone. Uninstall the old one first, or install through the Play testing track. A Play Store release needs its own upload key, kept out of the repository.

## Test harness

`tools/` holds the checks the game is developed against:

```
python3 tools/mksim.py nightshift.html     # writes sim.html next to the game file
bash tools/run.sh play win levels boss boss2 newtypes death sound soak perf perf2 persistA persistB
```

Each mode prints `PASS` or `FAIL` and a JSON line; a mode fails if it logged any JavaScript error. The modes cover: real bot play, winning, every level building and spawning, both boss phases, the newer enemy types, dying and restarting, sound toggling, a 26,000-frame soak, frame timing, and save/load persistence. `tools/probes/` has one-off checks used for specific bugs (restart banking, quit banking, the title-menu crash, stuck input, the back button, hit boxes).

Screenshots: `bash tools/shot.sh nightshift.html play out.png 360 640` (needs Chrome).

The test hooks only exist when the page is opened with `?debug=1`: that exposes `window.NIGHT`, `NIGHT_UPDATE`, `NIGHT_STEP` and `NIGHT_FNS`. `?shot=<screen>` stages a screen for a screenshot.

## What works, and what is not done

Working: ten levels with per-level platform layouts, five painted map backgrounds (levels 1, 2, 3, 6, 8) and procedural arenas for the rest, five enemy types plus two boss fights, three weapons (rifle, SMG, shotgun) with pickups, coins and diamonds, saved progress with continue-from-level, a first-run tutorial, synthesized sound and an ambient bed, pause/settings/profile screens, and the back button handled.

Not done yet:

- Levels 4, 5, 7, 9 and 10 still use procedural arenas instead of painted art. The remaining five maps are waiting on art.
- Two of the painted maps (levels 2 and 6) have placeholder lettering baked into the art that needs repainting before a store release.
- Coins and diamonds are counted and saved but there is nothing to spend them on yet; there is no shop.
- No music, only the ambient bed and effects.

## Screenshots

| Title | Level 1: First Blood | Level 5: The Works, first boss |
| --- | --- | --- |
| ![Title screen](docs/screen-title.png) | ![Level 1](docs/screen-level-1.png) | ![Boss fight](docs/screen-boss.png) |

All of these are frames from `nightshift.html` itself, captured in headless Chrome through the `?shot=` staging the build already has (the same way `tools/shot.sh` does it), not mockups.

## Feedback

Found a bug, or a level that feels unfair? [Open an issue](https://github.com/tejavision/nightshift/issues/new) with the level number and what your phone or browser did, and I will look at it. Ideas for the five unfinished maps are welcome too.

## Contributing

Bug reports and map art are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the test harness and the two rules the project keeps.

## Licence

MIT. See [LICENSE](LICENSE).
