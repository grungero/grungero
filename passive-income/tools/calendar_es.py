"""Calendario 2027 gratis en español (PDF, carta, inicio en lunes): año de un vistazo + 12 meses.

Usage: python3 calendar_es.py <out_dir>   ->  calendario-2027-verde.pdf, calendario-2027-gris.pdf
"""
import os
import sys

from agenda_es import Agenda


class Calendario(Agenda):
    def __init__(self, path, theme):
        super().__init__(path, theme, print_mode=True)
        self.c.setTitle("Calendario 2027 para imprimir")

    def new_page(self, key=None, outline=None, level=0):
        super().new_page(key, outline, level)
        if self.page_no:  # undo the KDP gutter shift: centered pages for home printing
            self.c.translate(-(18 if self.page_no % 2 else 8) + 13, 0)

    def build_month(self, m):
        self.month_cal(m)
        self.c.save()
        return self.page_no

    def build(self):
        self.year()
        for m in range(1, 13):
            self.month_cal(m)
        self.c.save()
        return self.page_no


SLUGS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
         "octubre", "noviembre", "diciembre"]

if __name__ == "__main__":
    out = sys.argv[1]
    for m, name in enumerate(SLUGS, 1):
        Calendario(os.path.join(out, f"calendario-{name}-2027.pdf"), "sage").build_month(m)
    for theme, name in (("sage", "verde"), ("mono", "gris")):
        p = os.path.join(out, f"calendario-2027-{name}.pdf")
        print(p, Calendario(p, theme).build(), "pages")
