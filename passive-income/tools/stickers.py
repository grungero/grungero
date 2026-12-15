"""Boho digital planner stickers for GoodNotes / Notability (idea I3).

Outputs (in <out_dir>):
  png/NN-name.png             transparent PNG stickers with a white die-cut border
  MusaFiore-Boho-Stickers.pdf sticker book: open in GoodNotes, lasso a sticker -> copy / add to Elements
  MusaFiore-Boho-Stickers-PNG.zip
Usage: python3 stickers.py <out_dir>
"""
import math
import os
import sys
import zipfile

from PIL import Image, ImageDraw, ImageFilter
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as pdfcanvas

import wallart as WA

P = WA.PAL
SS = 2  # supersampling factor
FD = WA.FONT
pdfmetrics.registerFont(TTFont("Head", FD + "Caladea-Regular.ttf"))
pdfmetrics.registerFont(TTFont("HeadI", FD + "Caladea-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Body", FD + "Carlito-Regular.ttf"))


def blank(w, h):
    return Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))


def done(img, border=10):
    """downsample + white die-cut outline + soft shadow-free trim"""
    w, h = img.size[0] // SS, img.size[1] // SS
    img = img.resize((w, h), Image.LANCZOS)
    pad = border + 4
    canvas = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    canvas.paste(img, (pad, pad), img)
    if not border:
        return canvas.crop(canvas.getbbox())
    a = canvas.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    outline = a.filter(ImageFilter.MaxFilter(2 * border + 1)).filter(ImageFilter.GaussianBlur(1.2))
    base = Image.new("RGBA", canvas.size, (255, 255, 255, 0))
    base.putalpha(outline)
    base.alpha_composite(canvas)
    return base.crop(base.getbbox())


# ---------------- decorative stickers ----------------
def s_arch(cols):
    im = blank(400, 500)
    d = ImageDraw.Draw(im)
    for i, c in enumerate(cols):
        inset = i * 60 * SS
        WA.arch(d, 200 * SS, 500 * SS, 400 * SS - 2 * inset, 500 * SS - inset, P[c])
    return done(im)


def s_rainbow(cols):
    im = blank(520, 280)
    d = ImageDraw.Draw(im)
    WA.rainbow(d, 260 * SS, 270 * SS, [(250 - 48 * i) * SS for i in range(len(cols))], [P[c] for c in cols], 40 * SS)
    return done(im)


def s_sun(c, rays=True):
    im = blank(420, 420)
    d = ImageDraw.Draw(im)
    cx = cy = 210 * SS
    if rays:
        for k in range(12):
            a = math.radians(k * 30)
            d.line([cx + 120 * SS * math.cos(a), cy + 120 * SS * math.sin(a),
                    cx + 200 * SS * math.cos(a), cy + 200 * SS * math.sin(a)], fill=P[c], width=16 * SS)
    WA.sun(d, cx, cy, (100 if rays else 200) * SS, P[c])
    return done(im)


def s_hills():
    im = blank(560, 360)
    d = ImageDraw.Draw(im)
    WA.half_sun(d, 280 * SS, 230 * SS, 150 * SS, P["mustard"])
    d.ellipse([-80 * SS, 200 * SS, 380 * SS, 620 * SS], fill=P["sage"])
    d.ellipse([200 * SS, 230 * SS, 660 * SS, 660 * SS], fill=P["clay"])
    im = im.crop((0, 0, 560 * SS, 360 * SS))
    return done(im)


def s_stem(c, angle=-90, n=5):
    im = blank(360, 560)
    d = ImageDraw.Draw(im)
    WA.stem(d, 180 * SS, 540 * SS, 500 * SS, angle, P[c], n)
    return done(im)


def s_leaf(c):
    im = blank(420, 220)
    d = ImageDraw.Draw(im)
    WA.leaf(d, 10 * SS, 110 * SS, 400 * SS, 0, P[c])
    return done(im)


def s_flower(petal, center):
    im = blank(420, 420)
    d = ImageDraw.Draw(im)
    cx = cy = 210 * SS
    for k in range(8):
        a = math.radians(k * 45)
        px, py = cx + 110 * SS * math.cos(a), cy + 110 * SS * math.sin(a)
        d.ellipse([px - 85 * SS, py - 85 * SS, px + 85 * SS, py + 85 * SS], fill=P[petal])
    d.ellipse([cx - 75 * SS, cy - 75 * SS, cx + 75 * SS, cy + 75 * SS], fill=P[center])
    return done(im)


