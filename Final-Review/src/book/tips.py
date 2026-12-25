"""A+ tips pages for the review file -> Final-Review/STAT2101-Final-10-A-Plus-Tips.pdf"""
import os, sys, json, subprocess
for p in ("/home/user/STAT2101/Chapter3/src", "/home/user/STAT2101/Chapter5/src", os.path.dirname(os.path.abspath(__file__))): sys.path.insert(0, p)
import figs5, design
from ch3lib import head, markup
R = "/home/user/STAT2101/"; HTML = R + "Final-Review/html/10-A-Plus-Tips.html"; OUT = R + "Final-Review/STAT2101-Final-10-A-Plus-Tips.pdf"

TRAPS = [
 ("1", "Data and sampling", "Qualitative vs quantitative; discrete (counted) vs continuous (measured). Levels: nominal, ordinal, interval (no true zero, e.g. °C), ratio (true zero). Stratified = sample from <b>every</b> group; cluster = take <b>whole</b> groups."),
 ("2", "Tables and graphs", "Class width = range ÷ number of classes, always rounded <b>up</b>. Boundaries = limits ± half a unit. The ogive plots cumulative frequency at the <b>upper boundaries</b>."),
 ("3", "Describing data", "Sample variance divides by <b>n − 1</b>, population by N. Order the data before the median, position (n + 1)/2. Outlier fences: Q₁ − 1.5·IQR and Q₃ + 1.5·IQR. Empirical rule only for bell-shaped data; Chebyshev 1 − 1/k² for any shape."),
 ("4", "Probability", "P(A or B) = P(A) + P(B) − P(A and B); drop the last term only if mutually exclusive. Independent: P(A and B) = P(A)·P(B). P(B | A) = P(A and B) / P(A). “At least one” = 1 − P(none). Order matters → permutation; it does not → combination."),
 ("5", "Discrete distributions", "Check ΣP(x) = 1 and 0 ≤ P(x) ≤ 1. μ = ΣxP(x); σ² = Σx²P(x) − μ². Binomial needs fixed n, two outcomes, independent trials, constant p; then μ = np, σ² = npq."),
 ("6", "Normal", "Table E gives the area to the <b>left</b>. One value: z = (x − μ)/σ. A sample mean: z = (x̄ − μ)/(σ/√n). Normal approximation needs np ≥ 5 and nq ≥ 5, then the ±0.5 continuity correction."),
 ("7", "Confidence intervals", "σ known → z; σ unknown → t with d.f. = n − 1. Proportion: p̂ ± z·√(p̂q̂/n). Sample size: always round <b>up</b>; for a proportion with no estimate use p̂ = 0.5."),
 ("8", "Hypothesis testing", "H₀ always holds the equality; the claim can be H₀ or H₁. The sign in H₁ decides left, right or two tails. Reject H₀ when the test value falls in the critical region, or when P-value ≤ α. Finish with a sentence about the <b>claim</b>."),
 ("10", "Correlation and regression", "−1 ≤ r ≤ 1. Test r with t = r·√((n − 2)/(1 − r²)), d.f. = n − 2. Predict with y′ = a + bx only when r is significant and x is inside the data range. r² = share of the variation in y explained by x."),
]

