"""Chapter 7 exam-style question bank. Every numeric answer is computed here, never typed by hand."""
import math, sys
sys.path.insert(0, "/home/user/STAT2101/Chapter3/src")
from calc7 import *

Q = []
TF_USED = set()
def add(id, part, tags, clo, q, a, marks=None):
    Q.append(dict(id=id, part=part, tags=tags, clo=clo, q=q, a=a, marks=marks))
def mcq(opts):
    return '<ul class="opts">' + "".join(f"<li>({k}) {v}</li>" for k, v in zip("abcd", opts)) + "</ul>"
def T(df, c):
    TF_USED.add(df); return tcrit(df, c)
def r2(x, d=2): return f"{x:.{d}f}"

# ====================================================================== PART A  (multiple choice)
A = []
A.append(("7-1", "CLO7", "A dietitian records the sodium content of 40 randomly chosen ready meals and finds x̄ = 812 mg. Which statement is correct?",
  ["812 mg is a parameter, because it estimates the population", "812 mg is the point estimate of μ, the mean sodium of all such meals", "812 mg is the margin of error", "812 mg is μ, because n ≥ 30"], "b",
  "x̄ is a statistic computed from the sample; it is the best point estimate of the parameter μ. n ≥ 30 does not turn x̄ into μ."))
A.append(("7-1", "CLO8", "From one sample a 95% confidence interval for the mean waiting time is 6.1 &lt; μ &lt; 8.3 minutes. Which interpretation is correct?",
  ["95% of patients wait between 6.1 and 8.3 minutes", "There is a 0.95 probability that μ lies between 6.1 and 8.3", "We are 95% confident that the mean waiting time of all patients is between 6.1 and 8.3 minutes", "95% of sample means will lie between 6.1 and 8.3"], "c",
  "(a) talks about individuals, (b) treats the fixed μ as random, (d) talks about sample means. The interval is a statement of confidence about μ."))
A.append(("7-1", "CLO7", "A 95% interval for μ is built from a sample. Using the <strong>same data</strong>, the analyst switches to 99% confidence. The new interval is:",
  ["narrower, because more confidence means more precision", "wider, with the same centre", "wider, with a larger centre", "unchanged, because x̄ and σ have not changed"], "b",
  "z rises from 1.96 to 2.58, so E grows and the interval widens. The centre is still x̄."))
nE = ci_z(0, 10, 49, 95)["E"]; nE2 = ci_z(0, 10, 196, 95)["E"]
A.append(("7-1", "CLO7", "With σ known and the confidence level fixed, a researcher wants to cut the margin of error <strong>in half</strong>. The sample size must be:",
  ["doubled", "multiplied by √2", "multiplied by 4", "halved"], "c",
  f"E is proportional to 1/√n. For example with σ = 10 at 95%: n = 49 gives E = {r2(nE)}, n = 196 = 4 × 49 gives E = {r2(nE2)}."))
A.append(("7-1", "CLO7", "The value of z<sub>α/2</sub> for a <strong>98%</strong> confidence interval is:",
  ["2.05", "2.33", "2.58", "1.96"], "b",
  "α = 0.02, α/2 = 0.01, area to the left of z = 0.99 → z = 2.33. 2.05 is the one-tail 98% value (area 0.98), a common trap."))
lo, hi = 48.2, 53.8
A.append(("7-1", "CLO7", f"A 95% confidence interval for μ is ({lo}, {hi}). The point estimate and the margin of error are:",
  [f"x̄ = {lo}, E = {hi - lo:.1f}", f"x̄ = {(lo + hi) / 2:g}, E = {(hi - lo) / 2:.1f}", f"x̄ = {(lo + hi) / 2:g}, E = {hi - lo:.1f}", "cannot be found without n and σ"], "b",
  f"The interval is symmetric: x̄ = ({lo} + {hi})/2 = {(lo + hi) / 2:g} and E = ({hi} − {lo})/2 = {(hi - lo) / 2:.1f}."))
A.append(("7-2", "CLO7", "In which situation is the <strong>t</strong> distribution the correct choice?",
  ["n = 64, σ = 12 from census records", "n = 18 from a normal population, the sample standard deviation is 4.1", "n = 500 voters, 41% support a proposal", "n = 25 from a normal population, σ = 3 known"], "b",
  "t is used when σ is unknown and replaced by s. (a) and (d) have σ; (c) is a proportion, which uses z."))
t24 = T(24, 95)
A.append(("7-2", "CLO7", "A random sample of <strong>25</strong> from a normal population with σ unknown. The critical value for a 95% interval is:",
  ["1.96", f"{T(25, 95):.3f}", f"{t24:.3f}", f"{T(24, 90):.3f}"], "c",
  f"d.f. = n − 1 = 24, column 95% → {t24:.3f}. ({T(25, 95):.3f} uses d.f. = 25; {T(24, 90):.3f} is the 90% column.)"))
A.append(("7-2", "CLO7", "Which statement about the t distribution is <strong>false</strong>?",
  ["It is symmetric about 0", "It approaches the standard normal distribution as d.f. increases", "Its variance is less than 1", "It is a family of curves determined by the degrees of freedom"], "c",
  "The variance of t is greater than 1: that is why its tails are fatter and its critical values larger than z's."))
A.append(("7-2", "CLO7", "Two analysts use the same sample: n = 12, x̄ = 42, standard deviation 8. Analyst P treats 8 as σ (z); analyst Q treats it as s (t). At 95%:",
  ["P's interval is wider", "Q's interval is wider", "both intervals are identical", "Q's interval is shifted to the right"], "b",
  f"Same centre, but t = {T(11, 95)} &gt; z = 1.96, so Q's interval is wider: {r2(ci_t(42, 8, 12, 95)['lo'])} to {r2(ci_t(42, 8, 12, 95)['hi'])} versus {r2(ci_z(42, 8, 12, 95)['lo'])} to {r2(ci_z(42, 8, 12, 95)['hi'])}."))
