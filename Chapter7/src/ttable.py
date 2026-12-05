"""Table F (Student's t distribution) as a two-page A4 reference: page 1 the full table, page 2 how to read it.
Every value is computed from the t distribution in calc7.py and matches Bluman's Table F.
Run: python3 ttable.py && node ttable.js"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from calc7 import tcrit, qt, tpdf

OUT_HTML = "/home/user/STAT2101/Chapter7/html/t-Table.html"
CONF = (80, 90, 95, 98, 99)
ONE = ("0.10", "0.05", "0.025", "0.01", "0.005")
TWO = ("0.20", "0.10", "0.05", "0.02", "0.01")
DFS = list(range(1, 31)) + [32, 34, 36, 38, 40, 45, 50, 55, 60, 65, 70, 75, 80, 90, 100, 500, 1000]
ZROW = ("1.282", "1.645", "1.960", "2.326", "2.576")
# cells used in the Chapter 7 lecture examples: (d.f., confidence) -> label
USED = {(21, 95): "Ex 7-5", (11, 95): "Ex 7-6", (6, 99): "Ex 7-7", (14, 90): "Exe 5"}

def L(s):
    """keep a Latin/math run left-to-right inside Arabic text"""
    return f'<span dir="ltr" class="ltr">{s}</span>'

# ------------------------------------------------------------------ SVG
def curve(x0, x1, w, h, df, xmin=-4, xmax=4, top=None):
    top = top or tpdf(0, df) if df else 0.3989
    def X(x): return x0 + (x - xmin) / (xmax - xmin) * (x1 - x0)
    def Y(x):
        y = tpdf(x, df) if df else math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
        return h - y / top * (h - 4)
    return X, Y

def path(X, Y, a, b, n=120, close=False, base=None):
    pts = [(X(a + (b - a) * i / n), Y(a + (b - a) * i / n)) for i in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    if close:
        d = f"M{pts[0][0]:.1f},{base:.1f} L" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f" L{pts[-1][0]:.1f},{base:.1f} Z"
    return d

def icon(kind, col, wash):
    """small curve: kind = ci | one | two"""
    W, H = 150, 50; df = 8; top = tpdf(0, df)
    X, Y = curve(4, W - 4, W, H, df, top=top)
    c = 1.86
    sh = []
    if kind == "ci":
        sh.append(path(X, Y, -c, c, close=True, base=H))
    elif kind == "one":
        sh.append(path(X, Y, c, 4, close=True, base=H))
    else:
        sh.append(path(X, Y, -4, -c, close=True, base=H)); sh.append(path(X, Y, c, 4, close=True, base=H))
    fills = "".join(f'<path d="{d}" fill="{col}" fill-opacity=".85"/>' for d in sh)
    lab = ""
    if kind == "ci":
        lab = f'<text x="{W/2}" y="{H-12}" text-anchor="middle" class="ic-t" fill="#fff">C</text>'
        lab += f'<text x="{X(-c):.1f}" y="{H+11}" text-anchor="middle" class="ic-s">−t</text><text x="{X(c):.1f}" y="{H+11}" text-anchor="middle" class="ic-s">t</text>'
    elif kind == "one":
        lab = f'<text x="{X(2.85):.1f}" y="{H-14}" text-anchor="middle" class="ic-t" fill="{col}">α</text>'
        lab += f'<text x="{X(c):.1f}" y="{H+11}" text-anchor="middle" class="ic-s">t</text>'
    else:
        lab = f'<text x="{X(-2.95):.1f}" y="{H-14}" text-anchor="middle" class="ic-t" fill="{col}">α/2</text><text x="{X(2.95):.1f}" y="{H-14}" text-anchor="middle" class="ic-t" fill="{col}">α/2</text>'
        lab += f'<text x="{X(-c):.1f}" y="{H+11}" text-anchor="middle" class="ic-s">−t</text><text x="{X(c):.1f}" y="{H+11}" text-anchor="middle" class="ic-s">t</text>'
    return (f'<svg viewBox="0 -2 {W} {H+14}" class="icon">{fills}'
            f'<path d="{path(X, Y, -4, 4)}" fill="none" stroke="#1b2027" stroke-width="1.3"/>'
            f'<line x1="2" y1="{H}" x2="{W-2}" y2="{H}" stroke="#1b2027" stroke-width=".8"/>{lab}</svg>')

def big_curve():
    """t (d.f. = 5) against z, two tails shaded, critical values marked"""
    W, H = 330, 150; df = 5; top = 0.3989
    X, Yt = curve(10, W - 10, W, H, df, top=top)
    _, Yz = curve(10, W - 10, W, H, 0, top=top)
    t = tcrit(5, 95); z = 1.96
    tails = path(X, Yt, -4, -t, close=True, base=H) + " " + path(X, Yt, t, 4, close=True, base=H)
    s = f'<svg viewBox="0 -14 {W} {H+44}" class="big">'
    s += f'<path d="{tails}" fill="#7b2d6b" fill-opacity=".8"/>'
    s += f'<path d="{path(X, Yz, -4, 4)}" fill="none" stroke="#1f4e79" stroke-width="1.6" stroke-dasharray="5 3"/>'
    s += f'<path d="{path(X, Yt, -4, 4)}" fill="none" stroke="#1b2027" stroke-width="2"/>'
    s += f'<line x1="6" y1="{H}" x2="{W-6}" y2="{H}" stroke="#1b2027" stroke-width="1"/>'
    for v, lab, col, dy in ((-t, f"−{t:.3f}", "#7b2d6b", 14), (t, f"{t:.3f}", "#7b2d6b", 14), (-z, "−1.96", "#1f4e79", 27), (z, "1.96", "#1f4e79", 27)):
        s += f'<line x1="{X(v):.1f}" y1="{H}" x2="{X(v):.1f}" y2="{H+dy-9}" stroke="{col}" stroke-width="1"/>'
        s += f'<text x="{X(v):.1f}" y="{H+dy}" text-anchor="middle" class="bc-s" fill="{col}">{lab}</text>'
    s += f'<text x="{X(0):.1f}" y="{H+14}" text-anchor="middle" class="bc-s">0</text>'
    s += f'<text x="{X(0):.1f}" y="{H-45}" text-anchor="middle" class="bc-m">95%</text>'
    s += f'<text x="{X(-3.35):.1f}" y="{H-14}" text-anchor="middle" class="bc-s" fill="#7b2d6b">0.025</text>'
    s += f'<text x="{X(3.35):.1f}" y="{H-14}" text-anchor="middle" class="bc-s" fill="#7b2d6b">0.025</text>'
    s += f'<line x1="{W-118}" y1="-6" x2="{W-98}" y2="-6" stroke="#1b2027" stroke-width="2"/><text x="{W-94}" y="-2" class="bc-s">t, d.f. = 5</text>'
    s += f'<line x1="{W-118}" y1="8" x2="{W-98}" y2="8" stroke="#1f4e79" stroke-width="1.6" stroke-dasharray="5 3"/><text x="{W-94}" y="12" class="bc-s" fill="#1f4e79">z (d.f. = ∞)</text>'
    return s + "</svg>"

# ------------------------------------------------------------------ page 1: the table
def table():
    th = '<th class="df" rowspan="3">d.f.</th>'
    h1 = f'<tr class="h-ci">{th}<th class="rl">Confidence intervals</th>' + "".join(f"<th>{c}%</th>" for c in CONF) + '<th class="df" rowspan="3">d.f.</th></tr>'
    h2 = '<tr class="h-one"><th class="rl">One tail, α</th>' + "".join(f"<th>{a}</th>" for a in ONE) + "</tr>"
    h3 = '<tr class="h-two"><th class="rl">Two tails, α</th>' + "".join(f"<th>{a}</th>" for a in TWO) + "</tr>"
    rows = []
    for i, d in enumerate(DFS):
        cls = []
        if (i // 5) % 2: cls.append("band")
        if d == 30: cls.append("cut")
        cells = []
        for c in CONF:
            v = f"{tcrit(d, c):.3f}"
            if (d, c) in USED:
                cells.append(f'<td class="used">{v}<sup>{USED[(d, c)]}</sup></td>')
            else:
                cells.append(f"<td>{v}</td>")
        rows.append(f'<tr class="{" ".join(cls)}"><td class="df">{d}</td><td class="rl"></td>{"".join(cells)}<td class="df">{d}</td></tr>')
    rows.append('<tr class="zrow"><td class="df">(z) ∞</td><td class="rl">= Table E z values</td>' + "".join(f"<td>{v}</td>" for v in ZROW) + '<td class="df">∞</td></tr>')
    return f'<table class="tf"><thead>{h1}{h2}{h3}</thead><tbody>{"".join(rows)}</tbody></table>'

P1 = f"""<section class="page">
<header class="top">
  <div><p class="eye">STAT 2101 · Sultan Qaboos University · Bluman, Elementary Statistics</p>
  <h1>Table F · The t Distribution</h1></div>
  <div class="ar-title" dir="rtl">جدول توزيع <span dir="ltr" class="ltrh">t</span> · الجدول <span dir="ltr" class="ltrh">F</span><span class="sub">قيم t الحرجة حسب درجات الحرية ومستوى الثقة</span></div>
