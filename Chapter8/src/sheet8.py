import sys; sys.path.insert(0, "/home/user/STAT2101/common")
import chapset
BODY = """<div class="wrap">
<div class="top"><h1>Chapter 8 · Hypothesis Testing · One-Page Sheet</h1>
<div class="sub">STAT 2101 · SQU · Dr. Yasir's slides · 8-1 to 8-4 · Final 45%<br>ورقة الفصل الثامن: الخطوات الخمس، الأخطاء، اختبارات z و t والنسبة</div></div>
<div class="cols">
<div class="box c1"><h2>Hypotheses (8-1)</h2>
<p><b>H₀</b>: accepted value, contains =, ≤, ≥. <b>H₁</b>: ≠, &lt;, &gt;. The tail follows H₁.</p>
<table><tbody><tr><td>more than, exceeds</td><td>H₁: &gt;</td><td>right</td></tr><tr><td>less than, fewer</td><td>H₁: &lt;</td><td>left</td></tr><tr><td>different, changed</td><td>H₁: ≠</td><td>two</td></tr>
<tr><td>at most, no more than</td><td>H₀: ≤</td><td>right</td></tr><tr><td>at least, no less than</td><td>H₀: ≥</td><td>left</td></tr><tr><td>is, equals, still</td><td>H₀: =</td><td>two</td></tr></tbody></table>
<span class="ar">≤ و ≥ و = في H₀ دائمًا، والذيل يتبع H₁ وليس الادعاء.</span></div>
<div class="box c1"><h2>Errors</h2>
<table><tbody><tr><td></td><td>H₀ true</td><td>H₀ false</td></tr><tr><td>reject H₀</td><td><b>Type I (α)</b></td><td>correct</td></tr><tr><td>do not reject</td><td>correct</td><td><b>Type II (β)</b></td></tr></tbody></table>
<p>α + β ≠ 1 · α ↓ ⇒ β ↑ · α = level of significance</p></div>
<div class="box c1"><h2>Critical z values</h2>
<table><tbody><tr><td>α</td><td>right</td><td>left</td><td>two</td></tr><tr><td>0.10</td><td>1.28</td><td>−1.28</td><td>±1.65</td></tr><tr><td>0.05</td><td>1.65</td><td>−1.65</td><td>±1.96</td></tr><tr><td>0.01</td><td>2.33</td><td>−2.33</td><td>±2.58</td></tr></tbody></table></div>
<div class="box c2"><h2>Five steps</h2>
<ol><li>H₀, H₁, mark the claim</li><li>critical value (Method I)</li><li>test value</li><li>decide: in critical region, or <b>P-value ≤ α</b> → reject H₀</li><li>sentence about the claim</li></ol>
<table><tbody><tr><td></td><td>claim = H₀</td><td>claim = H₁</td></tr><tr><td>reject</td><td>enough evidence to <b>reject</b> the claim</td><td>enough evidence to <b>support</b> the claim</td></tr><tr><td>not reject</td><td>not enough evidence to reject</td><td>not enough evidence to support</td></tr></tbody></table>
<p>P-value: right P(Z &gt; z₀) · left P(Z &lt; z₀) · two 2P(Z &gt; |z₀|)</p></div>
<div class="box c2"><h2>z test for μ (σ known) · 8-2</h2>
<span class="fb">z = (x̄ − μ₀)/(σ/√n)</span>
<p>8-5 rehab: (26343 − 24672)/(3251/√35) = <b>3.04</b> &gt; 2.58 → reject, support (≠)</p>
<p>8-6 tuition: (5950 − 5700)/(659/6) = <b>2.28</b>, P = 0.0113 ≤ 0.05 → reject, support (&gt;). At 0.01: not rejected.</p>
<p>Board: (11.2 − 12.4)/(2/√15) = <b>−2.32</b> &lt; −1.28 → reject (claim &lt; 12.4)</p></div>
<div class="box c3"><h2>t test for μ (σ unknown) · 8-3</h2>
<span class="fb">t = (x̄ − μ₀)/(s/√n), d.f. = n − 1</span>
<p>8-9: α .01, d.f. 24, left → −2.492 · 8-10: α .10, d.f. 18, two → ±1.734</p>
<p>8-12 infections: (17.7 − 16.3)/(1.8/√10) = <b>2.460</b> &gt; 2.262 → reject; claim = H₀ → <b>reject the claim</b></p>
<p><b>P-value interval</b>: place |t| between two row values, read the headings.</p>
<p>8-14: t 2.056, d.f. 10, right → 0.025 &lt; P &lt; 0.05 · 8-15: t 2.983, d.f. 5, two → 0.02 &lt; P &lt; 0.05</p>
<p>8-16 joggers: (40.6 − 36.7)/(6/√15) = <b>2.517</b>, d.f. 14 → 0.01 &lt; P &lt; 0.025 → reject, support</p>
<p>Board: (42.1 − 36)/(5.3/√24) = <b>5.64</b> &gt; 2.807 → reject, support (≠ 36)</p></div>
<div class="box c4"><h2>z test for p · 8-4</h2>
<span class="fb">z = (p̂ − p)/√(pq/n),  p̂ = X/n</span>
<p>Conditions: random, binomial, np ≥ 5 and nq ≥ 5. <b>Use H₀'s p under the root.</b></p>
<p>8-19 $1 coins: "at least 77%" = H₀; p̂ = 0.6875, z = <b>−1.75</b> &gt; −2.33 → do not reject; not enough evidence to reject the claim</p>
<p>8-20 attorneys: p̂ = 0.315, z = <b>2.12</b>, P = 0.0170 &lt; 0.05 → reject, support (&gt; 25%)</p>
<p>Board: 26/50 = 0.52 vs 0.6: z = <b>−1.15</b> &gt; −1.65 → do not reject</p></div>
<div class="box tr"><h2>Which test?</h2>
<table><tbody><tr><td>mean + σ given</td><td>z, Table E</td></tr><tr><td>mean + s given</td><td>t, Table F, n − 1</td></tr><tr><td>%, X out of n</td><td>z for p</td></tr></tbody></table>
<p>CI link: μ₀ outside the (1 − α) CI ⇔ reject H₀ (two-tailed).</p>
<span class="ar">σ للمجتمع ← z، و s للعينة ← t، والنسبة ← z مع p₀.</span></div>
<div class="box tr"><h2>Top traps</h2>
<ol><li>H₀ with &gt;, &lt; or ≠</li><li>tail from the claim instead of H₁</li><li>two-tailed P-value not doubled</li><li>d.f. = n instead of n − 1</li><li>p̂ under the root in 8-4</li><li>"support" vs "reject" the claim mixed up</li><li>"accept H₀" (write: do not reject)</li></ol></div>
</div></div>"""
if __name__ == "__main__":
    chapset.sheet("/home/user/STAT2101/Chapter8/html/07-One-Page-Sheet.html", "/home/user/STAT2101/Chapter8/STAT2101-Ch8-07-One-Page-Sheet.pdf", "Chapter 8 One-Page Sheet", BODY, "/home/user/STAT2101/Chapter8/src/sheet8.json")