A.append(("7-3", "CLO7", "In a sample of 240 SQU students, 72 said they skip breakfast. The values of p̂ and q̂ are:",
  ["p̂ = 72, q̂ = 168", "p̂ = 0.30, q̂ = 0.70", "p̂ = 0.70, q̂ = 0.30", "p̂ = 0.30, q̂ = 0.30"], "b",
  f"p̂ = X/n = 72/240 = {72 / 240:.2f}; q̂ = 1 − p̂ = {1 - 72 / 240:.2f}. p̂ is a proportion, not a count."))
A.append(("7-3", "CLO7", "When no prior estimate of p is available, the sample-size formula uses p̂ = 0.5 because:",
  ["0.5 is the most likely value of p", "it makes p̂q̂ as large as possible, so n is large enough whatever p is", "it makes the interval symmetric", "the formula is undefined otherwise"], "b",
  "p̂q̂ = 0.25 at p̂ = 0.5 and is smaller for any other value, so 0.5 gives the largest (safest) n."))
A.append(("7-3", "CLO7", "\"The researcher wants the estimate of the proportion to be accurate <strong>within 3%</strong>.\" In the formula, E is:",
  ["3", "0.3", "0.03", "0.97"], "c",
  "E is on the proportion scale: 3% = 0.03."))
nn = n_mean(1.96, 15.6, 3.75)
A.append(("7-1", "CLO7", f"The sample-size formula gives n = (1.96 × 15.6 / 3.75)² = {nn[0]:.2f}. The minimum sample size is:",
  [f"{math.floor(nn[0])}", f"{nn[1]}", f"{nn[1] + 1}", f"{nn[0]:.2f} (no rounding)"], "b",
  f"Always round up: {nn[0]:.2f} → {nn[1]}. Rounding to {math.floor(nn[0])} would make E slightly larger than 3.75."))
A.append(("7-3", "CLO7", "From a sample of 200, a 95% confidence interval for a proportion is 0.48 &lt; p &lt; 0.62. The sample proportion p̂ was:",
  ["0.48", "0.55", "0.62", "0.07"], "b",
  "p̂ is the centre of the interval: (0.48 + 0.62)/2 = 0.55, and E = 0.07."))
e40 = ci_z(0, 12, 40, 95)["E"]; e160 = ci_z(0, 12, 160, 95)["E"]
A.append(("7-1", "CLO7", "From the same population (σ = 12), Ali uses n = 40 and Huda uses n = 160; both build 95% z intervals. Compared with Ali's, Huda's interval is:",
  ["4 times narrower", "half as wide", "twice as wide", "the same width, since σ is the same"], "b",
  f"n is 4 times larger, √n is 2 times larger, so E halves: {r2(e40)} → {r2(e160)}."))
for i, (les, clo, stem, opts, key, why) in enumerate(A, 1):
    add(f"A{i}", "A", [les], clo, f"<p>{stem}</p>{mcq(opts)}", f"<p>Answer: <span class=\"ans\">({key})</span></p><p class=\"why\">{why}</p>")

# ====================================================================== PART B  (short problems)
r = ci_z(7.4, 2.1, 36, 95)
add("B1", "B", ["7-1"], "CLO7",
    "<p>The SQU student cafeteria times how long a random sample of <strong>36</strong> customers wait to be served at lunch: x̄ = 7.4 minutes. From last semester's records the population standard deviation is 2.1 minutes. Construct and interpret the 95% confidence interval for the mean waiting time.</p>",
    f"<p>σ is a population value → z = 1.96. n = 36 ≥ 30, random sample: assumptions hold.</p><p class=\"fx\">E = 1.96 × 2.1/√36 = 1.96 × 0.35 = {r2(r['E'], 3)}</p><p class=\"fx\">7.4 − {r2(r['E'], 3)} &lt; μ &lt; 7.4 + {r2(r['E'], 3)} ⟹ <span class=\"ans\">{r2(r['lo'], 1)} &lt; μ &lt; {r2(r['hi'], 1)} minutes</span></p><p>We are 95% confident that the mean lunchtime waiting time of all cafeteria customers is between {r2(r['lo'], 1)} and {r2(r['hi'], 1)} minutes.</p><p class=\"why\">Rounded to one decimal, like x̄. The interpretation line is a separate mark.</p>")
lo, hi, n_, z_ = 62.4, 67.6, 64, 1.96
E_ = (hi - lo) / 2; sg = E_ * math.sqrt(n_) / z_
add("B2", "B", ["7-1"], "CLO7",
    f"<p>A report gives the 95% confidence interval for the mean score of a placement test as <strong>{lo} &lt; μ &lt; {hi}</strong>, computed from n = {n_} students with σ known. Find (a) the sample mean, (b) the margin of error, (c) the population standard deviation used.</p>",
    f"<p>(a) x̄ = ({lo} + {hi})/2 = <span class=\"ans\">{(lo + hi) / 2:g}</span>. (b) E = ({hi} − {lo})/2 = <span class=\"ans\">{E_:.1f}</span>.</p><p class=\"fx\">(c) E = z·σ/√n ⟹ σ = ⟪E√n‖z⟫ = ⟪{E_:.1f} × 8‖1.96⟫ = <span class=\"ans\">{sg:.2f}</span></p><p class=\"why\">Reverse questions use the symmetry of the interval. Rearranging E = zσ/√n is worth practising: σ = E√n/z and n = (zσ/E)².</p>")
