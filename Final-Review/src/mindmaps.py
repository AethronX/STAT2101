"""File 05: one smart mind map per chapter (1-8, 10) plus a course map. Landscape A4.
Leaf markup: '= ' formula line, 'ع ' Arabic line, otherwise English (inline HTML allowed)."""
import os, html

COL = ["#1f5fa8", "#0d7c72", "#7a4bb5", "#c2410c", "#b02a4a", "#4d7c0f"]

CH = [
 dict(n="1", t="The Nature of Probability and Statistics", ar="طبيعة الإحصاء: صنّف ثم برّر",
  core="Name things correctly: the kind of statistics, the variable, its level, and the sampling method.",
  core_ar="الفصل الأول كله تصنيف: كل سؤال يقول «حدّد» ثم «لماذا».",
  ask="Is it describing what was observed, or saying something about everyone?",
  links=["→ Ch 2: the type of variable decides the table and the graph", "→ Ch 7–8: we estimate and test <b>parameters</b> using <b>statistics</b>"],
  hook="NOIR = Nominal · Ordinal · Interval · Ratio. كل مستوى يضيف خاصية: اسم ← ترتيب ← مسافات متساوية ← صفر حقيقي.",
  trap="Temperature in °C is <b>interval</b> (0 °C is not \"no heat\"). ID and phone numbers are <b>nominal</b> even though they are numbers.",
  br=[
  ("Descriptive vs inferential", "وصفي أم استدلالي", ["<b>Descriptive</b>: collect, organise, summarise, present", "<b>Inferential</b>: sample → population (estimate, test, predict)", "\"55% of those surveyed …\" → descriptive", "\"… of all Omani students will …\" → inferential"]),
  ("Population and sample", "مجتمع وعينة", ["population = all subjects · sample = a subgroup", "<b>parameter</b> (μ, σ, p) describes a population", "<b>statistic</b> (x̄, s, p̂) describes a sample", "census = data from every member"]),
  ("Variables", "المتغيرات", ["qualitative (categories) vs quantitative (numbers)", "<b>discrete</b> = counted · <b>continuous</b> = measured", "boundaries: ± half the last unit (17.6 → 17.55–17.65)", "ع العدّ منفصل، والقياس متصل"]),
  ("Levels of measurement", "مستويات القياس", ["<b>nominal</b>: names, no order (gender, ID no.)", "<b>ordinal</b>: order, unequal gaps (grades, ranks)", "<b>interval</b>: equal gaps, no true zero (°C, IQ, year)", "<b>ratio</b>: true zero, ratios make sense (height, time, salary)", "ع اسأل: ترتيب؟ مسافات متساوية؟ صفر حقيقي؟"]),
  ("Sampling methods", "طرق المعاينة", ["<b>random</b>: equal chance (numbers / table)", "<b>systematic</b>: every kᵗʰ, k = N/n rounded down", "<b>stratified</b>: some from <b>every</b> group", "<b>cluster</b>: <b>all</b> from some groups", "convenience · volunteer (self-selected) → biased"]),
  ("Data collection and errors", "جمع البيانات والأخطاء", ["surveys: telephone, mailed / online, personal interview", "records, observation, experiments, existing or census data, simulation", "<b>sampling error</b>: sample result − population result (56% vs 54%)", "<b>nonsampling error</b>: wrong data or biased sample (faulty instrument, recording)"]),
 ]),
 dict(n="2", t="Frequency Distributions and Graphs", ar="التوزيعات التكرارية والرسوم",
  core="Turn raw data into a table, then into the right picture.",
  core_ar="بيانات خام ← جدول تكراري ← رسم مناسب ← شكل التوزيع.",
  ask="Qualitative or quantitative? Small or large range? → which table → which graph.",
  links=["← Ch 1: variable type", "→ Ch 3: midpoints and f give the grouped mean and variance", "→ Ch 4: RF = f/n is an empirical probability"],
  hook="الهستوغرام = حدود الفئات · المضلع = منتصفات الفئات · الأوجيف = الحدود العليا مع التكرار التراكمي.",
  trap="The class width always rounds <b>up</b>, even a whole number (4 → 5). Histograms use <b>boundaries</b>, not limits.",
  br=[
  ("Categorical and ungrouped", "جدول نوعي وغير مبوّب", ["categorical: class · tally · f · percent (blood types, 2-1)", "ungrouped: each value its own class (small range)", "= percent = f/n × 100"]),
  ("Grouped table, step by step", "خطوات الجدول المبوّب", ["= range R = H − L", "= width = R / k → round UP", "next LCL = LCL + width · UCL = next LCL − 1", "boundaries = limits ± 0.5 (one more decimal)", "= midpoint Xₘ = (LCL + UCL)/2"]),
  ("Relative and cumulative", "النسبي والتراكمي", ["= RF = f/n (adds to 1)", "CF = running total, the last one = n", "\"less than\" questions → CF and the ogive", "RF = empirical probability (→ Ch 4)"]),
  ("Histogram · polygon · ogive", "الرسوم الثلاثة", ["<b>histogram</b>: boundaries on x, bars touch", "<b>frequency polygon</b>: midpoints, an empty class at each end", "<b>ogive</b>: upper boundaries, CF, starts at 0", "relative versions: same shapes, y-axis = RF"]),
  ("Other graphs", "رسوم أخرى", ["<b>bar</b> (gaps) · <b>Pareto</b>: bars from largest to smallest", "<b>pie</b>: angle = f/n × 360°", "<b>time series</b>: time on the x-axis", "<b>stem-and-leaf</b>: keeps the raw data, needs a key"]),
  ("Distribution shapes", "أشكال التوزيع", ["bell · uniform · J · reverse J · bimodal · U", "<b>right (positively) skewed</b>: long tail to the right", "<b>left (negatively) skewed</b>: long tail to the left", "ع الالتواء يُسمّى باسم جهة الذيل"]),
 ]),
 dict(n="3", t="Data Description", ar="وصف البيانات: الوسط والتشتت والموقع",
  core="Three questions for any data set: where is the centre, how spread out is it, and where does one value stand?",
  core_ar="أين المركز؟ كم التشتت؟ أين تقع قيمة واحدة؟",
  ask="Centre, spread, or position? Raw data or a grouped table?",
  links=["← Ch 2: grouped table", "→ Ch 5: weighted mean becomes E(X)", "→ Ch 6: z-score and the empirical rule", "→ Ch 10: Σx, Σx² sums"],
  hook="الوسط: أين؟ التشتت: كم؟ الموقع: أين تقع قيمة واحدة؟ والدرجة z هي الجسر إلى الفصل السادس.",
  trap="Sample variance divides by <b>n − 1</b>. CVar has no units, so it compares spread across different units or means.",
  br=[
  ("Centre", "مقاييس النزعة المركزية", ["= x̄ = ΣX/n · grouped x̄ = Σf·Xₘ/n", "median: order first, position (n + 1)/2", "mode (the only one for nominal) · midrange (L + H)/2", "= weighted x̄ = ΣwX / Σw (GPA)"]),
  ("Which centre?", "أي مقياس أختار؟", ["nominal → mode · outliers or skew → median", "right skew: mean &gt; median &gt; mode", "left skew: mean &lt; median &lt; mode", "symmetric: all three equal"]),
  ("Spread", "مقاييس التشتت", ["range = H − L · range rule s ≈ R/4", "= s² = [nΣX² − (ΣX)²] / [n(n − 1)]", "s = √s² · population divides by N", "= CVar = s/x̄ × 100%"]),
  ("Chebyshev and empirical", "تشيبيشيف والقاعدة التجريبية", ["<b>Chebyshev</b> (any shape): at least 1 − 1/k²", "k = 2 → 75% · k = 3 → 88.89%", "<b>empirical</b> (bell-shaped): 68 / 95 / 99.7%", "→ Ch 6 gives the exact areas"]),
  ("Position", "مقاييس الموقع", ["= z = (X − x̄)/s: compare across groups", "percentile rank = (below + 0.5)/n × 100", "c = n·p/100: whole → average cᵗʰ and (c+1)ᵗʰ; decimal → round up", "Q₁ = P₂₅ · Q₂ = median · Q₃ = P₇₅ · deciles D₁ … D₉"]),
  ("EDA and outliers", "تحليل استكشافي وقيم شاذة", ["five-number summary: min, Q₁, MD, Q₃, max → boxplot", "= IQR = Q₃ − Q₁", "outlier: &lt; Q₁ − 1.5·IQR or &gt; Q₃ + 1.5·IQR", "add c: centre + c, spread same · × c: both × c"]),
 ]),
 dict(n="4", t="Probability and Counting Rules", ar="الاحتمالات وقواعد العد",
  core="Count the favourable outcomes, divide by all outcomes, then combine events with four rules.",
  core_ar="أو ← جمع · و ← ضرب · بشرط ← قسمة · وقبل ذلك: كم طريقة؟",
  ask="\"or\" → add · \"and\" → multiply · \"given\" → divide · order matters? → P, else C",
  links=["← Ch 2: RF = empirical probability", "→ Ch 5: binomial = nCx × multiplication rule", "→ Ch 8: α is a probability (Type I error)"],
  hook="أو = جمع ناقص المشترك · و = ضرب · بشرط = قسمة على إجمالي الشرط · على الأقل واحد = 1 − ولا واحد.",
  trap="Mutually exclusive ≠ independent. Mutually exclusive events (with P &gt; 0) are always <b>dependent</b>.",
  br=[
  ("Three kinds of probability", "أنواع الاحتمال", ["<b>classical</b>: n(E)/n(S), equally likely outcomes", "<b>empirical</b>: f/n from observed data", "<b>subjective</b>: an educated guess", "0 ≤ P ≤ 1 · all outcomes add to 1"]),
  ("Sample space", "فضاء العينة", ["outcome · sample space S · event (simple / compound)", "list it or draw a tree: 2 coins → 4, 2 dice → 36", "= complement P(Ē) = 1 − P(E)"]),
  ("Addition: \"or\"", "قاعدة الجمع", ["= P(A or B) = P(A) + P(B) − P(A and B)", "mutually exclusive: P(A and B) = 0 → just add", "king or heart: 4/52 + 13/52 − 1/52 = 16/52"]),
  ("Multiplication: \"and\"", "قاعدة الضرب", ["independent: P(A)·P(B)", "= dependent: P(A)·P(B|A)", "without replacement → dependent (two aces 4/52·3/51)", "= at least one = 1 − P(none)"]),
  ("Conditional", "الاحتمال الشرطي", ["= P(B|A) = P(A and B) / P(A)", "two-way table: divide by the \"given\" total", "independent ⇔ P(B|A) = P(B)", "P(F|S) = 0.40 ≠ P(S|F) = 0.364"]),
  ("Counting", "قواعد العد", ["fundamental: k₁·k₂·k₃ … · with repetition nʳ · n!", "= nPr = n!/(n − r)!  (order matters)", "= nCr = n!/[(n − r)! r!]  (order does not)", "P = ways for E / all ways: ₅C₂·₄C₁/₉C₃ = 0.476"]),
 ]),
 dict(n="5", t="Discrete Probability Distributions", ar="التوزيعات الاحتمالية المنفصلة",
  core="A table of X values with probabilities: check it, find its centre and spread, and use the binomial when it fits.",
  core_ar="جدول X و P(X) ← تحقّق ← μ و σ ← وذو الحدين عندما تنطبق شروطه.",
  ask="A table is given → μ, σ formulas · n and p are given → binomial",
  links=["← Ch 3: weighted mean → μ = ΣX·P(X)", "← Ch 4: multiplication rule and nCx", "→ Ch 6: normal approximation to the binomial"],
  hook="μ = ΣXP هو المتوسط الموزون والأوزان هي الاحتمالات. ذو الحدين = عدد الطرق × احتمال طريق واحد.",
  trap="Write the list of X values first: \"more than 3\" starts at 4; \"at most 3\" = 0, 1, 2, 3.",
  br=[
  ("Probability distribution", "التوزيع الاحتمالي", ["X discrete: each value with its P(X)", "= ΣP(X) = 1 and 0 ≤ P(X) ≤ 1", "check both before any calculation", "graph: bars at the X values"]),
  ("Mean and variance", "المتوسط والتباين", ["= μ = ΣX·P(X)", "= σ² = ΣX²·P(X) − μ²", "four columns: X | P | XP | X²P", "5-10: μ = 4, σ² = 0.8, σ = 0.894"]),
  ("Expected value", "القيمة المتوقعة", ["E(X) = μ = the long-run average", "win: prize − cost · lose: −cost", "5-12: 1000 tickets at $1, TV $750 → E = −$0.25", "fair game: E(X) = 0"]),
  ("Is it binomial?", "هل التجربة ذات حدين؟", ["fixed number of trials n", "two outcomes: success / failure", "independent trials", "same p on every trial", "ع بدون إرجاع من مجموعة صغيرة ← ليست ذات حدين"]),
  ("Binomial probabilities", "احتمالات ذات الحدين", ["= P(X) = nCx · pˣ · qⁿ⁻ˣ, q = 1 − p", "Table B: n block → X row → p column", "5-18 (n 5, p 0.3): P(X = 3) = 0.132", "at least one = 1 − qⁿ = 0.832"]),
  ("Binomial μ and σ", "متوسط وانحراف ذي الحدين", ["= μ = np · σ² = npq · σ = √(npq)", "5-18: μ = 1.5, σ = 1.02", "→ Ch 6: normal approximation when np ≥ 5 and nq ≥ 5"]),
 ]),
 dict(n="6", t="The Normal Distribution", ar="التوزيع الطبيعي",
  core="Areas under one bell curve: value → z → area, or area → z → value.",
  core_ar="قيمة ← z ← مساحة، أو مساحة ← z ← قيمة. ارسم وظلّل دائمًا.",
  ask="One value (σ) or a sample mean (σ/√n)? Am I finding an area or a value?",
  links=["← Ch 3: z-score and the empirical rule", "← Ch 5: binomial np and √(npq)", "→ Ch 7 and Ch 8: the same z and the same σ/√n"],
  hook="ارسم المنحنى وظلّل أولًا. الجدول يعطي المساحة على اليسار. وإذا كان السؤال عن متوسط عينة فاقسم σ على √n.",
  trap="Table E gives <b>left</b> areas: for \"more than\" use 1 − table. For the top 5% look up area <b>0.95</b>, not 0.05.",
  br=[
  ("Properties", "خصائص المنحنى", ["bell-shaped, symmetric about μ; mean = median = mode", "continuous; total area 1; never touches the x-axis", "68–95–99.7% within 1, 2, 3 σ", "P(X = a) = 0, so &lt; and ≤ give the same area"]),
  ("Standard normal Z", "التوزيع الطبيعي المعياري", ["Z ~ N(0, 1); Table E = area to the LEFT", "left: table · right: 1 − table · between: subtract", "6-1: left of 1.73 = 0.9582", "6-2: right of −1.24 = 0.8925"]),
  ("Applications: one value X", "تطبيقات على قيمة واحدة", ["= z = (X − μ)/σ", "marks N(70, 12): P(X &lt; 40) = 0.0062", "P(X &gt; 85) = 0.1056 · P(40 &lt; X &lt; 85) = 0.8882", "how many = n × P (6-8: 100 × 0.0918 ≈ 9)"]),
  ("Inverse: area → value", "المسألة العكسية", ["find the area inside the table → read z", "= X = μ + z·σ", "top 5% → area 0.95 → z = 1.645 → 89.74", "find μ or σ from a given percentage (Ex 36: μ = 95.68)"]),
  ("CLT: sample means", "نظرية النهاية المركزية", ["= μ<sub>x̄</sub> = μ · σ<sub>x̄</sub> = σ/√n", "= z = (x̄ − μ)/(σ/√n)", "use when X is normal or n ≥ 30", "6-13: z = 1.94 → 0.0262"]),
  ("Normality and normal approx.", "الطبيعية والتقريب", ["PC = 3(x̄ − median)/s; |PC| ≥ 1 → significantly skewed", "binomial → normal if np ≥ 5 and nq ≥ 5", "μ = np, σ = √(npq), continuity ± 0.5", "6-16: P(X = 62) → 61.5 to 62.5 → 0.0094"]),
 ]),
 dict(n="7", t="Confidence Intervals and Sample Size", ar="فترات الثقة وحجم العينة",
  core="Estimate an unknown μ or p: point estimate ± margin of error.",
  core_ar="فترة الثقة = تقدير ± هامش خطأ، وهامش الخطأ = قيمة حرجة × خطأ معياري.",
  ask="Is σ given (z) or only s (t)? Mean or proportion?",
  links=["← Ch 6: CLT, σ/√n", "→ Ch 8: same SE and critical values; 95% CI ↔ two-tailed α = 0.05"],
  hook="الفترة = تقدير ± (قيمة حرجة × خطأ معياري). وحجم العينة يُقرَّب للأعلى دائمًا حتى لو كان الكسر صغيرًا.",
  trap="z or t depends on whether σ is <b>known</b>, not on n. The sample size n always rounds <b>up</b>.",
  br=[
  ("Point vs interval", "تقدير نقطي وفتري", ["point estimate: x̄ for μ, p̂ for p", "interval: estimate ± E", "confidence level 1 − α (90, 95, 99%)", "more confidence → wider · larger n → narrower"]),
  ("Mean, σ known: z", "المتوسط و σ معلومة", ["= x̄ ± z<sub>α/2</sub>·σ/√n", "z: 90% 1.65 · 95% 1.96 · 98% 2.33 · 99% 2.58", "7-1: 54 ± 1.96(6/√50) → 52.3 &lt; μ &lt; 55.7"]),
  ("Mean, σ unknown: t", "المتوسط و σ مجهولة", ["= x̄ ± t<sub>α/2</sub>·s/√n, d.f. = n − 1", "Table F: use the confidence-level / two-tails row", "t is wider than z; it approaches z as d.f. grows", "population approximately normal"]),
  ("Proportion", "النسبة", ["p̂ = X/n, q̂ = 1 − p̂", "= p̂ ± z<sub>α/2</sub>·√(p̂q̂/n)", "needs np̂ ≥ 5 and nq̂ ≥ 5"]),
  ("Sample size", "حجم العينة", ["= n = (z·σ/E)² → round UP", "= n = p̂q̂(z/E)²; no p̂ given → 0.5", "\"within 3%\" → E = 0.03", "it is the E formula solved for n"]),
  ("Interpretation", "التفسير", ["\"We are 95% confident that μ is between … and …\"", "not \"95% of the data\", not \"95% chance μ is in this interval\"", "μ₀ outside the 95% CI ⇔ reject at α = 0.05, two-tailed"]),
 ]),
 dict(n="8", t="Hypothesis Testing", ar="اختبار الفرضيات",
  core="A claim about μ or p: is the sample far enough from the claim to reject H₀?",
  core_ar="ادعاء ← H₀ و H₁ ← قيمة اختبار ← قرار ← جملة عن الادعاء.",
  ask="What does the claim say? Write H₀ and H₁; <b>H₁</b> decides the tail.",
  links=["← Ch 6: z areas and tails", "← Ch 7: the same SE; a CI is the third method", "→ Ch 10: t test for ρ"],
  hook="H₀ فيها مساواة دائمًا. الذيل يتبع H₁ وليس الادعاء. والجملة الأخيرة تكون عن الادعاء، وليست عن H₀.",
  trap="The proportion test uses <b>p₀</b> in the root, not p̂. \"At least 77%\" puts the claim in H₀ (left-tailed test).",
  br=[
  ("Hypotheses", "الفرضيات", ["H₀ always has =, ≤ or ≥", "H₁ has ≠, &lt; or &gt;", "the claim can be H₀ or H₁: label it", "≠ two-tailed · &lt; left · &gt; right"]),
  ("Errors", "أنواع الخطأ", ["<b>Type I</b>: reject a true H₀, probability α", "<b>Type II</b>: do not reject a false H₀, probability β", "α + β ≠ 1; smaller α → larger β", "α = level of significance"]),
  ("Five steps", "الخطوات الخمس", ["1 · H₀, H₁, claim", "2 · critical value(s) from α", "3 · test value", "4 · in the critical region → reject H₀", "5 · a sentence about the claim"]),
  ("Which test?", "أي اختبار؟", ["= σ known: z = (x̄ − μ₀)/(σ/√n)", "= σ unknown: t = (x̄ − μ₀)/(s/√n), d.f. n − 1", "= proportion: z = (p̂ − p₀)/√(p₀q₀/n)", "z one-tail 1.28 · 1.65 · 2.33 · two-tail 1.96 · 2.58"]),
  ("P-value method", "طريقة القيمة الاحتمالية", ["P-value = tail area beyond the test value", "two-tailed → double the tail", "P-value ≤ α → reject H₀", "t: bracket it in the Table F row (8-16: 0.01 &lt; P &lt; 0.025)"]),
  ("Conclusion", "الخلاصة", ["claim in H₁ + reject → enough evidence to <b>support</b>", "claim in H₁ + not reject → not enough evidence to support", "claim in H₀ + reject → enough evidence to <b>reject</b> the claim", "8-5: z = 3.04 &gt; 2.58 → reject"]),
 ]),
 dict(n="10", t="Correlation and Regression", ar="الارتباط والانحدار",
  core="Two quantitative variables: how strong is the straight-line relationship, and what does it predict?",
  core_ar="r للقوة والاتجاه · t للمعنوية · y′ للتنبؤ · r² للنسبة المفسَّرة.",
  ask="Strength (r)? Significance (t)? Prediction (y′)? Explained share (r²)?",
  links=["← Ch 3: the sums Σx, Σy, Σx², Σxy", "← Ch 8: the five-step test, now with t and d.f. n − 2"],
  hook="r للقوة والاتجاه، t للمعنوية، y′ للتنبؤ، r² للنسبة المفسَّرة. و r و b لهما نفس البسط فنفس الإشارة.",
  trap="A strong r does not prove that x causes y. Residual = <b>y − y′</b> (observed minus predicted), not the other way round.",
  br=[
  ("Scatter plot", "شكل الانتشار", ["x = independent (explanatory), y = dependent (response)", "positive · negative · no linear relationship", "correlation ≠ causation"]),
  ("Correlation r", "معامل الارتباط", ["= r = [nΣxy − ΣxΣy] / √{[nΣx² − (Σx)²][nΣy² − (Σy)²]}", "−1 ≤ r ≤ 1, no units, same if x and y swap", "near ±1 strong · near 0 no linear relation", "absences: r = −0.944"]),
  ("Test of ρ", "اختبار معنوية الارتباط", ["H₀: ρ = 0 · H₁: ρ ≠ 0", "= t = r·√[(n − 2)/(1 − r²)], d.f. = n − 2", "absences: t = −6.41, |t| &gt; 2.571 → significant"]),
  ("Regression line", "خط الانحدار", ["= y′ = a + bx", "= b = [nΣxy − ΣxΣy] / [nΣx² − (Σx)²]", "= a = ȳ − b·x̄ (the line passes through (x̄, ȳ))", "absences: y′ = 102.49 − 3.622x"]),
  ("Prediction and residual", "التنبؤ والبواقي", ["substitute x into y′: x = 15 → 48.2", "residual = y − y′ = 43 − 48.2 ≈ −5", "negative residual → the line over-predicts", "b = change in y′ for each +1 in x"]),
  ("Coefficient of determination", "معامل التحديد", ["r² = explained / total variation", "r² = 0.891 → 89.1% of the variation in y is explained by x", "1 − r² = 10.9% not explained", "b and r always have the same sign"]),
 ]),
]

