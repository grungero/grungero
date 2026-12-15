"""Free undated monthly budget worksheet (3 pages): monthly budget, expense tracker, monthly review.
English + Spanish. Lead magnet for the budget spreadsheet / budget book.

Usage: python3 budget_free.py <out_dir>
"""
import os
import sys

from pypdf import PdfReader, PdfWriter

import budgetbook2027 as BB

EN = {"Budget": "Monthly Budget", "Expenses": "Expense Tracker", "Review": "Monthly Review"}


def make(base, path, title_map, sub, doc_title):
    class Free(base):
        def new_page(self, key=None, outline=None, level=0):
            super().new_page(key, None, 0)
            self.c.translate(-(18 if self.page_no % 2 else 8) + 13, 0)  # centered for home printing

        def title(self, text, sub_=None):
            kind = text.split()[-1]
            return super().title(title_map.get(kind, text), sub if kind in title_map else sub_)

    tmp = path + ".tmp.pdf"
    b = Free(tmp, "sage", print_mode=True)
    b.c.setTitle(doc_title)
    b.month(1)  # budget, 4 expense logs, review
    b.c.save()
    r, w = PdfReader(tmp), PdfWriter()
    for i in (0, 1, 5):
        w.add_page(r.pages[i])
    w.add_metadata({"/Title": doc_title, "/Author": "MusaFiore"})
    with open(path, "wb") as f:
        w.write(f)
    os.remove(tmp)


if __name__ == "__main__":
    out = sys.argv[1]
    make(BB.BudgetBook, os.path.join(out, "monthly-budget-worksheet.pdf"), EN,
         "Month: ______________   Year: ________", "Free Monthly Budget Worksheet")
    import agenda_es as A  # patches month/day names: only after the English build
    A.EXACT_L.update({k.lower(): v for k, v in {
        "Income": "Ingresos", "Summary": "Resumen", "Total income": "Total ingresos", "Total expenses": "Total gastos",
        "Savings": "Ahorro", "Debt payments": "Pago de deudas", "Left over": "Sobrante",
        "Expense category": "Categoría de gasto", "Budget": "Presupuesto", "Actual": "Real", "Difference": "Diferencia",
        "Housing": "Vivienda", "Utilities": "Servicios básicos", "Phone & internet": "Teléfono e internet",
        "Groceries": "Supermercado", "Dining out": "Comer fuera", "Transport / fuel": "Transporte / combustible",
        "Insurance": "Seguros", "Health": "Salud", "Subscriptions": "Suscripciones", "Personal care": "Cuidado personal",
        "Clothing": "Ropa", "Kids / family": "Hijos / familia", "Pets": "Mascotas", "Entertainment": "Entretenimiento",
        "Gifts": "Regalos", "Other": "Otros", "Date": "Fecha", "Description": "Descripción", "Category": "Categoría",
        "Payment": "Pago", "Amount": "Monto", "Wins": "Logros", "Where I overspent": "Dónde gasté de más",
        "Spending by week": "Gasto por semana", "Changes for next month": "Cambios para el próximo mes",
        "No-spend days (cross off)": "Días sin gastos (táchalos)",
    }.items()})
    A.RULES.append((A.re.compile(r"^Week (\d)$"), lambda m: f"Semana {m.group(1)}"))
    A.KNOWN_ES |= {v.lower() for v in A.EXACT_L.values()}

    class ES(BB.BudgetBook, A.Agenda):
        pass
    make(ES, os.path.join(out, "presupuesto-mensual-para-imprimir.pdf"),
         {"Budget": "Presupuesto mensual", "Expenses": "Registro de gastos", "Review": "Revisión del mes"},
         "Mes: ______________   Año: ________", "Presupuesto mensual para imprimir")
    print("untranslated:", sorted(A.Agenda.UNTRANSLATED), "overflow:", A.Agenda.OVERFLOW)