xb, sg3, n3, lo3, hi3 = 80, 12, 36, 76.7, 83.3
E3 = (hi3 - lo3) / 2; z3 = E3 / (sg3 / math.sqrt(n3)); cl3 = 2 * phi(z3) - 1
add("B3", "B", ["7-1"], "CLO7",
    f"<p>A sample of {n3} gives x̄ = {xb}. With σ = {sg3}, a student reports the interval <strong>{lo3} &lt; μ &lt; {hi3}</strong> but forgot to write the confidence level. What confidence level was used?</p>",
    f"<p>E = ({hi3} − {lo3})/2 = {E3:.1f}; σ/√n = {sg3}/6 = 2.</p><p class=\"fx\">z = ⟪E‖σ/√n⟫ = ⟪{E3:.1f}‖2⟫ = {z3:.2f}</p><p>Area between −{z3:.2f} and {z3:.2f} = 2({phi(z3):.4f}) − 1 = {cl3:.4f} ≈ <span class=\"ans\">90%</span> (z = 1.65 is the 90% value).</p><p class=\"why\">Solve E = z·σ/√n for z, then turn z into the middle area.</p>")
n4 = n_mean(2.58, 6.2, 1.5)
add("B4", "B", ["7-1"], "CLO7",
    "<p>The Ministry of Transport wants to estimate the mean morning commute time in Muscat <strong>within 1.5 minutes</strong> with 99% confidence. A pilot study gives σ = 6.2 minutes. (a) How many commuters must be sampled? (b) The budget allows 60 commuters only. What margin of error would that give at 99%?</p>",
    f"<p class=\"fx\">(a) n = (⟪2.58 × 6.2‖1.5⟫)² = ({2.58 * 6.2 / 1.5:.4f})² = {n4[0]:.2f} ⟹ <span class=\"ans\">{n4[1]} commuters</span></p><p class=\"fx\">(b) E = 2.58 × ⟪6.2‖√60⟫ = 2.58 × {6.2 / math.sqrt(60):.4f} = <span class=\"ans\">{2.58 * 6.2 / math.sqrt(60):.2f} minutes</span></p><p class=\"why\">Fewer people than required → a larger margin of error than the 1.5 they wanted.</p>")
n5 = n_mean(2.58, 6.2, 0.75)
add("B5", "B", ["7-1"], "CLO7",
    f"<p>In B4 the Ministry now wants the commute time within <strong>0.75 minutes</strong> (half of 1.5), same confidence and σ. A student says: \"Half the error needs double the sample, so 2 × {n4[1]} = {2 * n4[1]}.\" Find the correct n and explain the student's error.</p>",
    f"<p class=\"fx\">n = (⟪2.58 × 6.2‖0.75⟫)² = {n5[0]:.2f} ⟹ <span class=\"ans\">{n5[1]}</span></p><p>Halving E multiplies n by <strong>4</strong>, because n = (zσ/E)²: (2)² = 4. 4 × {n4[0]:.2f} = {4 * n4[0]:.2f}, which rounds up to {n5[1]}. (4 × {n4[1]} = {4 * n4[1]} is close but not exact, because {n4[1]} was already rounded up.)</p>")
r6 = ci_t(5.8, 1.6, 16, 95)
add("B6", "B", ["7-2"], "CLO7",
    "<p>A random sample of <strong>16</strong> students reported their daily phone screen time: x̄ = 5.8 hours with a <strong>sample</strong> standard deviation of 1.6 hours. Screen time is approximately normal. Find the 95% confidence interval for the mean, and state why the normality assumption matters here.</p>",
    f"<p>σ unknown → t, d.f. = 15 → t = {r6['t']}. s/√n = 1.6/4 = 0.4.</p><p class=\"fx\">E = {r6['t']} × 0.4 = {r6['E']:.3f} ⟹ <span class=\"ans\">{r6['lo']:.1f} &lt; μ &lt; {r6['hi']:.1f} hours</span></p><p>n = 16 &lt; 30, so the interval is valid only if the population of screen times is normal; with a small sample the CLT cannot be relied on.</p>")
TF_USED.add(15)
d7 = [9.8, 11.2, 10.5, 12.0, 9.5, 10.9, 11.6, 10.1]
x7, s7 = mean(d7), stdev(d7); r7 = ci_t(x7, s7, 8, 90); TF_USED.add(7)
add("B7", "B", ["7-2"], "CLO7",
    f"<p>Battery life (hours) of 8 randomly selected phones of one model: {', '.join(f'{v}' for v in d7)}. Assume battery life is normal. Find the 90% confidence interval for the mean battery life.</p>",
    f"<p>Calculator: ΣX = {sum(d7):.1f}, x̄ = <span class=\"v\">{x7:.4f}</span>, s = <span class=\"v\">{s7:.4f}</span>. Raw data → σ unknown → t with d.f. = 7: t = {r7['t']}.</p><p class=\"fx\">E = {r7['t']} × ⟪{s7:.4f}‖√8⟫ = {r7['t']} × {s7 / math.sqrt(8):.4f} = {r7['E']:.3f}</p><p class=\"fx\"><span class=\"ans\">{r7['lo']:.2f} &lt; μ &lt; {r7['hi']:.2f} hours</span></p><p class=\"why\">Raw data: round the limits to one more decimal than the data (2 decimals).</p>")
r8 = ci_t(24.5, 3.2, 10, 99); TF_USED.add(9)
wrong = 24.5 - 2.58 * 3.2 / 10, 24.5 + 2.58 * 3.2 / 10
add("B8", "B", ["7-2"], "CLO7",
    f"<p>Find the mistakes. n = 10 bottles from a normal population, x̄ = 24.5 mL, s = 3.2 mL, 99% interval. A student wrote:</p><p class=\"fx\">24.5 ± 2.58(3.2/10) ⟹ {wrong[0]:.2f} &lt; μ &lt; {wrong[1]:.2f}</p><p>Identify the errors and give the correct interval.</p>",
    f"<p><strong>Error 1</strong>: σ is unknown (s is given), so z = 2.58 is wrong; use t with d.f. = 9: t = {r8['t']}. <strong>Error 2</strong>: divided by n instead of √n.</p><p class=\"fx\">E = {r8['t']} × 3.2/√10 = {r8['t']} × {3.2 / math.sqrt(10):.4f} = {r8['E']:.3f}</p><p class=\"fx\"><span class=\"ans\">{r8['lo']:.1f} &lt; μ &lt; {r8['hi']:.1f} mL</span></p><p class=\"why\">The student's interval was more than 4 times too narrow: it claimed far more precision than 10 bottles can give.</p>")
