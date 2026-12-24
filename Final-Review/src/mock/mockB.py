"""Mock Final B: same blueprint as A, new contexts and twists."""
from mocklib import *
e = Exam("B", "Mock Final Exam B")
e.M("1", "A researcher divides SQU students by college and randomly selects 30 from each college. This is:", ["cluster sampling", "stratified sampling", "systematic sampling", "convenience sampling"], "b", "Groups (strata) are all used and members are sampled within each.")
e.M("1", "Rating a course as poor / fair / good / excellent is measured at which level?", ["nominal", "ordinal", "interval", "ratio"], "b", "Ordered categories without equal measurable differences.")
e.M("2", "A distribution in which most values are small and a few are very large is:", ["symmetric", "positively (right) skewed", "negatively (left) skewed", "uniform"], "b", "The long tail is on the right.")
d = [3, 5, 5, 6, 8, 9]
e.M("3", f"The variance of the sample {', '.join(map(str, d))} is:", [fm(stdev(d) ** 2, 2), fm(sum((x - mean(d)) ** 2 for x in d) / 6, 2), fm(stdev(d), 2), "6"], "a", f"s² = Σ(x − x̄)²/(n − 1) = {fm(sum((x - mean(d))**2 for x in d),2)}/5.")
e.M("3", "Data are bell-shaped with mean 60 and SD 5. About what percentage lies between 50 and 70?", ["68%", "75%", "95%", "99.7%"], "c", "±2 SD → empirical rule 95%.")
e.M("3", "A data set has CV = 12% and mean 50. The standard deviation is:", ["6", "4.17", "0.24", "12"], "a", "s = CV × x̄ = 0.12 × 50 = 6.")
e.M("4", "Events A and B are mutually exclusive with P(A) = 0.3 and P(B) = 0.45. P(A and B) =", ["0.135", "0.75", "0", "0.15"], "c", "Mutually exclusive events cannot occur together.")
e.M("4", "How many different arrangements of the letters of NIZWA are there?", ["25", "120", "60", "3125"], "b", "5 distinct letters → 5! = 120.")
e.M("5", "Which can be a probability distribution?", ["P(x) = 0.2, 0.5, 0.4", "P(x) = 0.3, 0.3, 0.4", "P(x) = −0.1, 0.6, 0.5", "P(x) = 0.25, 0.25, 0.25"], "b", "Each 0 ≤ P ≤ 1 and the sum is 1.")
e.M("5", "X ~ B(20, 0.4). The variance of X is:", ["8", "4.8", "2.19", "12"], "b", "npq = 20 × 0.4 × 0.6 = 4.8.")
e.M("6", "The z value with an area of 0.0250 to its right is:", ["−1.96", "1.96", "1.645", "2.58"], "b", "Left area 0.975 → z = 1.96.")
e.M("6", "For the binomial P(X ≤ 15), the continuity correction gives:", ["P(X &lt; 14.5)", "P(X &lt; 15.5)", "P(X &gt; 15.5)", "P(14.5 &lt; X &lt; 15.5)"], "b", "15 is included → go to the outer edge 15.5.")
e.M("7", "Which is the correct interpretation of a 95% confidence interval (40, 46) for μ?", ["95% of the data are between 40 and 46", "we are 95% confident that μ lies between 40 and 46", "x̄ lies between 40 and 46 with probability 0.95", "μ = 43 with 95% certainty"], "b", "The confidence is about the method capturing the parameter μ.")
e.M("8", "A right-tailed t test with n = 18 has t = 2.20. The P-value is between:", ["0.01 and 0.025", "0.025 and 0.05", "0.02 and 0.05", "0.05 and 0.10"], "a", f"d.f. 17: {tcrit(17, 95)} &lt; 2.20 &lt; {tcrit(17, 98)} → one tail 0.01 to 0.025.")
e.M("10", "Which r value indicates no linear relationship?", ["−0.98", "0.03", "0.75", "−0.55"], "b", "r near 0.")