</header>
<div class="icons">
  <div class="ic ci">{icon("ci", "#1f4e79", "#eaf0f7")}<p><b>Confidence intervals</b> (Ch 7): middle area C, read the % row.<br><span dir="rtl" class="ar-s">فترة الثقة: المساحة في الوسط</span></p></div>
  <div class="ic one">{icon("one", "#9a5b12", "#f8efe1")}<p><b>One tail</b> (Ch 8, left- or right-tailed test): area α in one tail.<br><span dir="rtl" class="ar-s">ذيل واحد: كل α في طرف واحد</span></p></div>
  <div class="ic two">{icon("two", "#7b2d6b", "#f4e9f2")}<p><b>Two tails</b> (Ch 8, two-tailed test): α/2 in each tail.<br><span dir="rtl" class="ar-s">ذيلان: α/2 في كل طرف</span></p></div>
</div>
{table()}
<p class="foot1"><span class="key">2.080<sup>Ex 7-5</sup></span> = value used in a Chapter 7 lecture example. d.f. not listed (e.g. 49) → use the next <b>smaller</b> d.f. (45). Values computed from the t distribution to 3 decimals; they match Bluman's Table F.</p>
</section>"""

# ------------------------------------------------------------------ page 2: how to read it
t21 = tcrit(21, 95); r21 = qt(0.975, 21); r49 = qt(0.975, 49); t45 = tcrit(45, 95)
T11 = tcrit(11, 95); SE = 8 / math.sqrt(12); E = T11 * SE; LO, HI = 42 - E, 42 + E
t16o = tcrit(16, 90); t20t = tcrit(20, 99); t9o = tcrit(9, 98)

P2 = f"""<section class="page p2">
<header class="top slim">
  <div><p class="eye">Table F · companion page</p><h1>How to read the t table</h1></div>
  <div class="ar-title" dir="rtl">طريقة قراءة الجدول<span class="sub">خطوة بخطوة مع أمثلة المحاضرة</span></div>
