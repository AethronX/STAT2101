"""Chapter 6 exam-style question bank. Every number computed here."""
import sys, math, statistics as st
sys.path.insert(0, "/home/user/STAT2101/common")
from chapset import zt, zinv, mcq, f4, binom
Q = []
def add(id, part, tags, skill, q, a, marks=None): Q.append(dict(id=id, part=part, tags=tags, clo=skill, q=q, a=a, marks=marks))
def z2(x, mu, s): return round((x - mu) / s, 2)
def ap(n, p): return n * p, math.sqrt(n * p * (1 - p))

# ---------------- Part A
A = []
A.append(("6-1", "Concept", "Which statement about a normal curve is <strong>false</strong>?", ["mean = median = mode", "the total area under it is 1", "it touches the x-axis at μ ± 3σ", "it is symmetric about μ"], "c", "The curve never touches the x-axis; about 0.26% of the area lies beyond ±3σ."))
v = zt(.8) - zt(-1.5)
A.append(("6-1", "Compute", "P(−1.5 &lt; Z &lt; 0.8) equals:", [f4(v), f4(zt(.8) + zt(-1.5)), f4(1 - v), "0.7881"], "a", f"Between = 0.7881 − 0.0668 = {f4(v)}."))
A.append(("6-1", "Concept", "If X ~ N(50, 8), then P(X ≤ 58) − P(X &lt; 58) equals:", ["0", "0.8413", "0.1587", "it cannot be found"], "a", "A single point has area 0 for a continuous variable, so ≤ and &lt; give the same area."))
A.append(("6-2", "Reverse", "The z value with 10% of the area to its <strong>right</strong> is closest to:", ["−1.28", "1.28", "0.10", "1.65"], "b", "Right 10% → left area 0.90 → z = 1.28. −1.28 has 10% on the left."))
A.append(("6-2", "Interpret", "A student's mark has z = −0.75. This means the mark is:", ["0.75 marks below the mean", "0.75 standard deviations below the mean", "at the 75th percentile", "0.75% below the mean"], "b", "z counts standard deviations from the mean; the sign gives the side."))
v = 1 - zt(2)
A.append(("6-2", "Compute", "Marks are N(70, 12). The percentage of students scoring above 94 is:", ["97.72%", f"{v * 100:.2f}%", "4.56%", "5%"], "b", f"z = (94 − 70)/12 = 2.00 → 1 − 0.9772 = {f4(v)} = {v * 100:.2f}%."))
A.append(("6-3", "Compute", "σ = 12 and n = 36. The standard error of the mean is:", ["12", "0.33", "2", "6"], "c", "σ/√n = 12/6 = 2. Dividing by n (0.33) is the classic slip."))
A.append(("6-3", "Concept", "As the sample size n increases, the standard deviation of x̄:", ["increases", "stays equal to σ", "decreases", "becomes 1"], "c", "σ/√n gets smaller as n grows: larger samples give more stable means."))
A.append(("6-3", "Concept", "Which question needs σ/√n?", ["the probability one date packet weighs over 505 g", "the percentage of packets under 490 g", "the probability the average weight of 25 packets is over 502 g", "the weight of the heaviest 5% of packets"], "c", "Only (c) is about a <strong>mean of a sample</strong>; the others describe single packets."))
A.append(("6-4", "Concept", "With the continuity correction, P(X &lt; 30) for a binomial becomes:", ["P(X &lt; 29.5)", "P(X &lt; 30.5)", "P(X &gt; 29.5)", "P(29.5 &lt; X &lt; 30.5)"], "a", "&lt; 30 excludes 30, so go to the inner edge of the 30 bar: 29.5."))
A.append(("6-4", "Concept", "For which binomial can the normal approximation be used?", ["n = 50, p = 0.08", "n = 30, p = 0.2", "n = 100, p = 0.97", "n = 8, p = 0.5"], "b", "(b) np = 6, nq = 24 ✓. (a) np = 4, (c) nq = 3, (d) np = nq = 4: all fail."))
A.append(("6-2", "Interpret", "A data set has x̄ = 40, median = 46 and s = 5. The data are:", ["approximately normal", "significantly skewed to the right", "significantly skewed to the left", "uniform"], "c", "PC = 3(40 − 46)/5 = −3.6 ≤ −1: significantly left-skewed."))
for i, (t, sk, q, o, k, why) in enumerate(A, 1):
    add(f"A{i}", "A", [t], sk, f"<p>{q}</p>" + mcq(o), f"<p>⦃({k}) {o['abcd'.index(k)]}⦄</p><p class='why'><span class='v'>why</span> {why}</p>")

