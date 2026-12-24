"""Chapter 8 exam-style question bank. All numbers computed here."""
import sys, math
sys.path.insert(0, "/home/user/STAT2101/common")
from chapset import zt, mcq, f4, tcrit, tcdf
Q = []
def add(id, part, tags, sk, q, a, marks=None): Q.append(dict(id=id, part=part, tags=tags, clo=sk, q=q, a=a, marks=marks))
def zs(xb, mu, s, n): return (xb - mu) / (s / math.sqrt(n))
def ps(x, n, p): return (x / n - p) / math.sqrt(p * (1 - p) / n)
A = [
 ("8-1", "Set-up", "A factory claims that its bulbs last <strong>at least</strong> 1,000 hours on average. The correct hypotheses are:", ["H₀: μ ≥ 1000 (claim), H₁: μ &lt; 1000", "H₀: μ &lt; 1000, H₁: μ ≥ 1000 (claim)", "H₀: μ = 1000, H₁: μ &gt; 1000 (claim)", "H₀: μ ≠ 1000, H₁: μ = 1000"], "a", "\"At least\" is ≥, which contains equality, so it is H₀; H₁ is the opposite, &lt;, so the test is left-tailed."),
 ("8-1", "Concept", "A Type I error occurs when we:", ["do not reject a false H₀", "reject a true H₀", "reject a false H₀", "do not reject a true H₀"], "b", "Type I = rejecting H₀ although it is true; its probability is α."),
 ("8-1", "Concept", "If α is changed from 0.05 to 0.01, then β:", ["decreases", "increases", "stays the same", "becomes 0.99"], "b", "The slide: if α decreases, β increases. Also α + β ≠ 1."),
 ("8-1", "Compute", "For a right-tailed z test at α = 0.05, the critical value is:", ["1.96", "1.65", "−1.65", "2.33"], "b", "One tail of 0.05 on the right → +1.65 (1.96 is for two tails)."),
 ("8-2", "Decide", "A two-tailed z test gives z = −2.10. At α = 0.05, the decision is:", ["reject H₀, since −2.10 &lt; −1.96", "do not reject H₀, since −2.10 &lt; 1.96", "reject H₀, since the P-value is 0.0179", "do not reject, since z is negative"], "a", "Critical values ±1.96; −2.10 is beyond −1.96. (The two-tailed P-value is 2 × 0.0179 = 0.0358, not 0.0179.)"),
 ("8-2", "Compute", "A right-tailed z test gives z = 1.53. The P-value is:", ["0.9370", "0.0630", "0.1260", "0.0315"], "b", "P(Z &gt; 1.53) = 1 − 0.9370 = 0.0630."),
 ("8-3", "Choose", "n = 20, x̄ = 52, s = 4. To test μ = 50, which statistic and d.f.?", ["z, d.f. 20", "t, d.f. 19", "t, d.f. 20", "z, no d.f."], "b", "Only the sample s is known → t with d.f. = n − 1 = 19."),
 ("8-3", "Table F", "The critical value for a left-tailed t test, α = 0.05, n = 13 is:", ["−1.771", "−1.782", "−2.179", "1.782"], "b", f"d.f. = 12, one tail 0.05 → {tcrit(12, 90)}; left → −{tcrit(12, 90)}."),
 ("8-3", "P-value", "A two-tailed t test with d.f. = 8 gives t = 2.50. The P-value is between:", ["0.01 and 0.025", "0.02 and 0.05", "0.05 and 0.10", "0.025 and 0.05"], "b", f"Row 8: {tcrit(8, 95)} (two tails 0.05) &lt; 2.50 &lt; {tcrit(8, 98)} (two tails 0.02)."),
 ("8-4", "Compute", "In H₀: p = 0.40 with n = 150 and X = 69, the test value is:", [f"{ps(69,150,.4):.2f}", f"{(69/150-.4)/math.sqrt(.46*.54/150):.2f}", "0.46", "1.96"], "a", "p̂ = 0.46; z = (0.46 − 0.40)/√(0.40 × 0.60/150) = 0.06/0.04 = 1.50. Use p₀ under the root."),
 ("8-1", "Interpret", "The P-value is 0.032. Which is true?", ["reject H₀ at α = 0.05 and at α = 0.01", "reject H₀ at α = 0.05 but not at α = 0.01", "reject H₀ at α = 0.01 only", "never reject H₀"], "b", "0.032 ≤ 0.05 but 0.032 &gt; 0.01."),
 ("8-1", "Conclude", "The claim is H₁ and H₀ is not rejected. The conclusion is:", ["enough evidence to support the claim", "not enough evidence to support the claim", "enough evidence to reject the claim", "the claim is proven false"], "b", "Slide table: claim = H₁, do not reject → not enough evidence to support the claim."),
]
for i, (t, sk, q, o, k, why) in enumerate(A, 1):
    add(f"A{i}", "A", [t], sk, f"<p>{q}</p>" + mcq(o), f"<p>⦃({k}) {o['abcd'.index(k)]}⦄</p><p class='why'><span class='v'>why</span> {why}</p>")
