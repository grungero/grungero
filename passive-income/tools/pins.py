"""Pinterest pin kit (idea I4): 1000x1500 pins + a bulk-upload CSV with scheduled publish dates.

Pin images are published on the site (docs/pins/) so Pinterest can fetch them by URL.
Usage: python3 pins.py [start_date YYYY-MM-DD]
Outputs: products/pinterest/pins/*.jpg, products/pinterest/pinterest-bulk-upload.csv, docs/pins/*.jpg
"""
import csv
import datetime as dt
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont, ImageOps

import importlib.util

_spec = importlib.util.spec_from_file_location("mf_site", os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.py"))
SITE = importlib.util.module_from_spec(_spec)  # tools/site.py (name clashes with stdlib 'site')
_spec.loader.exec_module(SITE)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
PROD = os.path.join(ROOT, "products")
OUT = os.path.join(PROD, "pinterest")
DOCS_PINS = os.path.join(ROOT, "..", "docs", "pins")
FD = "/usr/share/fonts/truetype/crosextra/"
INK, ACC, ACC2, BG = "#2F3A33", "#7D9A86", "#A85A3C", "#F6F1EA"
W, H = 1000, 1500
S = SITE.SHOP
BOARDS = {"plan": "2027 Planners & Organization", "money": "Budget & Saving Money",
          "art": "Boho Wall Art & Decor", "es": "Organización y ahorro 2027"}


def f(name, size):
    return ImageFont.truetype(FD + name, size)


def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def pin(img_path, kicker, headline, cta, out, crop="fit"):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    hf = f("Caladea-Bold.ttf", 84 if crop == "fit" else 76)
    lines = wrap(d, headline, hf, W - 120)
    lh = hf.size + 12
    src = Image.open(img_path).convert("RGB")
    box_w = W - 100
    if crop == "cover":
        box_h = H - 330 - (85 + len(lines) * lh + 45)
        src = ImageOps.fit(src, (box_w, box_h), Image.LANCZOS)
    else:
        k = min(box_w / src.width, (H - 70 - 40 - 4 * 45 - 80 - len(lines) * lh - 50) / src.height)
        src = src.resize((int(src.width * k), int(src.height * k)), Image.LANCZOS)
    gap = 45
    total = 40 + gap + len(lines) * lh + gap + src.height + gap + 80
    y = max(50, (H - 70 - total) // 2)
    d.text((W / 2, y + 20), kicker.upper(), font=f("Carlito-Bold.ttf", 36), fill=ACC2, anchor="mm")
    y += 40 + gap
    for ln in lines:
        d.text((W / 2, y), ln, font=hf, fill=INK, anchor="ma")
        y += lh
    y += gap
    x = (W - src.width) // 2
    d.rectangle([x + 10, y + 10, x + src.width + 10, y + src.height + 10], fill="#DDD3C5")
    im.paste(src, (x, y))
    y += src.height + gap
    d.rounded_rectangle([170, y, W - 170, y + 80], radius=40, fill=ACC)
    d.text((W / 2, y + 40), cta, font=f("Carlito-Bold.ttf", 40), fill="white", anchor="mm")
    d.text((W / 2, H - 45), "MusaFiore  ·  musafiore.com", font=f("Caladea-Italic.ttf", 30), fill=INK, anchor="mm")
    im.save(out, quality=85, optimize=True)


def calendar_image(tmp, name="2027-calendar-sage.pdf", page=1):
    pdf = os.path.join(ROOT, "..", "docs", "downloads", name)
    out = f"{tmp}/{name}-{page}"
    subprocess.run(["pdftoppm", "-r", "90", "-png", "-f", str(page), "-l", str(page), "-singlefile", pdf, out], check=True)
    return out + ".png"


def specs(tmp):
    L = lambda p: os.path.join(PROD, p)
    wa = lambda s, i: L(f"wall-art/{s}/preview/{i}.jpg")
    cal = calendar_image(tmp)
    site = SITE.BASE
    P = []
    add = lambda *a: P.append(a)
    # (image, kicker, headline, cta, link, board, title, description, keywords)
    pd = ("2027 digital and printable planner by MusaFiore: monthly calendars, weekly pages, budget, goals "
          "and habit trackers. Hyperlinked for GoodNotes and Notability, or print at home. Instant download.")
    add(L("planner-2027/listing/01-hero.jpg"), "2027 Digital Planner", "Plan your best year yet",
        "Get the planner", S["planner_etsy"], "plan", "2027 Digital Planner for GoodNotes & Printable", pd,
        "2027 planner, digital planner, goodnotes planner")
    add(L("planner-2027/listing/03-weekly.jpg"), "Weekly planning", "53 weekly pages, Monday start",
        "See inside", S["planner_etsy"], "plan", "2027 Weekly Planner Pages, Monday Start", pd,
        "weekly planner, 2027 weekly planner, printable planner")
    add(L("planner-2027/listing/02-monthly.jpg"), "Monthly calendars", "Every month on one tidy page",
        "Get the planner", S["planner_etsy"], "plan", "2027 Monthly Calendar Planner Pages", pd,
        "monthly planner, 2027 calendar, minimalist planner")
    add(L("planner-2027/listing/04-features.jpg"), "Goals · Budget · Habits", "The only planner you need in 2027",
        "Instant download", S["planner_etsy"], "plan", "2027 Goal Planner with Budget and Habit Tracker", pd,
        "goal planner, habit tracker, 2027 planner")
    bd = ("2027 budget spreadsheet for Excel and Google Sheets: monthly budget, expense tracker, savings goals, "
          "debt payoff and automatic charts. Beginner friendly. Instant download from MusaFiore.")
    add(L("budget-2027/listing/01-hero.jpg"), "Budget spreadsheet", "Take control of your money in 2027",
        "Get the template", S["budget_etsy"], "money", "2027 Budget Spreadsheet for Google Sheets & Excel", bd,
        "budget spreadsheet, google sheets budget, budget template")
    add(L("budget-2027/listing/02-monthly.jpg"), "Monthly budget", "See where every dollar goes",
        "Get the template", S["budget_etsy"], "money", "Monthly Budget and Expense Tracker Spreadsheet", bd,
        "monthly budget, expense tracker, budgeting")
    add(L("budget-2027/listing/03-goals-debt.jpg"), "Savings & debt", "Pay off debt and grow your savings",
        "Start today", S["budget_etsy"], "money", "Debt Payoff and Savings Goal Tracker Spreadsheet", bd,
        "debt payoff, savings tracker, money goals")
    add(L("budget-2027/listing/04-features.jpg"), "Automatic charts", "A budget that does the math for you",
        "Instant download", S["budget_etsy"], "money", "Automatic Budget Dashboard Spreadsheet 2027", bd,
        "budget dashboard, personal finance, budget planner")
    sd = ("2027 savings challenges printable: 52 week money challenge, 100 envelope challenge, $1k / $5k / $10k "
          "savings trackers, no-spend calendar and sinking funds. Instant download from MusaFiore.")
    add(L("savings-2027/listing/01-hero.jpg"), "Savings challenges", "Save more money in 2027",
        "Start the challenge", S["savings_etsy"], "money", "2027 Savings Challenges Printable Pack", sd,
        "savings challenge, money saving challenge, 52 week challenge")
    add(L("savings-2027/listing/03-dated.jpg"), "52-week challenge", "Save $1,378 one week at a time",
        "Start the challenge", S["savings_etsy"], "money", "52 Week Money Challenge 2027 Printable", sd,
        "52 week money challenge, save money, savings plan")
    add(L("savings-2027/listing/04-inside.jpg"), "100 envelope challenge", "Fill 100 envelopes, save $5,050",
        "Get the printable", S["savings_etsy"], "money", "100 Envelope Challenge Printable Tracker", sd,
        "100 envelope challenge, envelope savings, cash stuffing")
    add(L("savings-2027/listing/02-colors.jpg"), "No-spend & sinking funds", "Small steps to big savings",
        "Get the printable", S["savings_etsy"], "money", "No Spend Challenge and Sinking Funds Printable", sd,
        "no spend challenge, sinking funds, frugal living")
    bn = ("2027 planner + budget spreadsheet bundle from MusaFiore: plan your time and your money together "
          "and save compared to buying separately. Instant download.")
    add(L("bundle-2027/listing/01-hero.jpg"), "Bundle & save", "Planner + budget, better together",
        "Get the bundle", S["bundle_etsy"], "plan", "2027 Planner and Budget Spreadsheet Bundle", bn,
        "planner bundle, budget planner, 2027 organization")
    add(L("budget-2027/listing/01-hero.jpg"), "New year reset", "Organize your time and money for 2027",
        "Get the bundle", S["bundle_etsy"], "money", "New Year Reset Bundle: 2027 Planner + Budget", bn,
        "new year reset, get organized, 2027 goals")
    ab = ("Boho abstract wall art set of 6: arches, rainbow, sun and hills in warm earth tones. Printable at home "
          "or at a print shop in 5 ratios up to 24x36. Instant download from MusaFiore.")
    for i, (k, h) in enumerate([("Boho wall art", "Warm earthy prints for a cozy home"),
                                ("Printable art", "Decorate for less with printable art"),
                                ("Gallery wall", "A 6-print gallery wall in minutes"),
                                ("Mid-century boho", "Arches, suns and soft neutral tones")]):
        add(wa("boho-abstract", [1, 2, 4, 6][i]), k, h, "Shop the set", S["abstract_etsy"], "art",
            ["Boho Abstract Wall Art Printable Set of 6", "Printable Boho Wall Art, Neutral Earth Tones",
             "Boho Gallery Wall Set of 6 Prints", "Mid Century Boho Arch and Sun Prints"][i], ab,
            "boho wall art, printable wall art, gallery wall")
    af = ("Boho affirmation wall art set of 6 positive quote prints in warm earth tones. Printable in 5 ratios. "
          "Instant download from MusaFiore.")
    for i, (k, h) in enumerate([("Affirmation prints", "Words to come home to"),
                                ("Positive quotes", "Slow down, you're right on time"),
                                ("Boho quote art", "Gentle reminders for every room"),
                                ("Printable decor", "Grow at your own pace")]):
        add(wa("boho-affirmations", [4, 1, 3, 2][i]), k, h, "Shop the set", S["affirm_etsy"], "art",
            ["Boho Affirmation Wall Art Set of 6", "Slow Down Quote Print, Boho Affirmation",
             "Positive Quote Wall Art Printable Set", "Grow at Your Own Pace Print, Boho Decor"][i], af,
            "affirmation wall art, quote prints, positive affirmations")
    cd = ("Free printable 2027 calendar from MusaFiore: full year and every month as PDF, Monday start, "
          "US holidays included. Print at home on Letter or A4.")
    add(cal, "Free printable", "Free 2027 calendar PDF", "Download free", site + "printable-calendar-2027.html",
        "plan", "Free Printable 2027 Calendar (PDF)", cd, "free printable calendar, 2027 calendar, printable")
    add(cal, "Free download", "2027 monthly calendars with holidays", "Download free",
        site + "january-2027-calendar.html", "plan", "Free 2027 Monthly Calendars with US Holidays", cd,
        "2027 monthly calendar, holidays 2027, free printable")
    add(L("budget-2027/listing/02-monthly.jpg"), "Free tool", "Free budget calculator (50/30/20)",
        "Try it free", site + "budget-calculator.html", "money", "Free 50/30/20 Budget Calculator",
        "Free online 50/30/20 budget calculator from MusaFiore: see how much to spend on needs, wants and "
        "savings in seconds. No sign-up.", "50 30 20 budget, budget calculator, free budget tool")
    add(L("budget-2027/listing/03-goals-debt.jpg"), "Free tool", "Debt snowball vs avalanche calculator",
        "Try it free", site + "debt-payoff-calculator.html", "money", "Free Debt Payoff Calculator: Snowball vs Avalanche",
        "Free debt payoff calculator from MusaFiore: compare snowball and avalanche, see your debt-free date "
        "and interest saved. No sign-up.", "debt snowball, debt avalanche, debt free")
    add(L("savings-2027/listing/03-dated.jpg"), "Free tracker", "Free 52 week money challenge tracker",
        "Track it free", site + "52-week-money-challenge.html", "money", "Free 52 Week Money Challenge Tracker 2027",
        "Free interactive 52 week money challenge tracker for 2027 with real dates: $1, $5, $10 or reverse. "
        "Tick off each week and watch your savings grow. No sign-up.", "52 week money challenge, savings tracker, save money 2027")
    add(L("savings-2027/listing/04-inside.jpg"), "Free tracker", "100 envelope challenge: save $5,050",
        "Track it free", site + "100-envelope-challenge.html", "money", "Free 100 Envelope Challenge Tracker",
        "Free interactive 100 envelope challenge tracker: tap each envelope as you fill it and pick a random "
        "envelope for today. Save $5,050. No sign-up.", "100 envelope challenge, cash stuffing, savings challenge")
    cal_es = calendar_image(tmp, "calendario-2027-verde.pdf", 2)
    add(cal_es, "Gratis para imprimir", "Calendario 2027 en español (PDF)", "Descargar gratis",
        site + "calendario-2027-para-imprimir.html", "es", "Calendario 2027 para imprimir gratis en PDF",
        "Calendario 2027 en español para imprimir gratis: año completo y 12 meses, semana de lunes a domingo, "
        "en color o en blanco y negro. Tamaño carta o A4.", "calendario 2027, calendario para imprimir, calendario 2027 pdf")
    add(L("pinterest/src/reto-52.png"), "Reto de ahorro", "Reto de 52 semanas 2027: tabla gratis",
        "Empieza gratis", site + "reto-52-semanas.html", "es", "Reto de ahorro 52 semanas 2027 (tabla interactiva)",
        "Reto de ahorro de 52 semanas 2027 con fechas reales: elige el monto, marca cada semana y mira cuánto llevas. "
        "Gratis, sin registro.", "reto 52 semanas, reto de ahorro, ahorrar dinero 2027")
    add(L("pinterest/src/reto-100.png"), "Reto de ahorro", "Reto de los 100 sobres: ahorra paso a paso",
        "Empieza gratis", site + "reto-100-sobres.html", "es", "Reto de los 100 sobres (tabla interactiva gratis)",
        "Reto de ahorro de los 100 sobres: marca cada sobre al llenarlo y elige uno al azar para hoy. Gratis, sin registro.",
        "reto 100 sobres, reto de ahorro, ahorro")
    hab_en = calendar_image(tmp, "2027-habit-tracker.pdf", 1)
    hab_es = calendar_image(tmp, "registro-de-habitos-2027.pdf", 1)
    bud_en = calendar_image(tmp, "monthly-budget-worksheet.pdf", 1)
    bud_es = calendar_image(tmp, "presupuesto-mensual-para-imprimir.pdf", 1)
    add(hab_en, "Free printable", "Free 2027 habit tracker (12 months)", "Download free", site + "habit-tracker-2027.html",
        "plan", "Free Printable Habit Tracker 2027 (PDF)",
        "Free printable 2027 habit tracker: 12 monthly pages, 15 habits x 31 days, mood and monthly wins. "
        "Clean minimalist PDF from MusaFiore.", "habit tracker, habit tracker 2027, free printable")
    add(bud_en, "Free printable", "Free monthly budget worksheet", "Download free", site + "monthly-budget-worksheet.html",
        "money", "Free Printable Monthly Budget Worksheet (PDF)",
        "Free printable monthly budget worksheet: budget vs actual for 19 categories, expense tracker and monthly "
        "review with no-spend days. Undated, reuse every month.", "budget worksheet, monthly budget, budget printable")
    add(hab_es, "Gratis para imprimir", "Registro de hábitos 2027 gratis", "Descargar gratis",
        site + "registro-de-habitos-2027.html", "es", "Registro de hábitos 2027 para imprimir gratis (PDF)",
        "Registro de hábitos 2027 gratis: 12 páginas mensuales, 15 hábitos por 31 días, con ánimo y logros del mes.",
        "registro de hábitos, habit tracker en español, hábitos 2027")
    add(bud_es, "Gratis para imprimir", "Plantilla de presupuesto mensual gratis", "Descargar gratis",
        site + "presupuesto-mensual-para-imprimir.html", "es", "Plantilla de presupuesto mensual para imprimir (PDF)",
        "Plantilla de presupuesto mensual gratis: presupuesto vs. real, registro de gastos y revisión del mes. "
        "PDF sin fecha para usar cada mes.", "presupuesto mensual, plantilla de presupuesto, finanzas personales")
    return P


def main():
    start = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date.today() + dt.timedelta(days=1)
    os.makedirs(os.path.join(OUT, "pins"), exist_ok=True)
    os.makedirs(DOCS_PINS, exist_ok=True)
    tmp = tempfile.mkdtemp()
    P = specs(tmp)
    # interleave boards so the account does not post the same product twice in a row
    order = sorted(range(len(P)), key=lambda i: (i % 4, i))
    rows = []
    for n, i in enumerate(order):
        img, kick, head, cta, link, board, title, desc, kw = P[i]
        assert link, f"missing link for {title}"
        name = f"pin-{n + 1:02d}.jpg"
        pin(img, kick, head, cta, os.path.join(OUT, "pins", name),
            crop="fit")
        shutil.copy(os.path.join(OUT, "pins", name), os.path.join(DOCS_PINS, name))
        day, slot = divmod(n, 2)
        when = dt.datetime.combine(start + dt.timedelta(days=day), dt.time(15 if slot == 0 else 23, 0))
        assert len(title) <= 100 and len(desc) <= 500
        rows.append([title, SITE.BASE + "pins/" + name, BOARDS[board], "", desc, link,
                     when.strftime("%Y-%m-%dT%H:%M:%S"), kw])
    with open(os.path.join(OUT, "pinterest-bulk-upload.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Title", "Media URL", "Pinterest board", "Thumbnail", "Description", "Link", "Publish date", "Keywords"])
        w.writerows(rows)
    print(len(rows), "pins; first", rows[0][6], "last", rows[-1][6])


if __name__ == "__main__":
    main()