# ---------------- Part B
s = 20 / 1.28
add("B1", "B", ["6-2"], "Reverse", "<p>Bags of rice have a mean of 500 g. 10% of bags weigh more than 520 g. Assuming normality, find σ.</p>",
    f"<p>Right 10% → z = 1.28. 1.28 = (520 − 500)/σ → σ = 20/1.28 = ⦃{s:.2f} g⦄.</p><p class='why'><span class='v'>why</span> The unknown is σ, not X: write z = (X − μ)/σ and solve.</p>")
lo, hi = 100 - 1.645 * 15, 100 + 1.645 * 15
add("B2", "B", ["6-2"], "Reverse", "<p>IQ scores are N(100, 15). Find the two scores that bound the middle 90% of IQs.</p>",
    f"<p>Middle 90% → 5% in each tail → z = ±1.645. X = 100 ± 1.645(15) = 100 ± 24.68 → ⦃{lo:.2f} and {hi:.2f}⦄.</p><p class='why'><span class='v'>why</span> Splitting the outside 10% into two tails of 5% is the step students skip.</p>")
p = zt(1.75) - zt(-.75)
add("B3", "B", ["6-2"], "Apply", "<p>Lunch time in the SQU cafeteria is N(18, 4) minutes. Of 500 students, about how many take between 15 and 25 minutes?</p>",
    f"<p>z = (15 − 18)/4 = −0.75 → 0.2266; z = (25 − 18)/4 = 1.75 → 0.9599. P = {f4(p)}.</p><p>500 × {f4(p)} = {500 * p:.1f} ≈ ⦃{round(500 * p)} students⦄.</p>")
add("B4", "B", ["6-2"], "Find the mistake", "<p>For marks N(70, 12) a student writes: \"P(X &gt; 85): z = 1.25, so the answer is 0.8944.\" What is wrong, and what is the correct answer?</p>",
    "<p>0.8944 is the area to the <strong>left</strong> of 1.25. \"More than 85\" is the right tail: 1 − 0.8944 = ⦃0.1056⦄.</p><p class='why'><span class='v'>why</span> A quick sketch shows the right tail is small: 0.89 cannot be right.</p>")
q1, q3 = 70 - .67 * 12, 70 + .67 * 12
add("B5", "B", ["6-2"], "Reverse", "<p>Marks are N(70, 12). Find the first and third quartiles and the IQR.</p>",
    f"<p>Q₁: left area 0.25 → z = −0.67 → 70 − 0.67(12) = {q1:.2f}. Q₃: left area 0.75 → z = 0.67 → {q3:.2f}.</p><p>IQR = ⦃{q3 - q1:.2f}⦄.</p><p class='why'><span class='v'>why</span> Links Chapter 3 (quartiles) with Chapter 6 (inverse problem).</p>")
p1, p2 = zt(-2), zt(round(-2 / 6, 2))
add("B6", "B", ["6-3"], "Compare", "<p>Battery life is normal with μ = 40 h and σ = 6 h. Find (a) P(one battery lasts less than 38 h); (b) P(the mean of 36 batteries is less than 38 h).</p>",
    f"<p>(a) z = (38 − 40)/6 = −0.33 → ⦃{f4(p2)}⦄. (b) σ<sub>x̄</sub> = 6/√36 = 1; z = −2.00 → ⦃{f4(p1)}⦄.</p><p class='why'><span class='v'>why</span> Same μ, same 38: the mean of 36 is far less likely to be that low.</p>")
add("B7", "B", ["6-3"], "Reverse", "<p>σ = 6. How large a sample is needed so that the standard error of the mean is 1.5?</p>",
    "<p>6/√n = 1.5 → √n = 4 → n = ⦃16⦄.</p><p class='why'><span class='v'>why</span> To halve the standard error you need four times the sample.</p>")
mu, sd = ap(150, .4); z = round((69.5 - mu) / sd, 2)
add("B8", "B", ["6-4"], "Apply", "<p>40% of SQU students live in the hostels. In a random sample of 150 students, find the probability that at least 70 live in the hostels.</p>",
    f"<p>np = 60, nq = 90 ✓. μ = 60, σ = √(150 × 0.4 × 0.6) = {sd:.2f}.</p><p>P(X ≥ 70) → P(X &gt; 69.5): z = (69.5 − 60)/{sd:.2f} = {z:.2f} → 1 − {f4(zt(z))} = ⦃{f4(1 - zt(z))}⦄.</p>")
