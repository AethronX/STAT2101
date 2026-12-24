"""Mock Final A."""
from mocklib import *
e = Exam("A", "Mock Final Exam A")
# ---------------- Section A (15 MCQ)
e.M("1", "The body temperature of patients in °C is measured at which level?", ["nominal", "ordinal", "interval", "ratio"], "c", "Differences are meaningful but 0 °C is not a true zero → interval.")
e.M("1", "SQU lists all 18,000 students, picks a random start between 1 and 50, then every 50th student. This is:", ["simple random", "systematic", "stratified", "cluster"], "b", "Every k-th member after a random start.")
e.M("2", "A frequency distribution has classes 15–24, 25–34, 35–44. The class width and the upper boundary of the first class are:", ["9 and 24", "10 and 24.5", "10 and 24", "9 and 24.5"], "b", "Width = 25 − 15 = 10; boundary = 24 + 0.5.")
d = [4, 7, 7, 9, 13]
e.M("3", f"For the data {', '.join(map(str, d))}, if 13 is replaced by 40, which measures change?", ["the median only", "the mean and the range", "the mode and the median", "none of them"], "b", f"Mean {fm(mean(d))} → {fm(mean([4,7,7,9,40]))}, range 9 → 36; median 7 and mode 7 stay.")
e.M("3", "Ali scored 72 in a test with mean 65 and SD 5; Sara scored 80 in a test with mean 74 and SD 4. Relative to their class:", ["Ali did better", "Sara did better", "they did equally well", "it cannot be compared"], "b", "z_Ali = 1.4, z_Sara = 1.5.")
e.M("3", "The shape of a distribution is unknown, mean 50, SD 4. At least what percentage of values lie between 42 and 58?", ["68%", "75%", "88.89%", "95%"], "b", "Chebyshev: k = 2 → 1 − 1/4 = 75%. The empirical rule needs a bell shape.")
e.M("4", "P(A) = 0.4, P(B) = 0.5, A and B independent. P(A or B) =", ["0.9", "0.2", "0.7", "0.45"], "c", "0.4 + 0.5 − 0.4 × 0.5 = 0.7.")
e.M("4", "In how many ways can a committee of 3 be chosen from 8 people?", ["336", "56", "24", "512"], "b", "₈C₃ = 56 (no titles → combination). 336 = ₈P₃.")
X5 = [0, 1, 2, 3]; P5 = [0.1, 0.3, 0.4, 0.2]; mu5 = sum(a * b for a, b in zip(X5, P5))
e.M("5", "X takes 0, 1, 2, 3 with probabilities 0.1, 0.3, 0.4, 0.2. E(X) =", ["1.5", fm(mu5), "2", "1.6"], "b", f"Σx·P(x) = 0 + 0.3 + 0.8 + 0.6 = {fm(mu5)}.")
e.M("5", "X ~ B(5, 0.3). P(X = 0) =", [fm(binom(5, 0, .3)), "0.3", "0.0024", "0.7"], "a", "0.7⁵ = 0.1681.")
e.M("6", "P(Z &gt; −1.20) =", ["0.1151", "0.8849", "0.3849", "0.7698"], "b", "1 − 0.1151 = 0.8849.")
e.M("6", "A population has σ = 15. For samples of n = 25, the standard deviation of x̄ is:", ["15", "0.6", "3", "5"], "c", "σ/√n = 15/5 = 3.")
e.M("7", "Keeping n and s fixed, changing the confidence level from 95% to 99% makes the interval:", ["narrower", "wider", "unchanged", "shifted to the right"], "b", "The critical value grows (1.96 → 2.58), so E grows.")
e.M("8", "A Type II error is:", ["rejecting a true H₀", "not rejecting a false H₀", "rejecting a false H₀", "not rejecting a true H₀"], "b", "Its probability is β.")
e.M("10", "R² = 0.64 and the regression slope is negative. Then r =", ["0.64", "−0.64", "0.8", "−0.8"], "d", "r = ±√0.64 = ±0.8, sign of the slope.")