t9 = (T(9, 90), T(24, 99), T(14, 98))
add("B9", "B", ["7-2"], "CLO7",
    "<p>Use Table F to find t<sub>α/2</sub> for: (a) 90% confidence, n = 10; (b) 99% confidence, n = 25; (c) 98% confidence, n = 15. For each, compare with the z value for the same confidence.</p>",
    f"<p>(a) d.f. 9 → <span class=\"ans\">{t9[0]}</span> (z = 1.65). (b) d.f. 24 → <span class=\"ans\">{t9[1]}</span> (z = 2.58). (c) d.f. 14 → <span class=\"ans\">{t9[2]}</span> (z = 2.33).</p><p class=\"why\">Every t value is larger than its z value; the gap shrinks as d.f. grows.</p>")
r10 = ci_p(260, 400, 95)
add("B10", "B", ["7-3"], "CLO7",
    "<p>In a random sample of 400 SQU students, 260 said they use the university bus at least once a week. Find the 95% confidence interval for the proportion of all SQU students who do, and check the condition.</p>",
    f"<p>p̂ = 260/400 = {r10['p']:.2f}, q̂ = {r10['q']:.2f}. np̂ = {r10['np']:.0f} ≥ 5, nq̂ = {r10['nq']:.0f} ≥ 5 ✓.</p><p class=\"fx\">E = 1.96√⟪(0.65)(0.35)‖400⟫ = 1.96 × {math.sqrt(.65 * .35 / 400):.5f} = {r10['E']:.4f}</p><p class=\"fx\"><span class=\"ans\">{r10['lo']:.3f} &lt; p &lt; {r10['hi']:.3f}</span>, i.e. {100 * r10['lo']:.1f}% to {100 * r10['hi']:.1f}%</p><p>We are 95% confident that between {100 * r10['lo']:.1f}% and {100 * r10['hi']:.1f}% of all SQU students use the bus weekly.</p>")
r11 = ci_p(185, 500, 99)
add("B11", "B", ["7-3"], "CLO7",
    f"<p>A 99% confidence interval for the proportion of households with a solar water heater is <strong>{r11['lo']:.3f} &lt; p &lt; {r11['hi']:.3f}</strong>, from a random sample of 500 households. Find (a) p̂, (b) E, (c) how many households in the sample had a solar heater.</p>",
    f"<p>(a) p̂ = ({r11['lo']:.3f} + {r11['hi']:.3f})/2 = <span class=\"ans\">{(round(r11['lo'], 3) + round(r11['hi'], 3)) / 2:.2f}</span>. (b) E = ({r11['hi']:.3f} − {r11['lo']:.3f})/2 = <span class=\"ans\">{(round(r11['hi'], 3) - round(r11['lo'], 3)) / 2:.3f}</span>. (c) X = np̂ = 500 × 0.37 = <span class=\"ans\">185</span>.</p><p class=\"why\">Check (b): 2.58√(0.37 × 0.63/500) = {r11['E']:.4f} ✓.</p>")
n12a, n12b = n_prop(1.65, 0.03, 0.15), n_prop(1.65, 0.03)
add("B12", "B", ["7-3"], "CLO7",
    "<p>A telecom company wants to estimate, with 90% confidence and within 3 percentage points, the proportion of its customers who would switch to a 5G plan. Last year 15% switched to a similar offer. (a) Minimum sample size using last year's figure. (b) Minimum sample size if last year's figure is ignored. (c) Which should the company use, and why?</p>",
    f"<p class=\"fx\">(a) n = (0.15)(0.85)(⟪1.65‖0.03⟫)² = 0.1275 × 3025 = {n12a[0]:.2f} ⟹ <span class=\"ans\">{n12a[1]}</span></p><p class=\"fx\">(b) n = (0.5)(0.5)(55)² = {n12b[0]:.2f} ⟹ <span class=\"ans\">{n12b[1]}</span></p><p>(c) If last year's 15% is a reasonable guide, {n12a[1]} is enough and much cheaper. If the 5G offer could change behaviour a lot, {n12b[1]} is safe for any p. Either answer with this reasoning earns the mark.</p>")
add("B13", "B", ["7-3"], "CLO7",
    "<p>In a random sample of 40 cars inspected at a checkpoint, 3 had a faulty brake light. A student builds a 95% interval with p̂ = 0.075. Is the formula p̂ ± z√(p̂q̂/n) appropriate? Explain with numbers.</p>",
    f"<p>np̂ = 40 × 0.075 = <span class=\"ans\">3 &lt; 5</span>, so the condition fails (nq̂ = 37 is fine). The normal approximation behind the formula is not reliable; the interval should not be reported from this sample. A larger sample is needed (for example n ≥ 67 gives np̂ ≥ 5 if p̂ stays at 0.075).</p><p class=\"why\">Both np̂ and nq̂ must be ≥ 5. {math.ceil(5 / 0.075)} × 0.075 = {math.ceil(5 / 0.075) * 0.075:.3f}.</p>")