COURSE_NODES = [  # id, label, title, essence, ar, x, y (mm inside map box), zone colour
 ("c1", "1", "Nature of statistics", "classify data, levels, sampling", "التصنيف", 2, 12, 0),
 ("c2", "2", "Tables and graphs", "frequency tables, histogram, ogive", "التنظيم والرسم", 2, 50, 0),
 ("c3", "3", "Data description", "centre, spread, position, z", "الوصف العددي", 2, 88, 0),
 ("c4", "4", "Probability and counting", "or / and / given, P and C", "الاحتمال والعد", 76, 12, 1),
 ("c5", "5", "Discrete distributions", "μ = ΣXP, binomial", "التوزيعات المنفصلة", 76, 50, 1),
 ("c6", "6", "Normal distribution", "z areas, CLT, approximation", "التوزيع الطبيعي", 76, 88, 1),
 ("c7", "7", "Confidence intervals", "estimate ± E, sample size", "فترات الثقة", 150, 30, 2),
 ("c8", "8", "Hypothesis testing", "H₀, H₁, five steps, P-value", "اختبار الفرضيات", 150, 70, 2),
 ("c10", "10", "Correlation and regression", "r, test of ρ, y′ = a + bx", "الارتباط والانحدار", 222, 50, 3),
]
ZONES = [("DESCRIBE DATA", "وصف البيانات", 0), ("PROBABILITY", "الاحتمالات", 74), ("INFERENCE", "الاستدلال", 148), ("RELATIONSHIPS", "العلاقات", 220)]
ZCOL = ["#1f5fa8", "#c2410c", "#0d7c72", "#7a4bb5"]
EDGES = [  # from, side, frac, to, side, frac, label, en, ar
 ("c1", "b", .5, "c2", "t", .5, "Variable type decides the table and graph: qualitative → bar / pie, quantitative → histogram.", "نوع المتغير يحدد الجدول والرسم."),
 ("c2", "b", .5, "c3", "t", .5, "Midpoints and frequencies give the grouped mean and variance.", "المنتصفات والتكرارات ← المتوسط والتباين المبوّب."),
 ("c2", "r", .35, "c4", "l", .65, "Relative frequency f/n is the empirical probability.", "التكرار النسبي هو الاحتمال التجريبي."),
 ("c3", "r", .3, "c5", "l", .75, "Weighted mean ΣwX/Σw becomes μ = ΣX·P(X).", "المتوسط الموزون يصبح μ = ΣXP."),
 ("c4", "b", .5, "c5", "t", .5, "Multiplication rule × nCx = the binomial formula.", "قاعدة الضرب × التوافيق = قانون ذي الحدين."),
 ("c3", "r", .7, "c6", "l", .5, "z-score and the 68–95–99.7 rule become exact Table E areas.", "الدرجة z والقاعدة التجريبية ← مساحات الجدول."),
 ("c5", "b", .5, "c6", "t", .5, "Binomial np, √(npq) → normal approximation with ± 0.5.", "ذو الحدين ← التقريب الطبيعي مع تصحيح 0.5."),
 ("c6", "r", .35, "c7", "l", .75, "CLT: σ/√n is the standard error inside every interval.", "نظرية النهاية المركزية: σ/√n في كل فترة."),
 ("c7", "b", .5, "c8", "t", .5, "Same SE, same z / t; a 95% CI ↔ a two-tailed test at α = 0.05.", "نفس الخطأ المعياري؛ فترة 95% ↔ اختبار طرفين 0.05."),
 ("c6", "r", .75, "c8", "l", .7, "Tail areas of the normal curve become P-values and critical regions.", "مساحات الذيول ← القيمة الاحتمالية ومناطق الرفض."),
 ("c8", "r", .5, "c10", "l", .65, "Five-step test reused: t = r√[(n − 2)/(1 − r²)], d.f. n − 2.", "نفس خطوات الاختبار لمعنوية الارتباط."),
 ("c3", "b", .7, "c10", "b", .4, "The sums ΣX, ΣX² and s from Ch 3 build r and b.", "مجاميع الفصل الثالث تبني r و b."),
]
CIRC = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫"

