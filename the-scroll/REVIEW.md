# REVIEW: THE SCROLL

## Checked
- `hyperframes check`: 0 errors. Lint warnings left on purpose: Scene 22 uses the same image four times (full triptych + three panels), and Scene 13 is a deliberate still (marked `data-hold`).
- Snapshot review of all 24 scenes at the moment each card is on screen, plus the blackout (76 s), the "1%" (79.5 s) and the triptych panels (160 s, 163 s). Contact sheets in `snapshots/review` and `snapshots/review2`.
- Inputs: 24 JPEGs, all 1600x900; clock.mp3 7.7 s, heartbeat.mp3 21.4 s, piano.mp3 25.8 s, rain.mp3 254.5 s, swipe.mp3 9.4 s (five separate swipes).

## Where the build differs from CLAUDE.md (and why)
1. **Image names:** the film uses `s1.jpeg`–`s24.jpeg` (via cleaned copies), not `sceneN.png`.
2. **Watermark:** the sparkle sits at about (1450, 750) on 1600x900, 7.5% from the right and 13% from the bottom. A centred 1.06 scale does not crop it (it would need about 1.67x). Instead `tools/clean_sparkle.py` finds it by template matching and inpaints it on copies in `assets/images/clean/`; the originals are untouched. The 1.06 base scale is kept. Textured backgrounds (s14–s18) show a faint smudge at that spot under the vignette.
3. **Text position:** cards sit in the lower third (about 83% down) instead of the middle, because at 71% they covered the character or bright cyan cards. Scene 1's card sits in the upper third because the figure lies at the bottom.
4. **Audio files shorter than their slots** (stacked, not stretched): clock-a is three tags (1.0–22.5), clock-b is two tags at 1.6x (52.5–60.0), piano is three tags (105–180), heartbeat ends at 111.4 (file is 21.4 s, slot 22.5). Swipes rotate through the five swipes inside swipe.mp3. No drone.mp3 was supplied, so there is no Act 2 drone.
5. **Scene 22:** the triptych dissolves in whole for 2 s, then shows each panel centred at full height (sketching, guitar, running) on cuts; the panels are not zoomed to full 16:9 because a third of a 1600 px image would be badly upscaled.
6. **Scene 24:** the card fades out by 178.0 as the blackout note says (not held to 180), then the cyan point pulses and fades by 179.8.
7. **Grade:** one media-treatment on every image: contrast +0.12, vignette 0.45, grain 0.18. The pure-black stretch of Scene 11 has no grain or vignette.
8. **Preview stop skipped:** you asked for a direct render in this session.