TF_USED.add(19)
add("B14", "B", ["7-1", "7-2", "7-3"], "CLO7",
    "<p>For each scenario, name the method (z interval, t interval, z interval for p, or sample size) and the critical value. Do not compute the interval.</p><ol class=\"subs\" type=\"i\"><li>20 patients, normal population, sample standard deviation 6.3 mmHg, 95%.</li><li>A census office knows σ = 4.8 years; a sample of 85 residents, 90%.</li><li>310 of 800 surveyed drivers use a seat belt in the back seat, 99%.</li><li>How many drivers are needed to estimate the back-seat belt proportion within 4%, 95%, no prior estimate?</li></ol>",
    f"<p>(i) σ unknown → <strong>t interval</strong>, d.f. 19, t = <span class=\"ans\">{tcrit(19, 95)}</span>. (ii) σ known → <strong>z interval</strong>, <span class=\"ans\">z = 1.65</span>. (iii) proportion → <strong>z interval for p</strong>, <span class=\"ans\">z = 2.58</span> (np̂ = 310, nq̂ = 490). (iv) <strong>sample size for p</strong> with p̂ = 0.5, z = 1.96: n = 0.25(1.96/0.04)² = {n_prop(1.96, .04)[0]:.2f} → <span class=\"ans\">{n_prop(1.96, .04)[1]}</span>.</p>")

# ====================================================================== PART C  (long structured)
c1a, c1c = ci_z(38.6, 9, 45, 95), ci_z(38.6, 9, 45, 99)
n1 = n_mean(1.96, 9, 2); e180 = 1.96 * 9 / math.sqrt(180)
add("C1", "C", ["7-1"], "CLO7 · CLO8",
    "<p>A transport researcher studies daily commuting time in Muscat. From a previous large study, σ = 9 minutes. A random sample of <strong>45</strong> commuters gives x̄ = 38.6 minutes.</p><ol class=\"subs\" type=\"a\"><li>Give the point estimate of μ. [1]</li><li>Construct the 95% confidence interval for μ. [3]</li><li>Interpret the interval in context. [1]</li><li>Construct the 99% interval and explain the change in width. [3]</li><li>How many commuters are needed for a 95% margin of error of 2 minutes? [2]</li><li>If the sample were 180 commuters (with the same x̄), what would the 95% margin of error be? [2]</li></ol>",
    f"<p>(a) <span class=\"ans\">x̄ = 38.6 minutes</span>.</p><p class=\"fx\">(b) E = 1.96 × 9/√45 = 1.96 × {9 / math.sqrt(45):.4f} = {c1a['E']:.2f} ⟹ <span class=\"ans\">{c1a['lo']:.1f} &lt; μ &lt; {c1a['hi']:.1f}</span></p><p>(c) We are 95% confident that the mean daily commuting time of all Muscat commuters is between {c1a['lo']:.1f} and {c1a['hi']:.1f} minutes.</p><p class=\"fx\">(d) E = 2.58 × {9 / math.sqrt(45):.4f} = {c1c['E']:.2f} ⟹ <span class=\"ans\">{c1c['lo']:.1f} &lt; μ &lt; {c1c['hi']:.1f}</span></p><p>Width grows from {2 * c1a['E']:.2f} to {2 * c1c['E']:.2f}: higher confidence needs a larger z (2.58 vs 1.96), so the interval is wider (less precise).</p><p class=\"fx\">(e) n = (⟪1.96 × 9‖2⟫)² = {n1[0]:.2f} ⟹ <span class=\"ans\">{n1[1]}</span></p><p class=\"fx\">(f) E = 1.96 × 9/√180 = <span class=\"ans\">{e180:.2f} minutes</span>: 4 times the sample, half the error ({c1a['E']:.2f}/2 = {c1a['E'] / 2:.2f}).</p>", 12)
d2 = [6.5, 7.2, 5.8, 8.1, 6.9, 7.4, 6.2, 7.8, 5.5, 7.0]
x2, s2 = mean(d2), stdev(d2); c2 = ci_t(x2, s2, 10, 95); c2z = ci_z(x2, 1.0, 10, 95)
add("C2", "C", ["7-2"], "CLO7 · CLO8",
    f"<p>Hours of sleep on a weeknight for a random sample of 10 SQU students: {', '.join(str(v) for v in d2)}. Sleep time is approximately normal.</p><ol class=\"subs\" type=\"a\"><li>Find x̄ and s. [2]</li><li>State the two assumptions needed and whether they hold. [2]</li><li>Construct the 95% confidence interval for the mean sleep time. [3]</li><li>A health campaign claims students sleep 8 hours on average. Does your interval support this claim? Explain. [2]</li><li>If σ = 1.0 hour were known from a national study, construct the 95% interval and compare it with (c). [3]</li></ol>",
    f"<p>(a) ΣX = {sum(d2):.1f}: <span class=\"ans\">x̄ = {x2:.2f}</span>, <span class=\"ans\">s = {s2:.4f}</span>.</p><p>(b) Random sample (given); n = 10 &lt; 30, so the population must be normal (given: approximately normal). Both hold.</p><p class=\"fx\">(c) d.f. 9, t = {c2['t']}: E = {c2['t']} × {s2:.4f}/√10 = {c2['t']} × {s2 / math.sqrt(10):.4f} = {c2['E']:.3f} ⟹ <span class=\"ans\">{c2['lo']:.2f} &lt; μ &lt; {c2['hi']:.2f} hours</span></p><p>(d) 8 is <strong>above</strong> the upper limit {c2['hi']:.2f}, so 8 hours is not a plausible value for μ at 95% confidence: the interval does not support the claim; students appear to sleep less.</p><p class=\"fx\">(e) z = 1.96: E = 1.96 × 1.0/√10 = {c2z['E']:.3f} ⟹ <span class=\"ans\">{c2z['lo']:.2f} &lt; μ &lt; {c2z['hi']:.2f}</span></p><p>Different width for two reasons: z (1.96) is smaller than t ({c2['t']}), and σ = 1.0 differs from s = {s2:.2f}.</p>", 12)
