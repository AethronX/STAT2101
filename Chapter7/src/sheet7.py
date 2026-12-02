"""One-page A4 sheet: all of Chapter 7. Zoom chosen by searching for the largest value that keeps one page (env Z)."""
import sys, os, json
sys.path.insert(0, "/home/user/STAT2101/Chapter3/src"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ch3lib import head, markup
from calc7 import tcrit
import figs7

CSS = open("/home/user/STAT2101/Chapter4/Sections-4-3-4-5/src/sheet43.py", encoding="utf-8").read().split('CSS = """')[1].split('"""')[0]
CSS = CSS.replace(".s43{", ".s73{").replace("--ink-3-wash)} .s41", "--ink-3-wash)} .s71").replace(".s42{", ".s72{")
CSS = CSS.replace("</style>", ".s71{--sec:var(--ink-1);--wash:var(--ink-1-wash)} .s72{--sec:var(--ink-2);--wash:var(--ink-2-wash)} .s73{--sec:var(--ink-3);--wash:var(--ink-3-wash)} span.g{text-transform:none} pre.r{font-family:var(--mono);font-size:8.4px;line-height:1.35;margin:2px 0;white-space:pre-wrap;background:var(--wash);padding:2px 4px;border-radius:2px}</style>")

tf = "".join(f"<tr><td>{d}</td>" + "".join(f"<td>{tcrit(d, c):.3f}</td>" for c in (90, 95, 99)) + "</tr>" for d in (6, 9, 11, 14, 19, 21, 24, 29))

BODY = f"""<div class="wrap">
<div class="top"><h1>Chapter 7 · Confidence Intervals &amp; Sample Size · One-Page Sheet</h1>
<div class="sub">STAT 2101 · SQU · Week 10 · CLO6–8 · Final 45%<br>ورقة الفصل السابع كاملًا: فترات الثقة وحجم العينة</div></div>
<div class="cols">

<div class="box tr"><h2>Estimation: the words</h2>
<ul><li><b>Point estimate</b>: one number. Best estimate of μ is <b>x̄</b>; of p is <b>p̂ = X/n</b>.</li>
<li><b>Interval estimate</b>: a range that <u>may or may not</u> contain the parameter.</li>
<li><b>Confidence level</b> 1 − α: probability the interval estimate contains the parameter = P(x̄ − E &lt; μ &lt; x̄ + E).</li>
<li><b>Confidence interval</b>: a specific interval from sample data + a confidence level.</li>
<li><b>E</b> = margin of error (maximal error of the estimate). LCL = x̄ − E, UCL = x̄ + E.</li></ul>
<span class="ar">التقدير النقطي رقم واحد، وفترة الثقة مدى مع مستوى ثقة. أفضل تقدير لـ μ هو x̄.</span></div>

<div class="box tr"><h2>Bridge from Chapter 6 (CLT)</h2>
<span class="fb">x̄ ~ N(μ, σ/√n)   z = (x̄ − μ)/(σ/√n)</span>
<p>95% of sample means lie in μ ± 1.96σ/√n ⟹ x̄ ± 1.96σ/√n contains μ in 95% of samples.</p>
<p>Ex 24: P(36&lt;X&lt;37.5) = 0.1567; for n = 15, P(36&lt;x̄&lt;37.5) = 0.4963. Ex 16: np = 43.35, σ = 5.55, P(X&gt;50.5) = 0.0985.</p></div>

<div class="box ex"><h2>First decision</h2>
<table><tbody>
<tr><td>mean, <b>σ known</b> ("population SD", "previous study σ")</td><td><b>z</b> · 7-1</td></tr>
<tr><td>mean, <b>σ unknown</b> ("sample SD", s, raw data)</td><td><b>t</b>, d.f. = n − 1 · 7-2</td></tr>
<tr><td><b>proportion</b> ("%", "how many of")</td><td><b>z</b> · 7-3</td></tr>
<tr><td>"how large a sample", "within"</td><td>n formula, round <b>UP</b></td></tr></tbody></table>
<p>n &lt; 30 ⟹ population must be normal. The choice z/t depends on σ, <u>not</u> on n.</p></div>

<div class="box s71"><h2>7-1 · CI for μ, σ known</h2>
<span class="fb">x̄ − z·σ/√n &lt; μ &lt; x̄ + z·σ/√n</span>
<span class="fb">E = z<sub>α/2</sub>·σ/√n</span>
<p><b>Assumptions</b>: random sample; n ≥ 30 or normal population.</p>
<table><thead><tr><th>Conf.</th><th>80%</th><th>90%</th><th>95%</th><th>98%</th><th>99%</th></tr></thead>
<tbody><tr><td>z<sub>α/2</sub></td><td>1.28</td><td><b>1.65</b></td><td><b>1.96</b></td><td>2.33</td><td><b>2.58</b></td></tr></tbody></table>
<p>Any level: α/2 in each tail ⟹ look up area 1 − α/2 (98%: 0.99 → 2.33; not 2.05).</p></div>

<div class="box s71"><h2>7-1 · Worked: Ex 7-1, 7-2, Ex 10</h2>
<p>54 ± 1.96(6/√50) = 54 ± 1.7 ⟹ <b>52.3 &lt; μ &lt; 55.7</b> days.</p>
<p>18 ± 2.58(3.2/√42) = 18 ± 1.3 ⟹ <b>16.7 &lt; μ &lt; 19.3</b> (17 to 19).</p>
<p>98%: 18.21 ± 2.33(5.92/√50) ⟹ <b>16.26 &lt; μ &lt; 20.16</b>.</p></div>

<div class="box s71"><h2>Interpretation (a separate mark)</h2>
<p>✔ "We are <b>95% confident</b> that the <b>population mean</b> … is between … and … (units)."</p>
<p>✔ Repeat sampling: ~95% of such intervals contain μ.</p>
<p>✘ "95% probability μ is in (52.3, 55.7)" · ✘ "95% of cars …" · ✘ "95% of x̄ …"</p>
<span class="ar">μ ثابتة والفترة هي التي تتغير. قل: «واثقون بنسبة 95% أن متوسط المجتمع بين … و …».</span></div>

<div class="box s71"><h2>What changes the width (2E)</h2>
<table><tbody><tr><td>confidence ↑</td><td>z ↑ → <b>wider</b></td></tr>
<tr><td>n ↑</td><td><b>narrower</b>; n × 4 → E ÷ 2</td></tr>
<tr><td>σ ↑</td><td><b>wider</b></td></tr>
<tr><td>x̄ changes</td><td>width unchanged</td></tr></tbody></table></div>

<div class="box s71"><h2>7-1 · Sample size for μ</h2>
<span class="fb">n = (z<sub>α/2</sub> · σ / E)²   → round UP</span>
<p>"within 2" ⟹ E = 2. Ex 7-4: (2.58·4.2/2)² = 29.35 → <b>30</b>. Ex 21: (1.96·7.5/2)² = 54.02 → <b>55</b>.</p>
<span class="ar">نقرّب للأعلى دائمًا حتى لو كان الكسر صغيرًا.</span></div>

<div class="box s72"><h2>7-2 · CI for μ, σ unknown (t)</h2>
<span class="fb">x̄ − t·s/√n &lt; μ &lt; x̄ + t·s/√n</span>
<span class="fb">E = t<sub>α/2</sub>·s/√n    d.f. = n − 1</span>
<p><b>t curve</b>: bell-shaped, symmetric about 0, mean = median = mode = 0, variance &gt; 1, fatter tails than z, a family by d.f., → z as n grows (Table F ∞ row = z).</p>
<span class="ar">σ مجهولة ← نستخدم s و t بدرجات حرية n − 1. منحنى t أعرض من z فالفترة أعرض.</span></div>

<div class="box s72"><h2>Table F (two-tailed confidence)</h2>
<table><thead><tr><th>d.f.</th><th>90%</th><th>95%</th><th>99%</th></tr></thead><tbody>{tf}
<tr><td>∞ (z)</td><td>1.645</td><td>1.960</td><td>2.576</td></tr></tbody></table>
<p>Row = d.f., column = confidence. d.f. missing → use next <b>smaller</b>. Ex 7-5: n = 22 → d.f. 21 → <b>2.080</b>.</p></div>

<div class="box s72"><h2>7-2 · Worked</h2>
<p>Ex 7-6: 42 ± 2.201(8/√12) = 42 ± 5.08 ⟹ <b>36.92 &lt; μ &lt; 47.08</b> (slide prints s/n: typo).</p>
<p>Ex 7-7 (raw): x̄ = 7041.4, s = 1610.3, d.f. 6, t = 3.707 ⟹ <b>4785.2 &lt; μ &lt; 9297.6</b>.</p>
<p>Ex 5: 44.2 ± 1.761(2.6/√15) ⟹ <b>43.0 &lt; μ &lt; 45.4</b>.</p></div>

<div class="box s73"><h2>7-3 · Proportions</h2>
<span class="fb">p̂ = X/n &nbsp;&nbsp; q̂ = 1 − p̂ = (n − X)/n</span>
<span class="fb">p̂ − z√(p̂q̂/n) &lt; p &lt; p̂ + z√(p̂q̂/n)</span>
<p><b>Need</b> np̂ ≥ 5 and nq̂ ≥ 5; random sample; binomial conditions. Always <b>z</b>. 33% → 0.33.</p>
<p>Ex 7-8: 45/150 → p̂ 0.30, q̂ 0.70. Ex 7-9: 0.23 ± 1.65√(0.23·0.77/1404) = 0.23 ± 0.019 ⟹ <b>21.1% &lt; p &lt; 24.9%</b>. Ex 3: <b>0.301 &lt; p &lt; 0.359</b>.</p></div>

<div class="box s73"><h2>7-3 · Sample size for a proportion</h2>
<span class="fb">n = p̂q̂ (z/E)²   no estimate: p̂ = q̂ = 0.5</span>
<p>"within 2%" ⟹ E = <b>0.02</b>. 0.5 maximises p̂q̂ (0.25) → safest n.</p>
<p>Ex 7-11: 0.4·0.6·(1.96/0.02)² = 2304.96 → <b>2305</b>. Ex 7-12: <b>2401</b> (+96). Ex 15: 0.2·0.8·49² = 384.16 → <b>385</b>; no estimate <b>601</b>.</p>
<span class="ar">بدون تقدير سابق نستخدم 0.5 لأنها تعطي أكبر حجم عينة.</span></div>

<div class="box tr"><h2>Reverse questions</h2>
<table><tbody><tr><td>x̄ or p̂</td><td>(LCL + UCL)/2</td></tr>
<tr><td>E</td><td>(UCL − LCL)/2</td></tr>
<tr><td>σ</td><td>E√n / z</td></tr>
<tr><td>conf. level</td><td>z = E√n/σ → 2·area(z) − 1</td></tr>
<tr><td>90% from 95%</td><td>E × 1.65/1.96, same centre</td></tr>
<tr><td>"is 160 plausible?"</td><td>inside → yes; outside → no</td></tr>
<tr><td>X from a p interval</td><td>X = n·p̂</td></tr></tbody></table></div>

<div class="box ex"><h2>R (lab quiz: CLO7-E, CLO8-C)</h2>
<pre class="r">qnorm(0.975)  # 1.96   qt(0.975, df=21)  # 2.080
xbar + c(-1,1)*qnorm(0.975)*sigma/sqrt(n)
t.test(x, conf.level = 0.99)
phat + c(-1,1)*qnorm(0.95)*sqrt(phat*(1-phat)/n)
ceiling((qnorm(0.995)*4.2/2)^2)   # round up</pre>
<p>t.test output: read "<b>confidence interval</b>" and "<b>mean of x</b>"; df = n − 1. t and p-value are for Chapter 8.</p></div>

<div class="box tr"><h2>Ten traps</h2>
<ol><li>z with s given</li><li>d.f. = n</li><li>s/n not s/√n</li><li>2.05 for 98%</li><li>n rounded down</li><li>E = 3 for "3%"</li><li>p̂ as a count</li><li>no np̂ ≥ 5 / normality check</li><li>interpretation about individuals</li><li>rounding mid-calculation</li></ol></div>

</div></div>"""

if __name__ == "__main__":
    Z = os.environ.get("Z", "1.0")
    doc = head("Chapter 7 One-Page Sheet") + CSS.replace("zoom:ZOOM", "zoom:" + Z) + figs7.keep_case(markup(BODY, {}))
    src = "/home/user/STAT2101/Chapter7/html/One-Page-Sheet.html"
    open(src, "w", encoding="utf-8").write(doc)
    json.dump([dict(src=src, out="/home/user/STAT2101/Chapter7/STAT2101-Ch7-07-One-Page-Sheet.pdf", title="sheet")],
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet7.json"), "w"))
