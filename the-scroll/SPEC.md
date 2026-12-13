# SPEC: THE SCROLL (as built)

- 180 s, 1920x1080, 30 fps, wordless. Root `index.html` mounts 24 scene sub-compositions (`compositions/s01.html`–`s24.html`) and holds every audio track.
- Source images: `assets/images/s1.jpeg`–`s24.jpeg` (1600x900). The film uses cleaned copies in `assets/images/clean/sN.jpg` (see REVIEW.md, watermark).
- Generated from `tools/build.py` (scene table, motion, text, audio) and graded with `tools/grade.sh` (HyperFrames media-treatment). To change anything: edit `tools/build.py`, then run `python tools/build.py && bash tools/grade.sh`.
- Motion: DRIFT 1.06→1.13, slow DRIFT 1.06→1.10, PAN 1.08 ±1.5%, STILL 1.06, PULSE = DRIFT + swipe-synced pulse/shake (seeded, deterministic). Hard cuts 1–14, 0.8 s cross-dissolves 15–24.
- Text: Inter 700 (single words 900), white with shadow, cyan highlight with glow, word-by-word (≤5 words) or line fade (longer); lower third (Scene 1 upper third so it does not cover the figure).
- Scene 11: 75.0–77.5 pure #0D0F14 and silence, image + flickering "1%" from 77.5, fade to black by 82.4.
- Scene 22: full triptych (dissolve in), then the three panels one at a time on cuts (sketching, guitar, running).
- Scene 24: text out by 178.0, cyan point pulses and fades by 179.8.
- Audio: clock (Act 1 and a 1.6x clock in Scene 8), 29 swipes cut from the five swipes inside swipe.mp3, rain 80–135, heartbeat 90–111.4, piano stacked three times 105–180. Final loudness pass to -14 LUFS with FFmpeg.
