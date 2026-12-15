"""Agenda 2027 en español (interior KDP, 8.5 x 11 in) reutilizando el motor de planner2027.

Traduce todo el texto que se dibuja en el lienzo (y los marcadores) con un diccionario + reglas.
Usage: python3 agenda_es.py <out.pdf> [--theme sage|blush] [--print]
"""
import re
import sys

from reportlab.pdfbase.pdfmetrics import stringWidth

import planner2027 as P

MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto",
         "Septiembre", "Octubre", "Noviembre", "Diciembre"]
EN_ABBR = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
ES_ABBR = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
             "September", "October", "November", "December"]
# patch the engine's module globals: months, weekday labels
P.MONTHS[:] = MESES
P.MON_ABBR[:] = [m[:3].upper() for m in MESES]
P.DAYS[:] = ["LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB", "DOM"]

EXACT = {
    "Planner": "Agenda",
    "GOALS  ·  BUDGET  ·  HABITS  ·  WEEKLY PLANNING": "METAS  ·  PRESUPUESTO  ·  HÁBITOS  ·  SEMANA A SEMANA",
    "This planner belongs to: ______________________________": "Esta agenda pertenece a: ______________________________",
    "Welcome": "Bienvenida",
    "How to use your planner": "Cómo usar tu agenda",
    "Start with the Year at a Glance and Yearly Goals pages to set your direction.":
        "Empieza por las páginas Año de un vistazo y Metas del año para marcar tu rumbo.",
    "Fill in the Yearly Finances page at the end of each month to watch your progress.":
        "Completa Finanzas del año al cierre de cada mes para ver tu progreso.",
    "Each month has 3 pages: a monthly calendar, a plan & budget page and a habit tracker.":
        "Cada mes tiene 3 páginas: calendario, plan y presupuesto, y registro de hábitos.",
    "Weekly pages follow each month's habit tracker. Weeks start on Monday.":
        "Las páginas semanales siguen al registro de hábitos. La semana empieza el lunes.",
    "Use the habit tracker to color in one square for every day you keep a habit.":
        "En el registro de hábitos, colorea un cuadro por cada día que cumplas.",
    "Review the 'What went well' and 'What I'll improve' boxes at the end of every month.":
        "Al cerrar cada mes, completa 'Lo que salió bien' y 'Lo que voy a mejorar'.",
    "Use the dot-grid Notes pages at the back for lists, ideas and brain dumps.":
        "Usa las páginas de Notas punteadas del final para listas e ideas.",
    "My intention for 2027": "Mi intención para 2027",
    "2027 at a Glance": "2027 de un vistazo",
    "Year at a glance": "Año de un vistazo",
    "Yearly goals": "Metas del año",
    "Yearly Goals": "Metas del año",
    "Dream it, plan it, do it": "Suéñalo, planéalo, hazlo",
    "Health & Fitness": "Salud y bienestar",
    "Money & Career": "Dinero y trabajo",
    "Relationships": "Relaciones",
    "Personal Growth": "Crecimiento personal",
    "Home & Lifestyle": "Hogar y estilo de vida",
    "Fun & Travel": "Ocio y viajes",
    "Yearly finance overview": "Finanzas del año",
    "Yearly Finances": "Finanzas del año",
    "Income · Expenses · Savings": "Ingresos · Gastos · Ahorro",
    "Month": "Mes", "Income": "Ingresos", "Expenses": "Gastos", "Savings": "Ahorro",
    "Debt paid": "Deuda pagada", "Notes": "Notas", "Total": "Total",
    "Savings goal tracker": "Seguimiento de meta de ahorro",
    "Notes & priorities": "Notas y prioridades",
    "Goals · Budget · Reflection": "Metas · Presupuesto · Reflexión",
    "Goals & to-do": "Metas y pendientes",
    "Important dates": "Fechas importantes",
    "Monthly budget": "Presupuesto mensual",
    "Planned": "Previsto", "Actual": "Real",
    "Rent / Mortgage": "Arriendo / Hipoteca", "Utilities": "Servicios básicos",
    "Groceries": "Supermercado", "Transport": "Transporte", "Insurance": "Seguros",
    "Debt payments": "Pago de deudas", "Subscriptions": "Suscripciones",
    "Dining out": "Comer fuera", "Shopping": "Compras", "Health": "Salud", "Other": "Otros",
    "Total expenses": "Total gastos", "Left over": "Sobrante",
    "What went well": "Lo que salió bien",
    "What I'll improve": "Lo que voy a mejorar",
    "Small steps, every day": "Pequeños pasos, cada día",
    "Mood & energy": "Ánimo y energía",
    "Wins this month": "Logros del mes",
    "Priorities & to-do": "Prioridades y pendientes",
    "Cover": "Portada", "How to use": "Cómo usarla",
}
EXACT_L = {k.lower(): v for k, v in EXACT.items()}
MES_RE = "|".join(MESES)
EN_ABBR_RE = "|".join(EN_ABBR)