e.Q("1", "Data and graphs", "<p>A clinic in Sohar records for each patient: blood type (A, B, AB, O), number of visits this year, waiting time in minutes, and satisfaction (1 = poor … 5 = excellent).</p>", [
 ("a", 2, "Classify each variable (qualitative/quantitative, discrete/continuous) and give its level of measurement.", "see steps", ["Blood type: qualitative, nominal.", "Visits: quantitative, discrete, ratio.", "Waiting time: quantitative, continuous, ratio.", "Satisfaction: qualitative (ordered categories), ordinal."], "", ""),
 ("b", 1, "The clinic surveys the first 40 patients who arrive on Sunday. Name this sampling method and one weakness.", "convenience", ["Convenience sample: Sunday morning patients may differ from others (bias)."], "", ""),
 ("c", 2, "The waiting times are grouped into classes 0–9, 10–19, …, 50–59. Give the class boundaries of the third class and its midpoint.", "19.5–29.5; midpoint 24.5", ["Boundaries 20 − 0.5 = 19.5 and 29 + 0.5 = 29.5.", "Midpoint (20 + 29)/2 = 24.5."], "", ""),
])
cl = [(5, 8), (15, 14), (25, 20), (35, 6), (45, 2)]; n = sum(f for _, f in cl); xm = sum(x * f for x, f in cl) / n
s2 = (n * sum(x * x * f for x, f in cl) - sum(x * f for x, f in cl) ** 2) / (n * (n - 1)); k = (60 - 26) / 6
e.Q("3", "Data description", "<p>The commuting times (minutes) of 50 SQU staff are grouped below.</p>" + tb(["Class", "0–9", "10–19", "20–29", "30–39", "40–49"], [["Frequency", 8, 14, 20, 6, 2]]), [
 ("a", 3, "Find the mean and the modal class.", f"x̄ = {fm(xm,2)}; modal class 20–29", ["Midpoints 4.5, 14.5, 24.5, 34.5, 44.5", f"x̄ = Σf·X<sub>m</sub>/n = {fm(sum((x-.5)*f for x,f in cl),1)}/50 = {fm(sum((x-.5)*f for x,f in cl)/50,2)}", "Largest frequency 20 → modal class 20–29"], "الوسط للبيانات المبوبة بمراكز الفئات.", "Using class limits instead of midpoints."),
 ("b", 3, "Find the standard deviation.", f"s = {fm(math.sqrt(s2),2)}", [f"Σf·X<sub>m</sub>² = {fm(sum((x-.5)**2*f for x,f in cl),2)}", f"s² = [nΣf·X<sub>m</sub>² − (Σf·X<sub>m</sub>)²]/[n(n − 1)] = {fm(s2,2)}", f"s = {fm(math.sqrt(s2),2)}"], "", "Using n instead of n − 1 in the denominator."),
 ("c", 3, "A second data set has mean 26 and SD 6, shape unknown. At least what percentage of values lie between 14 and 38? Between 11 and 41?", "75%; 88.89%", ["k = (38 − 26)/6 = 2 → 1 − 1/4 = 75%", "k = 15/6 = 2.5 → 1 − 1/6.25 = 84%"], "تشيبيشيف: «على الأقل» 1 − 1/k².", ""),
])
xm = sum((x - .5) * f for x, f in cl) / 50; s2 = (50 * sum((x - .5) ** 2 * f for x, f in cl) - sum((x - .5) * f for x, f in cl) ** 2) / (50 * 49)
e.qs[-1]["parts"][0] = ("a", 3, "Find the mean and the modal class.", f"x̄ = {fm(xm,2)}; modal class 20–29", e.qs[-1]["parts"][0][4], e.qs[-1]["parts"][0][5], e.qs[-1]["parts"][0][6])
e.qs[-1]["parts"][1] = ("b", 3, "Find the standard deviation.", f"s = {fm(math.sqrt(s2),2)}", e.qs[-1]["parts"][1][4], e.qs[-1]["parts"][1][5], e.qs[-1]["parts"][1][6])
e.qs[-1]["parts"][2] = ("c", 3, "A second data set has mean 26 and SD 6, shape unknown. At least what percentage of values lie between 14 and 38? Between 11 and 41?", "75%; 84%", e.qs[-1]["parts"][2][4], e.qs[-1]["parts"][2][5], "")
pd, ppos_d, ppos_h = 0.04, 0.95, 0.08
pp = pd * ppos_d + (1 - pd) * ppos_h; post = pd * ppos_d / pp
e.Q("4", "Probability and counting", "<p>A screening test for a condition is used at SQU Hospital. 4% of patients have the condition. The test is positive for 95% of patients with the condition and for 8% of patients without it.</p>", [
 ("a", 2, "Draw a tree diagram and find P(patient has the condition and tests positive).", fm(pd * ppos_d), ["Branches: C 0.04 / C′ 0.96; then + | C 0.95, + | C′ 0.08", f"P(C and +) = 0.04 × 0.95 = {fm(pd*ppos_d)}"], "قاعدة الضرب 2: P(A and B) = P(A)·P(B|A).", ""),
 ("b", 2, "Find P(a random patient tests positive).", fm(pp), [f"P(+) = 0.04(0.95) + 0.96(0.08) = {fm(pd*ppos_d)} + {fm((1-pd)*ppos_h)} = {fm(pp)}"], "نجمع فرعي الشجرة.", ""),
 ("c", 2, "A patient tests positive. Find the probability the patient has the condition.", fm(post), [f"P(C | +) = P(C and +)/P(+) = {fm(pd*ppos_d)}/{fm(pp)} = {fm(post)}"], "الاحتمال الشرطي = التقاطع ÷ الشرط.", "Answering 0.95: that is P(+ | C)."),
 ("d", 2, "A password has 2 letters (A–Z) followed by 3 digits; no letter or digit repeats. How many passwords are possible?", f"{26*25*10*9*8:,}", ["26 × 25 × 10 × 9 × 8 = 468,000"], "", ""),
 ("e", 2, "A team of 4 is chosen from 7 nurses and 5 doctors. Find P(at least one doctor).", fm(1 - C(7, 4) / C(12, 4)), [f"1 − P(no doctor) = 1 − ₇C₄/₁₂C₄ = 1 − {C(7,4)}/{C(12,4)} = {fm(1 - C(7,4)/C(12,4))}"], "", ""),
])
X = [0, 1, 2, 3]; Px = [0.40, 0.30, 0.20, 0.10]; mu = sum(a * b for a, b in zip(X, Px)); var = sum(a * a * b for a, b in zip(X, Px)) - mu ** 2
gain = [(-2, 0.9), (48, 0.1)]; EG = sum(a * b for a, b in gain)
pb = 1 - binom(10, 0, .15) - binom(10, 1, .15)
e.Q("5", "Discrete distributions", "<p>A small shop in Nizwa sells X laptops per day:</p>" + tb(["x", 0, 1, 2, 3], [["P(x)", 0.40, 0.30, 0.20, 0.10]]), [
 ("a", 3, "Find the mean, variance and standard deviation of daily sales.", f"μ = {fm(mu)}, σ² = {fm(var)}, σ = {fm(math.sqrt(var))}", [f"μ = 0 + 0.30 + 0.40 + 0.30 = {fm(mu)}", f"Σx²P(x) = 0.30 + 0.80 + 0.90 = {fm(var+mu**2)}", f"σ² = {fm(var+mu**2)} − {fm(mu)}² = {fm(var)}; σ = {fm(math.sqrt(var))}"], "", ""),
 ("b", 2, "A raffle ticket costs 2 OMR; the prize is 50 OMR and the probability of winning is 0.1. Find the expected gain.", f"{fm(EG)} OMR", ["Gain: −2 (prob 0.9) or 50 − 2 = 48 (prob 0.1)", f"E = −2(0.9) + 48(0.1) = {fm(EG)}"], "الربح = الجائزة − سعر التذكرة.", "Using 50 instead of 48."),
 ("c", 2, "15% of calls to a help desk are complaints. For 10 calls find P(exactly 2 complaints).", fm(binom(10, 2, .15)), [f"₁₀C₂(0.15)²(0.85)⁸ = 45 × 0.0225 × {fm(.85**8)} = {fm(binom(10,2,.15))}"], "", ""),
 ("d", 2, "Find P(at least 2 complaints) and the expected number of complaints.", f"{fm(pb)}; 1.5", [f"1 − P(0) − P(1) = 1 − {fm(binom(10,0,.15))} − {fm(binom(10,1,.15))} = {fm(pb)}", "μ = np = 1.5"], "", ""),
])
z1 = round((3.0 - 3.4) / 0.25, 2); z2 = round((3.8 - 3.4) / 0.25, 2); low = 3.4 + zinv(0.05) * 0.25
zc = round((3.3 - 3.4) / (0.25 / math.sqrt(25)), 2)
mu6, sd6 = 100 * 0.45, math.sqrt(100 * .45 * .55); zd = round((49.5 - mu6) / sd6, 2)
e.Q("6", "Normal distribution", "<p>Newborn weights at a Muscat hospital are normal with <b>μ = 3.4 kg</b> and <b>σ = 0.25 kg</b>.</p>", [
 ("a", 2, "Find the probability that a newborn weighs between 3.0 and 3.8 kg.", fm(zt(z2) - zt(z1)), [f"z = {z1} → {fm(zt(z1))}; z = {z2} → {fm(zt(z2))}", f"{fm(zt(z2))} − {fm(zt(z1))} = {fm(zt(z2)-zt(z1))}"], "", ""),
 ("b", 2, "The lightest 5% are monitored. Find the weight below which a newborn is monitored.", f"{fm(low,3)} kg", [f"Left area 0.05 → z = −1.645 (between −1.64 and −1.65)", f"X = 3.4 − 1.645(0.25) = {fm(3.4-1.645*.25,3)}"], "أقل 5% ← z سالبة.", "Using +1.645."),
 ("c", 2, "Of 400 newborns, about how many weigh more than 3.8 kg?", f"≈ {round(400*(1-zt(z2)))}", [f"P(X &gt; 3.8) = 1 − {fm(zt(z2))} = {fm(1-zt(z2))}", f"400 × {fm(1-zt(z2))} = {fm(400*(1-zt(z2)),1)}"], "", ""),
 ("d", 2, "Find the probability that the mean weight of 25 newborns is below 3.3 kg.", fm(zt(zc)), ["σ<sub>x̄</sub> = 0.25/5 = 0.05", f"z = (3.3 − 3.4)/0.05 = {zc} → {fm(zt(zc))}"], "", ""),
 ("e", 2, "45% of mothers choose breastfeeding only. In a sample of 100, use the normal approximation to find P(X ≥ 50).", fm(1 - zt(zd)), [f"np = 45, nq = 55 ✓; σ = √24.75 = {fm(sd6,3)}", f"P(X &gt; 49.5): z = (49.5 − 45)/{fm(sd6,3)} = {zd} → 1 − {fm(zt(zd))} = {fm(1-zt(zd))}"], "", "Using 50.5."),
])
e.qs[-1]["parts"][1] = ("b", 2, e.qs[-1]["parts"][1][2], f"{3.4-1.645*.25:.3f} kg", e.qs[-1]["parts"][1][4], e.qs[-1]["parts"][1][5], e.qs[-1]["parts"][1][6])
Ez = 1.96 * 4.5 / math.sqrt(36); n7 = (2.58 * 4.5 / 1) ** 2; ph = 0.62; np7 = 0.5 * 0.5 * (1.96 / .03) ** 2
e.Q("7", "Confidence intervals", "", [
 ("a", 3, "A sample of 36 SQU students shows a mean weekly study time of 21.3 hours. σ = 4.5 hours. Find a 95% confidence interval for μ and interpret it.", f"{21.3-Ez:.2f} &lt; μ &lt; {21.3+Ez:.2f}", ["σ known → z = 1.96", f"E = 1.96 × 4.5/6 = {fm(Ez,2)}", f"21.3 ± {fm(Ez,2)}; we are 95% confident the true mean study time lies in this interval."], "", ""),
 ("b", 2, "How large a sample is needed to estimate μ within 1 hour with 99% confidence?", f"n = {math.ceil(n7)}", [f"n = (2.58 × 4.5/1)² = {fm(n7,2)} → round up {math.ceil(n7)}"], "", ""),
 ("c", 3, "No estimate of p is available. How many students must be surveyed to estimate the proportion who own a car within 3% with 95% confidence?", f"n = {math.ceil(np7)}", ["No p̂ given → use p̂ = q̂ = 0.5", f"n = 0.5 × 0.5 × (1.96/0.03)² = {fm(np7,2)} → {math.ceil(np7)}"], "بدون تقدير مسبق نأخذ p̂ = 0.5.", "Using E = 3 instead of 0.03."),
])
z8 = (0.62 - 0.55) / math.sqrt(0.55 * 0.45 / 200); P8 = 2 * (1 - zt(round(z8, 2)))
t8 = (27.6 - 30) / (4.1 / math.sqrt(12))
e.Q("8", "Hypothesis testing", "", [
 ("a", 5, "A report says 55% of Omani youth use social media more than 3 hours a day. In a sample of 200, 124 do. At α = 0.05, test whether the proportion is different from 55%. Use the P-value method.", f"z = {fm(z8,2)}, P = {fm(P8)} → reject",
  ["H₀: p = 0.55, H₁: p ≠ 0.55 (claim); np = 110, nq = 90 ✓", f"p̂ = 124/200 = 0.62; z = (0.62 − 0.55)/√(0.55 × 0.45/200) = {fm(z8,2)}", f"P-value = 2 × P(Z &gt; {fm(z8,2)}) = 2 × {fm(1-zt(round(z8,2)))} = {fm(P8)}", f"{fm(P8)} ≤ 0.05 → reject H₀", "Enough evidence to support the claim that the proportion differs from 55%."], "اختبار بذيلين ← نضاعف القيمة الاحتمالية.", "Not doubling the P-value."),
 ("b", 4, "A manufacturer claims a battery lasts 30 hours on average. A sample of 12 batteries gives x̄ = 27.6 h and s = 4.1 h. At α = 0.01 test the claim (normal population).", f"t = {fm(t8,3)} → do not reject",
  ["H₀: μ = 30 (claim), H₁: μ ≠ 30", f"d.f. 11, two tails 0.01 → ±{tcrit(11,99)}", f"t = (27.6 − 30)/(4.1/√12) = {fm(t8,3)}", f"|{fm(t8,3)}| &lt; {tcrit(11,99)} → do not reject H₀", "Not enough evidence to reject the manufacturer's claim."], "", ""),
])
x = [1, 2, 4, 5, 7, 9]; y = [30, 27, 24, 20, 17, 12]; R = reg(x, y)
e.Q("10", "Correlation and regression", "<p>An SQU lab measures the age of 6 printers (years, x) and their speed (pages per minute, y):</p>" + tb(["x", *x], [["y", *y]]), [
 ("a", 3, "Compute r and describe the relationship.", f"r = {fm(R['r'])}", [f"Σx = {R['sx']}, Σy = {R['sy']}, Σxy = {R['sxy']}, Σx² = {R['sxx']}, Σy² = {R['syy']}", f"r = {R['S']}/√({R['Dx']} × {R['Dy']}) = {fm(R['r'])}", "very strong negative linear relationship"], "", ""),
 ("b", 3, "Find the regression line and interpret the slope.", f"y′ = {R['a']:.3f} − {abs(R['b']):.3f}x", [f"b = {R['S']}/{R['Dx']} = {fm(R['b'],3)}", f"a = [({R['sy']})({R['sxx']}) − ({R['sx']})({R['sxy']})]/{R['Dx']} = {fm(R['a'],3)}", f"each extra year → speed falls by about {fm(abs(R['b']),2)} pages per minute"], "", ""),
 ("c", 2, "The printer aged 5 years prints 20 pages per minute. Find its residual and interpret.", fm(20 - (R['a'] + 5 * R['b']), 2), [f"y′(5) = {fm(R['a']+5*R['b'],2)}", f"e = 20 − {fm(R['a']+5*R['b'],2)} = {fm(20-(R['a']+5*R['b']),2)} → {'model underestimated' if 20 > R['a']+5*R['b'] else 'model overestimated'}"], "", ""),
 ("d", 2, "Find R² and interpret. Would you use the line for a 20-year-old printer?", f"R² = {fm(R['r']**2)}; no", [f"R² = {fm(R['r']**2)}: {fm(100*R['r']**2,1)}% of the variation in speed is explained by age", "20 years is outside 1–9: extrapolation (it would predict a negative speed)."], "", ""),
])
PTS = {"1": [2, 1, 2], "3": [3, 3, 3], "4": [2, 2, 2, 2, 2], "5": [3, 2, 2, 2], "6": [2, 2, 2, 2, 2], "7": [3, 2, 3], "8": [5, 4], "10": [3, 3, 2, 2]}
for q in e.qs:
    q["parts"] = [(p[0], v, *p[2:]) for p, v in zip(q["parts"], PTS[q["ch"]])]; q["pts"] = sum(PTS[q["ch"]])
assert 2 * len(e.mcq) + sum(q["pts"] for q in e.qs) == 100, 2 * len(e.mcq) + sum(q["pts"] for q in e.qs)
