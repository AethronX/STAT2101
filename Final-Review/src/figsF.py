"""Diagrams for the final-review set (formula map, probability playbook, Ch 6-7-8 guide)."""
import math, sys
sys.path.insert(0, "/home/user/STAT2101/Chapter3/src"); sys.path.insert(0, "/home/user/STAT2101/Chapter5/src")
sys.path.insert(0, "/home/user/STAT2101/Final-Review/src")
import figs5  # bidi patch + keep_case
from ch3lib import *
from calcF import scenario

def pdf(z): return math.exp(-z * z / 2) / math.sqrt(2 * math.pi)

def curve(x0, x1, base, h, lo=-3.4, hi=3.4):
    """map z in [lo, hi] onto x0..x1; returns (sx, sy, path of the curve)"""
    sx = scale(lo, hi, x0, x1); sy = lambda z: base - pdf(z) / pdf(0) * h
    pts = [(sx(lo + (hi - lo) * i / 120), sy(lo + (hi - lo) * i / 120)) for i in range(121)]
    return sx, sy, P(pts, "ln thick")

def shade(sx, sy, base, a, b, cls):
    n = 40; pts = [(sx(a), base)] + [(sx(a + (b - a) * i / n), sy(a + (b - a) * i / n)) for i in range(n + 1)] + [(sx(b), base)]
    return PG(pts, cls)

def box(x, y, w, h, tone, l1, l2="", l3=""):
    g = [R(x, y, w, h, f"wash{tone} ln s{tone}", 5), T(x + w / 2, y + (17 if l2 else h / 2 + 4), l1, f"sm b t{tone}")]
    if l2: g.append(T(x + w / 2, y + 32, l2, "sm"))
    if l3: g.append(T(x + w / 2, y + 46, l3, "sm soft"))
    return g