CSS = r"""
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--ink:#1f2937;--muted:#5b6472;--line:#d6dbe3;--sans:'IBM Plex Sans',system-ui,sans-serif;--ar:'IBM Plex Sans Arabic','IBM Plex Sans',sans-serif;--mono:'IBM Plex Mono',monospace;--serif:'Spectral',Georgia,serif}
body{font-family:var(--sans);color:var(--ink);background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:297mm;height:210mm;padding:7mm 8mm 6mm;display:flex;flex-direction:column;gap:3mm;position:relative;overflow:hidden;break-after:page;background:#fff}
.page:last-child{break-after:auto}
.hd{display:flex;align-items:center;gap:4mm;border-bottom:1.4px solid var(--acc);padding-bottom:2mm}
.badge{background:var(--acc);color:#fff;font-family:var(--mono);font-weight:700;font-size:13px;line-height:1;padding:7px 9px;border-radius:5px;letter-spacing:.04em}
.hd h1{font-family:var(--serif);font-size:21px;font-weight:700;line-height:1.1}
.hd .art{font-family:var(--ar);direction:rtl;font-size:13px;color:var(--acc);font-weight:600;margin-left:auto}
.hd .meta{font-family:var(--mono);font-size:8.5px;color:var(--muted);letter-spacing:.06em;text-transform:uppercase;border:1px solid var(--line);border-radius:3px;padding:2px 5px}
.map{flex:1;display:grid;grid-template-columns:1fr 66mm 1fr;column-gap:13mm;position:relative;min-height:0}
.side{display:flex;flex-direction:column;justify-content:space-between;gap:3mm;min-height:0;position:relative;z-index:2}
.card{border:1.3px solid var(--c);border-radius:7px;background:#fff;overflow:hidden;flex:1 1 0;display:flex;flex-direction:column;min-height:0}
.card .ch{background:var(--c);color:#fff;display:flex;align-items:center;gap:6px;padding:3px 8px 3px 4px}
.card .no{background:#fff;color:var(--c);font-family:var(--mono);font-weight:700;font-size:10px;width:17px;height:17px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}
.card .tt{font-weight:700;font-size:12.6px;letter-spacing:.01em}
.card .ta{font-family:var(--ar);direction:rtl;font-size:11.6px;margin-left:auto;opacity:.95;font-weight:500}
.card ul{list-style:none;padding:4px 8px 4px 8px;display:flex;flex-direction:column;gap:4.2px;flex:1;justify-content:center;background:var(--w)}
.card li{font-size:13px;line-height:1.33;padding-left:10px;position:relative}
.card li:before{content:"";position:absolute;left:1px;top:7px;width:5px;height:5px;border-radius:50%;background:var(--c)}
.card li.f{font-family:var(--mono);font-size:11.9px;font-weight:600;background:#fff;border:1px dashed var(--c);border-radius:3px;padding:1px 5px;margin-left:10px;color:#111}
.card li.f:before{left:-10px;top:7px}
.card li.a{font-family:var(--ar);direction:rtl;text-align:right;color:var(--c);font-weight:600;font-size:12.8px;padding-left:0;padding-right:10px}
.card li.a:before{left:auto;right:1px}
.mid{display:flex;flex-direction:column;justify-content:center;gap:3.5mm;position:relative;z-index:2}
.core{border:2.4px solid var(--acc);border-radius:16px;padding:9px 11px;text-align:center;background:radial-gradient(circle at 50% 0,var(--accw),#fff 75%);box-shadow:0 0 0 4px #fff,0 0 0 5.4px var(--accw)}
.core .k{font-family:var(--mono);font-size:10px;font-weight:700;color:var(--acc);letter-spacing:.1em}
.core h2{font-family:var(--serif);font-size:19px;line-height:1.15;margin:3px 0 5px}
.core p{font-size:11.4px;line-height:1.35}
.core .ca{font-family:var(--ar);direction:rtl;font-size:12px;color:var(--acc);font-weight:600;margin-top:5px;line-height:1.45}
.ask{border:1.2px solid #d29b00;background:#fff8e0;border-radius:6px;padding:5px 8px;font-size:11.2px;line-height:1.38}
.ask b.l,.lk b.l{display:block;font-family:var(--mono);font-size:8.6px;letter-spacing:.08em;color:#8a6400;margin-bottom:2px}
.lk{border:1.2px solid var(--line);border-radius:6px;padding:5px 8px;font-size:10.6px;line-height:1.42;background:#f7f8fa}
.lk b.l{color:var(--muted)}
.ft{display:grid;grid-template-columns:1.15fr 1fr;gap:4mm}
.hook{border-radius:6px;background:var(--accw);border-right:4px solid var(--acc);padding:5px 9px;font-family:var(--ar);direction:rtl;font-size:12.4px;line-height:1.5}
.hook b{color:var(--acc)}
.trap{border-radius:6px;background:#fdecec;border-left:4px solid #b3363b;padding:5px 9px;font-size:11.2px;line-height:1.4}
.trap b.l{font-family:var(--mono);font-size:8.6px;color:#b3363b;letter-spacing:.08em;margin-right:4px}
.ltr{direction:ltr;unicode-bidi:isolate}
svg.wires{position:absolute;inset:0;width:100%;height:100%;z-index:1;overflow:visible;pointer-events:none}
.foot{position:absolute;bottom:2.2mm;left:8mm;right:8mm;display:flex;justify-content:space-between;font-family:var(--mono);font-size:7.5px;color:#8a929e}
/* course map */
.cmap{flex:1;position:relative;min-height:0}
.zone{position:absolute;top:0;width:61mm;height:100%;border-radius:8px;background:var(--zw);border:1px solid var(--zl)}
.zone .zh{font-family:var(--mono);font-size:9px;font-weight:700;letter-spacing:.1em;color:var(--z);padding:4px 7px;display:flex;justify-content:space-between}
.zone .zh span{font-family:var(--ar);letter-spacing:0;font-size:10.5px}
.node{position:absolute;width:57mm;background:#fff;border:1.6px solid var(--z);border-radius:8px;padding:5px 8px;z-index:2}
.node .nb{display:inline-block;background:var(--z);color:#fff;font-family:var(--mono);font-weight:700;font-size:10px;padding:1px 6px;border-radius:3px;margin-right:5px}
.node .nt{font-weight:700;font-size:11.5px}
.node .ne{font-size:9.6px;color:var(--muted);margin-top:2px}
.node .na{font-family:var(--ar);direction:rtl;text-align:right;font-size:10.5px;color:var(--z);font-weight:600;margin-top:1px}
.legend{display:grid;grid-template-columns:1fr 1fr;gap:1.6mm 6mm;font-size:9.4px;line-height:1.3}
.legend div{display:flex;gap:5px;align-items:baseline}
.legend .n{font-size:13px;color:#334155;flex:none;line-height:1}
.legend .ar{font-family:var(--ar);direction:rtl;color:#475569;margin-left:auto;font-size:9.8px;flex:none;max-width:44%;text-align:right}
.tip3{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm}
.tip3 div{border-radius:6px;padding:5px 8px;font-size:9.8px;line-height:1.38;background:#f4f6f9;border-top:3px solid var(--z)}
.tip3 .a{font-family:var(--ar);direction:rtl;display:block;font-size:10.4px;color:var(--z);font-weight:600;margin-top:2px}
"""

