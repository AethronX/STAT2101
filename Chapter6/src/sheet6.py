import sys; sys.path.insert(0, "/home/user/STAT2101/common")
import chapset
BODY = """<div class="wrap">
<div class="top"><h1>Chapter 6 · The Normal Distribution · One-Page Sheet</h1>
<div class="sub">STAT 2101 · SQU · Dr. Yasir's slides · 6-1 to 6-4 · Final 45%<br>ورقة الفصل السادس كاملًا: المساحات، المسائل العكسية، نظرية النهاية المركزية، التقريب</div></div>
<div class="cols">
<div class="box c1"><h2>Properties (6-1)</h2>
<p>Bell-shaped, unimodal, symmetric about μ, mean = median = mode, continuous, never touches the x-axis, <b>total area = 1</b>. 68 / 95 / 99.7% within 1, 2, 3σ.</p>
<p><b>P(X = a) = 0</b> → P(X &lt; a) = P(X ≤ a). Area = probability = proportion.</p>
<span class="ar">المساحة تحت المنحنى = احتمال. والنقطة الواحدة مساحتها صفر.</span></div>
<div class="box c1"><h2>Areas: three steps</h2>
<span class="fb">z = (X − μ)/σ</span>
<ol><li>draw the curve, shade the area</li><li>X → z (2 decimals)</li><li>Table E = area to the <b>left</b></li></ol>
<table><tbody><tr><td>left (&lt;)</td><td>table</td></tr><tr><td>right (&gt;)</td><td>1 − table</td></tr><tr><td>between</td><td>table(z₂) − table(z₁)</td></tr><tr><td>how many of N</td><td>N × P, round</td></tr></tbody></table>
<p>6-1: left of 1.73 = 0.9582 · 6-2: right of −1.24 = 0.8925</p></div>
<div class="box c1"><h2>Marks N(70, 12)</h2>
<table><tbody><tr><td>P(X &lt; 40)</td><td>z −2.50</td><td>0.0062</td></tr><tr><td>P(X &gt; 40)</td><td></td><td>0.9938</td></tr><tr><td>P(40 &lt; X &lt; 70)</td><td></td><td>0.4938</td></tr>
<tr><td>P(X &lt; 85)</td><td>z 1.25</td><td>0.8944</td></tr><tr><td>P(X &gt; 85)</td><td></td><td>0.1056</td></tr><tr><td>P(70 &lt; X &lt; 85)</td><td></td><td>0.3944</td></tr><tr><td>P(40 &lt; X &lt; 85)</td><td></td><td>0.8882</td></tr></tbody></table>
<p>6-7: 27–31 lb → 0.6247; &gt; 30.2 → 0.1357 · 6-8: z −1.33 → 0.0918 × 100 ≈ 9 · Teachers: 0.3031; &gt; $40 000 → 0.9131</p></div>
<div class="box c2"><h2>Inverse: area → X</h2>
<span class="fb">X = μ + z·σ</span>
<p>Look for the area <b>inside</b> the table, read z in the margins. Top 5% → left 0.95 → z 1.645 → 70 + 1.645(12) = <b>89.74</b>.</p>
<table><tbody><tr><td>top 10% / 5% / 2.5% / 1%</td><td>1.28 / 1.645 / 1.96 / 2.33</td></tr><tr><td>middle 90% / 95% / 99%</td><td>±1.645 / ±1.96 / ±2.58</td></tr><tr><td>Q₁, Q₃</td><td>∓0.67</td></tr></tbody></table>
<p>Ex 36: σ = 6, 3.75% left of 85 → z −1.78 → μ = 85 + 1.78(6) = <b>95.68</b>. Two unknowns (μ, σ) → two equations.</p>
<span class="ar">«أعلى 5%» = مساحة يسار 0.95. وإذا كانت X أقل من μ فإن z سالبة.</span></div>
<div class="box c2"><h2>Normality (6-2)</h2>
<span class="fb">PC = 3(x̄ − median)/s</span>
<p>PC ≥ 1 sig. right skew · PC ≤ −1 sig. left skew · otherwise not sig. skewed. Also check histogram and outliers.</p>
<p>6-11: 3(79.5 − 77.5)/40.45 = 0.15 → approx. normal · Ex 42 runs: −0.99 → not sig. (borderline)</p></div>
<div class="box c3"><h2>CLT: sample means (6-3)</h2>
<span class="fb">μ<sub>x̄</sub> = μ   σ<sub>x̄</sub> = σ/√n</span>
<span class="fb">z = (x̄ − μ)/(σ/√n)</span>
<p>Use when X is normal (any n) or n ≥ 30. Clue: "a sample of n … the <b>mean</b>".</p>
<p>6-13: (26.3 − 25)/(3/√20) = 1.94 → <b>0.0262</b> · 6-14: SE 0.3, z −2 and 1.33 → <b>0.8854</b></p>
<p>Same question for one child: z 0.43 → 0.3336. Larger n → smaller SE.</p>
<span class="ar">كلمة «متوسط» مع حجم عينة = اقسم σ على √n.</span></div>
<div class="box c4"><h2>Normal approx. to binomial (6-4)</h2>
<span class="fb">np ≥ 5 and nq ≥ 5 · μ = np · σ = √(npq)</span>
<table><tbody><tr><td>X = a</td><td>a − 0.5 to a + 0.5</td></tr><tr><td>X ≥ a</td><td>&gt; a − 0.5</td></tr><tr><td>X &gt; a</td><td>&gt; a + 0.5</td></tr><tr><td>X ≤ a</td><td>&lt; a + 0.5</td></tr><tr><td>X &lt; a</td><td>&lt; a − 0.5</td></tr></tbody></table>
<p>Ex 7: (a) yes (b) no, nq = 4 (c) no, nq = 4</p></div>
<div class="box c4"><h2>6-4 slide answers</h2>
<table><tbody><tr><td>6-16 n 200, p .25, X = 62</td><td>61.5–62.5, z 1.88, 2.04</td><td>0.0094</td></tr>
<tr><td>Ex 15 n 400, p .22, X ≤ 92</td><td>&lt; 92.5, z 0.54</td><td>0.7054</td></tr><tr><td>6-17 n 200, p .1, X ≥ 10</td><td>&gt; 9.5, z −2.47</td><td>0.9932</td></tr>
<tr><td>coin 100, X = 50</td><td>z ±0.1</td><td>0.0796</td></tr><tr><td>coin 100, X ≥ 50</td><td>&gt; 49.5</td><td>0.5398</td></tr><tr><td>Ex 16 n 150, p .289, X &gt; 50</td><td>&gt; 50.5, z 1.29</td><td>0.0985</td></tr></tbody></table>
<span class="ar">العدد الحدّي داخل المطلوب ← الحافة الخارجية، وخارج المطلوب ← الحافة الداخلية.</span></div>
<div class="box tr"><h2>Which formula?</h2>
<table><tbody><tr><td>one value</td><td>(X − μ)/σ</td></tr><tr><td>a sample mean</td><td>(x̄ − μ)/(σ/√n)</td></tr><tr><td>count, large n</td><td>(X ± 0.5 − np)/√(npq)</td></tr><tr><td>value from area</td><td>μ + zσ</td></tr></tbody></table></div>
<div class="box tr"><h2>R (Lab 7)</h2>
<pre class="r">pnorm(85, 70, 12)       # left area
1 - pnorm(85, 70, 12)   # right area
qnorm(0.95, 70, 12)     # cut-off
pnorm(26.3, 25, 3/sqrt(20))</pre></div>
<div class="box tr"><h2>Top traps</h2>
<ol><li>right area given as the table value (forgot 1 −)</li><li>σ instead of σ/√n for a mean</li><li>top 5% looked up as 0.05</li><li>positive z for X below μ</li><li>±0.5 on the wrong side</li><li>approximating when nq &lt; 5</li><li>σ = npq (that is the variance)</li></ol></div>
</div></div>"""
if __name__ == "__main__":
    chapset.sheet("/home/user/STAT2101/Chapter6/html/06-One-Page-Sheet.html", "/home/user/STAT2101/Chapter6/STAT2101-Ch6-06-One-Page-Sheet.pdf", "Chapter 6 One-Page Sheet", BODY, "/home/user/STAT2101/Chapter6/src/sheet6.json")