def build():
    F = {}
    S = scenario()

    # ---------------------------------------------------------------- formula family map
    g = [arrow_defs("fm")]
    rows = [("1", "THE z FAMILY: (value − centre) / spread", [("Ch 3", "z = (X − x̄)/s", "position in data"), ("Ch 6-1", "z = (X − μ)/σ", "one value"),
             ("Ch 6-3", "z = (x̄ − μ)/(σ/√n)", "a sample mean"), ("Ch 7-1", "x̄ ± z·σ/√n", "interval for μ"), ("Ch 8-2", "z = (x̄ − μ₀)/(σ/√n)", "test of μ")]),
            ("2", "THE t FAMILY: σ unknown → s and d.f.", [("Ch 3", "s = √[Σ(X − x̄)²/(n − 1)]", "sample SD"), ("Ch 7-2", "x̄ ± t·s/√n", "d.f. = n − 1"),
             ("Ch 8-3", "t = (x̄ − μ₀)/(s/√n)", "d.f. = n − 1"), ("Ch 10", "t = r√[(n − 2)/(1 − r²)]", "d.f. = n − 2")]),
            ("3", "THE PROPORTION FAMILY: counts of successes", [("Ch 4", "P(E) = n(E)/n(S)", "one event"), ("Ch 5-3", "μ = np, σ = √(npq)", "binomial X"),
             ("Ch 6-4", "z = (X ± 0.5 − np)/√(npq)", "normal approx."), ("Ch 7-3", "p̂ ± z√(p̂q̂/n)", "interval for p"), ("Ch 8-4", "z = (p̂ − p)/√(pq/n)", "test of p")]),
            ("4", "THE VARIANCE FAMILY: average squared distance", [("Ch 3", "s² = Σ(X − x̄)²/(n − 1)", "data"), ("Ch 5-2", "σ² = ΣX²P(X) − μ²", "table of X, P"),
             ("Ch 5-3", "σ² = npq", "binomial"), ("Ch 6-3", "σ²/n → σ/√n", "standard error"), ("Ch 10", "r² = explained/total", "regression")])]
    y = 8
    for tone, title, cells in rows:
        g.append(T(10, y + 12, title, f"sm b t{tone}", "start"))
        w = 148; gap = 14; x = 10
        for i, (ch, fx, note) in enumerate(cells):
            g += [R(x, y + 20, w, 52, f"wash{tone} ln s{tone}", 5), T(x + w / 2, y + 35, ch, f"sm b t{tone}"), T(x + w / 2, y + 52, fx, "sm b"), T(x + w / 2, y + 66, note, "sm soft")]
            if i < len(cells) - 1: g.append(AR(x + w + 1, y + 46, x + w + gap - 1, y + 46, "fm", "ln"))
            x += w + gap
        y += 88
    F["fam"] = fig(820, y, "\n".join(g),
        "Four formula families across the course: z, t, proportion and variance, each shown as a chain of chapters",
        "Four families carry almost every formula in the course. Each arrow is the same idea used one chapter later: learn the first box of a row and the rest follow.",
        "أربع عائلات تحمل تقريبًا كل قوانين المقرر. كل سهم هو نفس الفكرة في فصل لاحق: احفظ أول مربع في الصف والباقي يتبعه.")

    # ---------------------------------------------------------------- Ch 6/7/8 decision flow
    g = [arrow_defs("df")]
    g += box(260, 6, 300, 40, "A", "Read the LAST sentence of the question", "what is being asked for?")
    g += [L(410, 46, 410, 60, "ln"), L(140, 60, 680, 60, "ln")]
    for x in (140, 410, 680): g.append(AR(x, 60, x, 76, "df"))
    g += box(20, 78, 240, 56, "1", "\"find the probability\"", "\"what percent / how many\"", "\"find the value / cut-off\"")
    g += box(290, 78, 240, 56, "2", "\"estimate\" \"confidence interval\"", "\"between what values\"", "\"how large a sample\"")
    g += box(560, 78, 240, 56, "3", "\"test the claim\" \"at α =\"", "\"is there enough evidence\"", "\"reject? P-value?\"")
    g += [T(140, 156, "CHAPTER 6: the answer is an AREA", "sm b t1"), T(410, 156, "CHAPTER 7: the answer is an INTERVAL", "sm b t2"), T(680, 156, "CHAPTER 8: the answer is a DECISION", "sm b t3")]
    g += [T(140, 176, "one value X → z = (X − μ)/σ", "sm"), T(140, 192, "a mean x̄ of n → z = (x̄ − μ)/(σ/√n)", "sm"), T(140, 208, "binomial, large n → ±0.5, np, √npq", "sm"),
          T(410, 176, "mean, σ known → x̄ ± z·σ/√n", "sm"), T(410, 192, "mean, σ unknown → x̄ ± t·s/√n", "sm"), T(410, 208, "proportion → p̂ ± z√(p̂q̂/n)", "sm"),
          T(680, 176, "mean, σ known → z test", "sm"), T(680, 192, "mean, σ unknown → t test (n − 1)", "sm"), T(680, 208, "proportion → z test with p₀", "sm")]
    g += [R(20, 222, 780, 28, "washA ln sA", 5), T(410, 241, "Then one question inside every chapter: MEAN or PROPORTION?  and for a mean: is σ (population SD) GIVEN?", "sm b tA")]
    F["six78"] = fig(820, 256, "\n".join(g),
        "Decision diagram: read the last sentence; probability words lead to Chapter 6, estimate words to Chapter 7, claim and evidence words to Chapter 8",
        "The verb decides the chapter: a probability is an area (Ch 6), an estimate is an interval (Ch 7), a claim needs a decision (Ch 8). Inside each chapter the same two questions pick the formula.",
        "الفعل في آخر جملة يحدد الفصل: الاحتمال مساحة وهو الفصل السادس، والتقدير فترة وهو الفصل السابع، والادعاء يحتاج قرارًا وهو الفصل الثامن. وداخل كل فصل نفس السؤالين: متوسط أم نسبة؟ وهل σ معطاة؟")

    # ---------------------------------------------------------------- one story, three chapters (curves)
    g = []
    titles = [("1", "Ch 6-3 · P(x̄ > 55) = area", f"z = 1.5 → {S['mean_p']:.4f}"), ("2", "Ch 7 · 95% CI for μ", f"{S['ci'][0]:.2f} < μ < {S['ci'][1]:.2f}"),
              ("3", "Ch 8 · H₁: μ > 52, α = 0.05", "z = 1.5 < 1.65 → do not reject")]
    for k, (tone, t1, t2) in enumerate(titles):
        x0 = 10 + k * 272; base = 150
        sx, sy, cv = curve(x0 + 8, x0 + 252, base, 96)
        if k == 0: g.append(shade(sx, sy, base, 1.5, 3.4, "f1"))
        if k == 1: g.append(shade(sx, sy, base, -1.96, 1.96, "f2"))
        if k == 2: g.append(shade(sx, sy, base, 1.65, 3.4, "f3"))
        g += [cv, L(x0 + 4, base, x0 + 256, base, "ln"), T(x0 + 130, 18, t1, f"sm b t{tone}"), T(x0 + 130, 34, t2, "sm b")]
        if k == 0:
            g += [L(sx(0), base, sx(0), base + 5, "ln"), T(sx(0), base + 17, "μ = 52", "sm"), L(sx(1.5), sy(1.5) - 6, sx(1.5), base + 5, "ln s1"), T(sx(1.5), base + 17, "55", "sm b t1"),
                  T(sx(0), base + 31, "centre = μ, spread = σ/√n = 2", "sm soft")]
        if k == 1:
            g += [L(sx(0), sy(0), sx(0), base + 5, "ln s2"), T(sx(0), base + 17, "x̄ = 55", "sm b t2"), T(sx(-1.96), base + 17, "51.08", "sm"), T(sx(1.96), base + 17, "58.92", "sm"),
                  T(sx(0), base + 31, "centre = x̄, half-width E = 1.96 × 2 = 3.92", "sm soft")]
        if k == 2:
            g += [L(sx(0), base, sx(0), base + 5, "ln"), T(sx(0), base + 17, "0", "sm"), L(sx(1.65), sy(1.65) - 8, sx(1.65), base + 5, "ln s3"), T(sx(1.65) + 14, base + 17, "1.65", "sm b t3"),
                  L(sx(1.5), sy(1.5), sx(1.5), base, "dash"), L(sx(1.5), sy(1.5), sx(2.3), base - 62, "ln-soft"), T(sx(2.3) + 3, base - 64, "z₀ = 1.5", "sm b", "start"),
                  T(sx(0), base + 31, "centre = 0 (H₀ true), shaded = rejection region", "sm soft")]
    F["three"] = fig(830, 190, "\n".join(g),
        "Three normal curves for the same data: a shaded tail area for Chapter 6, a shaded middle interval for Chapter 7, a shaded rejection region for Chapter 8",
        "One story (μ = 52, σ = 10, n = 25, x̄ = 55) asked three ways. Same curve, same standard error 2, three different questions: an area, an interval, a decision.",
        "قصة واحدة (μ = 52 و σ = 10 و n = 25 و x̄ = 55) بثلاث طرق: نفس المنحنى ونفس الخطأ المعياري 2، لكن السؤال مرة مساحة، ومرة فترة، ومرة قرار.")

    # ---------------------------------------------------------------- normal area cases
    g = []
    cases = [("left of z", "table value", -3.4, 1.0, "1"), ("right of z", "1 − table", 1.0, 3.4, "2"), ("between z₁, z₂", "table(z₂) − table(z₁)", -0.8, 1.2, "3"),
             ("inverse: given area", "area → z → X = μ + zσ", 1.28, 3.4, "4")]
    for k, (t1, t2, a, b, tone) in enumerate(cases):
        x0 = 8 + k * 204; base = 108
        sx, sy, cv = curve(x0 + 6, x0 + 190, base, 70)
        g += [shade(sx, sy, base, a, b, f"f{tone}"), cv, L(x0 + 2, base, x0 + 194, base, "ln"), T(x0 + 98, 16, t1, f"sm b t{tone}"), T(x0 + 98, 128, t2, "sm b")]
    F["areas"] = fig(830, 138, "\n".join(g),
        "Four shaded normal curves: area to the left, area to the right, area between two values, and the inverse problem",
        "Every normal question is one of these four pictures. Draw it first; the picture tells you whether to use the table value, 1 minus it, a difference, or to read the table backwards.",
        "كل سؤال في التوزيع الطبيعي واحد من هذه الأربعة: يسار (قيمة الجدول)، يمين (1 − الجدول)، بين قيمتين (الفرق)، أو عكسي (من المساحة إلى z ثم X = μ + zσ). ارسم المنحنى أولًا دائمًا.")

    # ---------------------------------------------------------------- tails (Ch 8)
    g = []
    tails = [("right-tailed", "H₁: μ > μ₀", "P-value = P(Z > z₀)", 1.65, 3.4, None), ("left-tailed", "H₁: μ < μ₀", "P-value = P(Z < z₀)", -3.4, -1.65, None),
             ("two-tailed", "H₁: μ ≠ μ₀", "P-value = 2·P(Z > |z₀|)", 1.96, 3.4, (-3.4, -1.96))]
    for k, (t1, h1, pv, a, b, extra) in enumerate(tails):
        x0 = 10 + k * 272; base = 118
        sx, sy, cv = curve(x0 + 8, x0 + 252, base, 74)
        g += [shade(sx, sy, base, a, b, "f3")]
        if extra: g.append(shade(sx, sy, base, *extra, "f3"))
        g += [cv, L(x0 + 4, base, x0 + 256, base, "ln"), T(x0 + 130, 16, t1, "sm b t3"), T(x0 + 130, 32, h1, "sm b"), T(x0 + 130, 138, pv, "sm")]
    F["tails"] = fig(830, 148, "\n".join(g),
        "Three curves with rejection regions: right tail, left tail and both tails, with the matching P-value rule",
        "H₁ points to the rejection region: > right, < left, ≠ both tails (α/2 each). The P-value is the area beyond the test value in the same direction; two-tailed doubles it.",
        "الفرضية البديلة H₁ تشير إلى منطقة الرفض: > يمين، < يسار، ≠ الطرفين (α/2 لكل طرف). والقيمة الاحتمالية هي المساحة بعد قيمة الاختبار في نفس الاتجاه، وفي الطرفين نضاعفها.")

    # ---------------------------------------------------------------- probability decision tree
    g = [arrow_defs("pt")]
    g += box(270, 6, 300, 40, "A", "What is random in the question?", "name it before any formula")
    g += [L(420, 46, 420, 58, "ln"), L(92, 58, 748, 58, "ln")]
    xs = [92, 256, 420, 584, 748]
    for x in xs: g.append(AR(x, 58, x, 72, "pt"))
    heads = [("1", "EVENTS", "and / or / given", "Ch 4-1 → 4-3"), ("2", "ARRANGEMENTS", "how many ways", "Ch 4-4, 4-5"), ("3", "A COUNT X", "table or binomial", "Ch 5"),
             ("4", "A MEASUREMENT", "normal, one value", "Ch 6-1, 6-2"), ("A", "A MEAN / BIG n", "CLT, normal approx.", "Ch 6-3, 6-4")]
    for x, (tone, a, b, c) in zip(xs, heads): g += box(x - 76, 74, 152, 54, tone, a, b, c)
    rules = [["\"or\" → add (− both)", "\"and\" → multiply", "\"given / of those\"", "→ P(A and B)/P(A)", "\"at least one\"", "→ 1 − P(none)"],
             ["order matters → nPr", "order no → nCr", "repeats → nʳ", "identical → n!/(a!b!)", "then P = n(E)/n(S)", ""],
             ["table: ΣP = 1 rule", "μ = ΣXP", "binomial 4 checks", "nCx pˣ qⁿ⁻ˣ", "words → list of X", "μ = np, σ² = npq"],
             ["z = (X − μ)/σ", "draw + shade", "left / right / between", "P(X = a) = 0", "inverse: X = μ + zσ", ""],
             ["x̄: σ/√n", "n ≥ 30 or normal X", "binomial: np, nq ≥ 5", "±0.5 correction", "μ = np, σ = √npq", ""]]
    for x, rs in zip(xs, rules):
        for i, r in enumerate(rs): g.append(T(x, 148 + i * 15, r, "sm"))
    F["prob"] = fig(840, 240, "\n".join(g),
        "Probability decision tree: events, arrangements, a count X, a measurement, or a sample mean, each with its rules",
        "Every probability question in STAT 2101 starts by naming what is random. That one decision picks the chapter and the toolbox under it.",
        "كل سؤال احتمالات يبدأ بسؤال: ما هو العشوائي؟ أحداث، ترتيبات، عدد نجاحات، قياس متصل، أو متوسط عينة. هذا القرار وحده يحدد الفصل والأدوات.")

    # ---------------------------------------------------------------- continuity correction
    g = []
    sx = scale(2.5, 9.5, 40, 780)
    for x in range(3, 10):
        cls = "wash3 ln s3" if x >= 6 else "wash1 ln s1"
        g += [R(sx(x - .5), 30, sx(x + .5) - sx(x - .5), 50, cls), T(sx(x), 60, str(x), "m b")]
    g += [L(sx(5.5), 20, sx(5.5), 92, "ln thick s3"), T(sx(5.5), 108, "5.5", "sm b t3"), T(sx(7.5), 20, "X ≥ 6 includes the whole bar of 6 → start at 5.5", "sm b t3")]
    g += [T(410, 128, "Each whole number X is a bar from X − 0.5 to X + 0.5. Ask: is the bar of the boundary number IN or OUT?", "sm soft")]
    F["cc"] = fig(820, 138, "\n".join(g),
        "Continuity correction drawn as bars: X at least 6 starts at 5.5",
        "The ±0.5 rule from a picture, not a table: include the boundary bar → go to its outer edge; exclude it → go to its inner edge.",
        "تصحيح الاستمرارية بالرسم: كل عدد صحيح عمود من X − 0.5 إلى X + 0.5. إذا كان عمود الحد داخل المطلوب نأخذ حافته الخارجية، وإذا كان خارجه نأخذ حافته الداخلية.")
    return F