JS = r"""
function rel(el, box){const a=el.getBoundingClientRect(), b=box.getBoundingClientRect();return {x:a.left-b.left,y:a.top-b.top,w:a.width,h:a.height};}
function pt(r, side, f){if(side=='l')return [r.x, r.y+r.h*f]; if(side=='r')return [r.x+r.w, r.y+r.h*f]; if(side=='t')return [r.x+r.w*f, r.y]; return [r.x+r.w*f, r.y+r.h];}
function dir(side){return {l:[-1,0],r:[1,0],t:[0,-1],b:[0,1]}[side];}
function path(svg, p0, s0, p1, s1, col, w, k, extra){
  const d0=dir(s0), d1=dir(s1); k=k||Math.max(30, Math.abs(p1[0]-p0[0])*0.45);
  const c0=[p0[0]+d0[0]*k, p0[1]+d0[1]*k+(extra||0)], c1=[p1[0]+d1[0]*k, p1[1]+d1[1]*k+(extra||0)];
  const e=document.createElementNS('http://www.w3.org/2000/svg','path');
  e.setAttribute('d',`M${p0} C${c0} ${c1} ${p1}`); e.setAttribute('fill','none'); e.setAttribute('stroke',col); e.setAttribute('stroke-width',w); e.setAttribute('stroke-linecap','round');
  svg.appendChild(e);
  const t=.5, m=[0,1].map(i=>(1-t)**3*p0[i]+3*(1-t)**2*t*c0[i]+3*(1-t)*t*t*c1[i]+t**3*p1[i]); return m;
}
function dot(svg,p,r,col,fill){const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('cx',p[0]);c.setAttribute('cy',p[1]);c.setAttribute('r',r);c.setAttribute('fill',fill||col);c.setAttribute('stroke',col);c.setAttribute('stroke-width',1.5);svg.appendChild(c);}
function label(svg,p,txt){dot(svg,p,8.5,'#334155','#fff');const t=document.createElementNS('http://www.w3.org/2000/svg','text');t.setAttribute('x',p[0]);t.setAttribute('y',p[1]+3.6);t.setAttribute('text-anchor','middle');t.setAttribute('font-size','10.5');t.setAttribute('font-weight','700');t.setAttribute('font-family','IBM Plex Sans');t.setAttribute('fill','#334155');t.textContent=txt;svg.appendChild(t);}
function draw(){
  const rep=[];
  document.querySelectorAll('.map').forEach((m,pi)=>{
    const svg=m.querySelector('svg.wires'); const core=m.querySelector('.core'); const rc=rel(core,m);
    ['L','R'].forEach(S=>{
      const cards=[...m.querySelectorAll('.side.'+S+' .card')];
      cards.forEach((c,i)=>{
        const col=getComputedStyle(c).getPropertyValue('--c').trim(); const h=rel(c.querySelector('.ch'),m);
        const fr=[.22,.5,.78][i];
        const p0=pt(rc, S=='L'?'l':'r', fr), p1=pt(h, S=='L'?'r':'l', .5);
        path(svg,p0,S=='L'?'l':'r',p1,S=='L'?'r':'l',col,2.6,null); dot(svg,p0,3.2,col); dot(svg,p1,3.6,col,'#fff');
      });
    });
    m.querySelectorAll('.card').forEach(c=>{const u=c.querySelector('ul'); if(u.scrollHeight>u.clientHeight+1) rep.push(`p${pi+2} overflow ${c.querySelector('.tt').textContent} ${u.scrollHeight-u.clientHeight}`);});
  });
  document.querySelectorAll('.cmap').forEach(m=>{
    const svg=m.querySelector('svg.wires');
    JSON.parse(m.dataset.edges).forEach((e,i)=>{
      const a=rel(m.querySelector('#'+e[0]),m), b=rel(m.querySelector('#'+e[3]),m);
      const p0=pt(a,e[1],e[2]), p1=pt(b,e[4],e[5]);
      const k=(e[1]=='b'&&e[4]=='b')?105:null;
      const mid=path(svg,p0,e[1],p1,e[4],'#64748b',1.6,k);
      dot(svg,p0,2.6,'#64748b'); dot(svg,p1,2.6,'#64748b');
      label(svg,mid,'①②③④⑤⑥⑦⑧⑨⑩⑪⑫'[i]?String(i+1):'');
    });
  });
  document.querySelectorAll('.page').forEach((p,i)=>{if(p.scrollHeight>p.clientHeight+1) rep.push(`page ${i+1} overflow ${p.scrollHeight-p.clientHeight}`);});
  return rep;
}
"""

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Spectral:wght@600;700&family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600;700&display=swap">'