# Part B
add("B1", "B", ["8-1"], "Set-up", "<p>Write H₀ and H₁, mark the claim and name the tail: (a) The average Omani household spends <em>no more than</em> 45 OMR a week on fuel. (b) <em>Fewer than</em> 30% of SQU students own a car. (c) The mean waiting time at a clinic <em>has changed</em> from 25 minutes.</p>",
    "<p>(a) H₀: μ = 45 (claim, ≤), H₁: μ &gt; 45 → right. (b) H₀: p = 0.30, H₁: p &lt; 0.30 (claim) → left. (c) H₀: μ = 25, H₁: μ ≠ 25 (claim) → two-tailed.</p><p class='why'><span class='v'>why</span> ≤, ≥, = go in H₀; &lt;, &gt;, ≠ go in H₁. The tail follows H₁.</p>")
add("B2", "B", ["8-1"], "Errors", "<p>H₀: a new drug is no better than the old one. Describe a Type I error and a Type II error in words, and say which one the company would want to keep small.</p>",
    "<p>Type I: conclude the new drug is better when it is not (reject a true H₀). Type II: conclude it is not better when it really is (fail to reject a false H₀).</p><p>Patients are put at risk by a Type I error (an ineffective drug is approved), so it is kept small by choosing a small α.</p>")
z = zs(78.5, 75, 9, 40); P = 1 - zt(round(z, 2))
add("B3", "B", ["8-2"], "z test", "<p>A teacher claims that the mean score in a placement test is greater than 75. A sample of 40 students has a mean of 78.5. σ = 9. Test the claim at α = 0.01 using the P-value method.</p>",
    f"<p>H₀: μ = 75, H₁: μ &gt; 75 (claim). z = (78.5 − 75)/(9/√40) = 3.5/1.423 = {z:.2f}.</p><p>P-value = 1 − {f4(zt(round(z,2)))} = {f4(P)} ≤ 0.01 → ⦃reject H₀⦄; enough evidence to support the claim.</p>")
t = zs(11.2, 12, 1.5, 16)
add("B4", "B", ["8-3"], "t test", "<p>A machine is set to fill cans with 12 oz. A sample of 16 cans has x̄ = 11.2 oz and s = 1.5 oz. At α = 0.05 is the machine under-filling (μ &lt; 12)?</p>",
    f"<p>H₀: μ = 12, H₁: μ &lt; 12 (claim). d.f. 15, one tail 0.05 → −{tcrit(15, 90)}.</p><p>t = (11.2 − 12)/(1.5/4) = {t:.3f} &lt; −{tcrit(15, 90)} → ⦃reject H₀⦄; enough evidence to support the claim of under-filling.</p>")
add("B5", "B", ["8-3"], "P-value", "<p>Find the P-value interval: (a) t = 1.90, n = 21, right-tailed; (b) t = −2.85, n = 12, two-tailed.</p>",
    f"<p>(a) d.f. 20: {tcrit(20,90)} (0.05) &lt; 1.90 &lt; {tcrit(20,95)} (0.025) → ⦃0.025 &lt; P &lt; 0.05⦄ (calc {1-tcdf(1.9,20):.3f}).</p><p>(b) d.f. 11: {tcrit(11,98)} (two tails 0.02) &lt; 2.85 &lt; {tcrit(11,99)} (0.01) → ⦃0.01 &lt; P &lt; 0.02⦄ (calc {2*(1-tcdf(2.85,11)):.3f}).</p>")