v = zt(1.1) - zt(-1.1)
add("B9", "B", ["6-4"], "Apply", "<p>A fair coin is tossed 100 times. Find the probability of getting between 45 and 55 heads, inclusive.</p>",
    f"<p>μ = 50, σ = 5. P(45 ≤ X ≤ 55) → P(44.5 &lt; X &lt; 55.5): z = ±1.10 → 0.8643 − 0.1357 = ⦃{f4(v)}⦄.</p><p class='why'><span class='v'>why</span> \"Inclusive\" keeps both end bars, so go outward on both sides.</p>")
sg = 30 / (0.84 + 1.28); m = 60 + 0.84 * sg
add("B10", "B", ["6-2"], "Reverse", "<p>Exam marks are normal. 20% of students score below 60 and 10% score above 90. Find μ and σ.</p>",
    f"<p>Left 0.20 → z = −0.84: 60 = μ − 0.84σ. Right 0.10 → z = 1.28: 90 = μ + 1.28σ.</p><p>Subtract: 30 = 2.12σ → σ = ⦃{sg:.2f}⦄, μ = 60 + 0.84({sg:.2f}) = ⦃{m:.2f}⦄.</p><p class='why'><span class='v'>why</span> Two unknowns need two equations: one from each percentage.</p>")

# ---------------- Part C
a = 1 - zt(1.2); b = zt(.7) - zt(-1.3); c = zt(-1.8); d = 68 + 1.28 * 10; e = 1 - zt(1.5); f = 1 - zt(.3)
add("C1", "C", ["6-2", "6-3"], "Structured", """<p>STAT 2101 marks are normally distributed with μ = 68 and σ = 10.</p><ol class="subs" type="a">
<li>Find the probability that a student scores more than 80. (2)</li><li>Find the percentage of students scoring between 55 and 75. (2)</li>
<li>The pass mark is 50. Out of 240 students, about how many fail? (2)</li><li>An A+ is given to the top 10%. Find the minimum mark for A+. (2)</li>
<li>A sample of 25 students is chosen. Find the probability that their mean mark exceeds 71. (2)</li><li>Find P(one student scores above 71) and explain why it is much larger than (e). (2)</li></ol>""",
    f"""<p>(a) z = 1.20 → 1 − 0.8849 = ⦃{f4(a)}⦄.</p><p>(b) z = −1.30 → 0.0968; z = 0.70 → 0.7580; ⦃{f4(b)} = {b * 100:.2f}%⦄.</p>
<p>(c) z = −1.80 → {f4(c)}; 240 × {f4(c)} = {240 * c:.2f} ≈ ⦃{round(240 * c)} students⦄.</p><p>(d) top 10% → z = 1.28 → 68 + 1.28(10) = ⦃{d:.1f}⦄.</p>
<p>(e) σ<sub>x̄</sub> = 10/√25 = 2; z = (71 − 68)/2 = 1.50 → ⦃{f4(e)}⦄.</p><p>(f) z = 0.30 → ⦃{f4(f)}⦄. A mean of 25 students varies 5 times less than one mark, so being 3 marks above 68 is ordinary for one student but unusual for a mean.</p>""", 12)
mu, sd = ap(120, .35)
zc1, zc2 = round((39.5 - mu) / sd, 2), round((40.5 - mu) / sd, 2); zd = round((50.5 - mu) / sd, 2); ze = round((34.5 - mu) / sd, 2)
add("C2", "C", ["6-4"], "Structured", """<p>35% of households in Muscat have a fibre internet connection. A random sample of 120 households is taken. Let X = the number with fibre.</p><ol class="subs" type="a">
<li>Show that the normal approximation can be used. (1)</li><li>Find μ and σ of X. (2)</li><li>Find P(exactly 40 households have fibre). (3)</li><li>Find P(more than 50 have fibre). (2)</li><li>Find P(fewer than 35 have fibre). (2)</li></ol>""",
    f"""<p>(a) np = 42 ≥ 5, nq = 78 ≥ 5 ✓.</p><p>(b) μ = 42, σ = √(120 × 0.35 × 0.65) = √27.3 = {sd:.3f}.</p>
<p>(c) P(39.5 &lt; X &lt; 40.5): z = {zc1:.2f} → {f4(zt(zc1))}; z = {zc2:.2f} → {f4(zt(zc2))}; ⦃{f4(zt(zc2) - zt(zc1))}⦄ (exact binomial {binom(120, 40, .35):.4f}).</p>
<p>(d) P(X &gt; 50.5): z = {zd:.2f} → 1 − {f4(zt(zd))} = ⦃{f4(1 - zt(zd))}⦄.</p><p>(e) P(X &lt; 34.5): z = {ze:.2f} → ⦃{f4(zt(ze))}⦄.</p>""", 10)
D = [2, 3, 3, 4, 4, 4, 5, 5, 6, 15, 22, 30]; mn, md, sdd = st.mean(D), st.median(D), st.stdev(D); pcv = 3 * (mn - md) / sdd
add("C3", "C", ["6-2"], "Structured", f"""<p>The numbers of library visits last month for 12 SQU students are: {', '.join(map(str, D))}.</p><ol class="subs" type="a">
<li>Find the mean, median and standard deviation. (3)</li><li>Compute the Pearson coefficient of skewness. (2)</li><li>Is it reasonable to treat the data as normal? Give two reasons. (3)</li></ol>""",
    f"""<p>(a) x̄ = {mn:.2f}, median = ({D[5]} + {D[6]})/2 = {md}, s = {sdd:.2f}.</p><p>(b) PC = 3({mn:.2f} − {md})/{sdd:.2f} = ⦃{pcv:.2f}⦄.</p>
<p>(c) ⦃No⦄: PC ≥ 1, so the data are significantly right-skewed; Q₁ = 3.5, Q₃ = 10.5, IQR = 7, upper fence 10.5 + 1.5(7) = 21, so 22 and 30 are outliers; a histogram would show a long right tail.</p>""", 8)
a = zt(-1.25); b = zt(-1.5); c = 500 - 1.645 * 8; d = zt(-2)
add("C4", "C", ["6-2", "6-3"], "Structured", """<p>Packets of Omani dates are filled with weights N(500 g, 8 g).</p><ol class="subs" type="a">
<li>Find the probability that one packet weighs less than 490 g. (2)</li><li>Find the probability that the mean weight of 16 packets is less than 497 g. (2)</li>
<li>Find the weight that 95% of packets exceed. (2)</li><li>A carton of 16 packets is rejected if its mean is below 496 g. What percentage of cartons is rejected? (2)</li>
<li>Do you need n ≥ 30 for part (b)? Explain. (2)</li></ol>""",
    f"""<p>(a) z = −1.25 → ⦃{f4(a)}⦄.</p><p>(b) σ<sub>x̄</sub> = 8/4 = 2; z = −1.50 → ⦃{f4(b)}⦄.</p><p>(c) 95% exceed → 5% below → z = −1.645 → 500 − 1.645(8) = ⦃{c:.2f} g⦄.</p>
<p>(d) z = (496 − 500)/2 = −2.00 → {f4(d)} → ⦃{d * 100:.2f}%⦄.</p><p>(e) ⦃No⦄: the weights themselves are normal, so x̄ is normal for any n. n ≥ 30 is needed only when the population is not normal.</p>""", 10)

# ---------------- Part D
TF = [("6-1", "P(Z &gt; 0) = 0.5.", True, "The curve is symmetric about 0, so half the area is on each side."),
      ("6-1", "For a normal variable, P(X &lt; a) is larger than P(X ≤ a).", False, "P(X = a) = 0, so the two are equal."),
      ("6-3", "For any population, the mean of a sample of 4 is normally distributed.", False, "Only if the population is normal; otherwise n ≥ 30 is needed."),
      ("6-3", "Increasing n from 25 to 100 halves the standard error.", True, "σ/√100 = σ/10 is half of σ/√25 = σ/5."),
      ("6-4", "To approximate the binomial P(X &gt; 20), use P(X &gt; 20.5).", True, "20 is excluded, so start at the outer edge of its bar: 20.5."),
      ("6-2", "PC = 0.8 means the data are significantly right-skewed.", False, "Significant skew needs PC ≥ 1; 0.8 is inside (−1, 1).")]
for i, (t, s_, ans, why) in enumerate(TF, 1):
    add(f"D{i}", "D", [t], "True/false", f"<p>{s_}</p>", f"<p>⦃{'True' if ans else 'False'}⦄. {why}</p>")