import re
_LAT = r"A-Za-z0-9\u0370-\u03FF\u0300-\u036F√²³ⁿˣ′₀-₉"
_RUN = re.compile("[" + _LAT + "(][" + _LAT + r"()=+\-−×÷/.,·:%| ]*[" + _LAT + ")%]|[" + _LAT + "]")


def ar(s):
    """Isolate Latin / math runs inside Arabic text so they keep their order."""
    return _RUN.sub(lambda m: f'<span class="ltr">{m.group(0)}</span>', s)


def wash(hexc, a=0.075):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return f"rgb({round(255 - (255 - r) * a)},{round(255 - (255 - g) * a)},{round(255 - (255 - b) * a)})"


def leaf(s):
    if s.startswith("= "):
        return f'<li class="f">{s[2:]}</li>'
    if s.startswith("ع "):
        return f'<li class="a">{ar(s[2:])}</li>'
    return f"<li>{s}</li>"


def card(i, b):
    t, ta, leaves = b
    c = COL[i]
    return (f'<div class="card" style="--c:{c};--w:{wash(c, .06)}"><div class="ch"><span class="no">{i + 1}</span>'
            f'<span class="tt">{t}</span><span class="ta">{ar(ta)}</span></div><ul>{"".join(leaf(x) for x in leaves)}</ul></div>')


