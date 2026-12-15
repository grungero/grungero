"""Static site generator for the free-tools website (GitHub Pages, served from /docs).

Usage: python3 site.py   (writes ../../docs)
Edit SHOP links below once the stores exist; every page's product box updates on rebuild.
"""
import os

BASE = "https://musafiore.com/"
SITE = "MusaFiore"
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "docs")

# Live store links. Amazon ones stay empty until the KDP books are on sale; the promo boxes
# add an Amazon button automatically once they are filled in.
ETSY = "https://www.etsy.com/listing/"
SHOP = {
    "planner_kdp": "",      # Amazon link of 2027 Weekly & Monthly Planner (paperback)
    "budget_kdp": "",       # Amazon link of 2027 Budget Planner (paperback)
    "agenda_es_kdp": "",    # Amazon link of Agenda 2027 en español (paperback)
    "planner_etsy": ETSY + "4637534746",
    "budget_etsy": ETSY + "4637536301",
    "bundle_etsy": ETSY + "4637538123",
    "abstract_etsy": ETSY + "4637536943",
    "affirm_etsy": ETSY + "4637536732",
    "savings_etsy": ETSY + "4640620124",
    "etsy_shop": "https://www.etsy.com/shop/MusaFiore",
    "redbubble": "https://www.redbubble.com/people/MusaFiore/shop",
}

CSS = """
:root{--bg:#FBF8F3;--card:#fff;--ink:#2F3A33;--muted:#5E6B62;--acc:#7D9A86;--acc2:#C9825F;--line:#E3DDD3}
@media (prefers-color-scheme:dark){:root{--bg:#1C211E;--card:#262C28;--ink:#EDEAE4;--muted:#B5BDB7;--acc:#9DB9A6;--acc2:#E09B78;--line:#3A423D}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
a{color:var(--acc2)}header,main,footer{max-width:860px;margin:0 auto;padding:0 16px}
header{display:flex;justify-content:space-between;align-items:center;padding-top:18px;flex-wrap:wrap;gap:8px}
header a.logo{font-weight:700;text-decoration:none;color:var(--ink);font-size:20px}
nav a{margin-left:14px;font-size:15px;text-decoration:none;color:var(--muted)}
h1{font-size:clamp(28px,5vw,40px);line-height:1.2;margin:28px 0 8px}h2{margin-top:36px}
.lead{color:var(--muted);font-size:19px;margin-top:0}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;margin:20px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.grid a.card{display:block;text-decoration:none;color:var(--ink);margin:0}.grid a.card:hover{border-color:var(--acc)}
label{display:block;font-weight:600;margin:12px 0 4px;font-size:15px}
input,select{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:10px;font-size:16px;background:var(--bg);color:var(--ink)}
button,.btn{display:inline-block;background:var(--acc);color:#fff;border:0;border-radius:10px;padding:12px 20px;font-size:16px;font-weight:600;cursor:pointer;text-decoration:none;margin-top:14px}
.btn.alt{background:var(--acc2)}
.row{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}
table{width:100%;border-collapse:collapse;font-size:15px}th,td{text-align:left;padding:8px;border-bottom:1px solid var(--line)}
.result{font-size:20px;font-weight:700;color:var(--acc)}
.promo{border-left:5px solid var(--acc2)}
footer{color:var(--muted);font-size:14px;padding:40px 16px}
.debt-row{display:grid;grid-template-columns:2fr 1fr 1fr 1fr auto;gap:8px;align-items:end;margin-bottom:8px}
@media (max-width:600px){.debt-row{grid-template-columns:1fr 1fr}}
.x{background:none;color:var(--muted);border:1px solid var(--line);padding:8px 12px;margin:0}
"""


def promo(kind):
    if kind == "planner":
        title = "Want the full 2027 planner?"
        text = ("The MusaFiore 2027 Planner has 100 pages: yearly goals, 12 monthly calendars, monthly budget pages, "
                "habit trackers and 53 weekly pages. Print it at home or use it on your tablet with GoodNotes or any "
                "PDF app. Instant download in 3 colors.")
        main, label, kdp = SHOP["planner_etsy"], "See the planner on Etsy", SHOP["planner_kdp"]
    elif kind == "savings":
        title = "Want the printable version?"
        text = ("The MusaFiore 2027 Savings Challenges pack has 12 printable pages: the 52-week challenge dated for "
                "2027 (plus $5, $10 and reverse versions), the 100 envelope challenge, $1k, $5k and $10k trackers, "
                "a no-spend calendar and sinking funds. Instant download in 2 colors.")
        cta = (f'<a class="btn" href="{SHOP["savings_etsy"]}" rel="noopener">See the savings pack on Etsy</a> '
               f'<a class="btn alt" href="{SHOP["budget_etsy"]}" rel="noopener">Budget spreadsheet</a>')
        return f'<div class="card promo"><h3 style="margin-top:0">{title}</h3><p>{text}</p>{cta}</div>'
    else:
        title = "Track it all year long"
        text = ("The MusaFiore 2027 Budget Planner spreadsheet for Excel and Google Sheets turns this into a habit: "
                "log your spending and it does the math, with budget vs. actual for every category, a yearly "
                "dashboard, savings goals and a debt payoff tracker.")
        main, label, kdp = SHOP["budget_etsy"], "See the spreadsheet on Etsy", SHOP["budget_kdp"]
    cta = (f'<a class="btn" href="{main}" rel="noopener">{label}</a> '
           f'<a class="btn alt" href="{SHOP["bundle_etsy"]}" rel="noopener">Planner + budget bundle</a>')
    if kdp:
        cta += f' <a class="btn alt" href="{kdp}" rel="noopener">Paperback on Amazon</a>'
    return f'<div class="card promo"><h3 style="margin-top:0">{title}</h3><p>{text}</p>{cta}</div>'


SHOP_GRID = [
    ("planner_etsy", "2027 Planner", "100 pages, printable and hyperlinked for GoodNotes. 3 colors."),
    ("budget_etsy", "2027 Budget Spreadsheet", "Excel and Google Sheets. Dashboard, savings goals and debt payoff tracker."),
    ("bundle_etsy", "Planner + Budget Bundle", "Both products together for less than buying them separately."),
    ("abstract_etsy", "Boho Abstract Wall Art", "Set of 6 prints: arches, rainbow, sun and hills. 5 print sizes."),
    ("affirm_etsy", "Boho Affirmation Prints", "Set of 6 positive quote prints. 5 print sizes."),
    ("savings_etsy", "2027 Savings Challenges", "Printable pack: 52-week, 100 envelope, no-spend and savings trackers. 2 colors."),
    ("redbubble", "T-shirts, stickers &amp; more", "18 MusaFiore designs on clothing, stickers, mugs and posters at Redbubble."),
]


def shop_section():
    cards = "".join(f'<a class="card" href="{SHOP[k]}" rel="noopener"><h3>{t}</h3><p>{d}</p></a>' for k, t, d in SHOP_GRID)
    return ('<h2 id="shop">Shop MusaFiore</h2><p>Our printable and digital products are sold on Etsy. '
            f'Each one is an instant download.</p><div class="grid">{cards}</div>')


# English page <-> Spanish page (hreflang alternates, both directions)
ALT = {"printable-calendar-2027": "calendario-2027-para-imprimir",
       "52-week-money-challenge": "reto-52-semanas",
       "100-envelope-challenge": "reto-100-sobres",
       "habit-tracker-2027": "registro-de-habitos-2027",
       "monthly-budget-worksheet": "presupuesto-mensual-para-imprimir"}
ALT.update({v: k for k, v in list(ALT.items())})


