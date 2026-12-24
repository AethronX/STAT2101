"""Chapter 10 exam-style question bank (no Extra Reading)."""
import sys, math
sys.path.insert(0, "/home/user/STAT2101/common")
from chapset import mcq, tcrit
from calc10 import reg
Q = []
def add(id, part, tags, sk, q, a, marks=None): Q.append(dict(id=id, part=part, tags=tags, clo=sk, q=q, a=a, marks=marks))
A = [
 ("10-1", "Concept", "Which value of r shows the <strong>strongest</strong> linear relationship?", ["0.75", "−0.86", "0.09", "−0.40"], "b", "Strength is the distance from 0: |−0.86| is the largest. The sign only gives the direction."),
 ("10-1", "Property", "Heights are recorded in cm and weights in kg, giving r = 0.62. If heights are changed to metres, r becomes:", ["0.0062", "62", "0.62", "it cannot be known"], "c", "r is unitless; changing the scale does not change it."),
 ("10-1", "Property", "Which statement about r is <strong>false</strong>?", ["it is between −1 and 1", "interchanging x and y changes its sign", "it is sensitive to outliers", "it has no units"], "b", "Interchanging x and y does not change r at all."),
 ("10-1", "Causation", "A study finds r = 0.91 between the number of firefighters at a fire and the damage cost. The best conclusion is:", ["firefighters cause damage", "there is a strong positive linear relationship; a common cause (fire size) may drive both", "the relationship is negative", "r is too large to be correct"], "b", "Correlation does not imply causation: the size of the fire affects both."),
 ("10-1", "Variables", "In \"hours of study and exam mark\", the explanatory variable is:", ["exam mark", "hours of study", "both", "neither"], "b", "X is the one that might influence the response (exam mark)."),
 ("10-1", "Test", "To test H₀: ρ = 0 with n = 12 pairs, the degrees of freedom are:", ["12", "11", "10", "2"], "c", "d.f. = n − 2 = 10."),
 ("10-2", "Slope", "y′ = 15 + 2.4x, where x is hours of study and y is the mark. The slope means:", ["the mark is 2.4 when x = 0", "each extra hour adds 2.4 marks to the predicted mark", "the mark rises 15 per hour", "r = 2.4"], "b", "b is the change in y′ for a one-unit increase in x."),
 ("10-2", "Sign", "If r = −0.65, the slope b of the regression line is:", ["positive", "negative", "zero", "it cannot be known"], "b", "r and b have the same numerator nΣxy − ΣxΣy, so the same sign."),
 ("10-2", "Residual", "The line predicts y′ = 70 at x = 8. The observed value is 66. The residual is:", ["4", "−4", "66", "0.94"], "b", "e = actual − predicted = 66 − 70 = −4 (overestimate)."),
 ("10-3", "R²", "If r = 0.80, the percentage of the variation in y explained by x is:", ["80%", "64%", "20%", "36%"], "b", "R² = r² = 0.64 = 64%."),
 ("10-3", "R²", "R² = 0.49 and the slope is negative. Then r equals:", ["0.49", "0.70", "−0.70", "−0.49"], "c", "r = ±√0.49 = ±0.70; the sign follows the slope → −0.70."),
 ("10-2", "Extrapolation", "A line was fitted for x from 2 to 15. Predicting y at x = 40 is risky because:", ["r would change", "it is outside the data range (extrapolation)", "the slope becomes zero", "the residual is zero"], "b", "The linear pattern is only known within the observed x values."),
]
for i, (t, sk, q, o, k, why) in enumerate(A, 1):
    add(f"A{i}", "A", [t], sk, f"<p>{q}</p>" + mcq(o), f"<p>⦃({k}) {o['abcd'.index(k)]}⦄</p><p class='why'><span class='v'>why</span> {why}</p>")
def tbl(x, y, lx="x", ly="y"):
    return "<table class='mini'><tbody><tr><td>" + lx + "</td>" + "".join(f"<td>{v}</td>" for v in x) + "</tr><tr><td>" + ly + "</td>" + "".join(f"<td>{v}</td>" for v in y) + "</tr></tbody></table>"
# Part B
x = [1, 2, 3, 4, 5]; y = [3, 5, 6, 9, 12]; R = reg(x, y)
add("B1", "B", ["10-1"], "Compute r", "<p>Compute r for the data below and describe the relationship.</p>" + tbl(x, y),
    f"<p>n = 5, Σx = {R['sx']}, Σy = {R['sy']}, Σxy = {R['sxy']}, Σx² = {R['sxx']}, Σy² = {R['syy']}.</p><p>r = [5({R['sxy']}) − {R['sx']}({R['sy']})]/√{{[5({R['sxx']}) − {R['sx']}²][5({R['syy']}) − {R['sy']}²]}} = {5*R['sxy']-R['sx']*R['sy']}/√({5*R['sxx']-R['sx']**2} × {5*R['syy']-R['sy']**2}) = ⦃{R['r']:.3f}⦄: a very strong positive linear relationship.</p>")
