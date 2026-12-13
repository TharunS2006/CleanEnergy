"""Channel art from the film's own images: thumbnail v2, profile picture, banner."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = "/usr/share/fonts/opentype/inter/"
BLACK, CYAN, WHITE, CHAR = F + "Inter-Black.otf", (0, 229, 255), (255, 255, 255), (13, 15, 20)
NAME = "QUIET SIGNAL"

def vignette(im, strength=170):
    w, h = im.size
    v = Image.new("L", (w, h), 0); d = ImageDraw.Draw(v)
    d.ellipse([-w*0.2, -h*0.2, w*1.2, h*1.2], fill=255); v = v.filter(ImageFilter.GaussianBlur(min(w, h)*0.18))
    return Image.composite(im, Image.new("RGB", im.size, CHAR), v)

def glow_text(im, xy, txt, size, col, glow=True, anchor="la", spacing=0):
    f = ImageFont.truetype(BLACK, size)
    if glow:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text(xy, txt, font=f, fill=col + (190,), anchor=anchor)
        g = g.filter(ImageFilter.GaussianBlur(size * 0.12)); im.paste(g, (0, 0), g)
    ImageDraw.Draw(im).text(xy, txt, font=f, fill=col, anchor=anchor, stroke_width=max(2, size // 45), stroke_fill=(0, 0, 0))
    return im

# ---- thumbnail v2: huge glowing phone on the right, stacked LOOK / UP on the left
t = Image.open("assets/images/clean/s2.jpg").convert("RGB").crop((0, 0, 1300, 731)).resize((1280, 720), Image.LANCZOS)
t = vignette(ImageEnhance.Contrast(t).enhance(1.15))
shade = Image.new("L", (1280, 720), 0); sd = ImageDraw.Draw(shade)
for x in range(640): sd.line([(x, 0), (x, 720)], fill=int(170 * (1 - x / 640)))
t = Image.composite(Image.new("RGB", t.size, CHAR), t, shade)
t = glow_text(t, (70, 150), "LOOK", 210, WHITE, glow=False)
t = glow_text(t, (70, 365), "UP", 250, CYAN)
t.save("channel/thumbnail_v2_look_up.jpg", quality=93)

# ---- profile picture: the hooded figure with glowing headphones, centred for a circle crop
p = Image.open("assets/images/clean/s18.jpg").convert("RGB").crop((250, 0, 950, 700)).resize((800, 800), Image.LANCZOS)
p = ImageEnhance.Contrast(p).enhance(1.12)
m = Image.new("L", (800, 800), 0); ImageDraw.Draw(m).ellipse([40, 40, 760, 760], fill=255); m = m.filter(ImageFilter.GaussianBlur(70))
p = Image.composite(p, Image.new("RGB", p.size, CHAR), m)
p.save("channel/profile_800.png")

# ---- banner 2560x1440, text inside the 1546x423 safe area (centre)
b = Image.open("assets/images/clean/s20.jpg").convert("RGB").resize((2560, 1440), Image.LANCZOS)
b = vignette(ImageEnhance.Brightness(ImageEnhance.Contrast(b).enhance(1.1)).enhance(0.8))
band = Image.new("L", (2560, 1440), 0); bd = ImageDraw.Draw(band)
for y in range(1440): bd.line([(0, y), (2560, y)], fill=int(150 * max(0, 1 - abs(y - 720) / 330)))
b = Image.composite(Image.new("RGB", b.size, CHAR), b, band)
b = glow_text(b, (1280, 690), NAME, 150, WHITE, glow=False, anchor="ms")
ImageDraw.Draw(b).text((1280, 790), "Silent animated films about attention, distraction and quiet strength", font=ImageFont.truetype(F + "Inter-Regular.otf", 46), fill=CYAN, anchor="ms")
b.save("channel/banner_2560x1440.jpg", quality=92)
print("ok")
