"""Table E (standard normal, cumulative area to the LEFT of z) as a three-page A4 reference:
page 1 negative z, page 2 positive z, page 3 how to read it. Same look as ttable.py.
Run: python3 ztable.py && node ttable.js ztable"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from statistics import NormalDist
from ttable import CSS as TCSS, L, curve, path

N = NormalDist()
OUT_HTML = "/home/user/STAT2101/Chapter7/html/z-Table.html"

def area(z):
    return f"{round(N.cdf(round(z, 2)), 4):.4f}"

# highlighted cells: z -> (class, label)
CRIT = {1.28: "80%", 1.64: "90%", 1.65: "90%", 1.96: "95%", 2.33: "98%", 2.57: "99%", 2.58: "99%"}
LECT = {-0.05: "Ex 24", 0.35: "Ex 24", -0.21: "Ex 24", 1.36: "Ex 24", 1.29: "Ex 16"}

# ------------------------------------------------------------------ SVG
INK = "#1b2027"
def zcurve(W, H, shade, col, labels="", xmin=-3.6, xmax=3.6, cls="icon"):
    """shade: list of (a, b) intervals to fill under the standard normal curve"""
    X, Y = curve(4, W - 4, W, H, 0, xmin, xmax, top=0.3989)
    fills = "".join(f'<path d="{path(X, Y, a, b, close=True, base=H)}" fill="{col}" fill-opacity=".85"/>' for a, b in shade)
    lab = labels(X, Y) if callable(labels) else labels
    return (f'<svg viewBox="0 -4 {W} {H+18}" class="{cls}">{fills}'
            f'<path d="{path(X, Y, xmin, xmax)}" fill="none" stroke="{INK}" stroke-width="1.3"/>'
            f'<line x1="2" y1="{H}" x2="{W-2}" y2="{H}" stroke="{INK}" stroke-width=".8"/>{lab}</svg>')

def tick(X, H, v, txt, col=INK, size=9):
    return (f'<line x1="{X(v):.1f}" y1="{H}" x2="{X(v):.1f}" y2="{H+4}" stroke="{col}" stroke-width="1"/>'
            f'<text x="{X(v):.1f}" y="{H+13}" text-anchor="middle" class="ic-s" fill="{col}" style="font-size:{size}px">{txt}</text>')

def head_icon(z, col):
    W, H = 150, 50
    return zcurve(W, H, [(-3.6, z)], col, lambda X, Y: tick(X, H, z, "z") + tick(X, H, 0, "0", "#4c5663"))

def case_icon(kind):
    W, H = 150, 50; col = {"left": "#1f4e79", "right": "#9a5b12", "between": "#0f6f5c", "tails": "#7b2d6b"}[kind]
    if kind == "left":
        return zcurve(W, H, [(-3.6, 0.35)], col, lambda X, Y: tick(X, H, 0.35, "0.35"))
    if kind == "right":
        return zcurve(W, H, [(1.29, 3.6)], col, lambda X, Y: tick(X, H, 1.29, "1.29"))
    if kind == "between":
        def lb(X, Y):
            s = "".join(f'<line x1="{X(v):.1f}" y1="{H}" x2="{X(v):.1f}" y2="{H+4}" stroke="{INK}" stroke-width="1"/>' for v in (-0.05, 0.35))
            return s + f'<text x="{X(-0.75):.1f}" y="{H+13}" text-anchor="middle" class="ic-s">−0.05</text><text x="{X(1.0):.1f}" y="{H+13}" text-anchor="middle" class="ic-s">0.35</text>'
        return zcurve(W, H, [(-0.05, 0.35)], col, lb)
    return zcurve(W, H, [(-3.6, -1.96), (1.96, 3.6)], col, lambda X, Y: tick(X, H, -1.96, "−1.96") + tick(X, H, 1.96, "1.96"))

def big_curve():
    """symmetry: area left of −z equals area right of +z"""
    W, H = 330, 140; z = 1.96
    def labs(X, Y):
        s = tick(X, H, -z, "−1.96", "#7b2d6b", 10) + tick(X, H, z, "1.96", "#7b2d6b", 10) + tick(X, H, 0, "0", INK, 10)
        s += f'<text x="{X(0):.1f}" y="{H-40}" text-anchor="middle" class="bc-m">0.9500</text>'
        s += f'<text x="{X(-2.75):.1f}" y="{H-16}" text-anchor="middle" class="bc-s" fill="#7b2d6b">0.0250</text>'
        s += f'<text x="{X(2.75):.1f}" y="{H-16}" text-anchor="middle" class="bc-s" fill="#7b2d6b">0.0250</text>'
        s += f'<text x="{X(0):.1f}" y="{H+30}" text-anchor="middle" class="bc-s">Table E at 1.96 = 0.9750 · at −1.96 = 0.0250</text>'
        return s
    return zcurve(W, H, [(-3.6, -z), (z, 3.6)], "#7b2d6b", labs, cls="big")

# ------------------------------------------------------------------ the tables
COLS = [f".0{j}" for j in range(10)]
def table(neg):
    rows = []
    rng = [-(i / 10) for i in range(34, -1, -1)] if neg else [i / 10 for i in range(0, 35)]
    head = '<tr class="h-ci"><th class="df">z</th>' + "".join(f"<th>{c}</th>" for c in COLS) + '<th class="df">z</th></tr>'
    for i, base in enumerate(rng):
        lab = ("−" if neg else "") + f"{abs(base):.1f}"
        cells = []
        for j in range(10):
            z = round(base - j / 100, 2) if neg else round(base + j / 100, 2)
            v = area(z)
            if not neg and z in CRIT:
                cells.append(f'<td class="used">{v}<sup>{CRIT[z]}</sup></td>')
            elif z in LECT:
                cells.append(f'<td class="lect">{v}<sup>{LECT[z]}</sup></td>')
            else:
                cells.append(f"<td>{v}</td>")
        cls = "band" if (i // 5) % 2 else ""
        rows.append(f'<tr class="{cls}"><td class="df">{lab}</td>{"".join(cells)}<td class="df">{lab}</td></tr>')
    return f'<table class="tf ze"><colgroup><col style="width:7%">' + "<col>" * 10 + f'<col style="width:7%"></colgroup><thead>{head}</thead><tbody>{"".join(rows)}</tbody></table>'

def table_page(neg):
    sign = "negative" if neg else "positive"
    ar = "قيم z السالبة" if neg else "قيم z الموجبة"
    z_ic = -1.0 if neg else 1.2
    how = ("Row = z to one decimal (e.g. −0.2), column = second decimal (.01): z = −0.21 → <b>0.4168</b>." if neg else
           "Row = z to one decimal (e.g. 1.9), column = second decimal (.06): z = 1.96 → <b>0.9750</b>.")
    ar_how = (f"الصف هو الرقم الأول بعد الفاصلة، والعمود هو الرقم الثاني: {L('z = −0.21')} ← 0.4168" if neg else
              f"الصف هو الرقم الأول بعد الفاصلة، والعمود هو الرقم الثاني: {L('z = 1.96')} ← 0.9750")
    edge = ("For z ≤ −3.50 use <b>0.0001</b>." if neg else "For z ≥ 3.50 use <b>0.9999</b>.")
    key = ('<span class="key lk">0.4801<sup>Ex 24</sup></span> = value used in a Chapter 6 lecture exercise.' if neg else
           '<span class="key">0.9750<sup>95%</sup></span> = where the Chapter 7 critical values z<sub>α/2</sub> come from. '
           '<span class="key lk">0.6368<sup>Ex 24</sup></span> = Chapter 6 lecture exercise.')
    return f"""<section class="page zt">