add("B2", "B", ["10-2"], "Line", "<p>Using the data in B1, find the regression line and predict y at x = 3.5.</p>",
    f"<p>b = {5*R['sxy']-R['sx']*R['sy']}/{5*R['sxx']-R['sx']**2} = {R['b']:.3f}; a = [({R['sy']})({R['sxx']}) − ({R['sx']})({R['sxy']})]/{5*R['sxx']-R['sx']**2} = {R['a']:.3f}.</p><p>⦃y′ = {R['a']:.3f} + {R['b']:.3f}x⦄. At x = 3.5: y′ = {R['a'] + 3.5*R['b']:.2f}.</p>")
r, n = 0.58, 15; t = r * math.sqrt((n - 2) / (1 - r * r))
add("B3", "B", ["10-1"], "Test ρ", "<p>For n = 15 pairs, r = 0.58. At α = 0.05, is there a significant linear correlation?</p>",
    f"<p>H₀: ρ = 0, H₁: ρ ≠ 0. t = 0.58·√(13/(1 − 0.3364)) = ⦃{t:.3f}⦄. d.f. 13, two tails 0.05 → ±{tcrit(13, 95)}.</p><p>{t:.3f} &gt; {tcrit(13,95)} → reject H₀: the correlation is significant.</p>")
r, n = 0.45, 10; t = r * math.sqrt((n - 2) / (1 - r * r))
add("B4", "B", ["10-1"], "Test ρ", "<p>For n = 10 pairs, r = 0.45. At α = 0.05 (two-tailed) test the correlation. Explain why a moderate r is not significant here.</p>",
    f"<p>t = 0.45·√(8/(1 − 0.2025)) = ⦃{t:.3f}⦄ &lt; {tcrit(8, 95)} (d.f. 8) → do not reject H₀.</p><p>With only 10 pairs, an r of 0.45 could easily arise by chance when ρ = 0; small samples need larger |r|.</p>")
add("B5", "B", ["10-2"], "Interpret", "<p>For the absences data, y′ = 102.493 − 3.622x. (a) Predict the grade of a student with 10 absences. (b) A student with 9 absences scored 74; find the residual and say whether the model under- or overestimated.</p>",
    f"<p>(a) y′ = 102.493 − 36.22 = ⦃{102.493-36.22:.2f}⦄.</p><p>(b) y′(9) = {102.493-3.622*9:.2f}; e = 74 − {102.493-3.622*9:.2f} = ⦃{74-(102.493-3.622*9):.2f}⦄ → negative → overestimated.</p>")
add("B6", "B", ["10-1"], "Find the mistake", "<p>A student computes, for n = 6, nΣxy − ΣxΣy = 240, nΣx² − (Σx)² = 150, nΣy² − (Σy)² = 300 and reports r = 240/√(150 + 300) = 11.3. Find the error and the correct r.</p>",
    f"<p>The two brackets are <strong>multiplied</strong>, not added: r = 240/√(150 × 300) = 240/212.13 = ⦃{240/math.sqrt(45000):.3f}⦄. Any r outside [−1, 1] signals an error.</p>")
add("B7", "B", ["10-3"], "R²", "<p>Explain the difference between r = −0.944 and R² = 0.891 for the absences data, in one sentence each.</p>",
    "<p>r: there is a strong <strong>negative linear</strong> relationship between absences and grades.</p><p>R²: <strong>89.1%</strong> of the total variation in final grades is explained by the regression on absences; 10.9% is due to other factors.</p>")
add("B8", "B", ["10-1"], "Causation", "<p>Across Omani cities, the number of mosques and the number of car accidents have r = 0.88. A newspaper writes \"more mosques cause more accidents\". Criticise this.</p>",
    "<p>Correlation does not imply causation. A <strong>common cause</strong>, city population, increases both the number of mosques and the number of cars (and so accidents).</p>")
