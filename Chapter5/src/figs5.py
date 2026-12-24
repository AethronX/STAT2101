"""All Chapter 5 diagrams, drawn to scale from the lecture numbers."""
import math, sys, re
sys.path.insert(0, "/home/user/STAT2101/Chapter3/src"); sys.path.insert(0, "/home/user/STAT2101/Chapter5/src")
from ch3lib import *
import ch3lib
from calc5 import *
# keep Greek letters, ≤ ≥ and binomial notation inside the left-to-right runs of Arabic captions
ch3lib._RUN = re.compile(r"[A-Za-z0-9(σμ√Σ][A-Za-z0-9(){}|=+−×÷/!ᶜ∩∪≈.,%σμΣ√²³±·≤≥<>\- ]*[A-Za-z0-9(){}|!ᶜ%²³]")

def keep_case(html):
    """stop uppercase headings from turning μ into M and σ into Σ"""
    out, i = [], 0
    for m in re.finditer(r"(<svg.*?</svg>|<title>.*?</title>|<style>.*?</style>)", html, re.S):
        out.append(re.sub(r"(μ|σ²|σ|Σ)", r'<span class="g">\1</span>', html[i:m.start()])); out.append(m.group(0)); i = m.end()
    out.append(re.sub(r"(μ|σ²|σ|Σ)", r'<span class="g">\1</span>', html[i:]))
    s = "".join(out)
    # never inside attribute values
    return re.sub(r'(="[^"<>]*?)<span class="g">(.*?)</span>', r"\1\2", s)

def bars(sx, sy, base, xs, ps, cls_of, w=0.8):
    g = []
    for x, p in zip(xs, ps):
        g.append(R(sx(x - w / 2), sy(p), sx(x + w / 2) - sx(x - w / 2), base - sy(p), cls_of(x)))
    return g

