"""Thumbnail v3: the tiny figure trapped INSIDE the phone screen (s4 tunnel warped into s2's screen)."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
phone = cv2.imread("assets/images/clean/s2.jpg").astype(np.float32)
tun = cv2.imread("assets/images/clean/s4.jpg")[0:900, 600:1000]            # portrait slice with the figure
quad = np.float32([[815, 311], [990, 328], [840, 710], [645, 664]])        # screen TL, TR, BR, BL (found by colour)
c = quad.mean(0); quad = c + (quad - c) * 0.94                             # stay inside the bezel
h, w = tun.shape[:2]
M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), quad)
warp = cv2.warpPerspective(tun, M, (1600, 900)).astype(np.float32)
mask = np.zeros((900, 1600), np.float32); cv2.fillConvexPoly(mask, quad.astype(np.int32), 1.0)
mask = cv2.GaussianBlur(mask, (0, 0), 2.5)[..., None]
warp = np.clip(warp * 1.25 + np.array([18, 14, 0]), 0, 255)                # brighten, slight cyan lift
out = phone * (1 - mask * 0.9) + warp * mask * 0.9
cv2.imwrite("/tmp/claude-0/s/916558336800/v3_base.jpg", out.astype(np.uint8))

FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; CHAR, CYAN, WHITE = (13, 15, 20), (0, 229, 255), (255, 255, 255)
im = Image.open("/tmp/claude-0/s/916558336800/v3_base.jpg").crop((150, 0, 1450, 731)).resize((1280, 720), Image.LANCZOS)
im = ImageEnhance.Contrast(im).enhance(1.12)
shade = Image.new("L", im.size, 0); d = ImageDraw.Draw(shade)
for y in range(260): d.line([(0, y), (1280, y)], fill=int(200 * (1 - y / 260)))
im = Image.composite(Image.new("RGB", im.size, CHAR), im, shade)
f = ImageFont.truetype(FONT, 122); dr = ImageDraw.Draw(im)
w1, w2 = dr.textlength("STILL ", font=f), dr.textlength("SCROLLING?", font=f); x = (1280 - w1 - w2) / 2
g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text((x + w1, 40), "SCROLLING?", font=f, fill=CYAN + (200,))
im.paste(g.filter(ImageFilter.GaussianBlur(16)), (0, 0), g.filter(ImageFilter.GaussianBlur(16)))
dr = ImageDraw.Draw(im)
dr.text((x, 40), "STILL ", font=f, fill=WHITE, stroke_width=3, stroke_fill=(0, 0, 0))
dr.text((x + w1, 40), "SCROLLING?", font=f, fill=CYAN, stroke_width=3, stroke_fill=(0, 0, 0))
im.save("channel/thumbnail_v3_still_scrolling.jpg", quality=93)
print("ok")