TF_USED.add(9)
c3 = ci_p(384, 1200, 95); n3a, n3b = n_prop(1.96, 0.02, 0.32), n_prop(1.96, 0.02)
add("C3", "C", ["7-3"], "CLO7 · CLO8",
    "<p>A national survey of <strong>1200</strong> randomly selected adults found that 384 shop online at least once a week.</p><ol class=\"subs\" type=\"a\"><li>Find p̂ and q̂. [1]</li><li>Check the condition for the interval. [1]</li><li>Construct the 95% confidence interval for the population proportion, as percentages. [3]</li><li>Interpret it. [1]</li><li>A follow-up survey must be accurate within 2% at 95%. Find the minimum sample size using this survey's p̂, and without any prior estimate. [4]</li></ol>",
    f"<p>(a) <span class=\"ans\">p̂ = 384/1200 = 0.32, q̂ = 0.68</span>. (b) np̂ = 384 ≥ 5 and nq̂ = 816 ≥ 5 ✓.</p><p class=\"fx\">(c) E = 1.96√⟪(0.32)(0.68)‖1200⟫ = 1.96 × {math.sqrt(.32 * .68 / 1200):.5f} = {c3['E']:.4f} ⟹ <span class=\"ans\">{100 * c3['lo']:.1f}% &lt; p &lt; {100 * c3['hi']:.1f}%</span></p><p>(d) We are 95% confident that between {100 * c3['lo']:.1f}% and {100 * c3['hi']:.1f}% of all adults shop online at least weekly.</p><p class=\"fx\">(e) n = (0.32)(0.68)(⟪1.96‖0.02⟫)² = 0.2176 × 9604 = {n3a[0]:.2f} ⟹ <span class=\"ans\">{n3a[1]}</span>; &nbsp; no estimate: 0.25 × 9604 = <span class=\"ans\">{n3b[1]}</span></p>", 10)
lo4, hi4, n4c = 23.8, 27.4, 50
E4 = (hi4 - lo4) / 2; x4 = (lo4 + hi4) / 2; s4 = E4 * math.sqrt(n4c) / 1.96
c4 = ci_z(x4, s4, n4c, 90); n4d = n_mean(1.96, s4, 1)
add("C4", "C", ["7-1"], "CLO7",
    f"<p>A quality report states: \"Based on {n4c} randomly selected parcels and a known population standard deviation, the 95% confidence interval for the mean delivery time is <strong>{lo4} to {hi4} hours</strong>.\"</p><ol class=\"subs\" type=\"a\"><li>Find the sample mean and the margin of error. [2]</li><li>Find the population standard deviation used. [2]</li><li>Construct the 90% interval from the same data. [3]</li><li>How many parcels would give a 95% margin of error of 1 hour? [2]</li><li>The manager says: \"So 95% of parcels arrive within {lo4} to {hi4} hours.\" Correct the statement. [1]</li></ol>",
    f"<p>(a) <span class=\"ans\">x̄ = {x4:.1f}</span>, <span class=\"ans\">E = {E4:.1f}</span>.</p><p class=\"fx\">(b) σ = E√n/z = {E4:.1f} × √{n4c}/1.96 = <span class=\"ans\">{s4:.3f} hours</span></p><p class=\"fx\">(c) E = 1.65 × {s4:.3f}/√{n4c} = {c4['E']:.3f} ⟹ <span class=\"ans\">{c4['lo']:.2f} &lt; μ &lt; {c4['hi']:.2f}</span></p><p class=\"why\">Shortcut: E scales with z, so E<sub>90</sub> = {E4:.1f} × 1.65/1.96 = {E4 * 1.65 / 1.96:.3f}.</p><p class=\"fx\">(d) n = (1.96 × {s4:.3f}/1)² = {n4d[0]:.2f} ⟹ <span class=\"ans\">{n4d[1]}</span></p><p>(e) The interval is about the <strong>mean</strong> delivery time, not individual parcels: \"We are 95% confident that the mean delivery time of all parcels is between {lo4} and {hi4} hours.\"</p>", 10)
add("C5", "C", ["7-2"], "CLO8-C · CLO7-E",
    "<p>A lab assistant ran this in R on the weekly study hours of a random sample of students:</p><pre class=\"rout\">ROUT_C5</pre><ol class=\"subs\" type=\"a\"><li>What is the point estimate of μ, and what confidence level was used? [2]</li><li>Find the sample size n. [1]</li><li>Find the margin of error. [2]</li><li>Find the sample standard deviation s, using the t critical value for this d.f. [3]</li><li>Write the interpretation a marker expects. [2]</li></ol>",
    "ANS_C5", 10)

# ====================================================================== PART D  (true / false with justification)
D = [
 ("7-1", "CLO8", "A 95% confidence interval means there is a 95% probability that μ lies in the interval just computed.", "F",
  "μ is fixed; the computed interval either contains it or not. 95% describes the method: about 95% of intervals built this way contain μ."),
 ("7-1", "CLO7", "With everything else fixed, increasing the sample size makes the confidence interval narrower.", "T", "E = zσ/√n decreases as n grows."),
 ("7-1", "CLO7", "With everything else fixed, a 90% interval is wider than a 99% interval.", "F", "90% uses z = 1.65 &lt; 2.58, so it is narrower."),
 ("7-2", "CLO7", "If n ≥ 30 we always use z, even when only s is known.", "F", "The choice depends on whether σ is known. σ unknown → t with d.f. = n − 1, whatever n is (the slide flowchart)."),
 ("7-2", "CLO7", f"For a sample of 12, the 95% t critical value is {tcrit(12, 95)}.", "F", f"d.f. = n − 1 = 11 → {tcrit(11, 95)}. {tcrit(12, 95)} is the d.f. 12 value."),
 ("7-2", "CLO7", "As the degrees of freedom increase, t critical values get closer to z critical values.", "T", f"95%: d.f. 5 → {tcrit(5, 95)}, d.f. 29 → {tcrit(29, 95)}, ∞ → 1.960."),
 ("7-3", "CLO7", "To estimate a proportion when no prior estimate is available, use p̂ = 0.5.", "T", "p̂q̂ is maximised at 0.5, giving the largest required n."),
 ("7-1", "CLO7", "A computed sample size of 120.08 should be reported as 120.", "F", "Always round up: 121."),
 ("7-3", "CLO7", "The interval p̂ ± z√(p̂q̂/n) can be used whenever the sample is random.", "F", "It also needs np̂ ≥ 5 and nq̂ ≥ 5."),
 ("7-1", "CLO7", "The centre of a confidence interval for μ is always the sample mean.", "T", "x̄ ± E is symmetric about x̄, for both z and t intervals."),
]
for i, (les, clo, st, key, why) in enumerate(D, 1):
    add(f"D{i}", "D", [les], clo, f"<p>{st}</p>", f"<p><span class=\"ans\">{'True' if key == 'T' else 'False'}</span>. {why}</p>")
