"""Free 2027 monthly habit tracker PDFs (lead magnet for the planner): English + Spanish, 12 pages each.

Usage: python3 habits_free.py <out_dir>
"""
import os
import sys

import planner2027 as P


def make(cls, path, title):
    class Free(cls):
        def new_page(self, key=None, outline=None, level=0):
            super().new_page(key, outline, 0)
            self.c.translate(-(18 if self.page_no % 2 else 8) + 13, 0)  # centered for home printing

        def build(self):
            self.c.setTitle(title)
            for m in range(1, 13):
                self.habits(m)
            self.c.save()
            return self.page_no
    return Free(path, "sage", print_mode=True).build()


if __name__ == "__main__":
    out = sys.argv[1]
    print(make(P.Planner, os.path.join(out, "2027-habit-tracker.pdf"), "Free 2027 Habit Tracker"))
    import agenda_es  # patches month/day names in planner2027: import only after the English build
    print(make(agenda_es.Agenda, os.path.join(out, "registro-de-habitos-2027.pdf"), "Registro de hábitos 2027"))
