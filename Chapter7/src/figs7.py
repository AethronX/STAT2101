"""All Chapter 7 diagrams, drawn to scale from the lecture numbers."""
import math, random, sys, os
sys.path.insert(0, "/home/user/STAT2101/Chapter3/src")
from ch3lib import *
from calc7 import *
import ch3lib
# widen the Arabic-caption LTR isolation so Greek letters, hats and inequality signs stay with their run
ch3lib._RUN = __import__("re").compile(r"[A-Za-z0-9(σμ√αp̂x̄][A-Za-z0-9(){}|=+−×÷/!ᶜ∩∪≈.,%σμα̂̄√²³±·≤≥\- ]*[A-Za-z0-9(){}|!ᶜ%²³̂̄]")

def zs(base="z", s="α/2"):
    return f'{base}<tspan dy="4" font-size="9">{s}</tspan><tspan dy="-4"></tspan>'

def npdf(x, m, s):
    return math.exp(-0.5 * ((x - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))

def curve(sx, sy, fn, a, b, k=160):
    return [(sx(a + (b - a) * i / k), sy(fn(a + (b - a) * i / k))) for i in range(k + 1)]

def area(sx, sy, fn, a, b, base, k=80):
    pts = curve(sx, sy, fn, a, b, k)
    return [(sx(a), base)] + pts + [(sx(b), base)]

def build():
    F = {}

    # ------------------------------------------------ bridge: X vs X-bar (proofreaders, Ex 24)
    m, s, n = 36.2, 3.7, 15
    se = s / math.sqrt(n)
    sx = scale(26, 46.4, 40, 640)
    pk = npdf(m, m, se)
    sy = lambda v: 200 - v / pk * 160
    g = axis(sx, 26, 46.4, 200, range(26, 47, 2))
    g += [PG(area(sx, sy, lambda x: npdf(x, m, se), 36, 37.5, 200), "wash2"),
          PG(area(sx, sy, lambda x: npdf(x, m, s), 36, 37.5, 200), "wash1"),
          P(curve(sx, sy, lambda x: npdf(x, m, s), 26, 46.4), "ln s1 thick"),
          P(curve(sx, sy, lambda x: npdf(x, m, se), 31, 41.4), "ln s2 thick"),
          L(sx(36), 30, sx(36), 200, "ln-soft dash"), L(sx(37.5), 30, sx(37.5), 200, "ln-soft dash"),
          T(sx(36) - 4, 26, "36", "m", "end"), T(sx(37.5) + 4, 26, "37.5", "m", "start"),
          T(sx(40.6), 64, "x̄ for n = 15: σx̄ = 3.7/√15 = 0.955", "sm b t2", "start"),
          T(sx(40.6), 82, "P(36 &lt; x̄ &lt; 37.5) = 0.4963", "sm b t2", "start"),
          T(sx(41.6), 166, "one proofreader: σ = 3.7", "sm b t1", "start"),
          T(sx(41.6), 184, "P(36 &lt; X &lt; 37.5) = 0.1567", "sm b t1", "start"),
          T(sx(36.2), 236, "μ = 36.2", "m b")]
    F["bridge_clt"] = fig(680, 244, "\n".join(g),
        "Two normal curves with the same centre 36.2: a wide one for single ages and a tall narrow one for means of 15 ages; the band 36 to 37.5 holds far more area under the narrow curve",
        "Chapter 6 review, Exercise 24 to scale. Both curves are centred at μ = 36.2, but the sample mean of 15 ages has standard error 0.955 instead of 3.7, so the same band 36–37.5 captures 0.4963 of the means and only 0.1567 of single ages. This narrowing is the reason a confidence interval works.",
        "مراجعة الفصل السادس (تمرين 24) مرسومة بمقياس حقيقي: المنحنيان مركزهما μ = 36.2، لكن متوسط 15 عمرًا انحرافه المعياري 0.955 بدل 3.7، لذلك الفترة نفسها 36–37.5 تحتوي 0.4963 من المتوسطات و 0.1567 فقط من الأعمار المفردة. هذا التضيّق هو أساس فترة الثقة.")

    # ------------------------------------------------ bridge: normal approximation to binomial (Ex 16)
    n2, p2 = 150, 0.289
    mu2, sd2 = n2 * p2, math.sqrt(n2 * p2 * (1 - p2))
    sx = scale(26.5, 61.5, 40, 640)
    pk = npdf(mu2, mu2, sd2)
    sy = lambda v: 190 - v / pk * 150
    g = axis(sx, 26.5, 61.5, 190, range(28, 62, 4))
    for k in range(27, 62):
        pk_ = math.comb(n2, k) * p2 ** k * (1 - p2) ** (n2 - k)
        cls = "wash2 ln s2" if k >= 51 else "bg ln-soft"
        g.append(R(sx(k - 0.5), sy(pk_), sx(k + 0.5) - sx(k - 0.5), 190 - sy(pk_), cls))
    g += [PG(area(sx, sy, lambda x: npdf(x, mu2, sd2), 50.5, 61.5, 190), "washA"),
          P(curve(sx, sy, lambda x: npdf(x, mu2, sd2), 26.5, 61.5), "ln sA thick"),
          L(sx(50.5), 34, sx(50.5), 190, "ln sA dash"), T(sx(50.5) + 4, 32, "50.5 (continuity correction)", "sm b tA", "start"),
          T(sx(mu2), 226, "μ = np = 43.35", "m b"), T(sx(30), 60, "σ = √(npq) = 5.55", "m", "start"),
          T(sx(56), 96, "X &gt; 50 means 51, 52, …", "sm b t2", "middle"),
          T(sx(56), 112, "P ≈ P(Z &gt; 1.29) = 0.0985", "sm b tA", "middle")]
    F["bridge_binom"] = fig(680, 234, "\n".join(g),
        "Binomial bars for the number of non-students in 150 people with a normal curve over them; bars from 51 up are shaded and the curve area is shaded from 50.5",
        "Chapter 6 review, Exercise 16 to scale. X = non-students in 150, with p = 1 − 0.711 = 0.289. \"More than 50\" starts at the bar for 51, whose left edge is 50.5, so the textbook uses 50.5 (continuity correction).",
        "مراجعة الفصل السادس (تمرين 16): X عدد غير الطلاب في 150 شخصًا و p = 1 − 0.711 = 0.289. «أكثر من 50» تبدأ من العمود 51 وحافته اليسرى 50.5، لذلك يستخدم الكتاب 50.5 (تصحيح الاستمرارية).")

    # ------------------------------------------------ estimation tree
    u = "es"
    g = [R(250, 14, 180, 40, "washA ln sA", 5), T(340, 39, "Estimation", "b tA"),
         L(340, 54, 340, 70, "ln"), L(160, 70, 520, 70, "ln"), L(160, 70, 160, 84, "ln"), L(520, 70, 520, 84, "ln"),
         R(50, 84, 220, 40, "wash1 ln s1", 5), T(160, 109, "Point estimate", "b t1"),
         R(410, 84, 220, 40, "wash2 ln s2", 5), T(520, 109, "Interval estimate", "b t2"),
         T(160, 148, "μ̂ = x̄   ·   p̂ = X/n", "b"),
         T(160, 170, "one number, e.g. 57 years", "sm soft"),
         T(160, 190, "no measure of how close it is", "sm soft"),
         T(520, 148, "x̄ − E &lt; μ &lt; x̄ + E", "m b"),
         T(520, 170, "a range, e.g. 40 to 80 years", "sm soft"),
         T(520, 190, "+ a confidence level (95%)", "sm soft")]
    F["estimation"] = fig(680, 204, "\n".join(g),
        "Tree: estimation splits into a point estimate, a single number, and an interval estimate, a range with a confidence level",
        "A point estimate is one number (the sample mean 57 years for the town's residents). An interval estimate gives a range and says how confident we are that it contains the parameter. It may or may not contain the parameter.",
        "التقدير نوعان: تقدير نقطي (رقم واحد مثل 57 سنة) وتقدير بفترة (مدى مثل 40 إلى 80 سنة مع مستوى ثقة 95%). فترة الثقة قد تحتوي المعلمة وقد لا تحتويها.")

    # ------------------------------------------------ 95% picture with alpha/2 tails
    sx = scale(-3.4, 3.4, 40, 640)
    pk = npdf(0, 0, 1)
    sy = lambda v: 200 - v / pk * 165
    fz = lambda x: npdf(x, 0, 1)
    g = [PG(area(sx, sy, fz, -1.96, 1.96, 200), "wash2"),
         PG(area(sx, sy, fz, -3.4, -1.96, 200), "washA"), PG(area(sx, sy, fz, 1.96, 3.4, 200), "washA"),
         P(curve(sx, sy, fz, -3.4, 3.4), "ln thick")]
    g += axis(sx, -3.4, 3.4, 200, [-3, -1.96, 0, 1.96, 3], lambda v: f"{v:g}".replace("-", "−"))
    g += [L(sx(-1.96), sy(fz(1.96)) - 4, sx(-1.96), 200, "ln sA"), L(sx(1.96), sy(fz(1.96)) - 4, sx(1.96), 200, "ln sA"),
          T(sx(0), 130, "1 − α = 0.95", "big t2"), T(sx(0), 152, "confidence level", "sm soft"),
          T(sx(-2.55), 150, "α/2 = 0.025", "m b tA"), T(sx(2.55), 150, "α/2 = 0.025", "m b tA"),
          T(sx(-1.96), 240, "−" + zs(), "sm b tA"), T(sx(1.96), 240, "+" + zs(), "sm b tA"),
          T(sx(-1.96), 256, "area to the left 0.025", "sm soft"), T(sx(1.96), 256, "area to the left 0.975", "sm soft")]
    F["ci95"] = fig(680, 264, "\n".join(g),
        "Standard normal curve with the middle 95 percent shaded between minus 1.96 and 1.96 and 0.025 in each tail",
        "The middle 1 − α of the standard normal curve lies between −z<sub>α/2</sub> and +z<sub>α/2</sub>; each tail holds α/2. For 95%: α = 0.05, α/2 = 0.025, and the cumulative area up to +z is 0.975, which Table E gives at z = 1.96.",
        "الوسط 1 − α من المنحنى الطبيعي المعياري يقع بين −z و +z، وفي كل ذيل α/2. عند 95%: α = 0.05 و α/2 = 0.025، والمساحة التراكمية حتى z الموجبة 0.975 وهي عند z = 1.96 في الجدول E.")

    # ------------------------------------------------ the three standard z values
    g = []
    for i, (cl, z) in enumerate(((90, 1.65), (95, 1.96), (99, 2.58))):
        ox = 20 + i * 220
        sx = scale(-3.3, 3.3, ox, ox + 200)
        sy = lambda v: 130 - v / pk * 100
        tone = "123"[i]
        g += [PG(area(sx, sy, fz, -z, z, 130), f"wash{tone}"), P(curve(sx, sy, fz, -3.3, 3.3), "ln"),
              L(ox, 130, ox + 200, 130, "ln"), L(sx(-z), 130, sx(-z), 135, "ln"), L(sx(z), 130, sx(z), 135, "ln"),
              T(sx(-z), 150, f"−{z}", "m"), T(sx(z), 150, f"{z}", "m"),
              T(sx(0), 22, f"{cl}%", f"b t{tone}"), T(sx(0), 112, f"{cl / 100:.2f}", "m b"),
              T(ox + 4, 112, f"{(100 - cl) / 200:g}", "sm soft", "start"), T(ox + 196, 112, f"{(100 - cl) / 200:g}", "sm soft", "end"),
              T(sx(0), 172, zs() + f" = {z}", f"m b t{tone}")]
    F["zvalues"] = fig(680, 182, "\n".join(g),
        "Three normal curves: 90 percent between plus and minus 1.65, 95 percent between plus and minus 1.96, 99 percent between plus and minus 2.58",
        "The three values to know by heart. More confidence needs a wider slice of the curve, so a larger z and a wider interval.",
        "القيم الثلاث التي يجب حفظها: 90% ← 1.65، 95% ← 1.96، 99% ← 2.58. كلما زادت الثقة زادت z واتسعت الفترة.")

    # ------------------------------------------------ anatomy of the interval: Example 7-1
    r = ci_z(54, 6, 50, 95)
    sx = scale(51.5, 56.5, 60, 620)
    g = axis(sx, 51.5, 56.5, 120, [52, 53, 54, 55, 56])
    g += [L(sx(r["lo"]), 74, sx(r["hi"]), 74, "ln s2 thick"),
          L(sx(r["lo"]), 64, sx(r["lo"]), 84, "ln s2 thick"), L(sx(r["hi"]), 64, sx(r["hi"]), 84, "ln s2 thick"),
          C(sx(54), 74, 6, "f1"), T(sx(54), 52, "x̄ = 54 (point estimate)", "sm b t1"),
          T(sx(r["lo"]), 100, f"LCL {r['lo']:.1f}", "m b t2"), T(sx(r["hi"]), 100, f"UCL {r['hi']:.1f}", "m b t2")]
    g += bracket(sx(r["lo"]), sx(54), 30, f"E = {r['E']:.1f}", "sm b tA", True) + bracket(sx(54), sx(r["hi"]), 30, f"E = {r['E']:.1f}", "sm b tA", True)
    g += [T(340, 164, "E = " + zs() + " · σ/√n = 1.96 × 6/√50 = 1.96 × 0.849 = 1.66", "m"),
          T(120, 186, "width = UCL − LCL = 2E", "sm soft"), T(340, 186, "x̄ = (LCL + UCL)/2", "sm soft"), T(560, 186, "E = (UCL − LCL)/2", "sm soft")]
    F["anatomy"] = fig(680, 194, "\n".join(g),
        "Number line from 51.5 to 56.5 with the interval from 52.3 to 55.7 drawn around the point estimate 54, each half labelled E equals 1.7",
        "Example 7-1 to scale. The interval is the point estimate plus and minus the margin of error E. Because it is symmetric, the midpoint of any z or t interval gives x̄ back, and half its width gives E: a favourite reverse question.",
        "مثال 7-1 بمقياس حقيقي: الفترة = التقدير النقطي ± هامش الخطأ E. ولأنها متماثلة فإن منتصفها يعطي x̄ ونصف طولها يعطي E، وهذا سؤال عكسي شائع.")

    # ------------------------------------------------ many intervals (meaning of 95%)
    rng = random.Random(7)
    mu, sig, nn = 50.0, 10.0, 25
    E = 1.96 * sig / math.sqrt(nn)
    means = []
    while len(means) < 20:
        xb = rng.gauss(mu, sig / math.sqrt(nn))
        means.append(xb)
    miss = [abs(x - mu) > E for x in means]
    # make exactly one miss, as 19/20 = 95%
    if sum(miss) != 1:
        k = 12
        means = [mu + (x - mu) * 0.8 if abs(x - mu) > E * 0.95 else x for x in means]
        means[k] = mu + E * 1.18
        miss = [abs(x - mu) > E for x in means]
    sx = scale(mu - 3.4 * E / 1.96 * 1.96 / 1.4, mu + 3.4 * E / 1.96 * 1.96 / 1.4, 60, 620)
    sx = scale(mu - 2.4 * E, mu + 2.4 * E, 60, 620)
    g = [L(sx(mu), 14, sx(mu), 266, "ln s3 thick"), T(sx(mu), 284, "μ (fixed, unknown)", "sm b t3")]
    for i, (xb, ms) in enumerate(zip(means, miss)):
        y = 22 + i * 12
        cls = "ln sA thick" if ms else "ln s2"
        g += [L(sx(xb - E), y, sx(xb + E), y, cls), L(sx(xb - E), y - 3, sx(xb - E), y + 3, cls), L(sx(xb + E), y - 3, sx(xb + E), y + 3, cls),
              C(sx(xb), y, 2.6, "fA" if ms else "f1")]
        if ms:
            g.append(T(sx(xb + E) + 8, y + 4, "misses μ", "sm b tA", "start"))
    g += [T(640, 250, f"{20 - sum(miss)} of 20 intervals", "sm b t2", "end"), T(640, 266, "contain μ", "sm b t2", "end")]
    F["many"] = fig(680, 292, "\n".join(g),
        "Twenty horizontal 95 percent confidence intervals from twenty samples; nineteen cross the vertical line at mu and one misses it",
        "What \"95% confidence\" means. μ does not move; the samples do. Repeat the sampling many times and about 95% of the intervals built this way contain μ; the one in red is a sample that landed far out. Any single interval either contains μ or it does not.",
        "معنى «ثقة 95%»: المعلمة μ ثابتة والعينات هي التي تتغير. لو كررنا أخذ العينات مرات كثيرة فحوالي 95% من الفترات تحتوي μ. والفترة الواحدة إما أن تحتويها أو لا، لذلك لا نقول «احتمال 95% أن μ داخل هذه الفترة».")

    # ------------------------------------------------ confidence level vs width (Example 7-1 data)
    sx = scale(51.2, 56.8, 140, 540)
    g = axis(sx, 51.2, 56.8, 136, [52, 53, 54, 55, 56])
    for i, (cl, tone) in enumerate(((90, "1"), (95, "2"), (99, "3"))):
        r = ci_z(54, 6, 50, cl); y = 30 + i * 34
        g += [L(sx(r["lo"]), y, sx(r["hi"]), y, f"ln s{tone} thick"), L(sx(r["lo"]), y - 6, sx(r["lo"]), y + 6, f"ln s{tone} thick"),
              L(sx(r["hi"]), y - 6, sx(r["hi"]), y + 6, f"ln s{tone} thick"), C(sx(54), y, 3.5, f"f{tone}"),
              T(130, y + 4, f"{cl}%  z = {r['z']}", f"m b t{tone}", "end"),
              T(sx(r["hi"]) + 8, y + 4, f"{r['lo']:.2f} to {r['hi']:.2f}   width {2 * r['E']:.2f}", "sm", "start")]
    F["levels"] = fig(680, 160, "\n".join(g),
        "Three intervals for the Aveo data at 90, 95 and 99 percent confidence, each wider than the last, all centred at 54",
        "Same sample (x̄ = 54, σ = 6, n = 50), three confidence levels, drawn to scale. Higher confidence buys a wider, less precise interval; the centre never moves.",
        "العينة نفسها بثلاثة مستويات ثقة: كلما زادت الثقة اتسعت الفترة وقلّت الدقة، والمركز x̄ = 54 لا يتغير.")

    # ------------------------------------------------ sample size vs margin of error
    sx = scale(0, 210, 70, 640)
    sy = scale(0, 4.2, 200, 20)
    fE = lambda n: 1.96 * 6 / math.sqrt(n)
    g = axis(sx, 0, 210, 200, range(0, 211, 25))
    g += [L(70, 200, 70, 20, "ln")]
    for v in (0, 1, 2, 3, 4):
        g += [L(65, sy(v), 70, sy(v), "ln"), T(60, sy(v) + 4, f"{v}", "m soft", "end"), L(70, sy(v), 640, sy(v), "ln-soft dash")]
    g += [P([(sx(n), sy(fE(n))) for n in range(9, 211)], "ln s2 thick")]
    for nn_, lab in ((50, "n = 50 → E = 1.66"), (200, "n = 200 → E = 0.83")):
        g += [C(sx(nn_), sy(fE(nn_)), 4.5, "fA"), T(sx(nn_) + (8 if nn_ == 50 else -8), sy(fE(nn_)) + 16, lab, "sm b tA", "start" if nn_ == 50 else "end")]
    g += [T(355, 236, "sample size n", "sm b"), T(24, 110, "E", "m b", "middle"),
          T(360, 46, "4 times the sample → half the error", "sm b t2", "start"), T(360, 62, "E = 1.96 × 6/√n", "m t2", "start")]
    F["n_vs_e"] = fig(680, 244, "\n".join(g),
        "Curve of the margin of error against sample size, falling quickly at first then flattening; n 50 gives 1.66 and n 200 gives 0.83",
        "E shrinks with √n, not with n. Quadrupling the sample (50 → 200) only halves E (1.66 → 0.83). This is why the sample-size formula squares the ratio.",
        "هامش الخطأ يتناسب عكسيًا مع √n وليس مع n. مضاعفة العينة أربع مرات (50 ← 200) تُنصّف E فقط (1.66 ← 0.83)، ولهذا يوجد تربيع في قانون حجم العينة.")

    # ------------------------------------------------ t vs z
    sx = scale(-4, 4, 40, 640)
    pk = npdf(0, 0, 1)
    sy = lambda v: 200 - v / pk * 165
    g = axis(sx, -4, 4, 200, range(-4, 5), lambda v: f"{v:g}".replace("-", "−"))
    g += [P(curve(sx, sy, lambda x: tpdf(x, 2), -4, 4), "ln s3 dash"),
          P(curve(sx, sy, lambda x: tpdf(x, 5), -4, 4), "ln s2 thick dash"),
          P(curve(sx, sy, lambda x: tpdf(x, 20), -4, 4), "ln s1"),
          P(curve(sx, sy, fz, -4, 4), "ln thick"),
          T(sx(1.05), sy(fz(0)) - 6, "z (standard normal)", "sm b", "start"),
          T(sx(2.3), 120, "t, d.f. = 20", "sm b t1", "start"), T(sx(2.3), 138, "t, d.f. = 5", "sm b t2", "start"),
          T(sx(2.3), 156, "t, d.f. = 2", "sm b t3", "start"),
          T(sx(-3.9), 160, "fatter tails", "sm b tA", "start"), T(sx(-3.9), 176, "= larger critical value", "sm tA", "start")]
    F["t_vs_z"] = fig(680, 230, "\n".join(g),
        "Standard normal curve and three t curves with 2, 5 and 20 degrees of freedom; the t curves are lower in the middle and higher in the tails, approaching z as degrees of freedom grow",
        "Drawn from the exact density functions. Every t curve is bell-shaped, symmetric about 0 and lower in the middle than z, with fatter tails; as d.f. grows it closes in on z. At d.f. = 20 it is already close.",
        "مرسومة من دوال الكثافة الدقيقة: منحنى t جرسي ومتماثل حول الصفر، أقل ارتفاعًا في الوسط من z وأذياله أثقل، وكلما زادت درجات الحرية اقترب من z.")

    # ------------------------------------------------ z interval vs t interval, same numbers (Example 7-6)
    rz, rt = ci_z(42, 8, 12, 95), ci_t(42, 8, 12, 95)
    sx = scale(35, 49, 150, 640)
    g = axis(sx, 35, 49, 110, range(35, 50))
    for i, (r, lab, tone) in enumerate(((rz, f"if σ = 8 known: z = 1.96", "1"), (rt, f"s = 8 (σ unknown): t = {rt['t']}", "2"))):
        y = 36 + i * 36
        g += [L(sx(r["lo"]), y, sx(r["hi"]), y, f"ln s{tone} thick"), L(sx(r["lo"]), y - 6, sx(r["lo"]), y + 6, f"ln s{tone} thick"),
              L(sx(r["hi"]), y - 6, sx(r["hi"]), y + 6, f"ln s{tone} thick"), C(sx(42), y, 3.5, f"f{tone}"),
              T(140, y + 4, lab, f"sm b t{tone}", "end"),
              T(sx(r["hi"]) + 6, y + 4, f"{r['lo']:.2f} to {r['hi']:.2f}", "m", "start")]
    F["zt_width"] = fig(680, 136, "\n".join(g),
        "Two intervals around 42: the z interval from 37.47 to 46.53 and the wider t interval from 36.92 to 47.08",
        "Example 7-6 numbers (x̄ = 42, n = 12). Using s instead of σ adds uncertainty, and t = 2.201 is larger than 1.96, so the t interval is wider.",
        "أرقام مثال 7-6: عندما نستخدم s بدل σ يزيد عدم اليقين، و t = 2.201 أكبر من 1.96، لذلك تكون فترة t أعرض.")

    # ------------------------------------------------ decision flowchart
    u = "fl"
    g = [R(240, 10, 200, 36, "washA ln sA", 5), T(340, 33, "What is estimated?", "b tA"),
         AR(300, 46, 170, 76, u), AR(380, 46, 510, 76, u),
         T(212, 62, "mean μ", "sm b", "end"), T(468, 62, "proportion p", "sm b", "start"),
         R(70, 78, 200, 36, "bg ln", 5), T(170, 101, "Is σ known?", "b"),
         AR(130, 114, 80, 150, u), AR(210, 114, 260, 150, u), T(92, 134, "yes", "sm b", "end"), T(248, 134, "no", "sm b", "start"),
         R(10, 152, 140, 76, "wash1 ln s1", 5), T(80, 172, "z interval", "b t1"), T(80, 192, "x̄ ± z·σ/√n", "m"), T(80, 212, "Section 7-1", "sm soft"),
         R(190, 152, 150, 76, "wash2 ln s2", 5), T(265, 172, "t interval", "b t2"), T(265, 192, "x̄ ± t·s/√n", "m"), T(265, 212, "d.f. = n − 1 · 7-2", "sm soft"),
         R(420, 78, 230, 150, "wash3 ln s3", 5), T(535, 100, "z interval for p", "b t3"),
         T(535, 124, "p̂ ± z·√(p̂q̂/n)", "m"), T(535, 148, "p̂ = X/n,  q̂ = 1 − p̂", "m"),
         T(535, 172, "check np̂ ≥ 5 and nq̂ ≥ 5", "sm"), T(535, 192, "Section 7-3", "sm soft"),
         T(175, 252, "* if n &lt; 30 the population must be normally distributed", "sm soft")]
    F["flow"] = fig(680, 262, "\n".join(g),
        "Flowchart: a mean with sigma known uses z, a mean with sigma unknown uses t with n minus 1 degrees of freedom, a proportion uses z with p hat q hat over n",
        "The first decision in every Chapter 7 question. Look for the word that tells you which: \"population standard deviation\" (σ known) versus \"sample standard deviation\" or raw data (σ unknown, t).",
        "أول قرار في كل سؤال: هل المطلوب متوسط أم نسبة؟ وإذا كان متوسطًا: هل σ للمجتمع معلومة (z) أم لدينا s للعينة فقط أو بيانات خام (t بدرجات حرية n − 1)؟")

    # ------------------------------------------------ p(1-p) curve
    sx = scale(0, 1, 70, 630)
    sy = scale(0, 0.27, 200, 24)
    g = axis(sx, 0, 1, 200, [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1])
    g += [L(70, 200, 70, 24, "ln")]
    for v in (0, 0.05, 0.1, 0.15, 0.2, 0.25):
        g += [L(65, sy(v), 70, sy(v), "ln"), T(60, sy(v) + 4, f"{v:g}", "m soft", "end")]
    g += [P([(sx(i / 200), sy(i / 200 * (1 - i / 200))) for i in range(201)], "ln s3 thick")]
    for pv, lab in ((0.5, "0.5 × 0.5 = 0.25 (largest)"), (0.4, "0.4 × 0.6 = 0.24"), (0.2, "0.2 × 0.8 = 0.16")):
        g += [C(sx(pv), sy(pv * (1 - pv)), 4.5, "fA"), L(sx(pv), sy(pv * (1 - pv)), sx(pv), 200, "ln-soft dash")]
        if pv == 0.5: g.append(T(sx(pv), sy(0.25) - 10, lab, "sm b tA"))
        elif pv == 0.4: g.append(T(sx(pv) - 8, sy(0.24) + 4, lab, "sm b tA", "end"))
        else: g.append(T(sx(pv) + 8, sy(0.16) + 4, lab, "sm b tA", "start"))
    g += [T(350, 236, "p̂", "m b"), T(22, 60, "p̂q̂", "m b")]
    F["pq"] = fig(680, 244, "\n".join(g),
        "Parabola of p hat times q hat against p hat, peaking at 0.25 when p hat is 0.5; marked points 0.24 at 0.4 and 0.16 at 0.2",
        "Why p̂ = 0.5 is used when no estimate exists: p̂q̂ is largest at 0.5, so it gives the largest (safest) sample size. Example 7-11 (p̂ = 0.4) needs 2305; Example 7-12 (no estimate) needs 2401.",
        "لماذا نستخدم p̂ = 0.5 عند عدم وجود تقدير سابق؟ لأن p̂q̂ تكون أكبر ما يمكن (0.25) عند 0.5، فتعطي أكبر حجم عينة وأكثره أمانًا: 2305 في مثال 7-11 مقابل 2401 في مثال 7-12.")

    # ------------------------------------------------ p-hat bar (Example 7-8)
    sx = scale(0, 150, 40, 640)
    g = [R(sx(0), 40, sx(45) - sx(0), 40, "wash3 ln s3"), R(sx(45), 40, sx(150) - sx(45), 40, "bg ln"),
         T((sx(0) + sx(45)) / 2, 65, "X = 45", "m b t3"), T((sx(45) + sx(150)) / 2, 65, "n − X = 105", "m b")]
    g += axis(sx, 0, 150, 80, [0, 45, 150])
    g += [T((sx(0) + sx(45)) / 2, 28, "p̂ = 45/150 = 0.30", "sm b t3"), T((sx(45) + sx(150)) / 2, 28, "q̂ = 105/150 = 0.70", "sm b"),
          T(340, 124, "no self-protection action   |   some self-defence action", "sm soft")]
    F["phat"] = fig(680, 134, "\n".join(g),
        "A bar of 150 victims split to scale into 45, 30 percent, and 105, 70 percent",
        "Example 7-8 to scale: X counts the units with the characteristic (\"successes\"). p̂ and q̂ always add to 1.",
        "مثال 7-8: X عدد الذين لديهم الصفة المطلوبة («النجاح»). p̂ و q̂ مجموعهما دائمًا 1.")

    # ------------------------------------------------ proportion interval (Example 7-9)
    r = ci_p(0, 1404, 90, phat=0.23)
    sx = scale(0.19, 0.27, 60, 620)
    g = axis(sx, 0.19, 0.27, 100, [0.19, 0.20, 0.21, 0.22, 0.23, 0.24, 0.25, 0.26, 0.27], lambda v: f"{v:.2f}")
    g += [L(sx(r["lo"]), 56, sx(r["hi"]), 56, "ln s3 thick"), L(sx(r["lo"]), 46, sx(r["lo"]), 66, "ln s3 thick"),
          L(sx(r["hi"]), 46, sx(r["hi"]), 66, "ln s3 thick"), C(sx(0.23), 56, 5, "f3"),
          T(sx(0.23), 36, "p̂ = 323/1404 = 0.23", "sm b t3"),
          T(sx(r["lo"]), 84, f"{r['lo']:.3f}", "m b"), T(sx(r["hi"]), 84, f"{r['hi']:.3f}", "m b"),
          T(340, 144, "E = 1.65 × √(0.23 × 0.77 / 1404) = 1.65 × 0.01123 = 0.019", "m")]
    F["ci79"] = fig(680, 156, "\n".join(g),
        "Number line from 0.19 to 0.27 with the 90 percent interval 0.211 to 0.249 around 0.23",
        "Example 7-9 to scale: 21.1% &lt; p &lt; 24.9%. A large n (1404) makes the interval narrow even at 90%.",
        "مثال 7-9: النسبة الحقيقية بين 21.1% و 24.9% بثقة 90%. حجم العينة الكبير (1404) يجعل الفترة ضيقة.")
    return F

if __name__ == "__main__":
    F = build(); print(len(F), sorted(F))

import re as _re
_G = _re.compile(r"(x̄|p̂|q̂|μ̂|[μσα])")
def keep_case(html):
    """Wrap Greek letters and hatted symbols so uppercase headings cannot turn μ into M or x̄ into X̄. SVG blocks are left alone."""
    parts = _re.split(r"(<svg.*?</svg>|<title>.*?</title>|<style.*?</style>)", html, flags=_re.S)
    return "".join(p if p.startswith(("<svg", "<title", "<style")) else _G.sub(r'<span class="g">\1</span>', p) for p in parts)