</header>

<div class="g2">
<div class="box b1"><h2>1 · Four steps</h2>
<ol class="steps">
<li><b>Check it is a t question</b>: σ unknown (you have s, or raw data). With σ known use z (Table E).</li>
<li><b>d.f. = n − 1</b> (one sample). Go <b>down</b> the d.f. column to that row.</li>
<li><b>Pick the header row</b> that matches the question: confidence %, one tail α, or two tails α.</li>
<li>Go <b>across</b> to that column and read the value: that is t<sub>α/2</sub> (or t<sub>α</sub>).</li>
</ol>
<div class="ar" dir="rtl"><b>بالعربي:</b> احسب درجات الحرية {L("d.f. = n − 1")}، انزل في العمود الأيسر إلى صفّها، ثم اختر الصف العلوي المناسب (مستوى الثقة لفترة الثقة، أو α لذيل واحد أو ذيلين في اختبار الفرضيات)، وتقاطع الصف مع العمود هو القيمة الحرجة.</div>
</div>

<div class="box b2"><h2>2 · What the number means</h2>
{big_curve()}
<p class="cap">For d.f. = 5 at 95%, t = <b>{tcrit(5,95):.3f}</b>: the area between −{tcrit(5,95):.3f} and {tcrit(5,95):.3f} is 0.95, with 0.025 in each tail. z needs only 1.96: t has <b>fatter tails</b>, so its critical value is larger and the interval wider.</p>
<div class="ar" dir="rtl">القيمة في الجدول هي t التي تترك المساحة α في ذيل واحد، أو {L("α/2")} في كل ذيل. منحنى t أذياله أثقل من z، لذلك قيمته أكبر والفترة أعرض.</div>
</div>
</div>

