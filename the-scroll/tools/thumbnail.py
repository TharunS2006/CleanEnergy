"""Builds two 1280x720 YouTube thumbnail options from the cleaned scene images."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import glob
FONT = (glob.glob("/usr/share/fonts/opentype/inter/Inter-Black.otf") + glob.glob("C:/Windows/Fonts/arialbd.ttf"))[0]
CYAN, WHITE = (0, 229, 255), (255, 255, 255)

def base(src, crop=None):
    im = Image.open(src).convert("RGB")
    if crop: im = im.crop(crop)
    im = im.resize((1280, 720), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.12)
    # vignette
    v = Image.new("L", (1280, 720), 0); d = ImageDraw.Draw(v)
    d.ellipse([-260, -200, 1540, 920], fill=255); v = v.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im, Image.new("RGB", im.size, (13, 15, 20)), v)

def text(im, parts, xy, size, anchor="la"):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, size)
    x, y = xy
    total = sum(d.textlength(t, font=f) for t, _ in parts)
    if anchor == "ra": x -= total
    for t, col in parts:
        if col == CYAN:  # soft glow
            g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
            gd.text((x, y), t, font=f, fill=CYAN + (170,)); g = g.filter(ImageFilter.GaussianBlur(14))
            im.paste(g, (0, 0), g); d = ImageDraw.Draw(im)
        d.text((x, y), t, font=f, fill=col, stroke_width=3, stroke_fill=(0, 0, 0))
        x += d.textlength(t, font=f)
    return im

a = base("assets/images/clean/s4.jpg")
a = text(a, [("LOOK ", WHITE), ("UP", CYAN)], (60, 40), 150)
a.save("thumbnails/thumb_A_look_up.jpg", quality=92)
b = base("assets/images/clean/s9.jpg")
b = text(b, [("TRAPPED", WHITE), ("?", CYAN)], (1220, 40), 140, anchor="ra")
b.save("thumbnails/thumb_B_trapped.jpg", quality=92)
print("ok")
