# THE SCROLL — HyperFrames build instructions for Claude Code

You are building a 180-second, 16:9, 1920x1080, 30 fps wordless animated short from 24 still images, using HeyGen HyperFrames (HTML/CSS/GSAP rendered to MP4). Follow this file exactly. Where this file and the official HyperFrames skill disagree on syntax or rules, the skill wins; tell me what you changed.

## 0. Setup (do this first, once)
1. Check tools: `node -v` (needs 22.19+), `ffmpeg -version`, `ffprobe -version`. If any is missing, stop and tell me how to install it (Windows: `winget install OpenJS.NodeJS.LTS`, `winget install ffmpeg`).
2. Install the HyperFrames skills: `npx hyperframes skills update` (or `npx skills add heygen-com/hyperframes`, Core Skills). Then READ the `hyperframes` skill's SKILL.md, `references/format.md`, `references/motion.md`, `references/sound.md`, and the `media-use` skill's `references/media-treatments.md` before writing any HTML.
3. Initialise a HyperFrames project in THIS folder. Run `npx hyperframes init --help` first. If init needs an empty folder, init into `./_init` and move its files here without touching `assets/`, then delete `./_init`.
4. Run `npx hyperframes doctor --json` and report anything not `ok`.
5. Verify inputs: `assets/images/scene1.png` … `scene24.png` (24 files) and `assets/audio/clock.mp3, swipe.mp3, rain.mp3, heartbeat.mp3, piano.mp3` (optional: `drone.mp3`). List anything missing and stop.

## 1. Composition structure
- Root `index.html`: `data-width="1920" data-height="1080"`, root `data-duration="180"`, background `#0D0F14` on a full-bleed child (not the root).
- One sub-composition per scene in `compositions/`: `s01.html` … `s24.html`. Host id = scene root id = timeline key (`s01`…`s24`), as the skill requires.
- Each scene: one `<img>` of `assets/images/sceneN.png` (with `id`, `class="clip"`) inside a wrapper div that GSAP transforms, plus the text card for that scene.
- Audio `<audio>` tags live in the root only (Section 6).
- Obey the HyperFrames contract: `class="clip"` + `data-start` + `data-duration` on timed elements; one paused GSAP timeline per composition registered as `window.__timelines["sNN"] = tl`; `fromTo` not `from`; no CSS `transform` on elements GSAP transforms; no `Math.random()` (use a seeded function); no `repeat: -1`; asset paths `assets/...` without a leading slash.

## 2. Look (every frame)
- Base framing: every image starts at **scale 1.06** (applied by GSAP on the wrapper) so the generator watermark in the bottom-right corner is cropped. After the first snapshot, check the bottom-right of every scene; if any watermark is still visible, raise that scene's base scale (max 1.10) and tell me.
- Grade: slight contrast boost, deep blacks kept near #0D0F14, no colour shift on cyan. **Vignette and film grain:** apply them with `npx hyperframes media-treatment` on the scene images (the skill forbids CSS filters/overlays for this). Use one consistent treatment for all 24 images: subtle dark radial vignette, fine light grain, small contrast lift. Run `--analyze` on scene1 first if needed. For the pure-black blackout and end card (no image), CSS vignette/grain is acceptable; say so in REVIEW.md.

## 3. Typography
- Font: **Inter** (bundled; weights 700 and 900). Fallback: Montserrat.
- Text: `#FFFFFF`, letter-spacing 0.01em, centred in the lower-middle third, inside the 80% title-safe box. Size 64–76px for cards, 96px for single-word cards. Subtle shadow: `text-shadow: 0 2px 12px rgba(0,0,0,0.65)`.
- Cyan highlight words (marked **like this** in the table): `color:#00E5FF; text-shadow: 0 0 14px rgba(0,229,255,0.55), 0 0 32px rgba(0,229,255,0.25)`.
- Reveals: word-by-word for short lines (each word `fromTo` opacity 0→1, y 14→0, 0.35s, ease `power2.out`, stagger 0.12s); line-by-line for longer lines. Exit: opacity to 0 over 0.4s ending 0.1s before the scene ends. No bounce, elastic, scale-pop or spin. Never more than one card on screen.
- Text appears ~0.8s after the scene starts unless the table says otherwise.