def _url(slug):
    return BASE + ("" if slug == "index" else slug + ".html")


def page(slug, title, desc, body, lang="en"):
    canon = _url(slug)
    alt = ""
    if slug in ALT:
        other = "es" if lang == "en" else "en"
        alt = (f'\n<link rel="alternate" hreflang="{lang}" href="{canon}">'
               f'<link rel="alternate" hreflang="{other}" href="{_url(ALT[slug])}">')
    if lang == "es":
        nav = ('<a href="calendario-2027-para-imprimir.html">Calendario 2027</a><a href="reto-52-semanas.html">Reto 52 semanas</a>'
               '<a href="reto-100-sobres.html">Reto 100 sobres</a><a href="./">English</a>')
        foot = (f'© 2026 {SITE} · Herramientas gratis para organizar tu tiempo y tu dinero. No es asesoría financiera.<br>'
                f'Tienda: <a href="{SHOP["etsy_shop"]}" rel="noopener">MusaFiore en Etsy</a>')
    else:
        nav = ('<a href="printable-calendar-2027.html">2027 Calendar</a><a href="budget-calculator.html">Budget</a>'
               '<a href="debt-payoff-calculator.html">Debt</a><a href="savings-goal-calculator.html">Savings</a><a href="./#shop">Shop</a>')
        foot = (f'© 2026 {SITE} · Free tools for planning your time and money. Calculators are for educational purposes and are not financial advice.<br>'
                f'Shop MusaFiore: <a href="{SHOP['etsy_shop']}" rel="noopener">planners &amp; printables on Etsy</a> · <a href="{SHOP['redbubble']}" rel="noopener">t-shirts, stickers &amp; more on Redbubble</a>'
                ' · <a href="calendario-2027-para-imprimir.html" hreflang="es">En español</a>')
    html = f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}">{alt}
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<meta property="og:url" content="{canon}"><meta property="og:site_name" content="{SITE}"><meta property="og:image" content="{BASE}og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css"></head><body>
<header><a class="logo" href="./">{SITE}</a><nav>{nav}</nav></header>
<main>{body}</main>
<footer>{foot}</footer>
</body></html>"""
    with open(os.path.join(OUT, slug + ".html"), "w") as f:
        f.write(html)
    return canon


PAGES = []

PAGES.append(page("index", "Free 2027 Calendar & Budget Tools | " + SITE,
    "Free printable 2027 calendar and simple money calculators: 50/30/20 budget, debt payoff (snowball vs avalanche) and savings goals.",
    """<h1>Free tools to plan your 2027</h1><p class="lead">Printable calendars and simple money calculators. No sign-up, no email, nothing to install.</p>
<div class="grid">
<a class="card" href="printable-calendar-2027.html"><h3>📅 2027 Printable Calendar</h3><p>Free PDF: year at a glance + 12 monthly pages.</p></a>
<a class="card" href="budget-calculator.html"><h3>💵 50/30/20 Budget Calculator</h3><p>Split your income into needs, wants and savings.</p></a>
<a class="card" href="debt-payoff-calculator.html"><h3>📉 Debt Payoff Calculator</h3><p>Snowball vs avalanche: see your debt-free date.</p></a>
<a class="card" href="savings-goal-calculator.html"><h3>🎯 Savings Goal Calculator</h3><p>How much to save each month to hit your goal.</p></a>
<a class="card" href="52-week-money-challenge.html"><h3>🗓️ 52 Week Money Challenge</h3><p>Interactive 2027 tracker: tick off each week and watch your total grow.</p></a>
<a class="card" href="100-envelope-challenge.html"><h3>✉️ 100 Envelope Challenge</h3><p>Tap an envelope when you fill it. Save $5,050 in 100 steps.</p></a>
<a class="card" href="habit-tracker-2027.html"><h3>✅ 2027 Habit Tracker</h3><p>Free printable PDF: 12 months, 15 habits a day.</p></a>
<a class="card" href="monthly-budget-worksheet.html"><h3>🧾 Monthly Budget Worksheet</h3><p>Free 3-page printable: budget, expense tracker, review.</p></a>
</div>""" + shop_section() + promo("planner")))

PAGES.append(page("printable-calendar-2027", "Free Printable 2027 Calendar (PDF) – Monthly & Yearly | " + SITE,
    "Download a free printable 2027 calendar PDF: year at a glance plus 12 monthly calendars, Monday start, US Letter. Color or ink-saving black & white.",
    """<h1>Free Printable 2027 Calendar</h1><p class="lead">A clean, minimalist 2027 calendar you can print at home. 13 pages: one year-at-a-glance page plus a full page for every month.</p>
<div class="card"><h3 style="margin-top:0">Download (PDF, US Letter, prints on A4)</h3>
<a class="btn" href="downloads/2027-calendar-sage.pdf" download>Sage green version</a>
<a class="btn alt" href="downloads/2027-calendar-mono.pdf" download>Ink-saving black &amp; white</a>
<p style="font-size:14px;color:var(--muted)">Free for personal use. Weeks start on Monday. Weekends are shaded.</p></div>
<h2>What's inside</h2><ul><li>2027 year at a glance</li><li>12 monthly calendars with big writing boxes</li><li>Notes &amp; priorities space on every month</li></ul>
<h2>Single months</h2><p><a href="january-2027-calendar.html">January 2027</a> · <a href="february-2027-calendar.html">February 2027</a> · <a href="march-2027-calendar.html">March 2027</a> · <a href="april-2027-calendar.html">April 2027</a> · <a href="may-2027-calendar.html">May 2027</a> · <a href="june-2027-calendar.html">June 2027</a> · <a href="july-2027-calendar.html">July 2027</a> · <a href="august-2027-calendar.html">August 2027</a> · <a href="september-2027-calendar.html">September 2027</a> · <a href="october-2027-calendar.html">October 2027</a> · <a href="november-2027-calendar.html">November 2027</a> · <a href="december-2027-calendar.html">December 2027</a></p><h2>How to print</h2><p>Open the PDF, choose <strong>Actual size</strong> (or "Fit to page" for A4) and print. You can print only the months you need.</p>""" + promo("planner")))

PAGES.append(page("budget-calculator", "50/30/20 Budget Calculator (Free) | " + SITE,
    "Free 50/30/20 budget calculator: enter your monthly take-home pay and see how much to spend on needs, wants and savings.",
    """<h1>50/30/20 Budget Calculator</h1><p class="lead">The 50/30/20 rule splits your take-home pay: 50% for needs, 30% for wants and 20% for savings and debt payoff.</p>
