"""One-page A4 sheet: all of Chapter 5. Zoom chosen by searching for the largest value that keeps one page (env Z)."""
import sys, os, json
sys.path.insert(0, "/home/user/STAT2101/Chapter3/src"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ch3lib import head, markup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calc5 import *
import figs5

CSS = open("/home/user/STAT2101/Chapter4/Sections-4-3-4-5/src/sheet43.py", encoding="utf-8").read().split('CSS = """')[1].split('"""')[0]
CSS = CSS.replace(".s43{", ".s73{").replace("--ink-3-wash)} .s41", "--ink-3-wash)} .s71").replace(".s42{", ".s72{")
CSS = CSS.replace("</style>", ".s71{--sec:var(--ink-1);--wash:var(--ink-1-wash)} .s72{--sec:var(--ink-2);--wash:var(--ink-2-wash)} .s73{--sec:var(--ink-3);--wash:var(--ink-3-wash)} span.g{text-transform:none} pre.r{font-family:var(--mono);font-size:8.4px;line-height:1.35;margin:2px 0;white-space:pre-wrap;background:var(--wash);padding:2px 4px;border-radius:2px}</style>")

BODY = f"""<div class="wrap">
<div class="top"><h1>Chapter 5 · Discrete Probability Distributions · One-Page Sheet</h1>
<div class="sub">STAT 2101 · SQU · Dr. Yasir's slides · 5-1, 5-2, 5-3 (5-4 not on the slides) · Final 45%<br>ورقة الفصل الخامس كاملًا: التوزيعات الاحتمالية المنفصلة وذو الحدين</div></div>
<div class="cols">

<div class="box tr"><h2>Random variable</h2>
<ul><li><b>Random variable</b>: a variable whose values are determined by chance.</li>
<li><b>Discrete</b>: counted (0, 1, 2 …). <b>Continuous</b>: measured (Ch 6).</li>
<li><b>Probability distribution</b>: the values X can take + the probability of each (table, graph or formula).</li>
<li>3 coins: X = heads → P = 1/8, 3/8, 3/8, 1/8.</li>
<li>From frequencies: P(X) = f/Σf (batteries 5, 10, 8, 2 of 25 → 0.20, 0.40, 0.32, 0.08).</li></ul>
<span class="ar">المتغير العشوائي يحوّل النواتج إلى أرقام. المنفصل يُعَدّ والمتصل يُقاس.</span></div>

<div class="box s71"><h2>5-1 · Is it a distribution?</h2>
<span class="fb">ΣP(X) = 1  AND  0 ≤ P(X) ≤ 1</span>
<table><thead><tr><th>Case</th><th>ΣP</th><th>Verdict</th></tr></thead><tbody>
<tr><td>5-4a</td><td>1.1</td><td>no</td></tr><tr><td>5-4b, c</td><td>1</td><td>yes</td></tr><tr><td>5-4d</td><td>0.2</td><td>no (−0.6)</td></tr>
<tr><td>Ex 7</td><td>0.6</td><td>no (−0.8)</td></tr><tr><td>Ex 8</td><td>1</td><td><b>no</b> (−0.4)</td></tr><tr><td>Ex 9, 10</td><td>1</td><td>yes</td></tr><tr><td>Ex 11</td><td>1.1</td><td>no</td></tr></tbody></table>
<p>Negative <b>X</b> is fine; negative <b>P</b> is not. Missing k: set ΣP = 1, then check 0 ≤ k ≤ 1.</p></div>

<div class="box s72"><h2>5-2 · Mean, variance, SD</h2>
<span class="fb">μ = ΣX·P(X)</span>
<span class="fb">σ² = ΣX²·P(X) − μ²   σ = √σ²</span>
<p>Four columns: X | P | XP | X²P. Subtract μ² <b>once</b>. No ÷ n. Round to one more decimal than X.</p>
<p>Die: μ = 3.5 · 4 children: μ = 2 girls · batteries: μ = 4.56</p>
<p>Balls 3, 4, 5 (0.4, 0.2, 0.4): μ = 4, ΣX²P = 16.8, σ² = 0.8, σ = 0.894.</p>
<p>Suits 19–23: μ = 20.8, ΣX²P = 434.2, σ² = 1.56, σ = 1.249.</p>
<span class="ar">المتوسط مجموع X ضرب P بدون قسمة. التباين: مجموع X²P ناقص μ² مرة واحدة.</span></div>

<div class="box s72"><h2>Expected value</h2>
<span class="fb">E(X) = μ = ΣX·P(X)</span>
<p>Tickets: 1000 at $1, prize $750 → gains 749 and −1: E = 749(0.001) − 1(0.999) = <b>−$0.25</b>.</p>
<p>Gain on a win = prize − cost. Fair game: E(X) = 0 ⟹ fair price = expected winnings. Insurer: premium − claim.</p>
<span class="ar">القيمة المتوقعة = متوسط الربح على المدى الطويل. الصفر = لعبة عادلة.</span></div>

<div class="box ex"><h2>Which formulas?</h2>
<table><tbody>
<tr><td>a table of X and P(X)</td><td>ΣXP, ΣX²P − μ²</td></tr>
<tr><td>count of successes in n identical independent trials</td><td><b>binomial</b>: formula / Table B; np, npq</td></tr>
<tr><td>"is it a distribution?"</td><td>two rules</td></tr>
<tr><td>"expected gain / fair price"</td><td>E(X) with net gains</td></tr></tbody></table></div>

<div class="box s73"><h2>5-3 · Binomial: 4 requirements</h2>
<ol><li>fixed number of trials n</li><li>two outcomes (success / failure)</li><li>independent trials</li><li>same p every trial</li></ol>
<p>Ex 5-15: rank ✗ (5 outcomes) · gender ✓ · cards no replacement ✗ (dependent) · dean's list ✓ · children ✗.</p>
<span class="ar">أربعة شروط: n ثابت، ناتجان، استقلال، p ثابتة.</span></div>

<div class="box s73"><h2>Binomial formula</h2>
<span class="fb">P(X) = n!/((n−X)! X!) · pˣ · qⁿ⁻ˣ,  q = 1 − p</span>
<p>Chain: n → X → p → P(X = ?). Exponents add to n. Table B: block n, row X, column p (3 decimals).</p>
<p>5-16: n 3, X 2, p 0.5 → <b>0.375</b> · 5-17: n 10, X 3, p 0.2 → <b>0.201</b></p>
<p>5-18: n 5, p 0.3, X ≥ 3 → 0.132 + 0.028 + 0.002 = <b>0.162</b></p>
<p>5-21: n 15, p 0.7, 10 ≤ X ≤ 15 → <b>0.723</b></p></div>

<div class="box s73"><h2>Words → values (n = 5)</h2>
<table><tbody>
<tr><td>exactly 3</td><td>3</td></tr><tr><td>at least 3</td><td>3, 4, 5</td></tr><tr><td>more than 3</td><td>4, 5</td></tr>
<tr><td>at most 3</td><td>0, 1, 2, 3</td></tr><tr><td>fewer than 3</td><td>0, 1, 2</td></tr><tr><td>between 2 and 4 incl.</td><td>2, 3, 4</td></tr></tbody></table>
<p>Complement: P(X ≥ 1) = 1 − P(0); P(X ≥ 2) = 1 − P(0) − P(1). UFO n 10, p 0.1: P(X ≥ 2) = 1 − 0.349 − 0.387 = <b>0.264</b>; P(2 or 3) = 0.251; P(1) = 0.387.</p></div>

<div class="box s73"><h2>Binomial μ, σ², σ</h2>
<span class="fb">μ = np   σ² = npq   σ = √(npq)</span>
<p>5-22: n 4, p ½ → 2, 1, 1 · 5-23: n 560, p ⅛ → 70, 61.25, 7.83</p>
<p>5-24: n 1000, p 0.65, <b>q 0.35</b> → 650, 227.5, 15.08 (slide's handwriting has 0.75: wrong)</p>
<p>Ex 17: (100, .75) 75, 18.75, 4.33 · (300, .3) 90, 63, 7.94 · (20, .5) 10, 5, 2.24 · (10, .8) 8, 1.6, 1.26</p>
<p>Shape: p &lt; 0.5 skewed right · p = 0.5 symmetric · p &gt; 0.5 skewed left. Reverse: q = σ²/μ, n = μ/p.</p></div>

<div class="box ex"><h2>R (Lab 7)</h2>
<pre class="r">dbinom(3,10,0.2)   # =3: 0.2013
pbinom(2,10,0.3)   # at most 2
1-pbinom(2,5,0.3)  # ≥3: 0.1631
sum(dbinom(10:15,15,0.7)) # .7216
x&lt;-c(3,4,5); p&lt;-c(.4,.2,.4)
sum(x*p)               # 4
sum(x^2*p)-sum(x*p)^2  # 0.8</pre></div>

<div class="box tr"><h2>Ten traps</h2>
<ol><li>only one of the two rules checked</li><li>rejecting negative X</li><li>ΣXP ÷ n</li><li>(ΣXP)² for ΣX²P</li><li>prize instead of net gain</li><li>no-replacement called binomial</li><li>3 in "more than 3"</li><li>exponents not adding to n</li><li>q wrong</li><li>σ² reported as σ</li></ol></div>

</div></div>"""

if __name__ == "__main__":
    Z = os.environ.get("Z", "1.0")
    doc = head("Chapter 5 One-Page Sheet") + CSS.replace("zoom:ZOOM", "zoom:" + Z) + figs5.keep_case(markup(BODY, {}))
    src = "/home/user/STAT2101/Chapter5/html/One-Page-Sheet.html"
    open(src, "w", encoding="utf-8").write(doc)
    json.dump([dict(src=src, out="/home/user/STAT2101/Chapter5/STAT2101-Ch5-07-One-Page-Sheet.pdf", title="sheet")],
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet5.json"), "w"))