<header class="top">
  <div><p class="eye">STAT 2101 · Sultan Qaboos University · Bluman, Elementary Statistics</p>
  <h1>Table E · The Standard Normal Distribution</h1></div>
  <div class="ar-title" dir="rtl">جدول التوزيع الطبيعي المعياري <span dir="ltr" class="ltrh">Z</span><span class="sub">الجدول <span dir="ltr" class="ltrh">E</span> · {ar} · صفحة {1 if neg else 2} من 2</span></div>
</header>
<div class="icons zi">
  <div class="ic ci">{head_icon(z_ic, "#1f4e79")}<p><b>Cumulative area to the LEFT of z</b> ({sign} z).<br>{how}<br><span dir="rtl" class="ar-s">المساحة على يسار z، أي {L("P(Z < z)")}.</span></p></div>
  <div class="ic one"><p class="big-p"><b>Right of z</b> = 1 − table &nbsp;·&nbsp; <b>Between</b> = table(z₂) − table(z₁)<br>{edge} Round z to <b>2 decimals</b> first.<br><span dir="rtl" class="ar-s">{ar_how}</span></p></div>
</div>
{table(neg)}
<p class="foot1">{key} Areas computed from the standard normal distribution, rounded to 4 decimals; they match Bluman's Table E.</p>
</section>"""

# ------------------------------------------------------------------ page 3: how to read it
def A(z): return area(z)
P3 = f"""<section class="page p2 zp">
<header class="top slim">
  <div><p class="eye">Table E · companion page</p><h1>How to read the z table</h1></div>
  <div class="ar-title" dir="rtl">طريقة قراءة جدول <span dir="ltr" class="ltrh">Z</span><span class="sub">الحالات الأربع مع أمثلة المحاضرة</span></div>
