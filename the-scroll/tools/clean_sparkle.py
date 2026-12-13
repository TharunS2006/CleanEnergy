"""Removes the small sparkle mark in the bottom-right of each image (writes copies only).
Finds the mark by template matching against the sparkle cut from s1, masks its exact
shape (dilated) and inpaints. Usage: python tools/clean_sparkle.py"""
import cv2, numpy as np, os
SRC, DST = "assets/images", "assets/images/clean"
os.makedirs(DST, exist_ok=True)
ref = cv2.cvtColor(cv2.imread(f"{SRC}/s1.jpeg"), cv2.COLOR_BGR2GRAY)
tpl = ref[715:785, 1415:1485].astype(np.float32)            # sparkle centred ~ (1450, 750)
shape = (tpl > np.median(tpl) + 12).astype(np.uint8) * 255  # the star itself
shape = cv2.dilate(shape, np.ones((7, 7), np.uint8))
th, tw = tpl.shape
for i in range(1, 25):
    im = cv2.imread(f"{SRC}/s{i}.jpeg"); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    x0, y0 = 1330, 640
    region = g[y0:880, x0:1580]
    # match on the high-pass image so background brightness does not matter
    hp = lambda a: a - cv2.GaussianBlur(a, (0, 0), 6)
    res = cv2.matchTemplate(hp(region), hp(tpl), cv2.TM_CCOEFF_NORMED)
    _, score, _, (mx, my) = cv2.minMaxLoc(res)
    mask = np.zeros(g.shape, np.uint8)
    mask[y0+my:y0+my+th, x0+mx:x0+mx+tw] = shape
    out = cv2.inpaint(im, mask, 11, cv2.INPAINT_TELEA)
    cv2.imwrite(f"{DST}/s{i}.jpg", out, [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(f"s{i}: match {score:.2f} at ({x0+mx+tw//2},{y0+my+th//2})")
