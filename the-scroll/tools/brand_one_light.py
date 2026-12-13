"""One Light Films: profile picture (film's last shot), plain logo mark, banner."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = "/usr/share/fonts/opentype/inter/"; CHAR, CYAN, WHITE = (13, 15, 20), (0, 229, 255), (255, 255, 255)

def glow_dot(im, cx, cy, r, halo):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse([cx-halo, cy-halo, cx+halo, cy+halo], fill=CYAN + (110,)); g = g.filter(ImageFilter.GaussianBlur(halo*0.45))
    im.paste(g, (0, 0), g)
    ImageDraw.Draw(im).ellipse([cx-r, cy-r, cx+r, cy+r], fill=(200, 250, 255))
    return im

# 1) profile: the film's last shot (one light over the city, tiny figure), square, light boosted for small sizes
p = Image.open("assets/images/clean/s24.jpg").convert("RGB").crop((350, 0, 1250, 900)).resize((800, 800), Image.LANCZOS)
p = ImageEnhance.Brightness(ImageEnhance.Contrast(p).enhance(1.15)).enhance(1.15)
p = glow_dot(p, 400, 400, 16, 120)
m = Image.new("L", (800, 800), 0); ImageDraw.Draw(m).ellipse([30, 30, 770, 770], fill=255); m = m.filter(ImageFilter.GaussianBlur(60))
p = Image.composite(p, Image.new("RGB", p.size, CHAR), m)
p.save("channel/onelight_profile_800.png")

# 2) plain logo mark (watermark / end card): one glowing dot on charcoal
l = Image.new("RGB", (800, 800), CHAR); l = glow_dot(l, 400, 400, 46, 260); l.save("channel/onelight_logo_mark_800.png")

# 3) banner 2560x1440, text in the 1546x423 safe area
b = Image.open("assets/images/clean/s20.jpg").convert("RGB").resize((2560, 1440), Image.LANCZOS)
b = ImageEnhance.Brightness(ImageEnhance.Contrast(b).enhance(1.1)).enhance(0.78)
band = Image.new("L", b.size, 0); bd = ImageDraw.Draw(band)
for y in range(1440): bd.line([(0, y), (2560, y)], fill=int(165 * max(0, 1 - abs(y - 720) / 330)))
b = Image.composite(Image.new("RGB", b.size, CHAR), b, band)
f = ImageFont.truetype(F + "Inter-Black.otf", 140); d = ImageDraw.Draw(b)
name = "ONE LIGHT FILMS"; w = d.textlength(name, font=f); x0 = 1280 - (w + 90) / 2
b = glow_dot(b, int(x0 + 28), 640, 22, 95)                         # the "one light" before the name
d = ImageDraw.Draw(b); d.text((x0 + 90, 640), name, font=f, fill=WHITE, anchor="lm", stroke_width=2, stroke_fill=(0, 0, 0))
d.text((1280, 780), "Silent animated films about the quiet battles of modern life", font=ImageFont.truetype(F + "Inter-Regular.otf", 46), fill=CYAN, anchor="mm")
b.save("channel/onelight_banner_2560x1440.jpg", quality=92)
print("ok")