<div class="box b3"><h2>3 · Which header row? Same table, three readings</h2>
<table class="which">
<thead><tr><th>The question says…</th><th>Use row</th><th>Example</th><th>Read</th><th>Answer</th></tr></thead>
<tbody>
<tr><td>"Find the 95% confidence interval" <span class="tg">Ch 7</span></td><td class="c-ci">Confidence intervals</td><td>n = 22</td><td>d.f. 21, column 95%</td><td class="ansv">{t21:.3f}</td></tr>
<tr><td>"Right-tailed (or left-tailed) test, α = 0.05" <span class="tg">Ch 8</span></td><td class="c-one">One tail, α</td><td>n = 17</td><td>d.f. 16, column 0.05</td><td class="ansv">{t16o:.3f}</td></tr>
<tr><td>"Two-tailed test, α = 0.01" <span class="tg">Ch 8</span></td><td class="c-two">Two tails, α</td><td>n = 21</td><td>d.f. 20, column 0.01</td><td class="ansv">±{t20t:.3f}</td></tr>
<tr><td>"Left-tailed test, α = 0.01"</td><td class="c-one">One tail, α</td><td>n = 10</td><td>d.f. 9, column 0.01, then make it negative</td><td class="ansv">−{t9o:.3f}</td></tr>
</tbody></table>
<p class="note">One column carries three labels: 95% confidence = two tails α 0.05 = one tail α 0.025. So 95% CI and a two-tailed test at α = 0.05 give the same t. A left-tailed test uses the same number with a minus sign (the curve is symmetric).</p>
</div>

