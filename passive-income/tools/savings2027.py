"""2027 Savings Challenge Pack (printable PDF, US Letter). Idea I1.

Usage: python3 savings2027.py <out.pdf> [--theme sage|blush|mono]
"""
import calendar
import datetime as dt
import sys

from planner2027 import CW, H, M, MONTHS, W, YEAR, Planner


class Savings(Planner):
    def grid_circles(self, top, bottom, n, cols, labels, total_label):
        c = self.c
        rows = -(-n // cols)
        cw = CW / cols
        rh = (top - bottom) / rows
        r = min(cw, rh) * 0.4
        for i in range(n):
            row, col = divmod(i, cols)
            x = M + col * cw + cw / 2
            y = top - row * rh - rh / 2
            c.setStrokeColor(self.A)
            c.setLineWidth(1)
            c.circle(x, y, r, stroke=1, fill=0)
            c.setFillColor(self.INK)
            c.setFont("BodyB", max(7, min(11, r * 0.7)))
            c.drawCentredString(x, y - r * 0.25, labels[i])
        self.label(M, bottom - 18, total_label, 10)

    def grid_boxes(self, top, bottom, n, cols, labels):
        c = self.c
        rows = -(-n // cols)
        cw = CW / cols
        rh = (top - bottom) / rows
        for i in range(n):
            row, col = divmod(i, cols)
            x = M + col * cw
            y = top - (row + 1) * rh
            c.setStrokeColor(self.LN)
            c.setLineWidth(0.8)
            c.roundRect(x + 3, y + 3, cw - 6, rh - 6, 4, stroke=1, fill=0)
            if labels:
                c.setFillColor(self.INK)
                c.setFont("Body", 9)
                c.drawCentredString(x + cw / 2, y + rh / 2 - 3, labels[i])

    def cover(self):
        self.new_page("cover", "Cover")
        c = self.c
        c.setFillColor(self.L)
        c.rect(M, M, CW + 26, H - 2 * M, stroke=0, fill=1)
        cx = M + (CW + 26) / 2
        c.setFillColor(self.INK)
        c.setFont("Head", 64)
        c.drawCentredString(cx, H / 2 + 70, "2027")
        c.setFont("HeadI", 34)
        c.drawCentredString(cx, H / 2 + 20, "Savings Challenges")
        c.setFont("Body", 12)
        c.setFillColor(self.A)
        c.drawCentredString(cx, H / 2 - 12, "52 WEEK  ·  100 ENVELOPE  ·  $1K · $5K · $10K  ·  NO-SPEND  ·  SINKING FUNDS")
        c.setFillColor(self.INK)
        c.setFont("Body", 11)
        c.drawCentredString(cx, M + 40, "Color in, cross off, watch your savings grow.")

    def week52(self, mult, reverse=False):
        total = sum(range(1, 53)) * mult
        kind = "Reverse " if reverse else ""
        self.new_page(f"w52_{mult}_{reverse}", f"{kind}52-week ${mult}")
        sub = (f"Save ${52*mult:,} in week 1 and ${mult:,} less each week" if reverse
               else f"Save ${mult:,} in week 1 and ${mult:,} more each week")
        y = self.title(f"{kind}52-Week Challenge", f"{sub}. Total: ${total:,}")
        c = self.c
        start = dt.date(YEAR, 1, 4)  # first Monday of 2027
        col_w = (CW - 16) / 2
        rh = (y - M - 40) / 27
        for half in range(2):
            x0 = M + half * (col_w + 16)
            yy = y - 8
            c.setFillColor(self.L)
            c.rect(x0, yy - rh, col_w, rh, stroke=0, fill=1)
            for lab, off in (("WK", 6), ("WEEK OF", 30), ("DEPOSIT", 105), ("TOTAL", 165), ("✓", col_w - 18)):
                self.label(x0 + off, yy - rh + 6, "" if lab == "✓" else lab, 7.5)
            running = 0
            for k in range(26):
                wk = half * 26 + k + 1
                amt = (53 - wk) * mult if reverse else wk * mult
                running = sum(((53 - j) * mult if reverse else j * mult) for j in range(1, wk + 1))
                ry = yy - rh * (k + 2)
                c.setStrokeColor(self.LN)
                c.setLineWidth(0.4)
                c.line(x0, ry, x0 + col_w, ry)
                c.setFillColor(self.INK)
                c.setFont("Body", 9.5)
                c.drawString(x0 + 6, ry + 6, str(wk))
                c.drawString(x0 + 30, ry + 6, (start + dt.timedelta(weeks=wk - 1)).strftime("%b %d"))
                c.drawString(x0 + 105, ry + 6, f"${amt:,}")
                c.drawString(x0 + 165, ry + 6, f"${running:,}")
                c.setStrokeColor(self.A)
                c.rect(x0 + col_w - 18, ry + 5, 9, 9, stroke=1, fill=0)
        self.label(M, M + 10, f"Goal: ${total:,} by January 2, 2028", 10)

    def envelope100(self):
        self.new_page("env100", "100 envelope")
        y = self.title("100 Envelope Challenge", "Pick an envelope, save that amount, color it in. Total: $5,050")
        self.grid_circles(y - 10, M + 40, 100, 10, [str(i) for i in range(1, 101)], "Total saved: $____________ of $5,050")

    def amount_tracker(self, goal, n, cols):
        each = goal // n
        self.new_page(f"goal_{goal}", f"${goal:,} challenge")
        y = self.title(f"${goal:,} Savings Challenge", f"{n} boxes × ${each:,}. Color one in every time you save")
        self.grid_circles(y - 10, M + 40, n, cols, [f"${each:,}"] * n, f"Started: ______________     Finished: ______________")

    def custom(self):
        self.new_page("custom", "Custom goal")
        y = self.title("My Savings Goal", "Choose any goal and amount")
        self.box(M, y - 60, CW, 56, "Saving for:                                        Goal: $                       Each box = $")
        self.grid_boxes(y - 72, M, 100, 10, None)

    def nospend(self):
        self.new_page("nospend", "No-spend challenge")
        y = self.title("2027 No-Spend Challenge", "Cross off every day you spend nothing on non-essentials")
        c = self.c
        cols, gap = 3, 14
        w = (CW - gap * (cols - 1)) / cols
        hgt = (y - M) / 4
        calendar.setfirstweekday(calendar.MONDAY)
        for m in range(1, 13):
            r, col = divmod(m - 1, cols)
            x0 = M + col * (w + gap)
            top = y - r * hgt - 4
            c.setFillColor(self.INK)
            c.setFont("BodyB", 10)
            c.drawString(x0, top - 10, MONTHS[m - 1].upper())
            c.setFont("Body", 8)
            c.setFillColor(self.A)
            c.drawRightString(x0 + w, top - 10, "days: ____")
            cw = w / 7
            for i, d in enumerate("MTWTFSS"):
                c.drawCentredString(x0 + i * cw + cw / 2, top - 24, d)
            for rr, week in enumerate(calendar.monthcalendar(YEAR, m)):
                for i, d in enumerate(week):
                    if d:
                        cx, cy = x0 + i * cw + cw / 2, top - 38 - rr * 17
                        c.setStrokeColor(self.LN)
                        c.circle(cx, cy + 3, 7.5, stroke=1, fill=0)
                        c.setFillColor(self.INK)
                        c.setFont("Body", 7.5)
                        c.drawCentredString(cx, cy, str(d))

    def sinking(self):
        self.new_page("sinking", "Sinking funds")
        y = self.title("Sinking Funds", "Save a little every month for big, predictable expenses")
        c = self.c
        gap = 14
        w = (CW - gap) / 2
        h = (y - M - gap) / 2
        for k, name in enumerate(["Holidays & gifts", "Car repairs", "Vacation", "______________"]):
            r, col = divmod(k, 2)
            x = M + col * (w + gap)
            by = y - (r + 1) * h - r * gap
            self.box(x, by, w, h, f"{name}      Goal: $")
            yy = by + h - 40
            for mo in MONTHS:
                c.setFillColor(self.INK)
                c.setFont("Body", 9)
                c.drawString(x + 12, yy, mo[:3])
                c.setStrokeColor(self.LN)
                c.line(x + 45, yy - 2, x + w - 12, yy - 2)
                yy -= (h - 50) / 12

    def build(self):
        self.cover()
        self.week52(1)
        self.week52(1, reverse=True)
        self.week52(5)
        self.week52(10)
        self.envelope100()
        self.amount_tracker(1000, 50, 5)
        self.amount_tracker(5000, 100, 10)
        self.amount_tracker(10000, 100, 10)
        self.custom()
        self.nospend()
        self.sinking()
        self.c.save()
        return self.page_no


if __name__ == "__main__":
    theme = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "sage"
    print(sys.argv[1], Savings(sys.argv[1], theme, print_mode=True).build(), "pages")