def body():
    traps = "".join(f'<tr><td class="cn">Ch {k}</td><td><strong>{t}</strong></td><td>{x}</td></tr>' for k, t, x in TRAPS)
    return f"""
<section style="--sec:var(--accent);--wash:var(--accent-wash)">
  <div class="sec-head"><span class="sec-num">A+</span>
    <h2>Smart-study tips for the A+<span class="ar">نصائح المذاكرة الذكية للـ A+</span></h2></div>
  <div class="big3">
    <div class="c1"><h4>1 · ACTIVE, NOT PASSIVE</h4><p>Never just read a worked example: cover the solution, solve it, then compare. A page you solved is worth five you read.</p></div>
    <div class="c2"><h4>2 · ONE MISTAKES SHEET</h4><p>Every wrong answer goes on one sheet with its reason: formula, table, wording, arithmetic. Read it every night and on exam morning.</p></div>
    <div class="c3"><h4>3 · TOOL BEFORE NUMBERS</h4><p>Before any calculation, say which chapter and which tool: z or t, interval or test, binomial or normal. Most lost marks start here.</p></div>
  </div>
  <ar t="الفكرة الأساسية">الـ A+ لا تأتي من عدد الصفحات التي قرأتها، بل من عدد الأسئلة التي حللتها وصحّحتها بنفسك. حل، ثم صحّح فورًا، ثم اكتب سبب الخطأ. وكرّر الأسئلة التي أخطأت فيها حتى تحلها بدون تردد.</ar>

  <h3>The study day</h3>
  <ul>
    <li><strong>Blocks of 50–80 minutes</strong>, then 10 minutes away from the screen. Water and a light meal keep focus; heavy lunches do not.</li>
    <li><strong>New chapters (10, 6, 8) when you are freshest</strong>; review chapters later in the day.</li>
    <li><strong>End each chapter with its summary sheet aloud</strong>: say each formula and when to use it, without looking.</li>
    <li><strong>Sleep 7 hours.</strong> Memory is fixed during sleep; a night without sleep costs more marks than it gains.</li>
  </ul>

  <h3>The two decisions that decide most marks</h3>
  <div class="tbl-wrap"><table><thead><tr><th>Question says</th><th>Tool</th></tr></thead><tbody>
    <tr><td>one value X, area/probability</td><td>Ch 6: z = (x − μ)/σ</td></tr>
    <tr><td>a sample <b>mean</b> x̄ of n values</td><td>Ch 6 CLT: z = (x̄ − μ)/(σ/√n)</td></tr>
    <tr><td>“estimate”, “interval”, “% confident”</td><td>Ch 7: interval (z if σ known, t if not, p̂ for a proportion)</td></tr>
    <tr><td>“test”, “claim”, “at α = …”, “is there evidence”</td><td>Ch 8: hypothesis test (z, t or proportion z)</td></tr>
    <tr><td>n trials, success/failure, small n, exact count</td><td>Ch 5: binomial (formula or Table B)</td></tr>
    <tr><td>binomial with large n, np ≥ 5 and nq ≥ 5</td><td>Ch 6: normal approximation with ±0.5</td></tr>
    <tr><td>two variables, “relationship”, “predict y”</td><td>Ch 10: r, its t test, y′ = a + bx</td></tr>
  </tbody></table></div>
</section>

<section style="--sec:var(--ink-1);--wash:var(--ink-1-wash)">
  <div class="sec-head"><span class="sec-num">!</span>
    <h2>The trap in every chapter<span class="ar">الفخ الأشهر في كل فصل</span></h2></div>
  <div class="tbl-wrap"><table class="traps"><thead><tr><th></th><th>Topic</th><th>Remember</th></tr></thead><tbody>{traps}</tbody></table></div>
</section>

<section style="--sec:var(--ink-3);--wash:var(--ink-3-wash)">
  <div class="sec-head"><span class="sec-num">⏱</span>
    <h2>In the exam room (3 hours)<span class="ar">داخل قاعة الاختبار</span></h2></div>
  <div class="tbl-wrap"><table><thead><tr><th>Time</th><th>Do</th></tr></thead><tbody>
    <tr><td>0:00–0:05</td><td>Read the whole paper. Mark each question with its chapter and tool.</td></tr>
    <tr><td>0:05–0:45</td><td>Multiple choice. A hard one: mark it and move on.</td></tr>
    <tr><td>0:45–2:40</td><td>Structured questions, easiest first. Formula → substitution → answer with units → one sentence.</td></tr>
    <tr><td>2:40–3:00</td><td>Check: every sign, every √n, n − 1 vs n, one vs two tails, table values, and that every part is answered.</td></tr>
  </tbody></table></div>
  <ul>
    <li><strong>Method marks:</strong> write the formula even when unsure; a correct formula with a slip still earns most of the marks.</li>
    <li><strong>Hypothesis tests:</strong> H₀ and H₁, critical value or P-value, decision, then the sentence about the claim. Four steps, four mark points.</li>
    <li><strong>Tables:</strong> z to two decimals; t with its d.f.; if the d.f. is not listed, use the next <b>smaller</b> one.</li>
  </ul>
  <ar t="الليلة الأخيرة وصباح الاختبار">الليلة الأخيرة: لا مادة جديدة. اقرأ ورقة الأخطاء والـ Master Sheet فقط، وجهّز الآلة الحاسبة بالبطارية والأقلام والبطاقة، ونم مبكرًا. الصباح: إفطار خفيف، ثم الخريطة الذهنية الكاملة 10 دقائق، ثم الوصول قبل الموعد بعشرين دقيقة. إذا واجهت سؤالًا صعبًا فلا تتوقف عنده: أكمل غيره ثم ارجع له.</ar>
</section>
"""

def build():
    css = """<style>
.big3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin:8px 0}
.big3 > div{border:1px solid var(--rule);border-top:4px solid var(--sec);border-radius:4px;padding:8px 10px;background:var(--surface);break-inside:avoid}
.big3 h4{margin:0 0 4px;font-family:var(--mono);font-size:12px;color:var(--sec)} .big3 p{margin:0}
.c1{--sec:var(--ink-1)} .c2{--sec:var(--ink-2)} .c3{--sec:var(--ink-3)}
table td:first-child{white-space:nowrap}
.traps td.cn{font-family:var(--mono);font-weight:700;white-space:nowrap;color:var(--accent)}
</style>"""
    doc = f"""{head("A+ Tips")}{css}{design.PLAN_CSS}
<div class="wrap">
<header class="masthead">
  <p class="eyebrow">Sultan Qaboos University · STAT 2101 · Final exam review</p>
  <div class="meta-strip"><span class="chip"><strong>A+</strong> tips</span><span class="chip"><strong>Final</strong> 29/12 · 8:00 · 45%</span></div>
</header>
{markup(body(), {})}
<footer><p><strong>STAT 2101 · A+ tips.</strong> Rules as in Dr. Yasir's slides (Bluman notation).</p></footer>
</div>
"""
    i = doc.index('<div class="wrap">'); doc = doc[:i] + figs5.keep_case(doc[i:])
    open(HTML, "w", encoding="utf-8").write(doc)
    man = os.path.join(os.path.dirname(os.path.abspath(__file__)), "manifest-tips.json")
    json.dump([dict(src=HTML, out=OUT, title="A+ tips")], open(man, "w"))
    subprocess.run(["python3", R + "common/restyle.py", man], check=True, capture_output=True)
    print(OUT)

if __name__ == "__main__":
    build()