z = ps(52, 120, .35)
add("B6", "B", ["8-4"], "Proportion", "<p>A report says 35% of young Omanis exercise daily. In a sample of 120, 52 exercise daily. At α = 0.05, is the true proportion different from 35%?</p>",
    f"<p>H₀: p = 0.35, H₁: p ≠ 0.35 (claim). np = 42, nq = 78 ✓. Critical ±1.96.</p><p>p̂ = 52/120 = {52/120:.4f}; z = ({52/120:.4f} − 0.35)/√(0.35 × 0.65/120) = {z:.2f}.</p><p>{z:.2f} &lt; 1.96 → ⦃do not reject H₀⦄; not enough evidence to support the claim that it differs from 35%.</p>")
add("B7", "B", ["8-2"], "Find the mistake", "<p>A student tests H₀: μ = 50 vs H₁: μ ≠ 50 and gets z = 1.80 with P-value = P(Z &gt; 1.80) = 0.0359, then rejects H₀ at α = 0.05. Find the mistake.</p>",
    "<p>For a two-tailed test, P-value = 2 × 0.0359 = ⦃0.0718⦄ &gt; 0.05 → do not reject H₀. Also, 1.80 &lt; 1.96 (the two-tailed critical value) gives the same decision.</p>")
add("B8", "B", ["8-1", "7-2"], "Link Ch 7", "<p>A 95% confidence interval for μ is (48.2, 53.6). Without any calculation, decide for H₀: μ = 55 vs H₁: μ ≠ 55 at α = 0.05, and for H₀: μ = 50.</p>",
    "<p>55 is outside the interval → ⦃reject H₀: μ = 55⦄. 50 is inside → ⦃do not reject H₀: μ = 50⦄.</p><p class='why'><span class='v'>why</span> The third method on the first slide: a (1 − α) interval contains exactly the μ₀ values that a two-tailed test at α does not reject.</p>")
add("B9", "B", ["8-1"], "Concept", "<p>A test of H₀: μ = 100 gives z = 2.20. Explain why the decision can differ between a right-tailed and a two-tailed test at α = 0.025.</p>",
    "<p>Right-tailed at 0.025: critical 1.96, 2.20 &gt; 1.96 → reject. Two-tailed at 0.025: 0.0125 in each tail → critical ±2.24, 2.20 &lt; 2.24 → do not reject. P-value: one tail 1 − 0.9861 = 0.0139 ≤ 0.025; two tails 0.0278 &gt; 0.025.</p>")
add("B10", "B", ["8-3"], "Choose", "<p>For each, name the test (z mean, t mean, z proportion) and give the d.f. if any: (a) n = 50, x̄ = 12, σ = 3; (b) 18 of 60 students; (c) n = 9, x̄ = 4.1, s = 0.6, normal population.</p>",
    "<p>(a) z for a mean (σ known). (b) z for a proportion, p̂ = 0.30. (c) t for a mean, d.f. = 8.</p>")