<div class="card"><label for="inc">Monthly take-home income ($)</label><input id="inc" type="number" min="0" step="any" value="4000" inputmode="decimal">
<div class="row"><div><label for="pn">Needs %</label><input id="pn" type="number" value="50"></div><div><label for="pw">Wants %</label><input id="pw" type="number" value="30"></div><div><label for="ps">Savings %</label><input id="ps" type="number" value="20"></div></div>
<table style="margin-top:18px"><tr><th>Category</th><th>Per month</th><th>Per year</th></tr>
<tr><td>Needs (rent, food, bills)</td><td id="n" class="result"></td><td id="ny"></td></tr>
<tr><td>Wants (fun, dining, shopping)</td><td id="w" class="result"></td><td id="wy"></td></tr>
<tr><td>Savings &amp; debt payoff</td><td id="s" class="result"></td><td id="sy"></td></tr></table><p id="warn" style="color:var(--acc2)"></p></div>
<h2>How the 50/30/20 rule works</h2><p><strong>Needs</strong> are bills you must pay: housing, utilities, groceries, insurance, minimum debt payments. <strong>Wants</strong> are everything that makes life fun but isn't essential. <strong>Savings</strong> covers your emergency fund, retirement and extra debt payments. If your needs are higher than 50%, adjust the percentages above to fit your real life.</p>
<script>
const $=id=>document.getElementById(id),f=v=>v.toLocaleString(undefined,{style:'currency',currency:'USD'});
function calc(){const i=+$('inc').value||0,p=[+$('pn').value,+$('pw').value,+$('ps').value];
[['n',0],['w',1],['s',2]].forEach(([k,j])=>{$(k).textContent=f(i*p[j]/100);$(k+'y').textContent=f(i*p[j]/100*12)});
const t=p.reduce((a,b)=>a+b,0);$('warn').textContent=t!==100?`Your percentages add up to ${t}%, not 100%.`:''}
document.querySelectorAll('input').forEach(e=>e.addEventListener('input',calc));calc();
</script>""" + promo("budget")))

PAGES.append(page("debt-payoff-calculator", "Debt Payoff Calculator: Snowball vs Avalanche (Free) | " + SITE,
    "Free debt payoff calculator. Compare the debt snowball and debt avalanche methods, see your debt-free date and total interest saved.",
    """<h1>Debt Payoff Calculator</h1><p class="lead">Compare the <strong>snowball</strong> (smallest balance first) and <strong>avalanche</strong> (highest interest first) methods and see when you'll be debt-free.</p>
<div class="card"><div id="debts"></div><button class="x" id="add" type="button">+ Add debt</button>
<label for="extra">Extra payment per month on top of minimums ($)</label><input id="extra" type="number" min="0" value="200">
<button id="go" type="button">Calculate</button><div id="out" style="margin-top:16px"></div></div>
<h2>Snowball or avalanche?</h2><p>The <strong>avalanche</strong> method usually saves the most interest. The <strong>snowball</strong> method gives quick wins by clearing small debts first, which helps many people stay motivated. Either way, paying a fixed extra amount every month is what gets you out of debt.</p>
<script>
const D=document.getElementById('debts');
function row(n='',b='',r='',m=''){const d=document.createElement('div');d.className='debt-row';
d.innerHTML=`<div><label>Debt name</label><input value="${n}"></div><div><label>Balance $</label><input type="number" value="${b}"></div><div><label>Rate %</label><input type="number" step="any" value="${r}"></div><div><label>Min. payment $</label><input type="number" value="${m}"></div><button class="x" type="button" aria-label="Remove">✕</button>`;
d.querySelector('button').onclick=()=>d.remove();D.appendChild(d)}
row('Credit card',6500,22.9,160);row('Medical bill',1200,0,50);row('Car loan',9800,6.9,310);
document.getElementById('add').onclick=()=>row();
function sim(debts,extra,order){debts=debts.map(d=>({...d}));let month=0,interest=0;const budget=debts.reduce((a,d)=>a+d.min,0)+extra;
while(debts.some(d=>d.bal>0.005)&&month<600){month++;let pay=budget;
debts.forEach(d=>{if(d.bal>0){const i=d.bal*d.rate/1200;d.bal+=i;interest+=i}});
debts.filter(d=>d.bal>0).forEach(d=>{const p=Math.min(d.min,d.bal);d.bal-=p;pay-=p});
debts.filter(d=>d.bal>0).sort(order).forEach(d=>{const p=Math.min(pay,d.bal);d.bal-=p;pay-=p})}
return{month,interest}}
const f=v=>v.toLocaleString(undefined,{style:'currency',currency:'USD',maximumFractionDigits:0});
function when(m){const d=new Date();d.setMonth(d.getMonth()+m);return d.toLocaleDateString(undefined,{month:'long',year:'numeric'})}
document.getElementById('go').onclick=()=>{const debts=[...D.children].map(r=>{const v=[...r.querySelectorAll('input')].map(i=>i.value);return{name:v[0],bal:+v[1]||0,rate:+v[2]||0,min:+v[3]||0}}).filter(d=>d.bal>0);
const extra=+document.getElementById('extra').value||0;const out=document.getElementById('out');
if(!debts.length){out.textContent='Add at least one debt.';return}
const sn=sim(debts,extra,(a,b)=>a.bal-b.bal),av=sim(debts,extra,(a,b)=>b.rate-a.rate);
if(sn.month>=600){out.innerHTML='<p>With these payments the debt never gets paid off. Try a higher extra payment.</p>';return}
out.innerHTML=`<table><tr><th>Method</th><th>Debt-free in</th><th>Debt-free by</th><th>Total interest</th></tr>
<tr><td>Snowball</td><td>${sn.month} months</td><td>${when(sn.month)}</td><td>${f(sn.interest)}</td></tr>
<tr><td>Avalanche</td><td>${av.month} months</td><td>${when(av.month)}</td><td>${f(av.interest)}</td></tr></table>
<p class="result">Avalanche saves you ${f(Math.max(sn.interest-av.interest,0))} in interest.</p>`};
document.getElementById('go').click();
</script>""" + promo("budget")))

PAGES.append(page("savings-goal-calculator", "Savings Goal Calculator – How Much to Save per Month | " + SITE,
    "Free savings goal calculator: find out how much you need to save each month to reach your goal by a target date, with optional interest.",
    """<h1>Savings Goal Calculator</h1><p class="lead">Find out how much to put aside every month to reach your goal on time.</p>
