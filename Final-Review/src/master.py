"""File 01: the master sheet, every chapter in dense three-column boxes."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, "/home/user/STAT2101/Chapter3/src")
import figsF  # noqa: F401  (bidi patch)
import figs5
from ch3lib import head, markup

CSS = open("/home/user/STAT2101/Chapter4/Sections-4-3-4-5/src/sheet43.py", encoding="utf-8").read().split('CSS = """')[1].split('"""')[0]
CSS = CSS.replace("</style>", """
.c1{--sec:var(--ink-1);--wash:var(--ink-1-wash)} .c2{--sec:var(--ink-2);--wash:var(--ink-2-wash)} .c3{--sec:var(--ink-3);--wash:var(--ink-3-wash)} .c4{--sec:var(--ink-4);--wash:var(--ink-4-wash)}
.chh{break-inside:avoid;break-after:avoid;font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.05em;color:#fff;background:var(--sec);padding:3px 6px;border-radius:3px;margin:3px 0 4px}
.chh span{font-weight:400;opacity:.85}
span.g{text-transform:none} pre.r{font-family:var(--mono);font-size:8.3px;line-height:1.33;margin:2px 0;white-space:pre-wrap;background:var(--wash);padding:2px 4px;border-radius:2px}
.kw{font-family:var(--mono);font-size:8.6px;background:var(--wash);padding:0 3px;border-radius:2px}
.box .ar{font-size:9.3px} .box h2 .lc{text-transform:none} .grp{break-inside:avoid}
</style>""")

BODY = r"""<div class="wrap">
<div class="top"><h1>STAT 2101 · Master Sheet · All Chapters</h1>
<div class="sub">Final exam 45% · 29/12/2026 · 8:00–11:00 am · Ch 1–8 + 10 · built from the doctors' slides<br>ورقة المراجعة الشاملة: كل الفصول في مكان واحد</div></div>
<div class="cols">

<div class="box tr"><h2>How to use this sheet</h2>
<p>Each chapter has a coloured band. Inside: <b>what to know</b>, <b>the formulas</b>, <b>the decision</b>, <b>the trap</b>. Cover a box, say it aloud, uncover, check. A box you cannot reproduce goes on tomorrow's list.</p>
<p>Companion files: <b>02</b> formula map (how formulas connect) · <b>03</b> probability playbook · <b>04</b> Ch 6–7–8 decision guide.</p>
<span class="ar">غطِّ الصندوق، اشرحه بصوت عالٍ، ثم اكشفه وقارن. أي صندوق لا تستطيع إعادته يدخل قائمة الغد.</span></div>

<div class="box tr"><h2>5-day plan to the final</h2>
<table><tbody>
<tr><td><b>Thu 24</b></td><td>Ch 6 (normal, CLT, approx.) + file 04 pages 1–2</td></tr>
<tr><td><b>Fri 25</b></td><td>Ch 7 + Ch 8 (5 steps, z / t / p tests) + file 04 rest</td></tr>
<tr><td><b>Sat 26</b></td><td>Ch 10 + Ch 5; formula map (02) from memory</td></tr>
<tr><td><b>Sun 27</b></td><td>Ch 1–4 fast pass (midterm material) + playbook (03)</td></tr>
<tr><td><b>Mon 28</b></td><td>mixed questions, timed; this sheet twice; sleep early</td></tr>
<tr><td><b>Exam day</b></td><td>this sheet only; no new material</td></tr></tbody></table>
<p>Chapters 5–10 were not on the midterm, so expect them to carry a large share of the final. Ch 4 probability feeds Ch 5–6, so it is never "old".</p>
<span class="ar">الفصول 5 إلى 10 لم تدخل الميدتيرم، فتوقع أن تأخذ جزءًا كبيرًا من النهائي. والاحتمالات (الفصل 4) أساس الفصلين 5 و 6.</span></div>

<div class="box tr"><h2>Exam-room strategy (3 hours)</h2>
<ol><li>First 5 min: read all questions, mark easy ones; do them first.</li>
<li>Before any formula write the <b>given</b> line: n, x̄, σ or s, p, α.</li>
<li>Underline the <b>last sentence</b>: probability / estimate / test.</li>
<li>Draw the curve and shade it for every normal, CI and test question.</li>
<li>Keep 4 decimals inside, round only the final answer.</li>
<li>End every answer with one sentence in words (interpretation = marks).</li>
<li>Last 15 min: check units, ± signs, "at least" vs "more than", √n.</li></ol></div>

<div class="grp"><div class="chh c1">CH 1 · NATURE OF STATISTICS <span>· classify and justify</span></div>
<div class="box c1"><h2>Terms</h2>
<p><b>Descriptive</b>: organise, summarise, present data. <b>Inferential</b>: generalise from a sample to a population (estimate, test, predict).</p>
<p><b>Population</b> = all subjects · <b>sample</b> = a part · <b>parameter</b> (μ, σ, p) describes a population · <b>statistic</b> (x̄, s, p̂) describes a sample.</p>
<p>A sample % reported as is ("55% of those surveyed") = <b>descriptive</b>.</p></div></div>
<div class="box c1"><h2>Variables and levels</h2>
<table><tbody>
<tr><td>category, no order</td><td>qualitative · <b>nominal</b> (ID number too)</td></tr>
<tr><td>category, ordered</td><td>qualitative · <b>ordinal</b> (grades, ranks)</td></tr>
<tr><td>number, no true zero</td><td><b>interval</b> (°C, year, IQ)</td></tr>
<tr><td>number, true zero</td><td><b>ratio</b> (height, time, money)</td></tr>
<tr><td>counted / measured</td><td><b>discrete</b> / <b>continuous</b></td></tr></tbody></table>
<p>Boundaries of a measured value: ± half the last unit (17.6 → 17.55–17.65).</p></div>
<div class="box c1"><h2>Sampling</h2>
<table><tbody>
<tr><td><b>random</b></td><td>every subject equal chance (table / numbers)</td></tr>
<tr><td><b>systematic</b></td><td>every kᵗʰ, k = N/n rounded <b>down</b></td></tr>
<tr><td><b>stratified</b></td><td>some from <b>every</b> group</td></tr>
<tr><td><b>cluster</b></td><td><b>all</b> from some groups</td></tr>
<tr><td>convenience / volunteer</td><td>not random → biased</td></tr></tbody></table>
<span class="ar">الطبقية: من كل مجموعة بعضها. العنقودية: كل أفراد بعض المجموعات.</span></div>

<div class="grp"><div class="chh c2">CH 2 · FREQUENCY DISTRIBUTIONS AND GRAPHS</div>
<div class="box c2"><h2>Grouped table</h2>
<span class="fb">width = (H − L)/k → round UP (4.0 → 5)</span>
<p>Next LCL = LCL + width · UCL = next LCL − 1 · boundaries ± 0.5 · midpoint = (LCL + UCL)/2 · RF = f/n · CF running total (ends at n).</p></div></div>
<div class="box c2"><h2>Which graph, which x-axis</h2>
<table><tbody>
<tr><td>histogram</td><td>class <b>boundaries</b>, no gaps</td></tr>
<tr><td>frequency polygon</td><td><b>midpoints</b> + empty class each end</td></tr>
<tr><td>ogive</td><td><b>upper boundaries</b>, starts at 0</td></tr>
<tr><td>bar / pie</td><td>categories (bars with gaps)</td></tr>
<tr><td>time series / stem-leaf</td><td>time / stems with key</td></tr></tbody></table>
<p>Skew is named after the <b>tail</b>: long right tail = right (positively) skewed.</p></div>

<div class="grp"><div class="chh c3">CH 3 · DATA DESCRIPTION</div>
<div class="box c3"><h2>Centre</h2>
<p>x̄ = ΣX/n · grouped x̄ = Σf·Xₘ/n · median: order, position (n+1)/2 · mode · midrange (L+H)/2 · weighted x̄ = ΣwX/Σw.</p>
<p>Nominal → mode · outliers / skew / salary → median · equal importance → mean. Right skew: mean &gt; median &gt; mode.</p></div></div>
<div class="box c3"><h2>Spread</h2>
<span class="fb">s² = [nΣX² − (ΣX)²] / [n(n − 1)]   σ² ÷ N</span>
<p>Range = H − L · s = √s² · <b>CVar = s/x̄ × 100%</b> (compare different units or means) · range rule s ≈ R/4.</p>
<p><b>Chebyshev</b> (any shape): at least 1 − 1/k². k = 2 → 75%, k = 3 → 88.89%. <b>Empirical</b> (bell): 68 / 95 / 99.7%.</p></div>
<div class="box c3"><h2>Position and EDA</h2>
<p><b>z = (X − x̄)/s</b> compares across groups. Percentile rank = (below + 0.5)/n × 100. Position of Pₚ: c = n·p/100 (whole → average c, c+1; decimal → round up).</p>
<p>Five-number: min, Q₁, MD, Q₃, max · IQR = Q₃ − Q₁ · outlier if &lt; Q₁ − 1.5·IQR or &gt; Q₃ + 1.5·IQR.</p>
<p>Adding c to data: centre +c, spread same. Multiplying by c: both × c.</p>
<span class="ar">إضافة ثابت تغيّر المتوسط فقط، والضرب في ثابت يغيّر المتوسط والانحراف معًا.</span></div>

<div class="grp"><div class="chh c4">CH 4 · PROBABILITY AND COUNTING</div>
<div class="box c4"><h2>Rules</h2>
<span class="fb">P(E) = n(E)/n(S)   P(Ē) = 1 − P(E)</span>
<span class="fb">P(A or B) = P(A) + P(B) − P(A and B)</span>
<span class="fb">P(A and B) = P(A)·P(B|A)   (indep.: P(A)P(B))</span>
<span class="fb">P(B|A) = P(A and B)/P(A)</span>
<p>Mutually exclusive: P(A and B) = 0 (cannot both happen). Independent: P(B|A) = P(B) (one does not change the other). <b>Not the same thing.</b></p>
<p>At least one = 1 − P(none). Two-way table: "given" → divide by that row/column total.</p></div></div>
<div class="box c4"><h2>Counting</h2>
<p>Fundamental: k₁·k₂·…· · nʳ with repetition · n! · <b>nPr = n!/(n−r)!</b> order matters · <b>nCr = n!/[(n−r)!r!]</b> order does not · identical objects n!/(a!b!…).</p>
<p>Probability with counting: P = (ways for E)/(all ways), e.g. 2 women of 3 chosen from 5W, 4M: ₅C₂·₄C₁/₉C₃.</p>
<span class="ar">هل الترتيب مهم؟ نعم → تباديل P. لا → توافيق C. ثم الاحتمال = عدد طرق الحدث ÷ كل الطرق.</span></div>

<div class="grp"><div class="chh c1">CH 5 · DISCRETE DISTRIBUTIONS</div>
<div class="box c1"><h2>Any discrete X (table)</h2>
<span class="fb">ΣP(X) = 1 and 0 ≤ P(X) ≤ 1</span>
<span class="fb">μ = E(X) = ΣX·P(X)   σ² = ΣX²·P(X) − μ²</span>
<p>Four columns X | P | XP | X²P. Gain = prize − cost. Fair game: E(X) = 0. Negative X allowed, negative P never.</p></div></div>
<div class="box c1"><h2>Binomial</h2>
<p>4 checks: fixed n · two outcomes · independent · same p.</p>
<span class="fb">P(X) = nCx · pˣ · qⁿ⁻ˣ   μ = np   σ² = npq</span>
<p>Words → list of X first: at least 3 = 3,…,n · more than 3 = 4,…,n · at most 3 = 0,…,3. Complement for long lists. Table B: n block, X row, p column.</p>
<span class="ar">بدون إرجاع من مجموعة صغيرة ليس ذا حدين. واحسب q = 1 − p دائمًا.</span></div>

<div class="grp"><div class="chh c2">CH 6 · NORMAL DISTRIBUTION</div>
<div class="box c2"><h2>Properties</h2>
<p>Bell-shaped, unimodal, symmetric about μ; mean = median = mode; continuous; never touches the x-axis; total area = 1; 68–95–99.7% within 1, 2, 3σ. Standard normal Z ~ N(0, 1).</p>
<p><b>P(X = a) = 0</b>, so &lt; and ≤ give the same area.</p></div></div>
<div class="box c2"><h2>Areas and values</h2>
<span class="fb">z = (X − μ)/σ    X = μ + z·σ</span>
<p>Left of z: table · right: 1 − table · between: difference. Marks N(70, 12): P(X &lt; 40) = 0.0062 · P(X &gt; 85) = 0.1056 · P(40 &lt; X &lt; 85) = 0.8882.</p>
<p>Top 5% → area 0.95 → z = 1.645 → X = 70 + 1.645(12) = <b>89.74</b>. Count = n × probability (6-8: 100 × 0.0918 ≈ 9).</p></div>
<div class="box c2"><h2>Normality check (6-2)</h2>
<span class="fb">PC = 3(x̄ − median)/s</span>
<p>PC ≥ 1 sig. right skew · PC ≤ −1 sig. left skew · −1 &lt; PC &lt; 1 not significantly skewed. Also histogram shape and outliers (6-11: PC = 0.15 → approx. normal).</p></div>
<div class="box c2"><h2>CLT and sample means (6-3)</h2>
<span class="fb">μₓ̄ = μ   σₓ̄ = σ/√n   z = (x̄ − μ)/(σ/√n)</span>
<p>Use when X is normal (any n) or n ≥ 30. "a sample of n … the <b>mean</b> …" → σ/√n. 6-13: z = 1.94 → 0.0262 · 6-14: 0.8854.</p></div>
<div class="box c2"><h2>Normal approx. to binomial (6-4)</h2>
<p>Check np ≥ 5 and nq ≥ 5 · μ = np · σ = √(npq) · continuity ±0.5:</p>
<table><tbody><tr><td>X = a</td><td>a − 0.5 &lt; X &lt; a + 0.5</td></tr><tr><td>X ≥ a</td><td>X &gt; a − 0.5</td></tr><tr><td>X &gt; a</td><td>X &gt; a + 0.5</td></tr>
<tr><td>X ≤ a</td><td>X &lt; a + 0.5</td></tr><tr><td>X &lt; a</td><td>X &lt; a − 0.5</td></tr></tbody></table>
<p>6-16: P(X = 62), n 200, p 0.25 → 0.0094 · Ex 15: P(X ≤ 92), n 400, p 0.22 → 0.7054.</p></div>

<div class="grp"><div class="chh c3">CH 7 · CONFIDENCE INTERVALS</div>
<div class="box c3"><h2>Intervals = estimate ± E</h2>
<span class="fb">σ known: x̄ ± z·σ/√n</span>
<span class="fb">σ unknown: x̄ ± t·s/√n, d.f. = n − 1</span>
<span class="fb">proportion: p̂ ± z√(p̂q̂/n), p̂ = X/n</span>
<table><thead><tr><th>conf.</th><th>90%</th><th>95%</th><th>98%</th><th>99%</th></tr></thead><tbody><tr><td>z</td><td>1.65</td><td>1.96</td><td>2.33</td><td>2.58</td></tr></tbody></table>
<p>Ex 7-1: 54 ± 1.96(6/√50) → 52.3 &lt; μ &lt; 55.7.</p></div></div>
<div class="box c3"><h2>Sample size and meaning</h2>
<span class="fb">n = (z·σ/E)²   n = p̂q̂(z/E)²  → round UP</span>
<p>No p̂ given → use 0.5. "Within 3%" → E = 0.03.</p>
<p>✔ "We are 95% confident that the population mean is between … and …". Wider with more confidence, narrower with larger n.</p></div>

<div class="grp"><div class="chh c4">CH 8 · HYPOTHESIS TESTING</div>
<div class="box c4"><h2>Set-up and errors</h2>
<p>H₀ always has =, ≤ or ≥; H₁ has ≠, &lt; or &gt;. The claim can be either; mark it "(claim)".</p>
<p>Type I = reject a true H₀ (prob α) · Type II = do not reject a false H₀ (β). α + β ≠ 1; smaller α → larger β.</p></div></div>
<div class="box c4"><h2>Five steps (both methods)</h2>
<ol><li>H₀, H₁, claim</li><li>critical value (I) / test value (II)</li><li>test value (I) / P-value (II)</li><li>reject if in region · if P-value ≤ α</li><li>sentence about the <b>claim</b></li></ol>
<span class="fb">z = (x̄ − μ₀)/(σ/√n) · t = (x̄ − μ₀)/(s/√n)</span>
<span class="fb">z = (p̂ − p₀)/√(p₀q₀/n)   (p₀ in the root!)</span>
<p>Critical z: one-tail 0.10 → 1.28, 0.05 → 1.65, 0.01 → 2.33; two-tail 0.05 → ±1.96, 0.01 → ±2.58.</p></div>
<div class="box c4"><h2>Conclusion wording</h2>
<table><thead><tr><th></th><th>claim is H₀</th><th>claim is H₁</th></tr></thead><tbody>
<tr><td>reject</td><td>enough evidence to <b>reject</b> the claim</td><td>enough evidence to <b>support</b> the claim</td></tr>
<tr><td>not reject</td><td>not enough evidence to reject the claim</td><td>not enough evidence to support the claim</td></tr></tbody></table>
<p>8-5: z = 3.04 &gt; 2.58 reject · 8-6: P = 0.0113 &lt; 0.05 reject · 8-19: z = −1.75 &gt; −2.33 not reject.</p></div>

<div class="grp"><div class="chh c1">CH 10 · CORRELATION AND REGRESSION</div>
<div class="box c1"><h2>Correlation <span class="lc">r</span></h2>
<span class="fb">r = [nΣxy − ΣxΣy] / √{[nΣx² − (Σx)²][nΣy² − (Σy)²]}</span>
<p>−1 ≤ r ≤ 1, no units, same if x and y swap, sensitive to outliers. r near ±1 strong, near 0 no <b>linear</b> relation. Correlation ≠ causation.</p>
<p>Test: H₀: ρ = 0 · <b>t = r√[(n − 2)/(1 − r²)]</b>, d.f. = n − 2.</p></div></div>
<div class="box c1"><h2>Regression line <span class="lc">y′ = a + bx</span></h2>
<span class="fb">b = [nΣxy − ΣxΣy] / [nΣx² − (Σx)²]   a = ȳ − b·x̄</span>
<p>x = explanatory (independent), y = response. b = change in y′ per 1 unit of x; a = y′ at x = 0. Residual = y − y′.</p>
<p>Absences: r = −0.944, y′ = 102.49 − 3.622x, x = 15 → 48.2; residual 43 − 48.2 ≈ −5 (model over-predicts). <b>r² = 0.891</b>: 89.1% of the variation in y is explained by x.</p>
<p>Test of ρ: t = −0.944√(5/0.109) = −6.41, |t| &gt; 2.571 → significant.</p>
<span class="ar">r يقيس قوة واتجاه العلاقة الخطية فقط. r² نسبة التباين في y التي يفسرها x. والارتباط لا يعني السببية.</span></div>

<div class="box tr"><h2>R across the course</h2>
<pre class="r">summary(x); sd(x); quantile(x)
boxplot(x); hist(x); table(x)
dbinom(3,10,.2)    # P(X = 3)
pbinom(2,10,.3)    # P(X ≤ 2)
pnorm(85,70,12)    # area left of 85
qnorm(.95,70,12)   # top-5% cut-off
t.test(x, mu=36, alternative="greater")
cor(x,y); lm(y ~ x)</pre></div>

<div class="box tr"><h2>The 12 most expensive traps</h2>
<ol><li>σ/√n forgotten for a <b>sample mean</b></li><li>z used when only s is given (needs t)</li><li>p̂ in the root of a <b>test</b> (use p₀)</li><li>"at least" vs "more than" (±0.5 side)</li><li>width rounded to nearest, not up</li><li>sample size rounded down</li><li>CI read as "95% of the data"</li><li>H₀ written with ≠ or &lt;</li><li>conclusion about H₀, not about the claim</li><li>P(X = a) ≠ 0 in a normal</li><li>stratified vs cluster swapped</li><li>r used to claim causation</li></ol></div>

</div></div>"""

if __name__ == "__main__":
    Z = os.environ.get("Z", "1.0")
    doc = head("STAT 2101 Master Sheet") + CSS.replace("zoom:ZOOM", "zoom:" + Z) + figs5.keep_case(markup(BODY, {}))
    os.makedirs("/home/user/STAT2101/Final-Review/html", exist_ok=True)
    src = "/home/user/STAT2101/Final-Review/html/01-Master-Sheet.html"
    open(src, "w", encoding="utf-8").write(doc)
    json.dump([dict(src=src, out="/home/user/STAT2101/Final-Review/STAT2101-Final-01-Master-Sheet.pdf", title="master")], open(os.path.join(HERE, "master.json"), "w"))
