"""Mixed drill: 40 short questions, chapters hidden, answers in a separate file. Trains 'which tool?'."""
import random
from mocklib import *
I = []   # (chapter, question, answer, tool)
def add(ch, q, a, tool): I.append((ch, q, a, tool))
add("3", "Exam marks: mean 64, SD 8, bell-shaped. What percentage of students scored between 56 and 72?", "≈ 68%", "empirical rule (±1 SD, bell-shaped)")
add("6", "Exam marks are N(64, 8). Find the percentage who scored between 56 and 72 using Table E.", f"{fm(100*(zt(1)-zt(-1)),2)}%", "normal areas: z = ±1.00 → 0.8413 − 0.1587")
add("3", "Marks: mean 64, SD 8, shape unknown. At least what percentage lie between 48 and 80?", "75%", "Chebyshev, k = 2")
add("6", "Marks N(64, 8). Find the mark that cuts off the top 2.5%.", f"{64 + 1.96*8:.2f}", "inverse normal: z = 1.96, X = μ + zσ")
add("6", "Marks N(64, 8). Find P(mean of 16 students &gt; 67).", fm(1 - zt(1.5)), "CLT: σ/√n = 2, z = 1.50")
add("7", "16 students: x̄ = 67, s = 8 (normal). Find a 95% CI for μ.", f"{67 - tcrit(15,95)*2:.2f} &lt; μ &lt; {67 + tcrit(15,95)*2:.2f}", f"t interval, d.f. 15, t = {tcrit(15,95)}")
add("8", "16 students: x̄ = 67, s = 8. Test μ = 64 vs μ ≠ 64 at α = 0.05.", f"t = 1.50 &lt; {tcrit(15,95)} → do not reject", "t test, d.f. 15")
add("8", "40 students: x̄ = 67, σ = 8. Test μ ≤ 64 vs μ &gt; 64 at α = 0.01.", f"z = {fm(3/(8/math.sqrt(40)),2)} &gt; 2.33 → reject", "z test (σ known), right-tailed")
add("7", "How many students are needed to estimate mean marks within 2 points at 95% confidence if σ = 8?", f"{math.ceil((1.96*8/2)**2)}", "n = (zσ/E)², round up")
add("5", "A multiple-choice quiz has 10 questions with 4 options each. A student guesses. Find P(exactly 3 correct).", fm(binom(10, 3, .25)), "binomial n = 10, p = 0.25")
add("5", "Same quiz: find the mean and SD of the number correct.", f"μ = 2.5, σ = {fm(math.sqrt(10*.25*.75),3)}", "binomial: np, √(npq)")
add("6", "A test has 100 questions with 4 options; a student guesses. Find P(at least 30 correct).", fm(1 - zt(round((29.5 - 25) / math.sqrt(18.75), 2))), "normal approximation: np = 25, nq = 75, P(X &gt; 29.5)")
add("4", "A quiz question has 4 options. A student guesses on 3 questions. Find P(all three correct).", fm(.25 ** 3), "multiplication rule 1 (independent)")
add("4", "From 10 questions (6 easy, 4 hard), 3 are drawn without replacement. Find P(all easy).", fm(C(6,3)/C(10,3)), "combinations: ₆C₃/₁₀C₃ (or 6/10 × 5/9 × 4/8)")
add("4", "In how many orders can 5 different questions be arranged on a paper?", "120", "5! (permutation)")
add("4", "P(A) = 0.6, P(B) = 0.5, P(A and B) = 0.3. Are A and B independent? Find P(A or B).", "yes (0.6 × 0.5 = 0.3); 0.8", "independence test; addition rule 2")
add("4", "P(B | A) = 0.7 and P(A) = 0.4. Find P(A and B).", "0.28", "multiplication rule 2")
add("5", "X = 0, 1, 2 with P = 0.5, 0.3, 0.2. Find σ².", fm(0.3 + 0.8 - 0.7**2), "Σx²P − μ² = 1.1 − 0.49")
add("5", "A game: pay 1 OMR, win 5 OMR with probability 0.15. Expected gain?", fm(4 * .15 - 1 * .85), "expectation: 4(0.15) − 1(0.85)")
add("3", "Data 2, 4, 4, 5, 10: mean, median, mode, midrange.", "5, 4, 4, 6", "measures of centre")
add("3", "A value has z = −2.5. Is it unusual?", "yes (|z| &gt; 2)", "z-score rule: beyond ±2 is unusual")
add("3", "Q₁ = 20, Q₃ = 32. Is 52 an outlier?", "yes (upper fence 50)", "1.5 × IQR rule")
add("3", "Two classes: A has mean 70, SD 7; B has mean 40, SD 6. Which is relatively more variable?", "B (CV 15% vs 10%)", "coefficient of variation")
add("2", "Which graph shows cumulative frequencies?", "ogive", "Chapter 2 graphs")
add("2", "Which graph shows qualitative data ordered from highest to lowest frequency?", "Pareto chart", "Chapter 2 graphs")
add("1", "A researcher selects all students in 5 randomly chosen sections. Sampling method?", "cluster", "sampling methods")
add("1", "\"Number of siblings\" is ____; \"height\" is ____.", "discrete; continuous", "types of quantitative data")
add("7", "In a survey of 400 students, 260 prefer online exams. Find a 95% CI for p.", f"{0.65 - 1.96*math.sqrt(.65*.35/400):.4f} &lt; p &lt; {0.65 + 1.96*math.sqrt(.65*.35/400):.4f}", "proportion interval with p̂")
add("8", "In a survey of 400, 260 prefer online exams. Test p = 0.60 vs p &gt; 0.60 at α = 0.05.", f"z = {fm((0.65-0.6)/math.sqrt(.6*.4/400),2)} &gt; 1.65 → reject", "proportion test with p₀ under the root")
add("7", "Estimate p within 4% at 90% confidence; a pilot gave p̂ = 0.3. Sample size?", f"{math.ceil(.3*.7*(1.65/.04)**2)}", "n = p̂q̂(z/E)², round up")
add("8", "P-value 0.072. Decide at α = 0.10 and α = 0.05.", "reject at 0.10; do not reject at 0.05", "P-value ≤ α")
add("8", "Claim: \"at most 20 minutes\". Write H₀, H₁.", "H₀: μ = 20 (claim, ≤), H₁: μ &gt; 20", "hypotheses from words")
add("8", "t = −1.90, n = 15, left-tailed. P-value interval?", f"0.025 &lt; P &lt; 0.05", f"Table F d.f. 14: {tcrit(14,90)} &lt; 1.90 &lt; {tcrit(14,95)}")
add("10", "n = 8, r = 0.62. Is the correlation significant at α = 0.05?", f"t = {fm(.62*math.sqrt(6/(1-.62**2)),3)} &lt; {tcrit(6,95)} → no", "t test for ρ, d.f. n − 2")
add("10", "y′ = 12 + 0.8x. Predict y at x = 50; the actual value is 49. Residual?", "52; −3", "prediction and residual = actual − predicted")
add("10", "r = −0.7. What percentage of the variation in y is explained by x?", "49%", "R² = r²")
add("6", "P(−1.5 &lt; Z &lt; 2.1)?", fm(zt(2.1) - zt(-1.5)), "standard normal between")
add("6", "Find z so that 80% of the area is to its left.", "0.84", "inverse Table E")
add("6", "Binomial n = 30, p = 0.1. Can the normal approximation be used?", "no (np = 3 &lt; 5)", "np ≥ 5 and nq ≥ 5")
add("7", "Which distribution for a CI of μ with n = 50, σ unknown, using the slides' rule?", "t with d.f. 49", "σ unknown → t (Chapter 7 slides)")
random.seed(2101); random.shuffle(I)
CSSD = """<style>body{font-size:12.4px}.it{display:grid;grid-template-columns:2.2em 1fr;gap:2px 6px;margin:0 0 6px;break-inside:avoid}.it .n{font-weight:700}
.it .sp{height:34px;border-bottom:1px dotted var(--rule)}.key{border-collapse:collapse;width:100%;font-size:11px}.key td,.key th{border:1px solid var(--rule);padding:3px 7px;vertical-align:top}
.key thead th{background:var(--surface-2);color:var(--fg);text-transform:none;letter-spacing:0}.ar-box{font-family:var(--arabic);direction:rtl;text-align:right;border:1px solid var(--rule);border-radius:4px;padding:8px 12px;margin:8px 0;background:var(--surface)}
h1{font-family:var(--display);font-size:19px;margin:0 0 4px}.sub{color:var(--fg-soft);margin:0 0 8px}</style>"""
def build():
    q = [f"<h1>Mixed Drill · 40 questions, chapters hidden</h1><p class='sub'>STAT 2101 Final · Time: 60 minutes · Answers in the separate file</p>",
         "<div class='ar-box'>الهدف: تمرين «أي أداة أستخدم؟» كما في النهائي حيث لا يُذكر رقم الفصل. اكتب أولًا اسم الأداة (مثل: اختبار t، تقريب طبيعي، تشيبيشيف) ثم احسب. الأسئلة المتشابهة متعمدة: لاحظ الكلمة التي تغيّر الأداة.</div>"]
    for i, (ch, t, a, tool) in enumerate(I, 1):
        q.append(f"<div class='it'><span class='n'>{i}.</span><div>{t}<div class='sp'></div></div></div>")
    a = ["<h1>Mixed Drill · Answers</h1><p class='sub'>Tool first, then the answer. The chapter column tells you which sheet to reread.</p><table class='key'><thead><tr><th>#</th><th>Ch</th><th>Tool</th><th>Answer</th></tr></thead><tbody>"]
    a += [f"<tr><td>{i}</td><td>{ch}</td><td>{tool}</td><td><b>{ans}</b></td></tr>" for i, (ch, t, ans, tool) in enumerate(I, 1)]
    a.append("</tbody></table><div class='ar-box'>كل إجابة خاطئة في «الأداة» أخطر من خطأ حسابي: ارجع إلى ملف 04 (دليل التمييز بين 6 و 7 و 8) أو ملف 03 (دليل الاحتمالات).</div>")
    man = []
    for slug, body in (("Questions", "\n".join(q)), ("Answers", "\n".join(a))):
        src = f"/home/user/STAT2101/Final-Review/html/08-Mixed-Drill-{slug}.html"
        open(src, "w", encoding="utf-8").write(head(f"Mixed Drill {slug}") + CSSD + f'<div class="wrap"><div class="paper">{body}</div></div>')
        man.append(dict(src=src, out=f"/home/user/STAT2101/Final-Review/STAT2101-Final-08-Mixed-Drill-{slug}.pdf", title=f"Mixed Drill {slug}"))
    return man
if __name__ == "__main__":
    import json; print(len(I)); json.dump(build(), open("manifestD.json", "w"), indent=1)