def s_moon(c):
    im = blank(400, 400)
    d = ImageDraw.Draw(im)
    d.ellipse([10 * SS, 10 * SS, 390 * SS, 390 * SS], fill=P[c])
    d.ellipse([120 * SS, -30 * SS, 460 * SS, 330 * SS], fill=(0, 0, 0, 0))
    return done(im)


def s_heart(c):
    im = blank(400, 380)
    d = ImageDraw.Draw(im)
    pts = []
    for t in range(0, 361, 2):
        a = math.radians(t)
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append(((200 + x * 11.5) * SS, (180 - y * 11.5) * SS))
    d.polygon(pts, fill=P[c])
    return done(im)


# ---------------- functional planner stickers ----------------
def s_label(text, bg, fg="cream", w=640, h=150, icon=None):
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * SS - 1, h * SS - 1], radius=h * SS // 2, fill=P[bg])
    f = WA.font("Caladea-Italic.ttf", 64 * SS)
    tw = d.textlength(text, font=f)
    x0 = (w * SS - tw) / 2
    if icon:
        x0 += 30 * SS
        WA.sun(d, x0 - 50 * SS, h * SS / 2, 22 * SS, P[icon])
    d.text((x0, h * SS / 2), text, font=f, fill=P[fg], anchor="lm")
    return done(im)


def s_banner(text, bg, fg="ink"):
    w, h = 760, 170
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    notch = 50 * SS
    d.polygon([(0, 0), (w * SS, 0), (w * SS - notch, h * SS / 2), (w * SS, h * SS), (0, h * SS), (notch, h * SS / 2)], fill=P[bg])
    f = WA.font("Carlito-Bold.ttf", 70 * SS)
    d.text((w * SS / 2, h * SS / 2), text.upper(), font=f, fill=P[fg], anchor="mm")
    return done(im)


def s_day(text, bg):
    im = blank(300, 300)
    d = ImageDraw.Draw(im)
    WA.arch(d, 150 * SS, 300 * SS, 300 * SS, 300 * SS, P[bg])
    f = WA.font("Carlito-Bold.ttf", 76 * SS)
    d.text((150 * SS, 190 * SS), text, font=f, fill=P["ink" if bg in ("sand", "blush", "mustard") else "cream"], anchor="mm")
    return done(im)


def s_checklist(bg, title, n=5):
    w, h = 560, 140 + n * 80
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * SS - 1, h * SS - 1], radius=36 * SS, fill=P[bg])
    f = WA.font("Caladea-Italic.ttf", 60 * SS)
    d.text((40 * SS, 75 * SS), title, font=f, fill=P["ink"], anchor="lm")
    for i in range(n):
        y = (150 + i * 80) * SS
        d.rounded_rectangle([40 * SS, y, 84 * SS, y + 44 * SS], radius=8 * SS, outline=P["ink"], width=5 * SS)
        d.line([110 * SS, y + 40 * SS, (w - 40) * SS, y + 40 * SS], fill=P["ink"], width=3 * SS)
    return done(im)


def s_note(bg):
    im = blank(420, 420)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 30 * SS, 420 * SS, 420 * SS], fill=P[bg])
    d.rectangle([140 * SS, 0, 280 * SS, 70 * SS], fill=(255, 255, 255, 170))  # tape
    for i in range(5):
        y = (130 + i * 56) * SS
        d.line([40 * SS, y, 380 * SS, y], fill=(61, 53, 48, 90), width=3 * SS)
    return done(im)


def s_washi(a, b):
    w, h = 820, 110
    im = blank(w, h)
    d = ImageDraw.Draw(im)
    # zig-zag torn ends
    pts = [(0, 0)]
    pts += [(w * SS, 0)] + [(w * SS - (18 if k % 2 else 0) * SS, k * h * SS / 6) for k in range(7)]
    pts += [(0 + (18 if k % 2 else 0) * SS, (6 - k) * h * SS / 6) for k in range(7)]
    d.polygon(pts, fill=P[a])
    for x in range(40, w - 20, 70):
        d.ellipse([x * SS, 35 * SS, (x + 40) * SS, 75 * SS], fill=P[b])
    return done(im, border=0)