# Part C
z1 = zs(29.1, 30, 2.4, 36); p1 = zt(round(z1, 2))
add("C1", "C", ["8-1", "8-2"], "Structured", """<p>A juice company claims that the mean sugar content of its bottles is 30 g. A consumer group suspects it is <em>less</em>. A sample of 36 bottles gives x̄ = 29.1 g. The population standard deviation is 2.4 g.</p><ol class="subs" type="a">
<li>State H₀ and H₁ and identify the claim of the consumer group. (2)</li><li>Find the critical value at α = 0.01. (1)</li><li>Compute the test value. (2)</li><li>Make the decision and summarise for the consumer group. (2)</li><li>Find the P-value and use it to decide at α = 0.05. (2)</li><li>Which type of error could have been made in (d)? Explain. (1)</li></ol>""",
    f"""<p>(a) H₀: μ = 30, H₁: μ &lt; 30 (consumer group's claim). Left-tailed.</p><p>(b) −2.33.</p><p>(c) z = (29.1 − 30)/(2.4/6) = −0.9/0.4 = {z1:.2f}.</p>
<p>(d) {z1:.2f} &lt; −2.33 → ⦃reject H₀⦄. There is enough evidence to support the consumer group's claim that the mean is less than 30 g.</p>
<p>(e) P = P(Z &lt; {z1:.2f}) = ⦃{f4(p1)}⦄ ≤ 0.05 → reject H₀.</p><p>(f) A ⦃Type I error⦄: H₀ was rejected, so the only possible mistake is rejecting a true H₀.</p>""", 10)
d = [4.2, 3.8, 5.1, 4.6, 4.9, 5.4, 4.4, 5.0]; n = len(d); m = sum(d) / n; s = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1)); t = zs(m, 4.3, s, n)
add("C2", "C", ["8-3"], "Structured", f"""<p>A nutritionist claims that the mean daily water intake of SQU students exceeds 4.3 cups. A sample of 8 students gives: {', '.join(map(str, d))}. Assume normality.</p><ol class="subs" type="a">
<li>Find x̄ and s. (2)</li><li>State the hypotheses and identify the claim. (1)</li><li>Find the critical value at α = 0.05. (1)</li><li>Compute the test value. (2)</li><li>Decide and summarise. (2)</li><li>Give the P-value interval from Table F. (2)</li></ol>""",
    f"""<p>(a) x̄ = {sum(d):.1f}/8 = {m:.4f}; s = {s:.4f}.</p><p>(b) H₀: μ = 4.3, H₁: μ &gt; 4.3 (claim).</p><p>(c) d.f. 7, one tail 0.05 → {tcrit(7, 90)}.</p>
<p>(d) t = ({m:.4f} − 4.3)/({s:.4f}/√8) = {t:.3f}.</p><p>(e) {t:.3f} &gt; {tcrit(7,90)} → ⦃reject H₀⦄; enough evidence to support the claim that the mean exceeds 4.3 cups.</p>
<p>(f) Row 7: {tcrit(7,95)} (0.025) &lt; {t:.3f} &lt; {tcrit(7,98)} (0.01) → ⦃0.01 &lt; P &lt; 0.025⦄ (calc {1 - tcdf(t, 7):.4f}).</p>""", 10)
z = ps(130, 400, .3); P = 1 - zt(round(z, 2))
add("C3", "C", ["8-4"], "Structured", """<p>A mobile company claims that <em>at most</em> 30% of its customers use more than 20 GB per month. A survey of 400 customers found 130 used more than 20 GB.</p><ol class="subs" type="a">
<li>Check the conditions for the test. (1)</li><li>State the hypotheses and identify the claim. (2)</li><li>Compute the test value. (2)</li><li>Use the P-value method at α = 0.05 to decide. (3)</li><li>Write the conclusion about the company's claim. (2)</li></ol>""",
    f"""<p>(a) Random sample; binomial; np = 120, nq = 280 ≥ 5 ✓.</p><p>(b) H₀: p = 0.30 (claim, ≤), H₁: p &gt; 0.30. Right-tailed.</p><p>(c) p̂ = 0.325; z = (0.325 − 0.30)/√(0.30 × 0.70/400) = 0.025/0.0229 = {z:.2f}.</p>
<p>(d) P = 1 − {f4(zt(round(z,2)))} = {f4(P)} &gt; 0.05 → ⦃do not reject H₀⦄.</p><p>(e) Claim is H₀, not rejected: there is not enough evidence to reject the company's claim that at most 30% use more than 20 GB.</p>""", 10)
# Part D
TF = [("8-1", "H₀ can be written as μ &gt; 50.", False, "H₀ always contains equality (=, ≤, ≥)."),
      ("8-1", "α + β = 1.", False, "The slide states α + β ≠ 1."),
      ("8-2", "If the P-value is 0.04, H₀ is rejected at α = 0.05.", True, "0.04 ≤ 0.05."),
      ("8-3", "For a t test with n = 10, the d.f. is 10.", False, "d.f. = n − 1 = 9."),
      ("8-4", "In the proportion test, p̂ is used under the square root.", False, "The H₀ value p is used: √(pq/n)."),
      ("8-1", "\"Do not reject H₀\" proves that H₀ is true.", False, "It only means there is not enough evidence against H₀.")]
for i, (t_, s_, a_, w) in enumerate(TF, 1):
    add(f"D{i}", "D", [t_], "True/false", f"<p>{s_}</p>", f"<p>⦃{'True' if a_ else 'False'}⦄. {w}</p>")
