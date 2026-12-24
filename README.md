# Nightshift

A 2D side-view survival shooter. You hold a street while zombies come at you from both sides, across twenty levels, with a boss every five levels and a bigger one at the end. It runs in a browser tab from a single HTML file, and the same file is wrapped as an Android app.

[Play it in the browser](https://tejavision.github.io/nightshift/) - nothing to install.

**Android builds in Releases are dev-signed.** They will not install over another build of the same package, so Android asks you to uninstall the existing copy first, and uninstalling erases local saves and settings. Keep the Play closed-testing copy if you want to keep your progress, and try these builds on a spare device.

![Nightshift, level 3: Back Alleys](docs/screen-gameplay.png)

## Controls

Laptop: A/D or the arrow keys to move, W or the up arrow or Space to fly, mouse to aim, click to fire, R to reload, P or Esc to pause, Enter to start or continue.

Phone: left thumb on the left half of the screen moves, push up to fly; right thumb aims and fires. Pause is the chip in the top right.

## What is in it

- Twenty levels, each one introducing a new enemy type and keeping the earlier ones in the mix.
- Nineteen enemy types: runner, brute, crawler, shielder, thrower, spitter, bloater, leaper, splitter, howler, flier, ripper, burrower, gunner, warden, widow, spore, hulk, phantom.
- Four boss fights: levels 5, 10 and 15, then the final one at level 20.
- Three weapons with pickups: rifle (14 rounds), SMG (30), shotgun (6 shells, five pellets a shot).
- Coins and saved progress, a first-run tutorial, pause and settings, and sound synthesised at runtime.

## Built with

One HTML file. Canvas 2D for the game, WebAudio for the sound, localStorage for the save. No framework, no build step, no network calls, no permissions. The Android version is the same file inside a WebView, packaged by `build-apk.sh`.

## Run it locally

Open `nightshift.html` in Chrome, Edge or Firefox. It runs from `file://`, with no server and nothing to install.

To build the Android APK on Linux (curl, unzip, zip, and the script downloads its own JDK):

```
bash build-apk.sh
```

`tools/` holds the test harness. `python3 tools/mksim.py nightshift.html` writes a headless copy, and `bash tools/run.sh play win levels boss boss2 newtypes death sound soak perf perf2 persistA persistB` runs the checks.

## Licence

MIT. See [LICENSE](LICENSE).