def build_all():
    S = []
    add = lambda name, img: S.append((name, img))
    # decorative (24)
    add("arch-rust-blush", s_arch(["rust", "blush", "cream"]))
    add("arch-sage-sand", s_arch(["sage", "sand"]))
    add("arch-clay", s_arch(["clay"]))
    add("arch-olive-mustard", s_arch(["olive", "mustard", "sand"]))
    add("rainbow-warm", s_rainbow(["rust", "clay", "blush", "sand"]))
    add("rainbow-earth", s_rainbow(["olive", "sage", "mustard"]))
    add("rainbow-clay", s_rainbow(["clay", "sand"]))
    add("sun-mustard", s_sun("mustard"))
    add("sun-rust", s_sun("rust"))
    add("sun-plain-clay", s_sun("clay", rays=False))
    add("hills-sun", s_hills())
    add("stem-olive", s_stem("olive"))
    add("stem-sage", s_stem("sage", n=6))
    add("stem-rust", s_stem("rust", n=4))
    add("leaf-sage", s_leaf("sage"))
    add("leaf-olive", s_leaf("olive"))
    add("flower-blush", s_flower("blush", "mustard"))
    add("flower-clay", s_flower("clay", "sand"))
    add("flower-mustard", s_flower("mustard", "rust"))
    add("moon-mustard", s_moon("mustard"))
    add("moon-sand", s_moon("sand"))
    add("heart-blush", s_heart("blush"))
    add("heart-rust", s_heart("rust"))
    add("heart-sage", s_heart("sage"))
    # functional labels (20)
    labels = [("To do", "clay"), ("Pay day", "olive"), ("Bills due", "rust"), ("Appointment", "sage"),
              ("Birthday", "blush"), ("Workout", "olive"), ("Self care", "blush"), ("Meal prep", "sage"),
              ("Rest day", "sand"), ("Deadline", "rust"), ("No spend day", "mustard"), ("Groceries", "sage"),
              ("Cleaning", "sand"), ("Date night", "clay"), ("Call", "olive"), ("Meeting", "sage"),
              ("Travel", "mustard"), ("Important", "rust"), ("Savings", "olive"), ("Reminder", "clay")]
    for t, c in labels:
        fg = "ink" if c in ("sand", "blush", "mustard") else "cream"
        add("label-" + t.lower().replace(" ", "-"), s_label(t, c, fg))
    # weekday arches (7) and month banners (12)
    for i, dname in enumerate(["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]):
        add(f"day-{dname.lower()}", s_day(dname, ["rust", "clay", "olive", "sage", "mustard", "blush", "sand"][i]))
    for i, m in enumerate(WA.calendar.month_name[1:] if hasattr(WA, "calendar") else
                          ["January", "February", "March", "April", "May", "June", "July", "August",
                           "September", "October", "November", "December"]):
        add(f"month-{i+1:02d}-{m.lower()}", s_banner(m, ["blush", "sand", "sage"][i % 3]))
    # checklists, notes, washi (10)
    add("checklist-today", s_checklist("sand", "Today"))
    add("checklist-top3", s_checklist("blush", "Top 3", 3))
    add("checklist-groceries", s_checklist("sage", "Groceries", 6))
    add("note-sand", s_note("sand"))
    add("note-blush", s_note("blush"))
    add("note-sage", s_note("sage"))
    add("washi-clay", s_washi("clay", "blush"))
    add("washi-sage", s_washi("sage", "cream"))
    add("washi-mustard", s_washi("mustard", "cream"))
    add("washi-rust", s_washi("rust", "sand"))
    return S


def sticker_book(stickers, path):
    W, H = letter
    c = pdfcanvas.Canvas(path, pagesize=letter, initialFontName="Body")
    c.setTitle("MusaFiore Boho Digital Stickers")
    c.setAuthor("MusaFiore")
    groups = [("Boho shapes", [s for s in stickers if not s[0].startswith(("label", "day", "month", "check", "note", "washi"))]),
              ("Planner labels", [s for s in stickers if s[0].startswith("label")]),
              ("Days & months", [s for s in stickers if s[0].startswith(("day", "month"))]),
              ("Checklists, notes & washi", [s for s in stickers if s[0].startswith(("check", "note", "washi"))])]
    M, G = 36, 14

    def layout(items, S):
        x, y, row_h, pos = M, H - M - 60, 0, []
        for name, img in items:
            w, h = img.size[0] * S, img.size[1] * S
            if x + w > W - M:
                x, y, row_h = M, y - row_h - G, 0
            if y - h < M:
                return None
            pos.append((img, x, y - h, w, h))
            x += w + G
            row_h = max(row_h, h)
        return pos

    for title, items in groups:
        S = 0.40
        while (pos := layout(items, S)) is None:
            S -= 0.01
        c.setFillColor(HexColor("#FBF8F3"))
        c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(HexColor(P["ink"]))
        c.setFont("Head", 26)
        c.drawString(M, H - M - 24, title)
        c.setFont("HeadI", 11)
        c.drawString(M, H - M - 42, "Lasso a sticker  >  Add to Elements (GoodNotes 6)  or  Copy & paste into any page")
        for img, x, y, w, h in pos:
            c.drawImage(ImageReader(img), x, y, w, h, mask="auto")
        c.showPage()
    c.save()


def hero(out):
    """Etsy hero image (2000x1600): 4 sticker-book pages + a row of enlarged stickers."""
    import glob
    import subprocess
    import tempfile
    from PIL import ImageFont
    tmp = tempfile.mkdtemp()
    subprocess.run(["pdftoppm", "-r", "70", "-png", os.path.join(out, "MusaFiore-Boho-Stickers.pdf"), tmp + "/p"], check=True)
    W, H = 2000, 1600
    im = Image.new("RGB", (W, H), P["cream"])
    d = ImageDraw.Draw(im)
    f = lambda n, z: ImageFont.truetype(FD + n, z)
    d.text((W / 2, 120), "73 Boho Digital Planner Stickers", font=f("Caladea-Bold.ttf", 96), fill=P["ink"], anchor="mm")
    d.text((W / 2, 215), "GoodNotes  ·  Notability  ·  any PDF app   |   PNG + sticker book PDF",
           font=f("Carlito-Regular.ttf", 48), fill=P["rust"], anchor="mm")
    pw = (W - 100 - 3 * 30) // 4
    for i, pth in enumerate(sorted(glob.glob(tmp + "/p-*.png"))):
        pg = Image.open(pth).convert("RGB")
        pg = pg.resize((pw, int(pg.height * pw / pg.width)), Image.LANCZOS)
        x, y = 50 + i * (pw + 30), 300
        d.rectangle([x + 8, y + 8, x + pw + 8, y + pg.height + 8], fill="#D8CBB8")
        im.paste(pg, (x, y))
    d.text((W / 2, 985), "Labels  ·  days  ·  months  ·  checklists  ·  sticky notes  ·  washi  ·  boho shapes",
           font=f("Caladea-Italic.ttf", 46), fill=P["ink"], anchor="mm")
    row = ["05-rainbow-warm", "01-arch-rust-blush", "25-label-to-do", "17-flower-blush", "64-checklist-today", "08-sun-mustard"]
    imgs = []
    for n in row:
        st = Image.open(os.path.join(out, "png", n + ".png"))
        h = 120 if "label" in n else 300
        imgs.append(st.resize((int(st.width * h / st.height), h), Image.LANCZOS))
    gap = 40
    total = sum(i.width for i in imgs) + gap * (len(imgs) - 1)
    k = min(1, (W - 120) / total)
    imgs = [i.resize((int(i.width * k), int(i.height * k)), Image.LANCZOS) for i in imgs]
    x = (W - sum(i.width for i in imgs) - int(gap * k) * (len(imgs) - 1)) // 2
    for st in imgs:
        im.paste(st, (x, 1240 - st.height // 2), st)
        x += st.width + int(gap * k)
    d.text((W / 2, 1500), "Transparent PNG files  ·  sticker book PDF  ·  instant download",
           font=f("Carlito-Regular.ttf", 44), fill=P["rust"], anchor="mm")
    os.makedirs(os.path.join(out, "listing"), exist_ok=True)
    im.save(os.path.join(out, "listing", "01-hero.jpg"), quality=88)


def main(out):
    os.makedirs(os.path.join(out, "png"), exist_ok=True)
    stickers = build_all()
    with zipfile.ZipFile(os.path.join(out, "MusaFiore-Boho-Stickers-PNG.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for i, (name, img) in enumerate(stickers, 1):
            fn = f"{i:02d}-{name}.png"
            p = os.path.join(out, "png", fn)
            img.save(p, optimize=True)
            z.write(p, "MusaFiore-Boho-Stickers/" + fn)
    sticker_book(stickers, os.path.join(out, "MusaFiore-Boho-Stickers.pdf"))
    hero(out)
    print(len(stickers), "stickers")


if __name__ == "__main__":
    main(sys.argv[1])