<div class="g2">
<div class="box b4"><h2>4 · Chapter 7 lecture values</h2>
<table class="lect">
<thead><tr><th>Example</th><th>n</th><th>d.f.</th><th>Level</th><th>t</th></tr></thead>
<tbody>
<tr><td>Example 7-5</td><td>22</td><td>21</td><td>95%</td><td>{tcrit(21,95):.3f}</td></tr>
<tr><td>Example 7-6 · temperature</td><td>12</td><td>11</td><td>95%</td><td>{tcrit(11,95):.3f}</td></tr>
<tr><td>Example 7-7 · candle fires</td><td>7</td><td>6</td><td>99%</td><td>{tcrit(6,99):.3f}</td></tr>
<tr><td>Exercise 5 · nurses</td><td>15</td><td>14</td><td>90%</td><td>{tcrit(14,90):.3f}</td></tr>
</tbody></table>
<h3>d.f. not in the table</h3>
<p>Use the next <b>smaller</b> listed d.f.: n = 50 → d.f. 49 → row <b>45</b> → 95%: <b>{t45:.3f}</b>. The smaller d.f. gives a larger t and a slightly wider, safer interval. (R's exact value: {r49:.3f}.)</p>
<div class="ar" dir="rtl">إذا لم تجد درجات الحرية في الجدول خذ الأصغر منها مباشرة، مثل {L("49 → 45")}.</div>
</div>

<div class="box b5"><h2>5 · Patterns worth a mark</h2>
<ul>
<li><b>Down a column</b> (d.f. grows), t <b>shrinks</b> toward z: 12.706 at d.f. 1, {tcrit(30,95):.3f} at 30, 1.960 at ∞.</li>
<li><b>Across a row</b> (more confidence), t <b>grows</b>: wider interval.</li>
<li>t is always <b>larger than z</b> for the same level; the last row (∞) <b>is</b> z.</li>
<li>n ≥ 30 does <b>not</b> switch you to z: the choice depends on σ known or not.</li>
</ul>
<h3>R (Lab 8)</h3>
<pre>qt(0.975, df = 21)   # 95% CI or two tails 0.05
[1] {r21:.6f}
qt(0.95, df = 16)    # one tail 0.05
[1] {qt(0.95,16):.6f}</pre>
<p class="note">Rule: CI or two tails → qt(1 − α/2, df); one tail → qt(1 − α, df). R gives more decimals; Table F rounds to 3.</p>
</div>
</div>

<div class="box b7"><h2>7 · One full question, start to finish (Example 7-6)</h2>
<div class="wx">
<div><p><b>Q.</b> 12 Thanksgiving Days: x̄ = 42°F, sample s = 8°F, variable normal. Find the 95% CI for μ.</p>
<p><b>1</b> σ unknown, s given → <b>t</b>. &nbsp;<b>2</b> d.f. = 12 − 1 = <b>11</b>. &nbsp;<b>3</b> Confidence row, 95% column → t<sub>α/2</sub> = <b>{T11:.3f}</b>.</p>
<p><b>4</b> E = t · s/√n = {T11:.3f} × 8/√12 = {T11:.3f} × {SE:.3f} = <b>{E:.2f}</b></p>
<p><b>5</b> 42 − {E:.2f} &lt; μ &lt; 42 + {E:.2f} ⟹ <span class="ansv">{LO:.2f} &lt; μ &lt; {HI:.2f}</span></p></div>
<div class="ar" dir="rtl" style="margin-top:0">السؤال أعطى انحراف <b>العينة</b> s، إذن t. درجات الحرية {L("11")}، ومن الجدول عند صف 11 وعمود 95% نجد {L(f"{T11:.3f}")}. ثم {L("E = t·s/√n")} والفترة {L("x̄ ± E")}. لو كانت σ معطاة لاستخدمنا 1.96 وكانت الفترة أضيق.</div>
</div></div>

<div class="box b6"><h2>6 · Mistakes that cost marks</h2>
<div class="mist">
<p>✗ d.f. = n instead of n − 1.</p>
<p>✗ Reading the one-tail row for a confidence interval (95% CI is one tail 0.025, not 0.05).</p>
<p>✗ Using t when σ is given (that is z), or z when only s is given.</p>
<p>✗ Rounding d.f. up when it is not listed (always go down).</p>
</div>
<div class="ar" dir="rtl"><b>انتبه:</b> درجات الحرية {L("n − 1")} وليست n. لفترة الثقة اقرأ صف مستوى الثقة، ولا تخلط بين صف الذيل الواحد والذيلين. وإذا كانت {L("σ")} معطاة فالسؤال z وليس t.</div>
</div>
</section>"""

CSS = """
@page{size:A4;margin:0}
:root{--fg:#1b2027;--soft:#4c5663;--rule:#d9d7ce;--i1:#1f4e79;--i2:#0f6f5c;--i3:#9a5b12;--i4:#7b2d6b;--acc:#b23b2e;
--w1:#eaf0f7;--w2:#e5f1ee;--w3:#f8efe1;--w4:#f4e9f2;--mono:"IBM Plex Mono",ui-monospace,monospace;--sans:"IBM Plex Sans",sans-serif;--ar:"IBM Plex Sans Arabic","IBM Plex Sans",sans-serif}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{margin:0;background:#fff;color:var(--fg);font-family:var(--sans)}
.page{width:210mm;height:297mm;padding:8mm 10mm 7mm;overflow:hidden;page-break-after:always;display:flex;flex-direction:column}
.page:last-child{page-break-after:auto}
.top{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2.5px solid var(--fg);padding-bottom:5px;margin-bottom:6px}
.eye{font-family:var(--mono);font-size:8.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--soft);margin:0 0 2px}
h1{font-family:"Spectral",serif;font-size:25px;margin:0;line-height:1.1}
.ar-title{font-family:var(--ar);font-size:16px;font-weight:600;text-align:right;line-height:1.3}
.ltrh{unicode-bidi:isolate}
.ar-title span.sub{display:block;font-size:10px;font-weight:400;color:var(--soft)}
.icons{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:6px}
.ic{display:flex;gap:6px;align-items:center;border:1px solid var(--rule);border-radius:4px;padding:3px 6px;border-top:3px solid}
.ic.ci{border-top-color:var(--i1);background:var(--w1)}.ic.one{border-top-color:var(--i3);background:var(--w3)}.ic.two{border-top-color:var(--i4);background:var(--w4)}
.icon{width:92px;flex:none}
.ic p{margin:0;font-size:9px;line-height:1.3}
.ar-s{font-family:var(--ar);font-size:8.6px;color:var(--soft)}
.ic-t{font-family:var(--mono);font-size:11px;font-weight:600}.ic-s{font-family:var(--mono);font-size:9px;fill:#1b2027}
table.tf{width:100%;border-collapse:collapse;font-family:var(--mono);font-size:11.3px;flex:1}
table.tf th{font-weight:600;padding:2.5px 4px;text-align:center;border-bottom:1px solid #fff}
table.tf th.rl{text-align:right;font-family:var(--sans);font-weight:600;font-size:9.5px;padding-right:8px;white-space:nowrap}
table.tf th.df{background:var(--fg);color:#fff;width:13%;font-size:11px}
tr.h-ci th:not(.df){background:var(--i1);color:#fff}
tr.h-one th{background:var(--w3);color:var(--i3)}
tr.h-two th{background:var(--w4);color:var(--i4)}
table.tf td{text-align:center;padding:0 4px;border-bottom:1px solid #eceae3;line-height:1}
table.tf td.df{font-weight:700;background:#f3f2ed;color:var(--fg)}
table.tf td.rl{width:13%}
table.tf tr.band td:not(.df){background:#f8f8f5}
table.tf tr.cut td{border-bottom:2px solid var(--fg)}
table.tf td.used{background:#fbe9e6!important;color:var(--acc);font-weight:700;position:relative}
table.tf td sup,.key sup{font-size:7px;font-weight:600;margin-left:2px;font-family:var(--sans);vertical-align:3px}
tr.zrow td{border-top:2px solid var(--fg);background:var(--w1)!important;font-weight:700;color:var(--i1);padding:3px 4px}
tr.zrow td.rl{font-family:var(--sans);font-size:8.5px;font-weight:500;text-align:right}
.foot1{font-size:8.6px;color:var(--soft);margin:5px 0 0;line-height:1.35}
.key{font-family:var(--mono);background:#fbe9e6;color:var(--acc);font-weight:700;padding:0 3px;border-radius:2px}
/* page 2 */
.p2{font-size:10.9px;line-height:1.45;gap:7px}
.top.slim{margin-bottom:0}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:7px}
.box{border:1px solid var(--rule);border-left:4px solid var(--c,var(--fg));border-radius:4px;padding:6px 9px;background:#fff}
.box h2{font-size:11.5px;margin:0 0 4px;color:var(--c);text-transform:uppercase;letter-spacing:.04em}
.box h3{font-size:10.4px;margin:6px 0 2px}
.box p{margin:3px 0}.box ul,.box ol{margin:2px 0;padding-left:16px}.box li{margin-bottom:2px}
.b1{--c:var(--i1)}.b2{--c:var(--i4)}.b3{--c:var(--i3)}.b4{--c:var(--i2)}.b5{--c:var(--i1)}.b6{--c:var(--acc)}.b7{--c:var(--i2)}
.wx{display:grid;grid-template-columns:1.25fr 1fr;gap:10px;align-items:start}
.ar{font-family:var(--ar);font-size:10.2px;line-height:1.6;background:var(--w2);border-right:3px solid var(--i2);padding:3px 8px;margin-top:5px;border-radius:2px;text-align:right}
.ltr{unicode-bidi:isolate;white-space:nowrap;font-family:var(--mono);font-size:.92em}
.big{width:100%;max-height:150px;display:block;margin:0 auto}
.bc-s{font-family:var(--mono);font-size:10px;fill:#1b2027}.bc-m{font-family:var(--sans);font-size:15px;font-weight:700;fill:#1b2027}
.cap{font-size:9.8px}
.note{font-size:9.4px;color:var(--soft)}
table.which,table.lect{width:100%;border-collapse:collapse;font-size:9.8px}
table.which th,table.lect th{text-align:left;background:#f3f2ed;padding:3px 5px;font-weight:600}
table.which td,table.lect td{padding:3px 5px;border-bottom:1px solid #eceae3}
.c-ci{color:var(--i1);font-weight:600}.c-one{color:var(--i3);font-weight:600}.c-two{color:var(--i4);font-weight:600}
.ansv{font-family:var(--mono);font-weight:700;color:var(--acc)}
table.lect td:last-child{font-family:var(--mono);font-weight:700;color:var(--acc)}
.tg{font-family:var(--mono);font-size:8px;border:1px solid var(--rule);border-radius:8px;padding:0 4px;color:var(--soft)}
pre{font-family:var(--mono);font-size:9.2px;background:#f6f5f1;border-left:3px solid var(--i4);padding:4px 7px;margin:3px 0;line-height:1.35}
.mist{display:grid;grid-template-columns:1fr 1fr;gap:1px 14px}.mist p{margin:1px 0}
"""

HTML = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>t Distribution Table</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Spectral:wght@600;700&family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600;700&display=swap">
<style>{CSS}</style></head><body>{P1}{P2}</body></html>"""

if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    open(OUT_HTML, "w", encoding="utf-8").write(HTML)
    print("wrote", OUT_HTML)