def chapter_page(k, ch, total):
    acc = COL[k % 6]
    left = "".join(card(i, ch["br"][i]) for i in range(3))
    right = "".join(card(i, ch["br"][i]) for i in range(3, 6))
    links = "<br>".join(ch["links"])
    return f'''<section class="page" style="--acc:{acc};--accw:{wash(acc, .12)}">
<div class="hd"><span class="badge">CH {ch["n"]}</span><h1>{ch["t"]}</h1><span class="art">{ar(ch["ar"])}</span><span class="meta">Mind map {k + 1}/{total}</span></div>
<div class="map"><svg class="wires"></svg>
<div class="side L">{left}</div>
<div class="mid"><div class="core"><div class="k">CHAPTER {ch["n"]} · CORE IDEA</div><h2>{ch["t"]}</h2><p>{ch["core"]}</p><div class="ca">{ar(ch["core_ar"])}</div></div>
<div class="ask"><b class="l">ASK FIRST</b>{ch["ask"]}</div>
<div class="lk"><b class="l">LINKS TO OTHER CHAPTERS</b>{links}</div></div>
<div class="side R">{right}</div></div>
<div class="ft"><div class="hook"><b>حيلة للحفظ: </b>{ar(ch["hook"])}</div><div class="trap"><b class="l">TOP TRAP</b>{ch["trap"]}</div></div>
<div class="foot"><span>STAT 2101 · Final review · File 05 · Mind maps</span><span>Read 1 → 6: left column top to bottom, then right column</span></div>
</section>'''