# Part C
x = [2, 4, 5, 7, 8, 10]; y = [55, 62, 64, 75, 78, 86]; R = reg(x, y); n = 6
ybar = R['sy'] / n
add("C1", "C", ["10-1", "10-2", "10-3"], "Structured", "<p>Six SQU students recorded weekly study hours (x) and their STAT 2101 quiz mark out of 100 (y):</p>" + tbl(x, y, "hours x", "mark y") + """<ol class="subs" type="a">
<li>Name the explanatory and response variables. (1)</li><li>Complete a table and find Σx, Σy, Σxy, Σx², Σy². (2)</li><li>Compute r and interpret it. (3)</li><li>Test H₀: ρ = 0 at α = 0.01. (3)</li><li>Find the regression line. (3)</li><li>Interpret the slope. (1)</li><li>Predict the mark for 6 hours; find the residual of the student with 7 hours. (2)</li><li>Find and interpret R². (2)</li></ol>""",
    f"""<p>(a) X = study hours (explanatory), Y = quiz mark (response).</p><p>(b) Σx = {R['sx']}, Σy = {R['sy']}, Σxy = {R['sxy']}, Σx² = {R['sxx']}, Σy² = {R['syy']}.</p>
<p>(c) r = [6({R['sxy']}) − {R['sx']}({R['sy']})]/√{{[6({R['sxx']}) − {R['sx']}²][6({R['syy']}) − {R['sy']}²]}} = {6*R['sxy']-R['sx']*R['sy']}/√({6*R['sxx']-R['sx']**2} × {6*R['syy']-R['sy']**2}) = ⦃{R['r']:.4f}⦄: a very strong positive linear relationship.</p>
<p>(d) t = {R['r']:.4f}·√(4/(1 − {R['r']**2:.4f})) = {R['t']:.2f}; d.f. 4, two tails 0.01 → ±{tcrit(4, 99)}. {R['t']:.2f} &gt; {tcrit(4,99)} → ⦃reject H₀⦄: significant correlation.</p>
<p>(e) b = {6*R['sxy']-R['sx']*R['sy']}/{6*R['sxx']-R['sx']**2} = {R['b']:.3f}; a = [({R['sy']})({R['sxx']}) − ({R['sx']})({R['sxy']})]/{6*R['sxx']-R['sx']**2} = {R['a']:.3f}. ⦃y′ = {R['a']:.3f} + {R['b']:.3f}x⦄.</p>
<p>(f) Each extra weekly study hour raises the predicted mark by about {R['b']:.2f} points.</p>
<p>(g) y′(6) = ⦃{R['a']+6*R['b']:.2f}⦄. y′(7) = {R['a']+7*R['b']:.2f}; e = 75 − {R['a']+7*R['b']:.2f} = ⦃{75-(R['a']+7*R['b']):.2f}⦄ ({'underestimate' if 75 > R['a']+7*R['b'] else 'overestimate'}).</p>
<p>(h) R² = {R['r']:.4f}² = ⦃{R['r']**2:.4f}⦄: {R['r']**2*100:.1f}% of the variation in quiz marks is explained by study hours.</p>""", 17)
x = [10, 15, 20, 25, 30]; y = [42, 38, 33, 30, 22]; R = reg(x, y)
add("C2", "C", ["10-1", "10-2"], "Structured", "<p>A café in Muscat records the outside temperature (°C, x) and the number of hot drinks sold before 9 am (y):</p>" + tbl(x, y, "temp x", "drinks y") + """<ol class="subs" type="a">
<li>Describe the scatter plot you expect. (1)</li><li>Compute r. (3)</li><li>Find the regression line. (3)</li><li>Predict sales at 18 °C. Would you predict at 45 °C? Explain. (2)</li><li>Find R² and interpret it. (1)</li></ol>""",
    f"""<p>(a) Points falling from left to right: a negative linear pattern.</p><p>(b) Σx = {R['sx']}, Σy = {R['sy']}, Σxy = {R['sxy']}, Σx² = {R['sxx']}, Σy² = {R['syy']}; r = ⦃{R['r']:.4f}⦄ (very strong negative).</p>
<p>(c) b = {R['b']:.3f}, a = {R['a']:.3f} → ⦃y′ = {R['a']:.3f} − {abs(R['b']):.3f}x⦄.</p><p>(d) y′(18) = ⦃{R['a']+18*R['b']:.1f} drinks⦄. 45 °C is outside 10–30 °C: extrapolation, the line may not hold.</p><p>(e) R² = ⦃{R['r']**2:.4f}⦄: {R['r']**2*100:.1f}% of the variation in sales is explained by temperature.</p>""", 10)
TF = [("10-1", "r = −0.95 shows a weaker relationship than r = 0.60.", False, "Strength is |r|: 0.95 &gt; 0.60."),
      ("10-1", "A correlation of 0.97 proves that x causes y.", False, "Correlation does not imply causation."),
      ("10-1", "r is not affected by an outlier.", False, "The slide: r is sensitive to outliers."),
      ("10-2", "The residual is the predicted value minus the actual value.", False, "e = actual − predicted."),
      ("10-2", "If b &gt; 0 then r &gt; 0.", True, "b and r share the numerator nΣxy − ΣxΣy."),
      ("10-3", "R² = 0.81 means r must be 0.9.", False, "r = ±0.9; the sign comes from the slope.")]
for i, (t_, s_, a_, w) in enumerate(TF, 1):
    add(f"D{i}", "D", [t_], "True/false", f"<p>{s_}</p>", f"<p>⦃{'True' if a_ else 'False'}⦄. {w}</p>")