<div class="card"><div class="row"><div><label for="g">Goal amount ($)</label><input id="g" type="number" value="6000"></div>
<div><label for="h">Already saved ($)</label><input id="h" type="number" value="500"></div>
<div><label for="m">Months to reach it</label><input id="m" type="number" min="1" value="12"></div>
<div><label for="r">Interest rate (APY %)</label><input id="r" type="number" step="any" value="4"></div></div>
<p>Save <span id="res" class="result"></span> per month <span id="wk" style="color:var(--muted)"></span></p></div>
<h2>Tips to reach your savings goal faster</h2><ul><li>Automate a transfer on payday so saving happens first.</li><li>Keep goal money in a separate high-yield savings account.</li><li>Use a sinking fund for each big expense (holidays, car repairs, travel).</li><li>Make it a game: try the free <a href="52-week-money-challenge.html">52 week money challenge</a> or the <a href="100-envelope-challenge.html">100 envelope challenge</a> tracker.</li></ul>
<script>
const $=id=>document.getElementById(id),f=v=>v.toLocaleString(undefined,{style:'currency',currency:'USD'});
function calc(){const g=+$('g').value||0,h=+$('h').value||0,n=Math.max(1,+$('m').value||1),r=(+$('r').value||0)/1200;
const need=g-h*Math.pow(1+r,n);let p=r>0?need*r/(Math.pow(1+r,n)-1):need/n;p=Math.max(p,0);
$('res').textContent=f(p);$('wk').textContent=`(about ${f(p*12/52)} per week)`}
document.querySelectorAll('input').forEach(e=>e.addEventListener('input',calc));calc();
</script>""" + promo("budget")))


# ---------- savings challenge trackers (SEO: high January demand) ----------
TRACKER_CSS = """<style>.wk{width:100%;border-collapse:collapse;font-size:15px}.wk th,.wk td{border-bottom:1px solid var(--line);padding:6px 4px;text-align:left}
.wk tr.done td{color:var(--muted);text-decoration:line-through}.wk input{width:20px;height:20px;margin:0}
.env{display:grid;grid-template-columns:repeat(10,1fr);gap:6px}.env button{aspect-ratio:1;margin:0;height:auto;width:100%;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink);font:inherit;font-size:clamp(11px,2.8vw,15px);font-weight:600;cursor:pointer;padding:0;min-width:0}
.env button.on{background:var(--acc);border-color:var(--acc);color:#fff}.stats{display:flex;flex-wrap:wrap;gap:4px 24px;margin:0 0 12px}.stats p{margin:0}
@media print{header,footer,.promo,.noprint{display:none}}</style>"""

PAGES.append(page("52-week-money-challenge", "52 Week Money Challenge 2027 – Free Interactive Tracker | " + SITE,
    "Free 52 week money challenge tracker for 2027 with real dates. Choose $1, $5, $10 or reverse, tick off each week and see your total. Save up to $13,780.",
    TRACKER_CSS + """<h1>52 Week Money Challenge 2027</h1><p class="lead">Save a little more every week. In week 1 you save $1, in week 2 $2, and so on: by the end of 2027 you have <strong>$1,378</strong>. Tick each week as you go; your progress is saved in this browser.</p>
<div class="card noprint"><label for="v">Challenge version</label><select id="v" style="width:100%;padding:10px;border:1px solid var(--line);border-radius:10px;font:inherit;background:var(--card);color:var(--ink)">
<option value="1">Classic $1 (total $1,378)</option><option value="r">Reverse $1: start big in January (total $1,378)</option><option value="5">$5 version (total $6,890)</option><option value="10">$10 version (total $13,780)</option></select>
<div class="stats"><p>Saved: <span id="saved" class="result"></span></p><p>Goal: <strong id="goal"></strong></p><p>Weeks done: <strong id="done"></strong>/52</p></div>
<button class="btn" onclick="window.print()" type="button">Print this tracker</button> <button class="btn alt" id="reset" type="button">Reset</button></div>
<div class="card"><table class="wk"><thead><tr><th></th><th>Week</th><th>Starts</th><th>Deposit</th><th>Total</th></tr></thead><tbody id="tb"></tbody></table></div>
<h2>How the 52 week challenge works</h2><ul><li>Each week you deposit the week number times the base amount ($1, $5 or $10).</li><li>The <strong>reverse</strong> version starts with the biggest deposit, when New Year motivation is high, and gets easier before the holidays.</li><li>Keep the money in a separate high-yield savings account so it also earns interest.</li></ul>
<script>
const $=id=>document.getElementById(id),f=v=>v.toLocaleString(undefined,{style:'currency',currency:'USD',maximumFractionDigits:0});
const start=new Date(2027,0,4),K='mf52';let st={};try{st=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
function save(){try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}}
function render(){const v=$('v').value,base=v==='r'?1:+v,done=st[v]||[];let tot=0,saved=0,rows='';
for(let w=1;w<=52;w++){const amt=(v==='r'?53-w:w)*base;tot+=amt;const d=new Date(start);d.setDate(d.getDate()+7*(w-1));const on=done.includes(w);if(on)saved+=amt;
rows+=`<tr class="${on?'done':''}"><td><input type="checkbox" data-w="${w}" ${on?'checked':''} aria-label="Week ${w} done"></td><td>${w}</td><td>${d.toLocaleDateString('en-US',{month:'short',day:'numeric'})}</td><td>${f(amt)}</td><td>${f(tot)}</td></tr>`}
$('tb').innerHTML=rows;$('saved').textContent=f(saved);$('goal').textContent=f(tot);$('done').textContent=done.length}
$('tb').addEventListener('change',e=>{const w=+e.target.dataset.w,v=$('v').value,a=st[v]||[];st[v]=e.target.checked?[...a,w]:a.filter(x=>x!==w);save();render()});
$('v').addEventListener('change',()=>{try{localStorage.setItem(K+'v',$('v').value)}catch(e){}render()});
$('reset').addEventListener('click',()=>{if(confirm('Clear all ticks for this version?')){st[$('v').value]=[];save();render()}});
try{const sv=localStorage.getItem(K+'v');if(sv)$('v').value=sv}catch(e){}render();
</script>""" + promo("savings")))

PAGES.append(page("100-envelope-challenge", "100 Envelope Challenge – Free Interactive Tracker ($5,050) | " + SITE,
    "Free 100 envelope challenge tracker: tap each envelope as you fill it, pick a random envelope for today and watch your total grow to $5,050.",
    TRACKER_CSS + """<h1>100 Envelope Challenge</h1><p class="lead">Number 100 envelopes from $1 to $100. Fill one envelope with its amount every day (or every few days) in any order. When all are full you have saved <strong>$5,050</strong>. Your progress is saved in this browser.</p>
<div class="card noprint"><div class="stats"><p>Saved: <span id="saved" class="result"></span></p><p>Left: <strong id="left"></strong></p><p>Envelopes: <strong id="cnt"></strong>/100</p></div>
<button class="btn" id="pick" type="button">Pick a random envelope</button> <button class="btn alt" onclick="window.print()" type="button">Print</button> <button class="btn alt" id="reset" type="button">Reset</button>
<p id="msg" style="font-weight:600;min-height:1.5em"></p></div>
<div class="card"><div class="env" id="grid"></div></div>
<h2>Tips for the 100 envelope challenge</h2><ul><li>Doing one envelope a day takes 100 days. Two a week takes about a year and is gentler on a budget.</li><li>On tight weeks, pick small numbers; on payday, pick big ones.</li><li>Prefer digital? Move the amount to a savings account and just tap the envelope here.</li></ul>
<script>
const $=id=>document.getElementById(id),f=v=>v.toLocaleString(undefined,{style:'currency',currency:'USD',maximumFractionDigits:0});
const K='mf100';let on=[];try{on=JSON.parse(localStorage.getItem(K)||'[]')}catch(e){}
function save(){try{localStorage.setItem(K,JSON.stringify(on))}catch(e){}}
function render(){let h='';for(let i=1;i<=100;i++)h+=`<button type="button" data-n="${i}" class="${on.includes(i)?'on':''}" aria-pressed="${on.includes(i)}">${i}</button>`;
$('grid').innerHTML=h;const s=on.reduce((a,b)=>a+b,0);$('saved').textContent=f(s);$('left').textContent=f(5050-s);$('cnt').textContent=on.length}
$('grid').addEventListener('click',e=>{const n=+e.target.dataset.n;if(!n)return;on=on.includes(n)?on.filter(x=>x!==n):[...on,n];save();render()});
$('pick').addEventListener('click',()=>{const free=[];for(let i=1;i<=100;i++)if(!on.includes(i))free.push(i);
$('msg').textContent=free.length?`Today: envelope #${free[Math.floor(Math.random()*free.length)]}`:'All 100 envelopes are full. Congratulations!'});
$('reset').addEventListener('click',()=>{if(confirm('Clear all envelopes?')){on=[];save();render()}});render();
</script>""" + promo("savings")))


# 404 (served by GitHub Pages for unknown URLs; not in the sitemap)
page("404", "Page not found | " + SITE, "This page does not exist.",
     """<h1>Page not found</h1><p class="lead">That page doesn't exist (or moved). Try one of our free tools:</p>
<div class="grid"><a class="card" href="printable-calendar-2027.html"><h3>2027 Printable Calendar</h3></a>
<a class="card" href="52-week-money-challenge.html"><h3>52 Week Money Challenge</h3></a>
<a class="card" href="budget-calculator.html"><h3>Budget Calculator</h3></a>
<a class="card" href="calendario-2027-para-imprimir.html"><h3>Calendario 2027 en español</h3></a></div>""" + shop_section())
_p404 = os.path.join(OUT, "404.html")  # served at any depth: make relative links resolve from the root
with open(_p404) as _f:
    _h = _f.read().replace("<head>", f'<head><base href="{BASE}"><meta name="robots" content="noindex">', 1)
with open(_p404, "w") as _f:
    _f.write(_h)


# ---------- Spanish pages (idea I10) ----------
def promo_es():
    if SHOP["agenda_es_kdp"]:
        cta = f'<a class="btn" href="{SHOP["agenda_es_kdp"]}" rel="noopener">Ver la agenda en Amazon</a>'
    else:
        cta = '<p style="font-size:14px;color:var(--muted);margin:0">Muy pronto en Amazon (EE. UU., México y España).</p>'
    return ('<div class="card promo"><h3 style="margin-top:0">Agenda 2027 en español, impresa</h3>'
            '<p>La Agenda 2027 de MusaFiore tiene 100 páginas en tamaño carta: metas del año, finanzas, 12 calendarios '
            'mensuales, plan y presupuesto de cada mes, registro de hábitos y 53 páginas semanales. Semana de lunes a domingo.</p>'
            f'{cta}</div>')


ES_FMT = "const f=v=>'$'+Math.round(v).toLocaleString('es-MX');"

PAGES.append(page("calendario-2027-para-imprimir", "Calendario 2027 para imprimir gratis (PDF) | " + SITE,
    "Descarga gratis el calendario 2027 en PDF para imprimir: año completo y los 12 meses, semana de lunes a domingo, en español. Versión en color y en blanco y negro.",
    """<h1>Calendario 2027 para imprimir</h1><p class="lead">Un calendario 2027 limpio y minimalista, en español, para imprimir en casa. 13 páginas: el año de un vistazo y una página grande para cada mes.</p>
<div class="card"><h3 style="margin-top:0">Descarga gratis (PDF, tamaño carta; también imprime en A4)</h3>
<a class="btn" href="downloads/calendario-2027-verde.pdf" download>Versión verde salvia</a>
<a class="btn alt" href="downloads/calendario-2027-gris.pdf" download>Versión gris (ahorra tinta)</a>
<p style="font-size:14px;color:var(--muted)">Gratis para uso personal. La semana empieza el lunes. Fines de semana sombreados y número de semana en cada fila.</p></div>
<h2>Qué incluye</h2><ul><li>2027 de un vistazo en una sola página</li><li>12 calendarios mensuales con cuadros grandes para escribir</li><li>Espacio de notas y prioridades en cada mes</li></ul>
<h2>Meses sueltos</h2><p>""" + " · ".join(f'<a href="calendario-{n.lower()}-2027.html">{n} 2027</a>' for n in ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]) + """</p>
<h2>Cómo imprimirlo</h2><p>Abre el PDF y elige <strong>Tamaño real</strong> (o "Ajustar a la página" si usas papel A4). Puedes imprimir solo los meses que necesites.</p>
<h2>Más herramientas gratis</h2><p><a href="reto-52-semanas.html">Reto de ahorro de 52 semanas</a> · <a href="reto-100-sobres.html">Reto de los 100 sobres</a></p>""" + promo_es(), lang="es"))

PAGES.append(page("reto-52-semanas", "Reto de ahorro 52 semanas 2027: tabla interactiva gratis | " + SITE,
    "Reto de ahorro de 52 semanas 2027 con fechas reales: elige el monto (1, 5, 10, 20, 50 o 100), marca cada semana y mira cuánto llevas ahorrado. Gratis.",
    TRACKER_CSS + """<h1>Reto de ahorro de 52 semanas 2027</h1><p class="lead">Cada semana ahorras un poco más: la semana 1 ahorras 1 vez el monto base, la semana 2 lo ahorras 2 veces, y así hasta la semana 52. Con base 10 terminas el año con <strong>$13,780</strong>. Tu avance se guarda en este navegador.</p>
<div class="card noprint"><div class="row"><div><label for="b">Monto base</label><select id="b"><option>1</option><option>5</option><option selected>10</option><option>20</option><option>50</option><option>100</option></select></div>
<div><label for="o">Orden</label><select id="o"><option value="n">Normal (de menos a más)</option><option value="r">Inverso (de más a menos)</option></select></div></div>
<div class="stats"><p>Ahorrado: <span id="saved" class="result"></span></p><p>Meta: <strong id="goal"></strong></p><p>Semanas: <strong id="done"></strong>/52</p></div>
<button class="btn" onclick="window.print()" type="button">Imprimir tabla</button> <button class="btn alt" id="reset" type="button">Reiniciar</button></div>
<div class="card"><table class="wk"><thead><tr><th></th><th>Semana</th><th>Inicio</th><th>Depósito</th><th>Total</th></tr></thead><tbody id="tb"></tbody></table></div>
<h2>Cómo funciona el reto de 52 semanas</h2><ul><li>Cada semana depositas el número de la semana multiplicado por el monto base.</li><li>El orden <strong>inverso</strong> empieza con el depósito más grande, cuando la motivación de año nuevo está alta, y se hace más fácil antes de fin de año.</li><li>Guarda el dinero en una cuenta de ahorro aparte para no gastarlo.</li></ul>
<script>
const $=id=>document.getElementById(id);""" + ES_FMT + """
const start=new Date(2027,0,4),K='mf52es';let st={};try{st=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
function save(){try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}}
const key=()=>$('b').value+$('o').value;
function render(){const base=+$('b').value,rev=$('o').value==='r',done=st[key()]||[];let tot=0,saved=0,rows='';
for(let w=1;w<=52;w++){const amt=(rev?53-w:w)*base;tot+=amt;const d=new Date(start);d.setDate(d.getDate()+7*(w-1));const on=done.includes(w);if(on)saved+=amt;
rows+=`<tr class="${on?'done':''}"><td><input type="checkbox" data-w="${w}" ${on?'checked':''} aria-label="Semana ${w} lista"></td><td>${w}</td><td>${d.toLocaleDateString('es-ES',{day:'numeric',month:'short'})}</td><td>${f(amt)}</td><td>${f(tot)}</td></tr>`}
$('tb').innerHTML=rows;$('saved').textContent=f(saved);$('goal').textContent=f(tot);$('done').textContent=done.length}
$('tb').addEventListener('change',e=>{const w=+e.target.dataset.w,k=key(),a=st[k]||[];st[k]=e.target.checked?[...a,w]:a.filter(x=>x!==w);save();render()});
['b','o'].forEach(id=>$(id).addEventListener('change',()=>{try{localStorage.setItem(K+'v',$('b').value+'|'+$('o').value)}catch(e){}render()}));
$('reset').addEventListener('click',()=>{if(confirm('¿Borrar todas las semanas marcadas?')){st[key()]=[];save();render()}});
try{const sv=(localStorage.getItem(K+'v')||'').split('|');if(sv.length===2){$('b').value=sv[0];$('o').value=sv[1]}}catch(e){}render();
</script>""" + promo_es(), lang="es"))

PAGES.append(page("reto-100-sobres", "Reto de los 100 sobres: tabla interactiva gratis | " + SITE,
    "Reto de ahorro de los 100 sobres: marca cada sobre al llenarlo, elige uno al azar para hoy y mira tu total. Con base 1 ahorras 5,050; con base 10, 50,500.",
    TRACKER_CSS + """<h1>Reto de los 100 sobres</h1><p class="lead">Numera 100 sobres del 1 al 100. Cada día (o cada pocos días) llenas un sobre con su número multiplicado por el monto base, en el orden que quieras. Con base 1 ahorras <strong>$5,050</strong>; con base 10, <strong>$50,500</strong>. Tu avance se guarda en este navegador.</p>
<div class="card noprint"><label for="b">Monto base</label><select id="b"><option>1</option><option>5</option><option>10</option><option>20</option></select>
<div class="stats"><p>Ahorrado: <span id="saved" class="result"></span></p><p>Falta: <strong id="left"></strong></p><p>Sobres: <strong id="cnt"></strong>/100</p></div>
<button class="btn" id="pick" type="button">Elegir un sobre al azar</button> <button class="btn alt" onclick="window.print()" type="button">Imprimir</button> <button class="btn alt" id="reset" type="button">Reiniciar</button>
<p id="msg" style="font-weight:600;min-height:1.5em"></p></div>
<div class="card"><div class="env" id="grid"></div></div>
<h2>Consejos para el reto de los 100 sobres</h2><ul><li>Un sobre al día toma 100 días; dos por semana, cerca de un año.</li><li>Las semanas difíciles, elige números chicos; el día de pago, los grandes.</li><li>¿Prefieres lo digital? Transfiere el monto a tu cuenta de ahorro y marca el sobre aquí.</li></ul>
<script>
const $=id=>document.getElementById(id);""" + ES_FMT + """
const K='mf100es';let on=[];try{on=JSON.parse(localStorage.getItem(K)||'[]')}catch(e){}
try{const b=localStorage.getItem(K+'b');if(b)$('b').value=b}catch(e){}
function save(){try{localStorage.setItem(K,JSON.stringify(on));localStorage.setItem(K+'b',$('b').value)}catch(e){}}
function render(){const b=+$('b').value;let h='';for(let i=1;i<=100;i++)h+=`<button type="button" data-n="${i}" class="${on.includes(i)?'on':''}" aria-pressed="${on.includes(i)}">${i}</button>`;
$('grid').innerHTML=h;const s=on.reduce((a,c)=>a+c,0)*b;$('saved').textContent=f(s);$('left').textContent=f(5050*b-s);$('cnt').textContent=on.length}
$('grid').addEventListener('click',e=>{const n=+e.target.dataset.n;if(!n)return;on=on.includes(n)?on.filter(x=>x!==n):[...on,n];save();render()});
$('b').addEventListener('change',()=>{save();render()});
$('pick').addEventListener('click',()=>{const free=[];for(let i=1;i<=100;i++)if(!on.includes(i))free.push(i);
if(!free.length){$('msg').textContent='¡Llenaste los 100 sobres! Felicitaciones.';return}const n=free[Math.floor(Math.random()*free.length)];
$('msg').textContent=`Hoy: sobre n.º ${n} (${f(n*+$('b').value)})`});
$('reset').addEventListener('click',()=>{if(confirm('¿Borrar todos los sobres?')){on=[];save();render()}});render();
</script>""" + promo_es(), lang="es"))


# ---------- monthly calendar pages (SEO: "<month> 2027 calendar") ----------
import calendar as _cal
import datetime as _dt

_cal.setfirstweekday(_cal.SUNDAY)  # US readers expect Sunday-first in HTML view


def _nth(year, month, weekday, n):
    d = _dt.date(year, month, 1)
    d += _dt.timedelta(days=(weekday - d.weekday()) % 7)
    if n > 0:
        return d + _dt.timedelta(weeks=n - 1)
    last = _dt.date(year, month, _cal.monthrange(year, month)[1])
    return last - _dt.timedelta(days=(last.weekday() - weekday) % 7)


def _easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mo = (h + l - 7 * m + 114) // 31
    return _dt.date(y, mo, ((h + l - 7 * m + 114) % 31) + 1)


Y = 2027
HOLIDAYS = {
    _dt.date(Y, 1, 1): "New Year's Day", _nth(Y, 1, 0, 3): "Martin Luther King Jr. Day",
    _dt.date(Y, 2, 14): "Valentine's Day", _nth(Y, 2, 0, 3): "Presidents' Day",
    _dt.date(Y, 3, 17): "St. Patrick's Day", _easter(Y): "Easter Sunday",
    _nth(Y, 5, 6, 2): "Mother's Day", _nth(Y, 5, 0, -1): "Memorial Day",
    _dt.date(Y, 6, 19): "Juneteenth", _nth(Y, 6, 6, 3): "Father's Day",
    _dt.date(Y, 7, 4): "Independence Day", _nth(Y, 9, 0, 1): "Labor Day",
    _nth(Y, 10, 0, 2): "Columbus / Indigenous Peoples' Day", _dt.date(Y, 10, 31): "Halloween",
    _dt.date(Y, 11, 11): "Veterans Day", _nth(Y, 11, 3, 4): "Thanksgiving",
    _dt.date(Y, 12, 24): "Christmas Eve", _dt.date(Y, 12, 25): "Christmas Day", _dt.date(Y, 12, 31): "New Year's Eve",
}
MONTH_NAMES = list(_cal.month_name)[1:]
MONTH_CSS = """<style>.cal{table-layout:fixed}.cal th{text-align:center;color:var(--muted);font-size:13px}.cal td{height:64px;vertical-align:top;border:1px solid var(--line);font-weight:600;padding:6px}
.cal td.h{background:color-mix(in srgb,var(--acc2) 18%,transparent)}.cal small{display:block;overflow-wrap:anywhere;font-weight:400;font-size:11px;line-height:1.2;color:var(--acc2)}
.months{display:flex;flex-wrap:wrap;gap:8px}.months a{padding:6px 10px;border:1px solid var(--line);border-radius:8px;text-decoration:none;font-size:14px}
@media (max-width:520px){.cal small{display:none}.cal td{height:52px}}</style>"""


def month_page(m):
    name = MONTH_NAMES[m - 1]
    slug = f"{name.lower()}-2027-calendar"
    rows = []
    for week in _cal.monthcalendar(Y, m):
        cells = []
        for d in week:
            if not d:
                cells.append("<td></td>")
                continue
            h = HOLIDAYS.get(_dt.date(Y, m, d))
            cells.append(f'<td class="h">{d}<small>{h}</small></td>' if h else f"<td>{d}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    hol = [f"<li><strong>{d:%A, %B %-d}</strong>: {n}</li>" for d, n in sorted(HOLIDAYS.items()) if d.month == m]
    hol_html = ("<h2>Holidays &amp; observances in " + name + " 2027 (US)</h2><ul>" + "".join(hol) + "</ul>") if hol else ""
    prev_m, next_m = MONTH_NAMES[(m - 2) % 12], MONTH_NAMES[m % 12]
    nav = '<div class="months">' + "".join(
        f'<a href="{n.lower()}-2027-calendar.html">{n[:3]}</a>' for n in MONTH_NAMES) + "</div>"
    body = f"""{MONTH_CSS}<h1>{name} 2027 Calendar</h1>
<p class="lead">Free printable {name} 2027 calendar with US holidays. Download the PDF or view it below.</p>
<div class="card"><a class="btn" href="downloads/{name.lower()}-2027-calendar.pdf" download>Download {name} 2027 PDF</a>
<a class="btn alt" href="printable-calendar-2027.html">Full 2027 calendar (all months)</a></div>
<table class="cal"><tr>{''.join(f'<th>{d}</th>' for d in ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'])}</tr>{''.join(rows)}</table>
<p style="font-size:14px;color:var(--muted)">{name} 2027 has {_cal.monthrange(Y, m)[1]} days and starts on a {_dt.date(Y, m, 1):%A}. The PDF version uses a Monday start with large writing boxes.</p>
{hol_html}<h2>Other months</h2>{nav}
<p><a href="{prev_m.lower()}-2027-calendar.html">← {prev_m} 2027</a> · <a href="{next_m.lower()}-2027-calendar.html">{next_m} 2027 →</a></p>""" + promo("planner")
    return page(slug, f"{name} 2027 Calendar – Free Printable PDF with Holidays | {SITE}",
                f"Free printable {name} 2027 calendar with US holidays. Download a clean PDF (US Letter, prints on A4) or view the {name} 2027 calendar online.",
                body)


PAGES.append(page("habit-tracker-2027", "Free Printable Habit Tracker 2027 (PDF, 12 Months) | " + SITE,
    "Free printable 2027 habit tracker: 12 monthly pages, 15 habits x 31 days, plus mood and monthly wins. Clean minimalist PDF, US Letter (prints on A4).",
    """<h1>Free Printable Habit Tracker 2027</h1><p class="lead">Track up to 15 habits every day of 2027. One page per month, with the dates already in place and space for your mood and monthly wins.</p>
<div class="card"><h3 style="margin-top:0">Download (PDF, 12 pages, US Letter; prints on A4)</h3>
<a class="btn" href="downloads/2027-habit-tracker.pdf" download>Download the 2027 habit tracker</a>
<p style="font-size:14px;color:var(--muted)">Free for personal use. Weekends are highlighted so you can spot patterns.</p></div>
<h2>How to use a habit tracker</h2><ul><li>Write one habit per row: drink water, walk 20 minutes, read 10 pages, no-spend day…</li><li>Color in the square for every day you do it. Don't break the chain!</li><li>At the end of the month, note your mood and wins, then choose what to keep for next month.</li><li>Start small: 3 to 5 habits are easier to keep than 15.</li></ul>
<h2>Habit ideas for 2027</h2><p><strong>Health:</strong> water, steps, stretch, sleep by 11. <strong>Money:</strong> log spending, no-spend day, save $5 (try the <a href="52-week-money-challenge.html">52 week money challenge</a>). <strong>Mind:</strong> read, journal, no phone in bed.</p>""" + promo("planner")))

PAGES.append(page("registro-de-habitos-2027", "Registro de hábitos 2027 para imprimir gratis (PDF) | " + SITE,
    "Registro de hábitos 2027 gratis para imprimir: 12 páginas mensuales, 15 hábitos por 31 días, con ánimo y logros del mes. PDF tamaño carta (sirve en A4).",
    """<h1>Registro de hábitos 2027 para imprimir</h1><p class="lead">Lleva el control de hasta 15 hábitos cada día de 2027. Una página por mes, con los días ya numerados y espacio para tu ánimo y tus logros.</p>
<div class="card"><h3 style="margin-top:0">Descarga gratis (PDF, 12 páginas, tamaño carta; sirve en A4)</h3>
<a class="btn" href="downloads/registro-de-habitos-2027.pdf" download>Descargar el registro de hábitos 2027</a>
<p style="font-size:14px;color:var(--muted)">Gratis para uso personal. Los fines de semana están destacados.</p></div>
<h2>Cómo usar un registro de hábitos</h2><ul><li>Escribe un hábito por fila: tomar agua, caminar 20 minutos, leer 10 páginas, día sin gastos…</li><li>Colorea el cuadro de cada día que lo cumplas. ¡No rompas la cadena!</li><li>Al final del mes, anota tu ánimo y tus logros, y decide qué hábitos mantener.</li><li>Empieza con 3 a 5 hábitos: es más fácil sostenerlos.</li></ul>
<p>Más herramientas gratis: <a href="calendario-2027-para-imprimir.html">calendario 2027</a> · <a href="reto-52-semanas.html">reto de 52 semanas</a> · <a href="reto-100-sobres.html">reto de los 100 sobres</a></p>""" + promo_es(), lang="es"))

PAGES.append(page("monthly-budget-worksheet", "Free Printable Monthly Budget Worksheet (PDF) | " + SITE,
    "Free printable monthly budget worksheet: budget vs actual for 19 categories, expense tracker and monthly review with no-spend days. Undated PDF, reuse every month.",
    """<h1>Free Printable Monthly Budget Worksheet</h1><p class="lead">A simple 3-page budget worksheet you can print every month: plan it, track it, review it.</p>
<div class="card"><h3 style="margin-top:0">Download (PDF, 3 pages, undated, US Letter; prints on A4)</h3>
<a class="btn" href="downloads/monthly-budget-worksheet.pdf" download>Download the budget worksheet</a>
<p style="font-size:14px;color:var(--muted)">Free for personal use. Print as many copies as you need.</p></div>
<h2>What's inside</h2><ul><li><strong>Monthly budget:</strong> income, summary and budget vs actual for 19 expense categories.</li><li><strong>Expense tracker:</strong> log every purchase with date, category and payment method.</li><li><strong>Monthly review:</strong> wins, where you overspent, spending by week and a no-spend day challenge.</li></ul>
<h2>How to fill it in</h2><ol><li>Write your expected take-home income. Not sure how to split it? Try the free <a href="budget-calculator.html">50/30/20 budget calculator</a>.</li><li>Give every category a budget before the month starts.</li><li>Log expenses as you go, then fill in the Actual column at month end.</li><li>Use the review page to decide what to change next month.</li></ol>""" + promo("budget")))

PAGES.append(page("presupuesto-mensual-para-imprimir", "Plantilla de presupuesto mensual para imprimir gratis (PDF) | " + SITE,
    "Plantilla de presupuesto mensual gratis para imprimir: presupuesto vs. real en 19 categorías, registro de gastos y revisión del mes con días sin gastos. PDF sin fecha.",
    """<h1>Presupuesto mensual para imprimir</h1><p class="lead">Una plantilla de presupuesto de 3 páginas para imprimir cada mes: planifica, registra y revisa.</p>
<div class="card"><h3 style="margin-top:0">Descarga gratis (PDF, 3 páginas, sin fecha, tamaño carta; sirve en A4)</h3>
<a class="btn" href="downloads/presupuesto-mensual-para-imprimir.pdf" download>Descargar la plantilla de presupuesto</a>
<p style="font-size:14px;color:var(--muted)">Gratis para uso personal. Imprime todas las copias que necesites.</p></div>
<h2>Qué incluye</h2><ul><li><strong>Presupuesto mensual:</strong> ingresos, resumen y presupuesto vs. real en 19 categorías de gasto.</li><li><strong>Registro de gastos:</strong> anota cada compra con fecha, categoría y forma de pago.</li><li><strong>Revisión del mes:</strong> logros, dónde gastaste de más, gasto por semana y reto de días sin gastos.</li></ul>
<h2>Cómo completarla</h2><ol><li>Anota tus ingresos del mes.</li><li>Asigna un presupuesto a cada categoría antes de que empiece el mes.</li><li>Registra tus gastos día a día y completa la columna "Real" a fin de mes.</li><li>En la revisión, decide qué vas a cambiar el próximo mes.</li></ol>
<p>Más herramientas gratis: <a href="reto-52-semanas.html">reto de 52 semanas</a> · <a href="reto-100-sobres.html">reto de los 100 sobres</a> · <a href="registro-de-habitos-2027.html">registro de hábitos 2027</a></p>""" + promo_es(), lang="es"))

# ---------- Spanish monthly pages (SEO: "calendario <mes> 2027") ----------
MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre",
         "Octubre", "Noviembre", "Diciembre"]
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
_E = _easter(Y)
FERIADOS = {}  # date -> list of "name (countries)"
for _d, _n in [
    (_dt.date(Y, 1, 1), "Año Nuevo"), (_dt.date(Y, 1, 6), "Día de Reyes"),
    (_nth(Y, 2, 0, 1), "Día de la Constitución (MX)"), (_dt.date(Y, 2, 14), "San Valentín"),
    (_nth(Y, 3, 0, 3), "Natalicio de Benito Juárez (MX)"),
    (_E - _dt.timedelta(days=3), "Jueves Santo"), (_E - _dt.timedelta(days=2), "Viernes Santo"),
    (_E, "Domingo de Pascua"), (_dt.date(Y, 5, 1), "Día del Trabajo"),
    (_nth(Y, 5, 6, 1), "Día de la Madre (ES)"), (_dt.date(Y, 5, 10), "Día de las Madres (MX)"),
    (_nth(Y, 5, 6, 2), "Día de la Madre (CL, EE. UU.)"), (_dt.date(Y, 5, 21), "Día de las Glorias Navales (CL)"),
    (_dt.date(Y, 7, 16), "Virgen del Carmen (CL)"), (_dt.date(Y, 8, 15), "Asunción de la Virgen (ES, CL)"),
    (_dt.date(Y, 9, 16), "Día de la Independencia (MX)"), (_dt.date(Y, 9, 18), "Fiestas Patrias (CL)"),
    (_dt.date(Y, 9, 19), "Día de las Glorias del Ejército (CL)"), (_dt.date(Y, 10, 12), "Fiesta Nacional (ES)"),
    (_dt.date(Y, 11, 1), "Todos los Santos (ES, CL)"), (_dt.date(Y, 11, 2), "Día de Muertos (MX)"),
    (_nth(Y, 11, 0, 3), "Día de la Revolución (MX)"), (_dt.date(Y, 12, 6), "Día de la Constitución (ES)"),
    (_dt.date(Y, 12, 8), "Inmaculada Concepción (ES, CL)"), (_dt.date(Y, 12, 12), "Virgen de Guadalupe (MX)"),
    (_dt.date(Y, 12, 24), "Nochebuena"), (_dt.date(Y, 12, 25), "Navidad"), (_dt.date(Y, 12, 31), "Nochevieja"),
]:
    FERIADOS.setdefault(_d, []).append(_n)


def mes_page(m):
    name = MESES[m - 1]
    low = name.lower()
    rows = []
    for week in _cal.Calendar(firstweekday=0).monthdayscalendar(Y, m):
        cells = []
        for d in week:
            if not d:
                cells.append("<td></td>")
                continue
            h = FERIADOS.get(_dt.date(Y, m, d))
            cells.append(f'<td class="h">{d}<small>{h[0]}</small></td>' if h else f"<td>{d}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    fer = [f"<li><strong>{DIAS[d.weekday()].capitalize()} {d.day} de {low}</strong>: {', '.join(n)}</li>"
           for d, n in sorted(FERIADOS.items()) if d.month == m]
    fer_html = (f"<h2>Feriados y fechas especiales de {low} 2027</h2><ul>" + "".join(fer) + "</ul>"
                '<p style="font-size:14px;color:var(--muted)">MX: México · ES: España · CL: Chile. Sin indicación: '
                'se celebra en la mayoría de los países hispanohablantes. Confirma los feriados oficiales de tu país.</p>') if fer else ""
    prev_m, next_m = MESES[(m - 2) % 12], MESES[m % 12]
    nav = '<div class="months">' + "".join(
        f'<a href="calendario-{n.lower()}-2027.html">{n[:3]}</a>' for n in MESES) + "</div>"
    first = DIAS[_dt.date(Y, m, 1).weekday()]
    body = f"""{MONTH_CSS}<h1>Calendario {low} 2027</h1>
<p class="lead">Calendario de {low} 2027 para imprimir gratis, con feriados y fechas especiales. Descarga el PDF o míralo aquí.</p>
<div class="card"><a class="btn" href="downloads/calendario-{low}-2027.pdf" download>Descargar {name} 2027 en PDF</a>
<a class="btn alt" href="calendario-2027-para-imprimir.html">Calendario 2027 completo</a></div>
<table class="cal"><tr>{''.join(f'<th>{d}</th>' for d in ['Lun','Mar','Mié','Jue','Vie','Sáb','Dom'])}</tr>{''.join(rows)}</table>
<p style="font-size:14px;color:var(--muted)">{name} 2027 tiene {_cal.monthrange(Y, m)[1]} días y empieza un {first}. El PDF tiene la semana de lunes a domingo y cuadros grandes para escribir.</p>
{fer_html}<h2>Otros meses</h2>{nav}
<p><a href="calendario-{prev_m.lower()}-2027.html">← {prev_m} 2027</a> · <a href="calendario-{next_m.lower()}-2027.html">{next_m} 2027 →</a></p>
<p>Herramientas gratis: <a href="reto-52-semanas.html">reto de ahorro de 52 semanas</a> · <a href="reto-100-sobres.html">reto de los 100 sobres</a> · <a href="registro-de-habitos-2027.html">registro de hábitos 2027</a> · <a href="presupuesto-mensual-para-imprimir.html">presupuesto mensual</a></p>""" + promo_es()
    return page(f"calendario-{low}-2027", f"Calendario {low} 2027 para imprimir (PDF) con feriados | {SITE}",
                f"Calendario de {low} 2027 para imprimir gratis en PDF, semana de lunes a domingo, con feriados de México, España y Chile.",
                body, lang="es")


for _m in range(1, 13):
    ALT[f"{MONTH_NAMES[_m - 1].lower()}-2027-calendar"] = f"calendario-{MESES[_m - 1].lower()}-2027"
    ALT[f"calendario-{MESES[_m - 1].lower()}-2027"] = f"{MONTH_NAMES[_m - 1].lower()}-2027-calendar"
for _m in range(1, 13):
    PAGES.append(mes_page(_m))

for _m in range(1, 13):
    PAGES.append(month_page(_m))


FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#7D9A86"/>'
           '<path d="M14 50V30a18 18 0 0 1 36 0v20" fill="none" stroke="#FBF8F3" stroke-width="7"/>'
           '</svg>')


def og_image(path):
    """1200x630 social / rich-pin preview card."""
    from PIL import Image, ImageDraw, ImageFont
    fd = "/usr/share/fonts/truetype/crosextra/"
    im = Image.new("RGB", (1200, 630), "#F6F1EA")
    d = ImageDraw.Draw(im)
    for i, c in enumerate(["#A85A3C", "#C9825F", "#E2B8A6", "#F6F1EA"]):  # boho rainbow
        r = 230 - i * 50
        d.ellipse([930 - r, 560 - r, 930 + r, 560 + r], fill=c)
    d.rectangle([0, 560, 1200, 630], fill="#7D9A86")
    d.text((80, 190), SITE, font=ImageFont.truetype(fd + "Caladea-Bold.ttf", 110), fill="#2F3A33")
    d.text((84, 330), "Free 2027 calendars, savings challenges", font=ImageFont.truetype(fd + "Carlito-Regular.ttf", 44), fill="#2F3A33")
    d.text((84, 385), "and money calculators", font=ImageFont.truetype(fd + "Carlito-Regular.ttf", 44), fill="#2F3A33")
    d.text((84, 575), "musafiore.com", font=ImageFont.truetype(fd + "Caladea-Italic.ttf", 36), fill="#FBF8F3")
    im.save(path, quality=88)


def main():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "favicon.svg"), "w") as f:
        f.write(FAVICON)
    og_image(os.path.join(OUT, "og.jpg"))
    with open(os.path.join(OUT, "style.css"), "w") as f:
        f.write(CSS)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u in PAGES:
            f.write(f"  <url><loc>{u}</loc></url>\n")
        f.write("</urlset>\n")
    print("site written to", os.path.abspath(OUT), len(PAGES), "pages")


if __name__ == "__main__":
    main()