## 4. Motion per scene type
- **DRIFT:** continuous push-in scale 1.06 → 1.13 over the whole scene, ease `none` or `sine.inOut`.
- **PAN:** scale 1.08 constant, x from -1.5% to +1.5% (or the reverse), ease `sine.inOut`.
- **PULSE (Act 2 tension):** DRIFT plus a subtle pulse on each swipe beat: scale +0.012 for 0.12s then back, and a 2–4px x/y shake using a seeded pseudo-random function. Pulses must line up with the swipe sound times in Section 6.
- **STILL:** scale 1.06 fixed, no motion.
- Cuts: hard cuts for scenes 1–14. Scenes 15–24 use **cross-dissolves**: each of those scenes starts 0.8s before the previous one ends (alternate `data-track-index` 1 and 2 so they overlap), fading its image in from 0 to 1 over 0.8s. Keep the total length exactly 180s.

## 5. Scene table (times in seconds; text exactly as written; **bold** = cyan)
| # | Start | Dur | Motion | Text |
|---|---|---|---|---|
| 1 | 0.0 | 7.5 | DRIFT | (2.5s of no text, then) **3:07** AM. |
| 2 | 7.5 | 7.5 | DRIFT | Just one **more**. |
| 3 | 15.0 | 7.5 | PULSE | Then **another**. |
| 4 | 22.5 | 7.5 | PULSE | Welcome to the **feed**. |
| 5 | 30.0 | 7.5 | PULSE | Everything. All at **once**. |
| 6 | 37.5 | 7.5 | PULSE | **Remember** this? |
| 7 | 45.0 | 7.5 | PULSE | Later. Later. **Later**. (one word per swipe beat) |
| 8 | 52.5 | 7.5 | PULSE | Where did the **hours** go? |
| 9 | 60.0 | 7.5 | PULSE | It doesn't feel like a **trap**. |
| 10 | 67.5 | 7.5 | PULSE (strongest) | That's how it **works**. |
| 11 | 75.0 | 7.5 | BLACKOUT (below) | **1%** |
| 12 | 82.5 | 7.5 | DRIFT (slow) | Who is **that**? |
| 13 | 90.0 | 7.5 | STILL | Just **stillness**. |
| 14 | 97.5 | 7.5 | DRIFT (slow) | Stay **here**. |
| 15 | 105.0 | 7.5 | DRIFT + dissolve | The light was never in the **screen**. |
| 16 | 112.5 | 7.5 | DRIFT + dissolve | Put it **down**. |
| 17 | 120.0 | 7.5 | PAN + dissolve | Boredom is the **doorway**. |
| 18 | 127.5 | 7.5 | DRIFT + dissolve | **Begin**. |
| 19 | 135.0 | 7.5 | PAN + dissolve | (no text) |
| 20 | 142.5 | 7.5 | PAN + dissolve | Your **attention** is your life. |
| 21 | 150.0 | 7.5 | DRIFT + dissolve | Spend it where you want to **grow**. |
| 22 | 157.5 | 7.5 | dissolve; inside the scene, three cuts on the beat (sketching, guitar, running) if the image is a triptych: zoom/crop to each third for 2.5s | (no text) |
| 23 | 165.0 | 7.5 | DRIFT + dissolve | Look **up**. |
| 24 | 172.5 | 7.5 | STILL + dissolve | What will you **build**? (hold to 180.0) |

**Scene 11 blackout (exact):** at 75.000s cut instantly to a full-frame `#0D0F14` layer. 75.0–77.5: complete stillness, no image, no text, no motion, no sound. At 77.5 the scene11 image fades in over 1.2s at scale 1.06; the text **1%** flickers twice (opacity 0.2↔1, 0.08s steps) and stays; at 81.6 everything fades to black by 82.4. Scene 12 (the reflection) then starts at 82.5.