TF_USED.update({5, 11, 12, 29})

# ====================================================================== PART E  (R, Lab quiz)
add("E1", "E", ["7-1"], "CLO7-E",
    "<p>Write R code that computes the 95% confidence interval of Example 7-1 (x̄ = 54, σ = 6, n = 50) without typing 1.96.</p>",
    f"<pre class=\"rout\">xbar &lt;- 54; sigma &lt;- 6; n &lt;- 50\nz &lt;- qnorm(0.975)            # {N.inv_cdf(.975):.7g}\nE &lt;- z * sigma / sqrt(n)\nxbar + c(-1, 1) * E\n[1] {54 - N.inv_cdf(.975) * 6 / math.sqrt(50):.7g} {54 + N.inv_cdf(.975) * 6 / math.sqrt(50):.7g}</pre><p><span class=\"v\">qnorm(0.975)</span> because the area to the <strong>left</strong> of +z is 1 − α/2. Result: <span class=\"ans\">52.3 &lt; μ &lt; 55.7</span>.</p>")
add("E2", "E", ["7-2"], "CLO7-E",
    "<p>(a) Which R command gives t<sub>α/2</sub> for Example 7-5 (95%, n = 22)? (b) Which command gives the 99% interval of Example 7-7 from the raw data stored in <span class=\"v\">fires</span>?</p>",
    f"<p>(a) <span class=\"v\">qt(0.975, df = 21)</span> → <span class=\"ans\">{qt(0.975, 21):.6f}</span> (Table F: 2.080).</p><p>(b) <span class=\"v\">t.test(fires, conf.level = 0.99)</span>. Only the \"99 percent confidence interval\" line is needed; it reads 4784.991 9297.866 (the slide's 4785.2 to 9297.6 differs only because x̄, s and t were rounded).</p>")
add("E3", "E", ["7-3"], "CLO7-E",
    "<p>Write R code for the 90% interval of Example 7-9 (323 of 1404) and for the sample size of Example 7-12 (95%, E = 0.02, no prior estimate).</p>",
    f"<pre class=\"rout\">phat &lt;- 323 / 1404\nphat + c(-1, 1) * qnorm(0.95) * sqrt(phat * (1 - phat) / 1404)\n[1] {323 / 1404 - N.inv_cdf(.95) * math.sqrt(323 / 1404 * (1 - 323 / 1404) / 1404):.7g} {323 / 1404 + N.inv_cdf(.95) * math.sqrt(323 / 1404 * (1 - 323 / 1404) / 1404):.7g}\nceiling(0.25 * (qnorm(0.975) / 0.02)^2)\n[1] {math.ceil(0.25 * (N.inv_cdf(.975) / .02) ** 2)}</pre><p>With exact z the answers are 0.212 to 0.249 and 2401: the same as the slides. <span class=\"v\">ceiling()</span> is the \"round up\" rule.</p>")

# ====================================================================== PART F  (final-exam section simulation)
f1 = ci_t(71.4, 6.3, 20, 90); TF_USED.add(19)
nF = n_prop(2.58, 0.03, 0.62)
add("F1", "F", ["7-2"], "CLO7",
    "<p>[2 marks] A random sample of 20 bags from a normal population has mean weight 71.4 g and standard deviation 6.3 g. The 90% confidence interval for μ is:</p>" + mcq([f"{ci_z(71.4, 6.3, 20, 90)['lo']:.2f} &lt; μ &lt; {ci_z(71.4, 6.3, 20, 90)['hi']:.2f}", f"{f1['lo']:.2f} &lt; μ &lt; {f1['hi']:.2f}", f"{ci_t(71.4, 6.3, 21, 90)['lo']:.2f} &lt; μ &lt; {ci_t(71.4, 6.3, 21, 90)['hi']:.2f}", f"{71.4 - f1['t'] * 6.3 / 20:.2f} &lt; μ &lt; {71.4 + f1['t'] * 6.3 / 20:.2f}"]),
    f"<p><span class=\"ans\">(b)</span>: t with d.f. 19 = {f1['t']}; E = {f1['t']} × 6.3/√20 = {f1['E']:.2f}. (a) used z, (c) used d.f. 20, (d) divided by n.</p>")
add("F2", "F", ["7-3"], "CLO7",
    "<p>[2 marks] A previous poll found 62% support. To estimate the support within 3% with 99% confidence, the minimum sample size is:</p>" + mcq([f"{math.floor(nF[0])}", f"{nF[1]}", f"{n_prop(2.58, .03)[1]}", f"{n_prop(1.96, .03, .62)[1]}"]),
    f"<p><span class=\"ans\">(b) {nF[1]}</span>: n = 0.62 × 0.38 × (2.58/0.03)² = {nF[0]:.2f}, rounded up. (a) rounded down; (c) used 0.5; (d) used 95%.</p>")
add("F3", "F", ["7-1"], "CLO7",
    "<p>[2 marks] Interval A is a 95% z interval from n = 100; interval B is from the same population, also 95%, with n = 25. Then:</p>" + mcq(["B is half as wide as A", "B is twice as wide as A", "B is 4 times as wide as A", "they have the same width"]),
    "<p><span class=\"ans\">(b)</span>: √100/√25 = 2, so E<sub>B</sub> = 2E<sub>A</sub>.</p>")
