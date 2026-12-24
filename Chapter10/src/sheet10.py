import sys; sys.path.insert(0, "/home/user/STAT2101/common")
import chapset
BODY = """<div class="wrap">
<div class="top"><h1>Chapter 10 · Correlation and Regression · One-Page Sheet</h1>
<div class="sub">STAT 2101 · SQU · Dr. Yasir's slides · 10-1 to 10-3 (no Extra Reading) · Final 45%<br>ورقة الفصل العاشر: الارتباط، اختبار ρ، خط الانحدار، البواقي، معامل التحديد</div></div>
<div class="cols">
<div class="box c1"><h2>Variables & scatter plot</h2>
<p><b>X</b> explanatory (independent, predictor) · <b>Y</b> response (dependent): the one that might depend on X. Y on the vertical axis.</p>
<p>Patterns: positive linear · negative linear · curvilinear · no relationship. A scatter plot shows the type, not the strength.</p></div>
<div class="box c1"><h2>Correlation r (10-1)</h2>
<span class="fb">r = [nΣxy − ΣxΣy] / √{[nΣx² − (Σx)²][nΣy² − (Σy)²]}</span>
<p>ρ population, r sample (Pearson). Strength and direction of a <b>linear</b> relationship.</p>
<ol><li>unitless</li><li>−1 ≤ r ≤ 1</li><li>swap x, y → same r</li><li>change of units → same r</li><li>sensitive to outliers</li></ol>
<p>Near ±1 strong · near 0 no linear relationship.</p>
<span class="ar">الارتباط لا يعني السببية: قد يكون هناك سبب مشترك (الشمس ← المثلجات والسرقات).</span></div>
<div class="box c2"><h2>Absences data (all slides)</h2>
<table><tbody><tr><td>x</td><td>6</td><td>2</td><td>15</td><td>9</td><td>12</td><td>5</td><td>8</td></tr><tr><td>y</td><td>82</td><td>86</td><td>43</td><td>74</td><td>58</td><td>90</td><td>78</td></tr></tbody></table>
<p>n = 7, Σx = 57, Σy = 511, Σxy = 3745, Σx² = 579, Σy² = 38993</p>
<p>7(3745) − 57(511) = <b>−2912</b> · 7(579) − 57² = <b>804</b> · 7(38993) − 511² = <b>11830</b></p>
<p>r = −2912/√(804 × 11830) = <b>−0.944</b>: strong negative</p></div>
<div class="box c3"><h2>Test of ρ</h2>
<span class="fb">t = r√[(n − 2)/(1 − r²)],  d.f. = n − 2</span>
<p>H₀: ρ = 0 (no correlation) · H₁: ρ ≠ 0 (or ρ &gt; 0, ρ &lt; 0). Reject if |t| &gt; critical (Table F) or P ≤ α.</p>
<p>Absences: t = −0.944√(5/0.109) = <b>−6.41</b>; d.f. 5 → ±2.571 → reject: significant.</p></div>
<div class="box c4"><h2>Regression line (10-2)</h2>
<span class="fb">y′ = a + bx</span>
<span class="fb">a = [(Σy)(Σx²) − (Σx)(Σxy)] / [nΣx² − (Σx)²]</span>
<span class="fb">b = [nΣxy − ΣxΣy] / [nΣx² − (Σx)²]</span>
<p>a = 82404/804 = <b>102.493</b> · b = −2912/804 = <b>−3.622</b></p>
<p><b>y′ = 102.493 − 3.622x</b></p>
<p><b>b</b>: each extra absence → grade down 3.62 points. <b>a</b>: y′ at x = 0 (outside 2–15: no practical meaning).</p>
<p>Sign of b = sign of r. Line passes through (x̄, ȳ) = (8.14, 73).</p></div>
<div class="box c4"><h2>Prediction & residual</h2>
<p>x = 15: y′ = 102.493 − 3.622(15) = 48.16 ≈ <b>48</b></p>
<span class="fb">e = y<sub>actual</sub> − y′ = 43 − 48 = −5</span>
<p>Negative → model <b>overestimated</b> (predicted too high). Positive → underestimated.</p>
<p>Predict only inside the x range (no extrapolation).</p></div>
<div class="box c2"><h2>R² (10-3)</h2>
<span class="fb">R² = r² = Σ(y′ − ȳ)²/Σ(y − ȳ)²</span>
<p>Proportion of the total variation in Y explained by X (one X only).</p>
<p>(−0.944)² = <b>0.8911</b> → 89.11% of the variation in grades is explained by absences. Table check: 1505.1/1690 = 0.8905.</p>
<span class="ar">r² نسبة التغير في y التي يفسرها x.</span></div>
<div class="box tr"><h2>Long-question order</h2>
<ol><li>table: x, y, xy, x², y² + totals</li><li>three brackets: S = nΣxy − ΣxΣy, nΣx² − (Σx)², nΣy² − (Σy)²</li><li>r, interpret</li><li>t test of ρ (d.f. n − 2)</li><li>b then a, write y′</li><li>predict, residual</li><li>R² in %</li></ol></div>
<div class="box tr"><h2>R (Lab)</h2>
<pre class="r">cor(x, y)
lm(y ~ x)
cor.test(x, y)
plot(x, y); abline(lm(y ~ x))</pre></div>
<div class="box tr"><h2>Top traps</h2>
<ol><li>(Σx)² confused with Σx²</li><li>brackets added instead of multiplied</li><li>d.f. n − 1 instead of n − 2</li><li>residual = predicted − actual</li><li>"r = 0.9 so x causes y"</li><li>r from R² without the slope's sign</li><li>rounding a, b too early</li></ol></div>
</div></div>"""
if __name__ == "__main__":
    chapset.sheet("/home/user/STAT2101/Chapter10/html/05-One-Page-Sheet.html", "/home/user/STAT2101/Chapter10/STAT2101-Ch10-05-One-Page-Sheet.pdf", "Chapter 10 One-Page Sheet", BODY, "/home/user/STAT2101/Chapter10/src/sheet10.json")