def _abbr(m):
    return ES_ABBR[EN_ABBR.index(m)]


def _range(mo):
    a, d1, b, d2, y = mo.groups()
    return f"{int(d1)} {_abbr(a)} – {int(d2)} {_abbr(b)} {y}"


RULES = [
    (re.compile(rf"^({EN_ABBR_RE}) (\d\d) – ({EN_ABBR_RE}) (\d\d), (\d{{4}})$"), _range),
    (re.compile(r"^Week (\d+)$"), lambda m: f"Semana {m.group(1)}"),
    (re.compile(rf"^Week (\d+): ({EN_ABBR_RE}) (\d\d)$"),
     lambda m: f"Semana {m.group(1)}: {int(m.group(3))} {_abbr(m.group(2))}"),
    (re.compile(r"^W(\d+)$"), lambda m: f"S{m.group(1)}"),
    (re.compile(rf"^({MES_RE}) Plan$"), lambda m: f"Plan de {m.group(1).lower()}"),
    (re.compile(rf"^({MES_RE}) Habits$"), lambda m: f"Hábitos de {m.group(1).lower()}"),
    (re.compile(rf"^({MES_RE}) plan & budget$"), lambda m: f"{m.group(1)}: plan y presupuesto"),
    (re.compile(rf"^({MES_RE}) habit tracker$"), lambda m: f"{m.group(1)}: hábitos"),
]


KNOWN_ES = {v.lower() for v in EXACT.values()} | {m.lower() for m in MESES} | {d.lower() for d in P.DAYS}


def T(s):
    if not isinstance(s, str) or not re.search("[A-Za-z]", s):
        return s
    if s in EN_MONTHS:  # strftime('%B') on weekly pages
        return MESES[EN_MONTHS.index(s)]
    hit = EXACT_L.get(s.lower())
    if hit is not None:
        return hit.upper() if s.isupper() else hit
    for rx, fn in RULES:
        mo = rx.match(s)
        if mo:
            return fn(mo)
    return s


class Agenda(P.Planner):
    UNTRANSLATED = set()
    OVERFLOW = []

    def __init__(self, path, theme, print_mode=False):
        super().__init__(path, theme, print_mode)
        c = self.c
        c.setTitle("Agenda 2027")
        c.setAuthor("MusaFiore")
        for name in ("drawString", "drawCentredString", "drawRightString"):
            orig = getattr(c, name)

            def wrapped(x, y, text, *a, _orig=orig, **k):
                out = T(text)
                if out == text and isinstance(text, str) and re.search("[A-Za-z]{2}", text) \
                        and text.lower() not in KNOWN_ES \
                        and not re.match(r"^(LUN|MAR|MIÉ|JUE|VIE|SÁB|DOM)\s", text):
                    Agenda.UNTRANSLATED.add(text)
                w = stringWidth(out, c._fontname, c._fontsize)
                if w > P.CW + 1:
                    Agenda.OVERFLOW.append((out, round(w)))
                return _orig(x, y, out, *a, **k)
            setattr(c, name, wrapped)
        orig_outline = c.addOutlineEntry
        c.addOutlineEntry = lambda title, *a, **k: orig_outline(T(title), *a, **k)

    def label(self, x, y, text, size=9):
        # translate before upper-casing so mixed-case keys match
        super().label(x, y, T(text), size)

    def mini_month(self, x, y_top, w, month, link=True):
        # weekday initials: patch the literal used by the engine
        c = self.c
        orig = c.drawCentredString

        def dc(x_, y_, t, *a, **k):
            if len(t) == 1 and t in "MTWFS":
                t = "LMMJVSD"[dc.i % 7]
                dc.i += 1
            return orig(x_, y_, t, *a, **k)
        dc.i = 0
        c.drawCentredString = dc
        try:
            super().mini_month(x, y_top, w, month, link)
        finally:
            c.drawCentredString = orig


if __name__ == "__main__":
    out = sys.argv[1]
    theme = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "sage"
    a = Agenda(out, theme, print_mode="--print" in sys.argv)
    n = a.build()
    print(f"{out}: {n} pages")
    print("untranslated:", sorted(Agenda.UNTRANSLATED))
    print("overflow:", Agenda.OVERFLOW)