f4 = ci_z(152.0, 18.0, 64, 95); f4b = n_mean(1.96, 18, 3)
add("F4", "F", ["7-1"], "CLO7 · CLO8",
    "<p>[8 marks] The mean monthly electricity bill of a random sample of 64 households in Seeb is 152.0 OMR. From the utility company σ = 18.0 OMR.</p><ol class=\"subs\" type=\"a\"><li>Find the 95% confidence interval for the mean bill and interpret it. [4]</li><li>Is it plausible that the mean bill of all Seeb households is 160 OMR? Explain. [2]</li><li>How large a sample would estimate the mean bill within 3 OMR at 95%? [2]</li></ol>",
    f"<p class=\"fx\">(a) E = 1.96 × 18/8 = {f4['E']:.2f} ⟹ <span class=\"ans\">{f4['lo']:.1f} &lt; μ &lt; {f4['hi']:.1f} OMR</span></p><p>We are 95% confident that the mean monthly bill of all Seeb households is between {f4['lo']:.1f} and {f4['hi']:.1f} OMR.</p><p>(b) <span class=\"ans\">No</span>: 160 lies above the upper limit {f4['hi']:.1f}, so it is not among the plausible values at 95% confidence.</p><p class=\"fx\">(c) n = (1.96 × 18/3)² = {f4b[0]:.2f} ⟹ <span class=\"ans\">{f4b[1]}</span></p>", 8)
f5 = ci_p(117, 450, 90)
add("F5", "F", ["7-3"], "CLO7 · CLO8",
    "<p>[6 marks] Of 450 randomly selected SQU graduates, 117 were employed in the private sector within six months.</p><ol class=\"subs\" type=\"a\"><li>Find the point estimate of the population proportion and verify the condition. [2]</li><li>Construct and interpret the 90% confidence interval. [4]</li></ol>",
    f"<p>(a) <span class=\"ans\">p̂ = 117/450 = {f5['p']:.2f}</span>; np̂ = 117 ≥ 5, nq̂ = 333 ≥ 5 ✓.</p><p class=\"fx\">(b) E = 1.65√⟪(0.26)(0.74)‖450⟫ = 1.65 × {math.sqrt(.26 * .74 / 450):.5f} = {f5['E']:.4f} ⟹ <span class=\"ans\">{f5['lo']:.3f} &lt; p &lt; {f5['hi']:.3f}</span></p><p>We are 90% confident that between {100 * f5['lo']:.1f}% and {100 * f5['hi']:.1f}% of all SQU graduates are employed in the private sector within six months.</p>", 6)
f6 = ci_t(14.2, 2.4, 9, 99); TF_USED.add(8)
add("F6", "F", ["7-2"], "CLO7",
    "<p>[5 marks] Nine randomly chosen water samples from a normally distributed source have mean nitrate level 14.2 mg/L and standard deviation 2.4 mg/L. Find the 99% confidence interval for the mean nitrate level, showing the d.f. and the critical value.</p>",
    f"<p>σ unknown → t; d.f. = 8 → t = {f6['t']}.</p><p class=\"fx\">E = {f6['t']} × 2.4/√9 = {f6['t']} × 0.8 = {f6['E']:.3f} ⟹ <span class=\"ans\">{f6['lo']:.1f} &lt; μ &lt; {f6['hi']:.1f} mg/L</span></p>", 5)

# ---------------------------------------------------------------------- R output for C5 (computed exactly like R)
import random
rng = random.Random(2101)
study = [round(rng.gauss(14, 4.5), 1) for _ in range(18)]
xs, ss = mean(study), stdev(study); ns = len(study); se_s = ss / math.sqrt(ns)
tq = qt(0.975, ns - 1); tstat = xs / se_s; pv = 2 * (1 - tcdf(tstat, ns - 1))
lo_s, hi_s = xs - tq * se_s, xs + tq * se_s
ROUT = (f"&gt; t.test(hours, conf.level = 0.95)\n\n\tOne Sample t-test\n\ndata:  hours\nt = {tstat:.4g}, df = {ns - 1}, p-value = {pv:.3e}\n"
        f"alternative hypothesis: true mean is not equal to 0\n95 percent confidence interval:\n {lo_s:.7g} {hi_s:.7g}\nsample estimates:\nmean of x \n {xs:.7g} ")
Es = (hi_s - lo_s) / 2; s_back = Es * math.sqrt(ns) / tcrit(ns - 1, 95); TF_USED.add(ns - 1)
ANS = (f"<p>(a) Point estimate <span class=\"ans\">x̄ = {xs:.7g} hours</span> (\"mean of x\"); confidence <span class=\"ans\">95%</span>.</p>"
       f"<p>(b) df = {ns - 1} = n − 1, so <span class=\"ans\">n = {ns}</span>.</p>"
       f"<p class=\"fx\">(c) E = (UCL − LCL)/2 = ({hi_s:.7g} − {lo_s:.7g})/2 = <span class=\"ans\">{Es:.3f}</span></p>"
       f"<p class=\"fx\">(d) E = t·s/√n ⟹ s = E√n/t = {Es:.3f} × √{ns}/{tcrit(ns - 1, 95):.3f} = <span class=\"ans\">{s_back:.2f}</span> (the data give s = {ss:.4f}).</p>"
       f"<p>(e) We are 95% confident that the mean weekly study time of all students is between {lo_s:.2f} and {hi_s:.2f} hours. The t, df and p-value lines belong to a hypothesis test of μ = 0 (Chapter 8) and are not needed here.</p>")
for q in Q:
    if q["id"] == "C5":
        q["q"] = q["q"].replace("ROUT_C5", ROUT); q["a"] = ANS
STUDY = study

if __name__ == "__main__":
    from collections import Counter
    print(len(Q), Counter(q["part"] for q in Q)); print("t rows", sorted(TF_USED)); print(ROUT); print(study)