</header>

<div class="box b1"><h2>1 · The table gives the area to the LEFT. Four cases</h2>
<div class="cases">
<div class="case c1">{case_icon("left")}<p><b>Left of z</b>: P(Z &lt; z) = <b>table</b></p><p class="ex">P(Z &lt; 0.35) = <span class="ansv">{A(0.35)}</span></p></div>
<div class="case c2">{case_icon("right")}<p><b>Right of z</b>: P(Z &gt; z) = <b>1 − table</b></p><p class="ex">P(Z &gt; 1.29) = 1 − {A(1.29)} = <span class="ansv">{1 - float(A(1.29)):.4f}</span> <span class="tg">Ex 16</span></p></div>
<div class="case c3">{case_icon("between")}<p><b>Between</b>: table(z₂) − table(z₁)</p><p class="ex">{A(0.35)} − {A(-0.05)} = <span class="ansv">{float(A(0.35)) - float(A(-0.05)):.4f}</span> <span class="tg">Ex 24</span></p></div>
<div class="case c4">{case_icon("tails")}<p><b>Both tails</b>: 2 × table(−z)</p><p class="ex">2 × {A(-1.96)} = <span class="ansv">0.0500</span></p></div>
</div>
<div class="ar" dir="rtl"><b>بالعربي:</b> الجدول يعطي دائمًا المساحة على <b>يسار</b> z. «أقل من» نقرأها مباشرة. «أكبر من» نطرح من 1. «بين قيمتين» نطرح الصغرى من الكبرى. والذيلان معًا ضعف مساحة الذيل الواحد لأن المنحنى متماثل.</div>
</div>

<div class="g2">
<div class="box b2"><h2>2 · Before the table: standardise</h2>
<p class="fxl">one value: z = (X − μ) / σ<br>a sample mean: z = (x̄ − μ) / (σ/√n)</p>
<p><b>Exercise 24</b> (μ = 36.2, σ = 3.7): one person, P(36 &lt; X &lt; 37.5): z = −0.05 and 0.35 → {A(0.35)} − {A(-0.05)} = <b>{float(A(0.35)) - float(A(-0.05)):.4f}</b>.</p>
<p>A sample of 15: σ/√n = 0.955, z = −0.21 and 1.36 → {A(1.36)} − {A(-0.21)} = <b>{float(A(1.36)) - float(A(-0.21)):.4f}</b>.</p>
<p class="note">Round z to 2 decimals, read 4-decimal areas, and do the subtraction last.</p>
<div class="ar" dir="rtl">حوّل القيمة إلى z أولًا ثم اذهب للجدول. للمتوسط {L("x̄")} نقسم على {L("σ/√n")} وليس σ، ولذلك الاحتمال للمتوسط أكبر بكثير.</div>
</div>

<div class="box b5"><h2>3 · Symmetry: one table, both signs</h2>
{big_curve()}
<p class="cap">Area left of −z = area right of +z. So table(−z) = 1 − table(z): {A(-0.05)} = 1 − {A(0.05)}.</p>
<div class="ar" dir="rtl">المنحنى متماثل حول الصفر: المساحة يسار {L("−z")} تساوي المساحة يمين {L("+z")}.</div>
</div>
</div>