**Scene 24:** after the text fades out at 178.0, only a small cyan point (12px circle, glow) remains at the centre; it pulses once and fades by 179.8.

## 6. Audio architecture (root `index.html`)
Every `<audio>` needs a unique `id`, `class="clip"`, `data-start`, `data-duration`, `data-volume`, and `data-fade-in` / `data-fade-out` (seconds). Use `data-media-start` to trim into a file and `data-playback-rate` for speed. Music on its own lane, ambience on one lane, SFX on one lane (add a second only where two overlap). Nothing may play between 75.0 and 77.5.

| id | file | start | duration | volume | fade in | fade out | notes |
|---|---|---|---|---|---|---|---|
| clock-a | clock.mp3 | 1.0 | 21.5 | 0.45 | 1.5 | 1.5 | slow tick, Act 1 |
| clock-b | clock.mp3 | 52.5 | 7.5 | 0.55 | 0.3 | 0.5 | `data-playback-rate="1.6"` (hours racing) |
| drone | drone.mp3 (optional) | 15.0 | 59.8 | 0.35 → build | 3.0 | 0.0 | must stop dead at 74.8; if absent, skip |
| swipe-01…swipe-NN | swipe.mp3 | see below | 0.6 each | 0.6 | 0.0 | 0.1 | one tag per swipe |
| rain | rain.mp3 | 80.0 | 55.0 | 0.40 | 3.0 | 4.0 | loop by stacking a second tag if the file is shorter |
| heartbeat | heartbeat.mp3 | 90.0 | 22.5 | 0.50 | 2.0 | 3.0 | steadies into Scene 14–15 |
| piano | piano.mp3 | 105.0 | 75.0 | 0.60 | 4.0 | 6.0 | swells from Scene 18; long final decay |

**Swipe times (seconds):** 8.6, 10.4, 12.2, 13.9 (Scene 2); 16.0, 18.5 (Scene 3); 23.0, 26.0, 28.5 (Scene 4); 30.5, 32.0, 33.3, 34.5, 35.6, 36.6 (Scene 5, accelerating); 41.0 (Scene 6, swipes the sketchbook away); 46.0, 48.5, 51.0 (Scene 7, one per "Later"); 61.5, 64.0, 66.5 (Scene 9); 68.0, 69.4, 70.6, 71.6, 72.5, 73.3, 74.0 (Scene 10, accelerating toward the cut). PULSE moves land on exactly these times.

Final mix target around -14 LUFS for YouTube (check the skill's `sound.md` for how; if HyperFrames has no loudness step, run a final FFmpeg `loudnorm=I=-14:TP=-1.5:LRA=11` pass on the render and keep the video stream copied).

## 7. Work loop
1. Write `SPEC.md` summarising this plan in your words. Do not ask me to approve it; continue.
2. Build scenes 1–4 + their audio first. Run `npx hyperframes check --json` and fix every error.
3. `npx hyperframes snapshot --review` (or the skill's snapshot command) for scenes 1–4; check watermark crop, text legibility, pulse sync. Then build 5–24 the same way.
4. Full check + snapshot review of all 24 scenes. Write `REVIEW.md`: what you checked, anything you could not match, any rule you bent.
5. Start the preview with `npx hyperframes preview --background` and give me the link. **Stop and wait for my approval.**
6. When I say "render": run `npx hyperframes render --help` to get the right flags, then render 1920x1080, 30 fps, high quality, to `renders/the-scroll-1080p.mp4`. Run `ffprobe` and report duration (must be 180.0s ±0.1), resolution, fps, audio present, and loudness.

## 8. Rules for you
- Do not invent new text, scenes or effects. Do not add a voiceover, captions or music I did not list.
- Do not download music, sound effects or fonts from the internet. Use only files in `assets/`.
- If an audio file is shorter than its slot, stack a second tag rather than stretching it, and tell me.
- Keep everything deterministic: same input, same video.