def build():
    F = {}

    # ------------------------------------------------ 1. tree: three tosses -> X
    g = []
    out = ["TTT", "TTH", "THT", "THH", "HTT", "HTH", "HHT", "HHH"]
    y0, dy = 30, 30
    g.append(C(40, y0 + 3.5 * dy, 6, "fA"))
    for a in range(2):
        ya = y0 + (1.5 + 4 * a) * dy; ca = "H" if a else "T"
        g += [L(49, y0 + 3.5 * dy, 120, ya, "ln-soft"), R(120, ya - 11, 26, 22, "wash2 ln s2" if a else "wash1 ln s1", 3), T(133, ya + 5, ca, "b")]
        for b in range(2):
            yb = y0 + (0.5 + 2 * b + 4 * a) * dy; cb = "H" if b else "T"
            g += [L(146, ya, 210, yb, "ln-soft"), R(210, yb - 11, 26, 22, "wash2 ln s2" if b else "wash1 ln s1", 3), T(223, yb + 5, cb, "b")]
            for c in range(2):
                k = 4 * a + 2 * b + c; yc = y0 + k * dy; cc = "H" if c else "T"
                g += [L(236, yb, 300, yc, "ln-soft"), R(300, yc - 11, 26, 22, "wash2 ln s2" if c else "wash1 ln s1", 3), T(313, yc + 5, cc, "b")]
                o = out[k]; h = o.count("H")
                g += [T(370, yc + 5, o, "m b"), T(420, yc + 5, "1/8", "sm soft")]
                g += [L(445, yc, 520, y0 + (0.5 + h * 2) * dy, "ln-soft dash")]
    for h in range(4):
        yy = y0 + (0.5 + h * 2) * dy; n = [1, 3, 3, 1][h]
        g += [R(520, yy - 14, 56, 28, "washA ln sA", 4), T(548, yy + 5, f"X = {h}", "m b tA"),
              T(640, yy + 5, f"P = {n}/8", "m b"), T(700, yy + 5, f"({n} path{'s' if n > 1 else ''})", "sm soft", "start")]
    g += [T(370, 16, "outcome", "sm b soft"), T(548, 16, "random variable", "sm b tA"), T(640, 16, "probability", "sm b soft")]
    F["tree3"] = fig(780, 270, "\n".join(g),
        "Tree diagram of three coin tosses giving eight outcomes; dashed lines send each outcome to its number of heads X = 0, 1, 2 or 3",
        "Slides 5-1. Three tosses give 8 equally likely outcomes (1/8 each). The random variable X = number of heads <strong>groups</strong> them: 1 outcome gives X = 0, 3 give X = 1, 3 give X = 2, 1 gives X = 3. Adding the 1/8's in each group gives the probability distribution.",
        "شرائح 5-1: رمي العملة 3 مرات يعطي 8 نواتج متساوية الاحتمال (1/8 لكل منها). المتغير العشوائي X = عدد الصور يجمعها في مجموعات: ناتج واحد يعطي X = 0، وثلاثة تعطي X = 1، وثلاثة تعطي X = 2، وواحد يعطي X = 3. بجمع الاحتمالات داخل كل مجموعة نحصل على التوزيع الاحتمالي.")

    # ------------------------------------------------ 2. probability distribution graph, Example 5-2
    sx = scale(-0.7, 3.7, 80, 620); sy = lambda p: 210 - p * 440
    g = axis(sx, -0.7, 3.7, 210, range(0, 4), cls="m b")
    for k in range(1, 4):
        g += [L(74, sy(k / 8), 620, sy(k / 8), "ln-soft dash"), T(66, sy(k / 8) + 4, f"{k}/8", "sm soft", "end")]
    g += [L(80, 30, 80, 210, "ln")]
    g += bars(sx, sy, 210, range(4), [1 / 8, 3 / 8, 3 / 8, 1 / 8], lambda x: "wash1 ln s1", w=1.0)
    g += [T(350, 248, "X = number of heads", "m b"), T(30, 120, "P(X)", "m b", "middle", 'transform="rotate(-90 30 120)"'),
          T(sx(1.5), 24, "sum of the bars = 1/8 + 3/8 + 3/8 + 1/8 = 1", "sm b t1")]
    F["dist_coin"] = fig(660, 262, "\n".join(g),
        "Bar graph with bars of height 1/8, 3/8, 3/8, 1/8 above X = 0, 1, 2, 3",
        "Example 5-2. A probability distribution is graphed with the values of X on the horizontal axis and P(X) on the vertical axis. The bar heights add to 1.",
        "مثال 5-2: نرسم التوزيع الاحتمالي بوضع قيم X على المحور الأفقي و P(X) على المحور الرأسي. مجموع ارتفاعات الأعمدة يساوي 1.")

    # ------------------------------------------------ 3. batteries: distribution + mean as balance point (Ex 5-3, 5-8)
    xs, ps = [2, 4, 6, 8], [.2, .4, .32, .08]; st = dist_stats(xs, ps)
    sx = scale(0.5, 9.5, 70, 630); sy = lambda p: 200 - p * 400
    g = axis(sx, 0.5, 9.5, 200, range(1, 10))
    g += [L(70, 30, 70, 200, "ln")]
    for v in (0.1, 0.2, 0.3, 0.4):
        g += [T(62, sy(v) + 4, f"{v:.1f}", "sm soft", "end"), L(66, sy(v), 70, sy(v), "ln")]
    g += bars(sx, sy, 200, xs, ps, lambda x: "wash3 ln s3", w=1.2)
    for x, p in zip(xs, ps):
        g.append(T(sx(x), sy(p) - 6, f"{p:.2f}", "sm b"))
    m = st["mu"]
    g += [PG([(sx(m), 202), (sx(m) - 11, 222), (sx(m) + 11, 222)], "fA ln sA"),
          T(sx(m), 240, f"μ = ΣX·P(X) = {m:.2f} (balance point)", "m b tA"),
          L(sx(m - st["sd"]), 262, sx(m + st["sd"]), 262, "ln sA thick"), L(sx(m - st["sd"]), 256, sx(m - st["sd"]), 268, "ln sA"), L(sx(m + st["sd"]), 256, sx(m + st["sd"]), 268, "ln sA"),
          T(sx(m + st["sd"]) + 10, 266, f"μ ± σ, σ = {st['sd']:.2f}", "sm b tA", "start"),
          T(350, 292, "X = number of batteries in a package", "m b")]
    F["batt"] = fig(680, 302, "\n".join(g),
        "Bars at 2, 4, 6, 8 with heights 0.20, 0.40, 0.32, 0.08; a triangle under 4.56 marks the mean as the balance point, and a bar shows one standard deviation either side",
        f"Examples 5-3 and 5-8. Frequencies 5, 10, 8, 2 out of 25 packs become probabilities 0.20, 0.40, 0.32, 0.08. The mean μ = {m:.2f} is where the graph would balance; it is <strong>not</strong> one of the values of X, which is fine.",
        f"المثالان 5-3 و 5-8: التكرارات 5 و 10 و 8 و 2 من 25 عبوة تتحول إلى احتمالات 0.20 و 0.40 و 0.32 و 0.08. المتوسط μ = {m:.2f} هو نقطة اتزان الرسم، وليس من الضروري أن يكون إحدى قيم X.")

    # ------------------------------------------------ 4. variance column method (Example 5-10)
    st = dist_stats([3, 4, 5], [.4, .2, .4])
    cols = [("X", 70), ("P(X)", 170), ("X · P(X)", 290), ("X² · P(X)", 420)]
    g = []
    for lab, x in cols:
        g += [R(x - 50, 14, 100, 28, "wash1 ln s1", 3), T(x, 33, lab, "m b t1")]
    for i, (x, p) in enumerate(zip([3, 4, 5], [.4, .2, .4])):
        y = 66 + i * 28
        g += [T(70, y, f"{x}", "m"), T(170, y, f"{p}", "m"), T(290, y, f"{x * p:.1f}", "m"), T(420, y, f"{x * x * p:.1f}", "m")]
    g += [L(240, 136, 340, 136, "ln"), L(370, 136, 470, 136, "ln"),
          T(290, 156, f"μ = {st['mu']:.1f}", "m b tA"), T(420, 156, f"Σ = {st['ex2']:.1f}", "m b tA"),
          R(515, 40, 210, 118, "washA ln sA", 5),
          T(620, 64, "σ² = ΣX²·P(X) − μ²", "m b"),
          T(620, 90, f"= {st['ex2']:.1f} − {st['mu']:.0f}² = {st['var']:.1f}", "m"),
          T(620, 120, f"σ = √{st['var']:.1f} = {st['sd']:.3f}", "m b tA"),
          T(620, 146, "subtract μ² once, at the end", "sm soft"),
          AR(470, 156, 512, 100, "v1", "ln sA")]
    F["var_cols"] = fig(740, 176, "\n".join(g),
        "Four-column table X, P(X), X·P(X), X²·P(X) for the balls example with column totals 4.0 and 16.8, then the variance 0.8 and standard deviation 0.894",
        "Example 5-10, the column method. Sum the X·P(X) column for μ and the X²·P(X) column for ΣX²P(X); then subtract μ² <strong>once</strong>. Squaring the sum, or subtracting μ² in every row, are the classic errors.",
        "مثال 5-10 بطريقة الأعمدة: مجموع عمود X·P(X) هو μ، ومجموع عمود X²·P(X) نطرح منه μ² مرة واحدة فقط في النهاية. الأخطاء المشهورة: تربيع المجموع، أو طرح μ² في كل صف.",
        defs=arrow_defs("v1"))

    # ------------------------------------------------ 5. expected value number line (Example 5-12)
    sx = scale(-60, 800, 40, 700)
    g = [L(40, 90, 700, 90, "ln")]
    for v in (0, 200, 400, 600, 800):
        g += [L(sx(v), 90, sx(v), 95, "ln"), T(sx(v), 110, f"${v}", "sm soft")]
    g += [C(sx(-1), 90, 8, "f2 ln s2"), T(sx(-1), 62, "lose: −$1", "m b t2"), T(sx(-1), 44, "P = 999/1000", "sm t2"),
          C(sx(749), 90, 3, "fA"), T(sx(749), 62, "win: +$749", "m b tA"), T(sx(749), 44, "P = 1/1000", "sm tA"),
          PG([(sx(-0.25), 124), (sx(-0.25) - 9, 140), (sx(-0.25) + 9, 140)], "fA"),
          T(sx(-0.25) + 16, 138, "E(X) = 749(1/1000) + (−1)(999/1000) = −$0.25", "m b tA", "start"),
          T(370, 168, "net gain on a win is $749, not $750: the $1 ticket is not returned", "sm soft")]
    F["ev"] = fig(740, 180, "\n".join(g),
        "Number line with a heavy dot at minus one dollar (probability 999/1000) and a small dot at 749 dollars (probability 1/1000); the expected value marker sits just below zero at minus 25 cents",
        "Example 5-12. The expected value is the long-run average gain per ticket. Almost all the probability sits at −$1, so E(X) = −$0.25: on average you lose 25 cents per ticket.",
        "مثال 5-12: القيمة المتوقعة هي متوسط الربح على المدى الطويل لكل تذكرة. معظم الاحتمال عند خسارة 1 دولار، لذلك E(X) = −0.25: تخسر في المتوسط 25 سنتًا عن كل تذكرة.")

    # ------------------------------------------------ 6. binomial requirements checklist (Example 5-15)
    reqs = ["Fixed number of trials n", "Two outcomes only", "Trials independent", "p the same on every trial"]
    g = []
    for i, r in enumerate(reqs):
        x = 20 + i * 180
        g += [R(x, 14, 168, 50, "wash1 ln s1", 5), T(x + 84, 34, f"{i + 1}", "b t1"), T(x + 84, 54, r, "sm b", "middle", 'style="font-size:10.5px"')]
    rows = [("a. class rank of 20 students", "✗ breaks 2: five outcomes (freshman … graduate)", "2"),
            ("b. gender of 20 students", "✓ binomial: all four hold", "ok"),
            ("c. 5 cards, no replacement", "✗ breaks 3: not independent", "3"),
            ("d. 5 students: on the dean's list?", "✓ binomial (large school: p barely changes)", "ok"),
            ("e. number of children in 50 families", "✗ breaks 2: many outcomes (0, 1, 2, …)", "2")]
    for j, (a, b, why) in enumerate(rows):
        y = 96 + j * 26
        cls = "t2" if why == "ok" else "tA"
        g += [T(24, y, a, "sm", "start"), T(330, y, b, f"sm b {cls}", "start")]
    F["binom_req"] = fig(740, 230, "\n".join(g),
        "Four requirement boxes for a binomial experiment and the five cases of Example 5-15 with ticks and crosses; dashed lines link each failing case to the requirement it breaks",
        "Example 5-15. A binomial experiment needs all four requirements. Each ✗ breaks exactly one of them: (a) and (e) have more than two outcomes, (c) is not independent because the cards are not replaced.",
        "مثال 5-15: التجربة ذات الحدين تحتاج الشروط الأربعة كلها. كل ✗ يكسر شرطًا واحدًا: (a) و (e) لهما أكثر من ناتجين، و (c) غير مستقلة لأن البطاقات لا تُعاد.")

    # ------------------------------------------------ 7. anatomy of the binomial formula
    g = [T(370, 70, "P(X) =", "big b", "end"),
         T(410, 56, "n!", "big b t1"), L(380, 64, 520, 64, "ln thick"), T(450, 90, "(n − X)! X!", "big b t1"),
         T(540, 72, "·", "big b"), T(585, 72, "p", "big b t2"), T(600, 58, "X", "m b t2"), T(625, 72, "·", "big b"),
         T(665, 72, "q", "big b tA"), T(690, 58, "n−X", "m b tA")]
    g += [bracket(382, 518, 104, "", "sm b", up=False)[0] if False else L(382, 104, 518, 104, "ln s1"),
          T(450, 124, "number of orders (nCX)", "sm b t1"), T(450, 140, "how many paths give X successes", "sm soft"),
          L(578, 104, 612, 104, "ln s2"), T(595, 124, "X successes", "sm b t2"),
          L(652, 104, 712, 104, "ln sA"), T(682, 140, "n − X failures", "sm b tA")]
    g += [T(40, 40, "Example 5-17", "m b", "start"), T(40, 62, "n = 10, X = 3, p = 1/5, q = 4/5", "sm", "start"),
          T(40, 86, f"P(3) = 120 · (0.2)³ · (0.8)⁷", "sm", "start"), T(40, 108, f"= {binom(10, 3, .2):.3f}", "m b tA", "start")]
    F["anatomy"] = fig(740, 156, "\n".join(g),
        "The binomial formula with its three parts labelled: n factorial over (n minus X) factorial X factorial counts the orders, p to the X is the successes, q to the n minus X is the failures; Example 5-17 worked beside it",
        "Reading the formula. The fraction counts the orders in which X successes can occur; p<sup>X</sup> is the probability of the successes and q<sup>n−X</sup> of the failures in one such order. The exponents must add to n.",
        "قراءة القانون: الكسر يحسب عدد الترتيبات التي يحدث بها X نجاح، و p أس X احتمال النجاحات، و q أس n−X احتمال الإخفاقات في ترتيب واحد. مجموع الأسّين يجب أن يساوي n.")

    # ------------------------------------------------ 8. words to values of X (n = 5)
    n = 5
    phr = [("exactly 3", lambda k: k == 3, "X = 3"), ("at least 3", lambda k: k >= 3, "X ≥ 3"), ("more than 3", lambda k: k > 3, "X > 3 → 4, 5"),
           ("at most 3", lambda k: k <= 3, "X ≤ 3"), ("fewer than 3", lambda k: k < 3, "X < 3 → 0, 1, 2"), ("between 2 and 4 inclusive", lambda k: 2 <= k <= 4, "2 ≤ X ≤ 4")]
    g = [T(190, 20, "n = 5", "sm b soft")]
    for k in range(n + 1):
        g.append(T(250 + k * 50, 20, str(k), "m b"))
    for j, (w, fn, sym) in enumerate(phr):
        y = 46 + j * 32
        g.append(T(200, y + 5, w, "m b", "end"))
        for k in range(n + 1):
            on = fn(k)
            g.append(C(250 + k * 50, y, 11, "f1 ln s1" if on else "bg ln-soft"))
        g.append(T(560, y + 5, sym, "m tA", "start"))
    g.append(T(370, 246, "at least 3 = 1 − P(at most 2)  ·  at most 3 = 1 − P(at least 4)", "sm b t2"))
    F["words"] = fig(740, 258, "\n".join(g),
        "Grid with the values 0 to 5 across and six phrases down; filled dots show which values each phrase includes",
        "Translate the words before you calculate. \"At least\" and \"at most\" include the number; \"more than\" and \"fewer than\" do not. When the list is long, use the complement: P(at least 1) = 1 − P(0).",
        "ترجم الكلمات قبل الحساب: «على الأقل» و «على الأكثر» تشمل الرقم، و «أكثر من» و «أقل من» لا تشمله. وإذا كانت القائمة طويلة استخدم المكمّل: P(على الأقل 1) = 1 − P(0).")

    # ------------------------------------------------ 9. reading Table B (n = 3, X = 2, p = 0.5)
    pcols = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    g = [R(20, 10, 700, 24, "wash1"), T(48, 27, "n", "sm b"), T(80, 27, "X", "sm b")]
    for i, p in enumerate(pcols):
        x = 125 + i * 60
        g.append(T(x, 27, f"{p}", "sm b t1" if p != .5 else "sm b tA"))
    rows = [(2, 0), (2, 1), (2, 2), (3, 0), (3, 1), (3, 2), (3, 3)]
    for r, (nn, xx) in enumerate(rows):
        y = 52 + r * 22
        if xx == 0: g.append(T(48, y, str(nn), "sm b"))
        g.append(T(80, y, str(xx), "sm"))
        for i, p in enumerate(pcols):
            v = tb(nn, xx, p); hit = (nn, xx, p) == (3, 2, 0.5)
            g.append(T(125 + i * 60, y, f"{v:.3f}" if v > 0 else "", "sm b tA" if hit else "sm"))
        if xx == 0 and r: g.append(L(20, y - 15, 720, y - 15, "ln-soft"))
    yh = 52 + 5 * 22
    g += [R(125 + 5 * 60 - 26, yh - 15, 52, 21, "ln sA thick"), R(125 + 5 * 60 - 26, 12, 52, 20, "ln sA thick"),
          R(66, yh - 15, 28, 21, "ln sA thick"), R(34, 52 + 3 * 22 - 15, 28, 21, "ln sA thick"),
          T(370, 228, "n = 3 → X = 2 → column p = 0.5 → 0.375 (Example 5-16: 3/8)", "m b tA")]
    F["tableb"] = fig(740, 240, "\n".join(g),
        "Excerpt of Table B for n = 2 and 3 with the cell n = 3, X = 2, p = 0.5 boxed at 0.375",
        "Table B (binomial). Find the block for n, the row for X, the column for p; the cell is P(X). It covers only the listed p values and gives 3 decimals; otherwise use the formula.",
        "الجدول B: ابحث عن مجموعة n ثم صف X ثم عمود p، والخلية هي P(X). الجدول يغطي قيم p المكتوبة فقط ويعطي 3 خانات عشرية، وفي غير ذلك استخدم القانون.")

    # ------------------------------------------------ 10. Example 5-18 bars, at least 3
    n, p = 5, 0.3
    sx = scale(-0.7, 5.7, 60, 640); sy = lambda v: 200 - v * 420
    g = axis(sx, -0.7, 5.7, 200, range(0, 6), cls="m b") + [L(60, 30, 60, 200, "ln")]
    for v in (0.1, 0.2, 0.3):
        g += [T(52, sy(v) + 4, f"{v:.1f}", "sm soft", "end"), L(56, sy(v), 60, sy(v), "ln")]
    ps = [binom(n, k, p) for k in range(n + 1)]
    g += bars(sx, sy, 200, range(n + 1), ps, lambda x: "washA ln sA" if x >= 3 else "wash1 ln s1")
    for k in range(n + 1):
        g.append(T(sx(k), sy(ps[k]) - 6, f"{tb(n, k, p):.3f}", "sm b tA" if k >= 3 else "sm"))
    g += [T(690, 30, "P(X ≥ 3) = 0.132 + 0.028 + 0.002 = 0.162", "m b tA", "end"), T(350, 238, "X = teenagers with part-time jobs (n = 5, p = 0.3)", "m b")]
    F["ex518"] = fig(700, 250, "\n".join(g),
        "Binomial bars for n = 5, p = 0.3; the bars for 3, 4 and 5 are shaded and add to 0.162",
        "Example 5-18. \"At least 3\" is X = 3, 4, 5: add the three shaded bars. The distribution is skewed right because p = 0.3 is below 0.5.",
        "مثال 5-18: «على الأقل 3» تعني X = 3 و 4 و 5، فنجمع الأعمدة الثلاثة المظللة. التوزيع ملتوٍ لليمين لأن p = 0.3 أقل من 0.5.")

    # ------------------------------------------------ 11. shapes of binomial, n = 10
    W = 740; g = []
    for j, p in enumerate((0.2, 0.5, 0.8)):
        x0 = 20 + j * 245; sx = scale(-0.6, 10.6, x0 + 10, x0 + 225); sy = lambda v: 170 - v * 420
        g += [L(x0 + 10, 170, x0 + 225, 170, "ln")]
        ps = [binom(10, k, p) for k in range(11)]
        tone = ["1", "2", "3"][j]
        g += bars(sx, sy, 170, range(11), ps, lambda x: f"wash{tone} ln s{tone}")
        g += [T(sx(0), 186, "0", "sm soft"), T(sx(10), 186, "10", "sm soft"),
              PG([(sx(10 * p), 172), (sx(10 * p) - 7, 184), (sx(10 * p) + 7, 184)], "fA"),
              T(x0 + 118, 24, f"p = {p}", f"m b t{tone}"),
              T(x0 + 118, 206, f"μ = np = {10 * p:g}, σ = {math.sqrt(10 * p * (1 - p)):.2f}", "sm b"),
              T(x0 + 118, 224, ["skewed right", "symmetric", "skewed left"][j], "sm soft")]
    F["shapes"] = fig(W, 236, "\n".join(g),
        "Three binomial bar charts with n = 10 for p = 0.2, 0.5 and 0.8: skewed right, symmetric, skewed left; a triangle marks the mean np under each",
        "Shape of the binomial (n = 10). The peak sits at μ = np. p &lt; 0.5 skews right, p = 0.5 is symmetric, p &gt; 0.5 skews left; σ = √(npq) is largest at p = 0.5.",
        "شكل توزيع ذي الحدين (n = 10): القمة عند μ = np. إذا p أقل من 0.5 يكون ملتويًا لليمين، وعند 0.5 متماثلًا، وأكبر من 0.5 ملتويًا لليسار. و σ = √(npq) أكبر ما يمكن عند p = 0.5.")

    # ------------------------------------------------ 12. which formula? decision flow
    g = [R(250, 10, 240, 34, "washA ln sA", 5), T(370, 32, "Discrete random variable X", "m b tA"),
         L(370, 44, 370, 60, "ln"), L(160, 60, 580, 60, "ln"), L(160, 60, 160, 74, "ln"), L(580, 60, 580, 74, "ln"),
         R(30, 74, 260, 40, "wash1 ln s1", 5), T(160, 92, "A table of X and P(X) is given", "sm b t1"), T(160, 107, "(any discrete distribution)", "sm soft"),
         R(450, 74, 260, 40, "wash2 ln s2", 5), T(580, 92, "n trials, success / failure, same p", "sm b t2"), T(580, 107, "(binomial: check 4 requirements)", "sm soft"),
         T(160, 140, "check ΣP(X) = 1, 0 ≤ P ≤ 1", "sm"),
         T(160, 162, "μ = ΣX·P(X)", "m b"), T(160, 184, "σ² = ΣX²·P(X) − μ²", "m b"), T(160, 206, "E(X) = μ (expected value)", "sm"),
         T(580, 140, "P(X) = nCX · pˣ · qⁿ⁻ˣ or Table B", "sm"),
         T(580, 162, "μ = n·p", "m b"), T(580, 184, "σ² = n·p·q   σ = √(npq)", "m b"), T(580, 206, "q = 1 − p", "sm")]
    F["flow"] = fig(740, 222, "\n".join(g),
        "Decision diagram: if a table of X and P(X) is given, use the general formulas; if the situation is binomial, use the binomial formula, Table B and the shortcuts np and npq",
        "Which formulas? A table of values and probabilities uses the general formulas (5-1, 5-2). A count of successes in n identical independent trials is binomial (5-3) and has the shortcuts μ = np and σ² = npq. The general formulas still work for a binomial, only slower.",
        "أي قانون؟ إذا أعطاك جدول قيم واحتمالات فاستخدم القوانين العامة (5-1 و 5-2). وإذا كان عدد النجاحات في n محاولات متماثلة مستقلة فهو ذو الحدين (5-3) وله اختصار μ = np و σ² = npq. والقوانين العامة تعطي النتيجة نفسها لكن أبطأ.")

    # ------------------------------------------------ 13. Example 5-21 bars n = 15, p = 0.7, X 10..15
    n, p = 15, 0.7
    sx = scale(-0.6, 15.6, 50, 690); sy = lambda v: 190 - v * 600
    g = axis(sx, -0.6, 15.6, 190, range(0, 16), cls="sm")
    ps = [binom(n, k, p) for k in range(n + 1)]
    g += bars(sx, sy, 190, range(n + 1), ps, lambda x: "washA ln sA" if x >= 10 else "wash1 ln s1")
    for k in range(10, 16):
        g.append(T(sx(k), sy(ps[k]) - 6, f"{tb(n, k, p):.3f}"[1:], "sm b tA"))
    g += [T(sx(4), 70, "P(10 ≤ X ≤ 15) = 0.723 (Table B values)", "m b tA"), T(sx(4), 90, f"exact: {sum(ps[10:]):.4f}", "sm soft"),
          T(370, 228, "X = drivers involved who were intoxicated (n = 15, p = 0.70)", "m b")]
    F["ex521"] = fig(740, 240, "\n".join(g),
        "Binomial bars for n = 15, p = 0.7; bars 10 to 15 shaded, adding to 0.723",
        "Example 5-21. \"Between 10 and 15, inclusive\" means 10, 11, 12, 13, 14, 15. Six Table B values add to 0.723; the exact sum is 0.7216, the difference is table rounding.",
        "مثال 5-21: «بين 10 و 15 شاملًا» تعني 10 و 11 و 12 و 13 و 14 و 15. مجموع قيم الجدول الست 0.723، والمجموع الدقيق 0.7216، والفرق من تقريب الجدول.")
    return F