<div class="box b3"><h2>4 · Backwards: from an area to z (where Chapter 7's <span class="g">z<sub>α/2</sub></span> come from)</h2>
<table class="which">
<thead><tr><th>Confidence</th><th>α</th><th>α/2</th><th>Look up area (1 − α/2)</th><th>Closest in Table E</th><th>z<sub>α/2</sub> (slides)</th><th>Exact (R)</th></tr></thead>
<tbody>
<tr><td>80%</td><td>0.20</td><td>0.10</td><td>0.9000</td><td>{A(1.28)} at 1.28</td><td class="ansv">1.28</td><td>{N.inv_cdf(0.90):.3f}</td></tr>
<tr><td>90%</td><td>0.10</td><td>0.05</td><td>0.9500</td><td>{A(1.64)} and {A(1.65)}: halfway</td><td class="ansv">1.65</td><td>{N.inv_cdf(0.95):.3f}</td></tr>
<tr><td>95%</td><td>0.05</td><td>0.025</td><td>0.9750</td><td>{A(1.96)} at 1.96 (exact)</td><td class="ansv">1.96</td><td>{N.inv_cdf(0.975):.3f}</td></tr>
<tr><td>98%</td><td>0.02</td><td>0.01</td><td>0.9900</td><td>{A(2.33)} at 2.33</td><td class="ansv">2.33</td><td>{N.inv_cdf(0.99):.3f}</td></tr>
<tr><td>99%</td><td>0.01</td><td>0.005</td><td>0.9950</td><td>{A(2.57)} and {A(2.58)}: halfway</td><td class="ansv">2.58</td><td>{N.inv_cdf(0.995):.3f}</td></tr>
</tbody></table>
<p class="note">Steps: α = 1 − confidence → α/2 → look <b>inside</b> the table for 1 − α/2 → read the z on the edges. For 90% and 99% the area sits exactly between two entries; the slides use 1.65 and 2.58, and 1.645 and 2.576 (Table F's ∞ row) are also accepted.</p>
<div class="ar" dir="rtl">للقيمة الحرجة نبحث <b>داخل</b> الجدول عن المساحة {L("1 − α/2")} (مثلًا 0.9750 لمستوى 95%) ثم نقرأ z من الصف والعمود. خطأ شائع: البحث عن 0.95 بدل 0.975.</div>
</div>

<div class="g2">
<div class="box b4"><h2>5 · R (Lab 8)</h2>
<pre>pnorm(0.35)          # area to the left
[1] {N.cdf(0.35):.7f}
1 - pnorm(1.29)      # area to the right
[1] {1 - N.cdf(1.29):.7f}
qnorm(0.975)         # z for 95% confidence
[1] {N.inv_cdf(0.975):.6f}</pre>
<p class="note">pnorm = the table forwards (z → area); qnorm = backwards (area → z). R uses unrounded z, so its answers differ slightly in the 3rd–4th decimal.</p>
</div>
<div class="box b6"><h2>6 · Mistakes that cost marks</h2>
<ul>
<li>"Greater than" read straight from the table (forgot <b>1 −</b>).</li>
<li>Treating the table as area between 0 and z: Bluman's Table E is from the <b>far left</b>.</li>
<li>Searching for 0.95 for a 95% interval: it is <b>0.975</b>.</li>
<li>Not rounding z to 2 decimals, or rounding the area.</li>
<li>Using z when σ is unknown: that is <b>t</b> (Table F).</li>
</ul>
<div class="ar" dir="rtl">الجدول من أقصى اليسار وليس من الصفر. وإذا كانت σ مجهولة فاستخدم جدول t.</div>
</div>
</div>
</section>"""

CSS = TCSS + """
table.tf.ze{font-size:11.6px;table-layout:fixed}
.zt h1{font-size:21px}.zt .ar-title{font-size:14px}
.zp{font-size:12px;gap:9px}.zp .case p{font-size:10.6px}.zp .case svg{max-height:62px}.zp .box h2{font-size:12.3px}.zp table.which{font-size:10.6px}.zp pre{font-size:10px}
span.g{text-transform:none}
table.tf.ze th{font-size:11.5px;padding:4px 2px}
table.tf.ze th.df{width:7.5%}
table.tf.ze td{padding:0 2px;white-space:nowrap}
table.tf.ze td.used,table.tf.ze td.lect{position:relative}
table.tf.ze td sup{position:absolute;top:0;right:1px;font-size:6.2px;line-height:1;margin:0}
table.tf td.lect{background:#e4edf7!important;color:var(--i1);font-weight:700}
.key.lk{background:#e4edf7;color:var(--i1)}
.icons.zi{grid-template-columns:1.15fr 1fr}
.ic .big-p{font-size:9.6px;line-height:1.45}
.icons.zi .ic.one{border-top-color:var(--i3);background:var(--w3)}
.cases{display:grid;grid-template-columns:repeat(4,1fr);gap:7px}
.case{border:1px solid var(--rule);border-radius:4px;padding:4px 6px;border-top:3px solid var(--cc)}
.case svg{width:100%;max-height:52px;display:block}
.case p{margin:2px 0;font-size:9.8px}.case .ex{font-family:var(--mono);font-size:9.4px}
.c1{--cc:var(--i1)}.c2{--cc:var(--i3)}.c3{--cc:var(--i2)}.c4{--cc:var(--i4)}
.fxl{font-family:var(--mono);font-size:10px;background:#f6f5f1;padding:3px 6px;border-radius:2px;text-align:center}
"""

HTML = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>z Distribution Table</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Spectral:wght@600;700&family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600;700&display=swap">
<style>{CSS}</style></head><body>{table_page(True)}{table_page(False)}{P3}</body></html>"""

if __name__ == "__main__":
    open(OUT_HTML, "w", encoding="utf-8").write(HTML)
    print("wrote", OUT_HTML)
    for z, want in ((0.35, "0.6368"), (-0.05, "0.4801"), (1.36, "0.9131"), (-0.21, "0.4168"), (1.29, "0.9015"), (1.96, "0.9750"), (-3.49, "0.0002"), (3.49, "0.9998")):
        assert area(z) == want, (z, area(z), want)
    print("lecture areas check: ok")