# ---------------- Section B
D1 = [12, 15, 18, 18, 21, 22, 25, 27, 30, 52]
m1, s1 = mean(D1), stdev(D1); q1, q2, q3 = quart(D1); iqr = q3 - q1; lf, uf = q1 - 1.5 * iqr, q3 + 1.5 * iqr
d2 = [x for x in D1 if x != 52]; m2 = mean(d2)
e.Q("3", "Data description", f"<p>The numbers of minutes 10 SQU students waited for the campus bus are:</p><p style='text-align:center'><b>{', '.join(map(str, D1))}</b></p>", [
 ("a", 3, "Find the mean, the median and the mode.", f"x̄ = {fm(m1,1)}, median = {fm(q2,1)}, mode = 18",
  [f"x̄ = Σx/n = {sum(D1)}/10 = {fm(m1,2)}", f"n even: median = average of 5th and 6th = (21 + 22)/2 = {fm(q2,1)}", "18 appears twice → mode 18"], "الوسيط لعدد زوجي = متوسط القيمتين في المنتصف.", "Taking the 5th value only (21) as the median."),
 ("b", 2, "Find the sample standard deviation.", f"s = {fm(s1,2)}",
  [f"Σx² = {sum(x*x for x in D1)}", f"s² = [nΣx² − (Σx)²]/[n(n − 1)] = [10({sum(x*x for x in D1)}) − {sum(D1)}²]/90 = {fm(s1**2,2)}", f"s = {fm(s1,2)}"], "", "Dividing by n instead of n − 1."),
 ("c", 3, "Find Q₁, Q₃ and the IQR, and check for outliers.", f"Q₁ = {fm(q1)}, Q₃ = {fm(q3)}, IQR = {fm(iqr)}; 52 is an outlier",
  [f"Lower half 12, 15, 18, 18, 21 → Q₁ = {fm(q1)}; upper half 22, 25, 27, 30, 52 → Q₃ = {fm(q3)}", f"IQR = {fm(iqr)}; fences {fm(q1)} − 1.5({fm(iqr)}) = {fm(lf)} and {fm(q3)} + 1.5({fm(iqr)}) = {fm(uf)}", f"52 &gt; {fm(uf)} → outlier"], "القيمة الشاذة خارج Q₁ − 1.5IQR أو Q₃ + 1.5IQR.", ""),
 ("d", 2, "Which measure of centre best describes these data? Explain, and say what happens to the mean if the outlier is removed.", f"median; mean → {fm(m2,2)}",
  ["The outlier 52 pulls the mean up (right skew: mean &gt; median), so the median is the better centre.", f"Without 52: mean = {sum(d2)}/9 = {fm(m2,2)}, close to the median."], "الوسيط لا يتأثر بالقيم الشاذة بخلاف الوسط.", ""),
])
T = {"Science": (30, 20), "Engineering": (45, 15), "Economics": (25, 15)}
N = sum(a + b for a, b in T.values()); Y = sum(a for a, b in T.values()); Sc = sum(T["Science"])
e.Q("4", "Probability and counting", "<p>A survey of SQU students asked whether they use the new campus app.</p>" + tb(["College", "Uses app (U)", "Does not (N)"], [[k, *v] for k, v in T.items()]) + "<p>One student is selected at random. Find the probability that the student:</p>", [
 ("a", 1, "uses the app.", f"{Y}/{N} = {fm(Y/N)}", [f"P(U) = {Y}/{N} = {fm(Y/N)}"], "", ""),
 ("b", 2, "is from Science <b>or</b> uses the app.", f"{Sc + Y - 30}/{N} = {fm((Sc + Y - 30)/N)}", [f"Not mutually exclusive (30 are both): P(S) + P(U) − P(S ∩ U) = {Sc}/{N} + {Y}/{N} − 30/{N} = {Sc + Y - 30}/{N}"], "«أو» مع تداخل: نطرح التقاطع.", "Adding 50 + 100 without subtracting 30."),
 ("c", 2, "uses the app, <b>given</b> that the student is from Engineering.", f"45/60 = {fm(45/60)}", ["The Engineering row has 60 students: P(U | E) = 45/60 = 0.75"], "«بشرط» تجعل المقام مجموع الصف.", "Dividing by 150."),
 ("d", 2, "Are the events \"Engineering\" and \"uses the app\" independent? Show why.", "No", [f"P(U) = {fm(Y/N)} but P(U | E) = 0.75", "P(U | E) ≠ P(U) → dependent"], "الاستقلال: P(A|B) = P(A).", ""),
 ("e", 3, "Three of the 50 Science students are chosen at random to test a new feature. Find the probability that exactly two of them use the app.", f"{fm(C(30,2)*C(20,1)/C(50,3))}",
  [f"n(S) = ₅₀C₃ = {C(50,3):,}", f"n(E) = ₃₀C₂ × ₂₀C₁ = {C(30,2)} × 20 = {C(30,2)*20:,}", f"P = {C(30,2)*20:,}/{C(50,3):,} = {fm(C(30,2)*C(20,1)/C(50,3))}"], "نختار 2 من المستخدمين و 1 من غيرهم ثم نقسم على كل الطرق.", "Using the binomial: sampling is without replacement from 50."),
 ("f", 2, "Find the probability that at least one of the three does <b>not</b> use the app.", f"{fm(1 - C(30,3)/C(50,3))}", [f"1 − P(all three use) = 1 − ₃₀C₃/₅₀C₃ = 1 − {C(30,3):,}/{C(50,3):,} = {fm(1 - C(30,3)/C(50,3))}"], "«على الأقل واحد» = 1 − «لا أحد».", ""),
])
k = round(1 - (0.15 + 0.25 + 0.30 + 0.10), 2); X = [0, 1, 2, 3, 4]; Pk = [0.15, 0.25, 0.30, k, 0.10]
mu = sum(a * b for a, b in zip(X, Pk)); var = sum(a * a * b for a, b in zip(X, Pk)) - mu ** 2
pb3 = sum(binom(8, i, .35) for i in range(3)); pb_ge = 1 - pb3
e.Q("5", "Discrete distributions", "<p>X = the number of assignments a STAT 2101 student submits late in a semester:</p>" + tb(["x", 0, 1, 2, 3, 4], [["P(x)", 0.15, 0.25, 0.30, "k", 0.10]]), [
 ("a", 1, "Find k.", f"k = {fm(k)}", [f"ΣP(x) = 1 → k = 1 − 0.80 = {fm(k)}"], "", ""),
 ("b", 1, "Find P(X ≥ 2).", f"{fm(0.30 + k + 0.10)}", [f"0.30 + {fm(k)} + 0.10 = {fm(0.30 + k + 0.10)}"], "", ""),
 ("c", 3, "Find the mean and the standard deviation of X.", f"μ = {fm(mu)}, σ = {fm(math.sqrt(var))}",
  [f"μ = Σx·P(x) = 0 + 0.25 + 0.60 + {fm(3*k)} + 0.40 = {fm(mu)}", f"Σx²P(x) = 0 + 0.25 + 1.20 + {fm(9*k)} + 1.60 = {fm(var + mu**2)}", f"σ² = {fm(var + mu**2)} − {fm(mu)}² = {fm(var)}; σ = {fm(math.sqrt(var))}"], "التباين = Σx²P(x) − μ².", "Forgetting to subtract μ²."),
 ("d", 1, "35% of students use the library on a given day. 8 students are chosen. Explain why X = number using the library is binomial.", "binomial", ["Fixed n = 8; two outcomes (uses / does not); independent students; same p = 0.35."], "", ""),
 ("e", 2, "Find P(X = 3).", f"{fm(binom(8,3,.35))}", [f"₈C₃(0.35)³(0.65)⁵ = 56 × {fm(.35**3)} × {fm(.65**5)} = {fm(binom(8,3,.35))}"], "", ""),
 ("f", 2, "Find P(at least 3) and the mean of X.", f"{fm(pb_ge)}; μ = 2.8",
  [f"P(X ≥ 3) = 1 − [P(0) + P(1) + P(2)] = 1 − ({fm(binom(8,0,.35))} + {fm(binom(8,1,.35))} + {fm(binom(8,2,.35))}) = {fm(pb_ge)}", "μ = np = 8(0.35) = 2.8"], "«على الأقل 3» = 1 − (0 و 1 و 2).", "1 − P(X ≤ 3) includes 3 wrongly."),
])
za = round((60 - 72) / 8, 2); zb1, zb2 = round((65 - 72) / 8, 2), round((80 - 72) / 8, 2); cut = 72 + zinv(0.90) * 8
zc = round((70 - 72) / (8 / 4), 2); mu6, sd6 = 200 * .3, math.sqrt(200 * .3 * .7); zd = round((69.5 - mu6) / sd6, 2)
e.Q("6", "Normal distribution", "<p>The daily walking time of SQU students on campus is normally distributed with <b>μ = 72 minutes</b> and <b>σ = 8 minutes</b>.</p>", [
 ("a", 2, "Find the probability that a student walks less than 60 minutes.", f"{fm(zt(za))}", [f"z = (60 − 72)/8 = {za}", f"P(Z &lt; {za}) = {fm(zt(za))}"], "", ""),
 ("b", 2, "Find the percentage of students who walk between 65 and 80 minutes.", f"{fm(zt(zb2) - zt(zb1))} = {fm(100*(zt(zb2)-zt(zb1)),2)}%", [f"z₁ = {zb1} → {fm(zt(zb1))}; z₂ = {zb2} → {fm(zt(zb2))}", f"{fm(zt(zb2))} − {fm(zt(zb1))} = {fm(zt(zb2) - zt(zb1))}"], "", ""),
 ("c", 2, "The top 10% receive a \"healthy campus\" badge. Find the minimum walking time for the badge.", f"{fm(cut,2)} min", [f"Left area 0.90 → z = {zinv(.90)}", f"X = μ + zσ = 72 + {zinv(.90)}(8) = {fm(cut,2)}"], "أعلى 10% = مساحة يسار 0.90.", "Looking up 0.10 (gives a negative z)."),
 ("d", 2, "For a random sample of 16 students, find the probability that their mean walking time is less than 70 minutes.", f"{fm(zt(zc))}", [f"σ<sub>x̄</sub> = 8/√16 = 2", f"z = (70 − 72)/2 = {zc} → {fm(zt(zc))}"], "متوسط عينة ← σ/√n.", "Using σ = 8 (gives 0.4013)."),
 ("e", 3, "30% of students walk to class every day. In a sample of 200 students, use the normal approximation to find P(fewer than 70 walk every day).", f"{fm(zt(zd))}",
  [f"np = 60, nq = 140 ≥ 5 ✓; μ = 60, σ = √(200 × 0.3 × 0.7) = {fm(sd6,3)}", "P(X &lt; 70) → P(X &lt; 69.5)", f"z = (69.5 − 60)/{fm(sd6,3)} = {zd} → {fm(zt(zd))}"], "«أقل من 70» لا يشمل 70 ← 69.5.", "Using 70.5."),
])
ci = (78.4 - tcrit(15, 95) * 6.2 / 4, 78.4 + tcrit(15, 95) * 6.2 / 4); E7 = tcrit(15, 95) * 6.2 / 4
nr = (1.96 * 6.2 / 1.5) ** 2; ph = 132 / 300; Ep = 1.65 * math.sqrt(ph * (1 - ph) / 300)
e.Q("7", "Confidence intervals", "<p>A random sample of 16 bottles from an Omani water plant has a mean sodium level of 78.4 mg with s = 6.2 mg (population approximately normal).</p>", [
 ("a", 3, "Find a 95% confidence interval for the population mean.", f"{ci[0]:.2f} &lt; μ &lt; {ci[1]:.2f}", ["σ unknown, n = 16 → t with d.f. 15", f"t = {tcrit(15,95)}; E = {tcrit(15,95)} × 6.2/√16 = {fm(E7,2)}", f"78.4 ± {fm(E7,2)}"], "σ مجهولة ← t بدرجات حرية n − 1.", "Using z = 1.96."),
 ("b", 1, "The plant claims μ = 75 mg. Does the interval support this claim?", "No", ["75 is outside the interval, so 75 is not a plausible value of μ at the 95% level."], "", ""),
 ("c", 2, "Assuming σ = 6.2, how many bottles are needed to estimate μ within 1.5 mg with 95% confidence?", f"n = {math.ceil(nr)}", [f"n = (zσ/E)² = (1.96 × 6.2/1.5)² = {fm(nr,2)}", f"round <b>up</b> → {math.ceil(nr)}"], "حجم العينة يقرّب دائمًا للأعلى.", "Rounding 65.63 down."),
 ("d", 3, "In another sample of 300 Omani households, 132 drink bottled water only. Find a 90% confidence interval for the true proportion.", f"{fm(ph-Ep)} &lt; p &lt; {fm(ph+Ep)}", [f"p̂ = 132/300 = {fm(ph)}; q̂ = {fm(1-ph)}", f"E = 1.65√({fm(ph)} × {fm(1-ph)}/300) = {fm(Ep)}", f"{fm(ph)} ± {fm(Ep)}"], "في فترة النسبة نستخدم p̂ تحت الجذر.", ""),
])
z8 = (3.42 - 3.6) / (0.55 / math.sqrt(40)); p8 = zt(round(z8, 2)); xb = sum([5.8, 6.4, 7.1, 6.0, 6.9, 7.5, 6.6, 7.2]) / 8
D8 = [5.8, 6.4, 7.1, 6.0, 6.9, 7.5, 6.6, 7.2]; s8 = stdev(D8); t8 = (mean(D8) - 6.2) / (s8 / math.sqrt(8))
e.Q("8", "Hypothesis testing", "", [
 ("a", 5, "A company says the mean battery life of its phones is <b>at least</b> 3.6 days. A sample of 40 phones gives x̄ = 3.42 days. σ = 0.55 days. Test the company's claim at α = 0.05 (five steps).", "z = " + fm(z8, 2) + " → reject; reject the claim",
  ["H₀: μ = 3.6 (claim, ≥), H₁: μ &lt; 3.6 → left-tailed", "Critical value −1.65", f"z = (3.42 − 3.6)/(0.55/√40) = −0.18/{fm(0.55/math.sqrt(40))} = {fm(z8,2)}", f"{fm(z8,2)} &lt; −1.65 → reject H₀", "The claim is H₀: there is enough evidence to <b>reject</b> the company's claim."], "«على الأقل» = ≥ في H₀، والاختبار يساري.", "Writing \"support the claim\": the claim is H₀ here."),
 ("b", 1, "Find the P-value of the test in (a).", fm(p8), [f"P(Z &lt; {fm(z8,2)}) = {fm(p8)}"], "", ""),
 ("c", 4, f"A nutritionist claims students sleep more than 6.2 hours on exam nights. A sample of 8 students gives: {', '.join(map(str, D8))}. Test at α = 0.05 (normal population).", f"t = {fm(t8,3)} → reject; support",
  [f"x̄ = {fm(mean(D8),4)}, s = {fm(s8,4)}", "H₀: μ = 6.2, H₁: μ &gt; 6.2 (claim); d.f. 7, critical " + str(tcrit(7, 90)), f"t = ({fm(mean(D8),4)} − 6.2)/({fm(s8,4)}/√8) = {fm(t8,3)}", f"{fm(t8,3)} &gt; {tcrit(7,90)} → reject H₀; enough evidence to support the claim"], "", "Using d.f. = 8."),
])
x = [3, 5, 6, 8, 10, 12]; y = [52, 60, 61, 70, 74, 83]; R = reg(x, y)
e.Q("10", "Correlation and regression", "<p>A tutor records the number of practice exams solved (x) and the final mark (y) of 6 students:</p>" + tb(["x", *x], [["y", *y]]), [
 ("a", 2, "Find Σx, Σy, Σxy, Σx², Σy².", f"{R['sx']}, {R['sy']}, {R['sxy']}, {R['sxx']}, {R['syy']}", ["Build the table x, y, xy, x², y² and add the columns."], "", ""),
 ("b", 2, "Compute r and interpret it.", f"r = {fm(R['r'])}", [f"r = {R['S']}/√({R['Dx']} × {R['Dy']}) = {fm(R['r'])}", "very strong positive linear relationship"], "", "Adding the brackets under the root."),
 ("c", 2, "Test H₀: ρ = 0 at α = 0.05.", f"t = {fm(R['t'],2)} → reject", [f"t = r√((n − 2)/(1 − r²)) = {fm(R['t'],2)}", f"d.f. 4 → ±{tcrit(4,95)}; {fm(R['t'],2)} &gt; {tcrit(4,95)} → significant"], "", "d.f. n − 1."),
 ("d", 3, "Find the regression line and interpret the slope.", f"y′ = {fm(R['a'],3)} + {fm(R['b'],3)}x", [f"b = {R['S']}/{R['Dx']} = {fm(R['b'],3)}", f"a = [({R['sy']})({R['sxx']}) − ({R['sx']})({R['sxy']})]/{R['Dx']} = {fm(R['a'],3)}", f"each extra practice exam → about {fm(R['b'],2)} more marks"], "", ""),
 ("e", 2, "Predict the mark for 7 practice exams and find R².", f"{fm(R['a']+7*R['b'],2)}; R² = {fm(R['r']**2)}", [f"y′ = {fm(R['a'],3)} + {fm(R['b'],3)}(7) = {fm(R['a']+7*R['b'],2)}", f"R² = {fm(R['r']**2)}: {fm(100*R['r']**2,1)}% of the variation in marks is explained by practice exams"], "", ""),
])
# Ch1-2 short question
e.Q("1", "Data and graphs", "<p>A researcher studies whether using the campus gym affects GPA. She records, for 120 students, the college (Science, Engineering, …), the number of gym visits per week and the GPA.</p>", [
 ("a", 2, "Classify each variable: qualitative or quantitative; discrete or continuous; level of measurement.", "see steps",
  ["College: qualitative, nominal.", "Gym visits: quantitative, discrete, ratio (0 means none).", "GPA: quantitative, continuous, ratio."], "", ""),
 ("b", 1, "Is the 120 students a population or a sample? Is the mean GPA of the 120 a statistic or a parameter?", "sample; statistic", ["The 120 are taken from all SQU students → sample, and a measure from a sample is a statistic."], "", ""),
 ("c", 2, "Which graph would you use to show (i) the college of the students, (ii) the GPA? Give one reason for each.", "(i) bar or pie chart · (ii) histogram", ["Qualitative data → bar chart / Pareto / pie.", "Quantitative continuous data → histogram (or frequency polygon, ogive)."], "", ""),
])
# order Section B by chapter
PTS = {"3": [3, 2, 3, 1], "4": [1, 2, 1, 1, 3, 2], "5": [1, 1, 2, 1, 2, 2], "6": [2, 2, 2, 2, 2], "7": [3, 1, 2, 2], "8": [4, 1, 4], "10": [1, 2, 2, 3, 2]}
for q in e.qs:
    if q["ch"] in PTS:
        q["parts"] = [(p[0], v, *p[2:]) for p, v in zip(q["parts"], PTS[q["ch"]])]; q["pts"] = sum(PTS[q["ch"]])
order = ["1", "3", "4", "5", "6", "7", "8", "10"]
e.qs.sort(key=lambda q: order.index(q["ch"]))
assert 2 * len(e.mcq) + sum(q["pts"] for q in e.qs) == 100, 2 * len(e.mcq) + sum(q["pts"] for q in e.qs)