def course_page():
    import json
    zones = "".join(f'<div class="zone" style="left:{x}mm;--z:{ZCOL[i]};--zw:{wash(ZCOL[i], .06)};--zl:{wash(ZCOL[i], .3)}"><div class="zh">{en}<span>{ar}</span></div></div>'
                    for i, (en, ar, x) in enumerate(ZONES))
    nodes = "".join(f'<div class="node" id="{i}" style="left:{x}mm;top:{y}mm;--z:{ZCOL[z]}"><span class="nb">CH {n}</span><span class="nt">{t}</span><div class="ne">{e}</div><div class="na">{a}</div></div>'
                    for (i, n, t, e, a, x, y, z) in COURSE_NODES)
    edges = [[e[0], e[1], e[2], e[3], e[4], e[5]] for e in EDGES]
    legend = "".join(f'<div><span class="n">{CIRC[i]}</span><span>{e[6]}</span><span class="ar">{ar(e[7])}</span></div>' for i, e in enumerate(EDGES))
    tips = (f'<div style="--z:{ZCOL[0]}"><b>How to use the maps.</b> Cover a branch card, rebuild it from memory on paper, then uncover and compare. A branch you cannot rebuild is tomorrow\'s first task.<span class="a">غطِّ الفرع، اكتبه من الذاكرة، ثم قارن.</span></div>'
            f'<div style="--z:{ZCOL[1]}"><b>Order that saves time.</b> Ch 6 → 7 → 8 → 10 first (not on the midterm, heavy on the final), then 5, then 1–4 as a fast pass.<span class="a">ابدأ بالفصول التي لم تدخل الميدتيرم.</span></div>'
            f'<div style="--z:{ZCOL[2]}"><b>Read the arrows.</b> Every arrow is a formula you do not need to memorise twice: learn the source, and the target follows.<span class="a">كل سهم = قانون تحفظه مرة واحدة فقط.</span></div>')
    return f'''<section class="page" style="--acc:#1e293b;--accw:#eef1f5">
<div class="hd"><span class="badge">MAP 0</span><h1>STAT 2101 · The whole course on one page</h1><span class="art">خريطة المقرر كاملًا: كيف ترتبط الفصول</span><span class="meta">Mind map 0/9</span></div>
<div class="cmap" data-edges='{json.dumps(edges)}'><svg class="wires"></svg>{zones}{nodes}</div>
<div class="legend">{legend}</div>
<div class="tip3">{tips}</div>
<div class="foot"><span>STAT 2101 · Final review · File 05 · Mind maps</span><span>Pages 1–9: one map per chapter</span></div>
</section>'''


if __name__ == "__main__":
    pages = [course_page()] + [chapter_page(k, ch, len(CH)) for k, ch in enumerate(CH)]
    doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>STAT 2101 Mind Maps</title>{FONTS}<style>{CSS}</style><script>{JS}</script></head><body>{"".join(pages)}</body></html>'
    os.makedirs("/home/user/STAT2101/Final-Review/html", exist_ok=True)
    open("/home/user/STAT2101/Final-Review/html/05-Mind-Maps.html", "w", encoding="utf-8").write(doc)
    print("pages", len(pages))
