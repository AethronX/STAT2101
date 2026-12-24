"""Chapter 6 diagrams (plus the shared ones from the final-review set)."""
import sys
sys.path.insert(0, "/home/user/STAT2101/common"); sys.path.insert(0, "/home/user/STAT2101/Final-Review/src")
import chapset  # noqa
import figsF
from figsF import curve, shade, pdf
from ch3lib import *

def panel(x0, w, base, h, a, b, cls, title, sub, xt):
    sx, sy, cv = curve(x0, x0 + w, base, h)
    g = [shade(sx, sy, base, a, b, cls), cv, L(x0, base, x0 + w, base, "ln")]
    for z, lab in xt: g += [L(sx(z), base, sx(z), base + 5, "ln"), T(sx(z), base + 18, lab, "m")]
    g += [T(x0 + w / 2, 16, title, "sm b"), T(x0 + w / 2, base + 36, sub, "sm b t4")]
    return g

def build():
    F = {k: v for k, v in figsF.build().items() if k in ("areas", "cc", "tails")}
    # empirical rule
    B = 220; sx, sy, cv = curve(40, 780, B, 160)
    g = [shade(sx, sy, B, -3, 3, "f3"), shade(sx, sy, B, -2, 2, "f2"), shade(sx, sy, B, -1, 1, "f1"), cv, L(30, B, 790, B, "ln")]
    for z in range(-3, 4):
        g += [L(sx(z), B, sx(z), B + 5, "ln"), T(sx(z), B + 20, "μ" if z == 0 else f"μ {'+' if z > 0 else '−'} {abs(z) if abs(z) > 1 else ''}σ", "m")]
    g += bracket(sx(-1), sx(1), 120, "68%") + bracket(sx(-2), sx(2), 236 - 10, "95%", up=False) if False else []
    g += [L(sx(-1), 44, sx(-1), 56, "ln"), L(sx(1), 44, sx(1), 56, "ln"), L(sx(-1), 50, sx(1), 50, "ln"), T(sx(0), 40, "≈ 68% within 1σ (Table E: 0.6826)", "sm b t1"),
          L(sx(-2), 258, sx(2), 258, "ln"), T(sx(0), 274, "≈ 95% within 2σ (0.9544)", "sm b t2"),
          L(sx(-3), 288, sx(3), 288, "ln"), T(sx(0), 304, "≈ 99.7% within 3σ (0.9974)", "sm b t3"),
          T(700, 60, "mean = median = mode", "sm"), T(700, 76, "symmetric, total area = 1", "sm"), T(700, 92, "never touches the x-axis", "sm")]
    F["emp"] = fig(820, 314, "\n".join(g), "Normal curve with the 68, 95 and 99.7 percent bands",
        "The normal curve: bell-shaped, symmetric about μ, total area 1. The empirical rule bands are the Chapter 3 rule; Table E gives the exact areas.",
        "المنحنى الطبيعي متماثل حول μ والمساحة الكلية تحته 1. نسب 68 و 95 و 99.7 هي القاعدة التجريبية من الفصل الثالث، والجدول E يعطي المساحات الدقيقة.")
    # marks N(70,12): three panels
    g = []
    g += panel(10, 260, 140, 100, -3.4, -2.5, "f4", "P(X < 40)", "z = −2.50 → 0.0062", [(-2.5, "40"), (0, "70")])
    g += panel(285, 260, 140, 100, 1.25, 3.4, "f2", "P(X > 85)", "1 − 0.8944 = 0.1056", [(0, "70"), (1.25, "85")])
    g += panel(560, 260, 140, 100, -2.5, 1.25, "f1", "P(40 < X < 85)", "0.8944 − 0.0062 = 0.8882", [(-2.5, "40"), (0, "70"), (1.25, "85")])
    F["marks"] = fig(830, 186, "\n".join(g), "Three shaded normal curves for marks with mean 70 and SD 12",
        "Marks N(70, 12): left area = table, right area = 1 − table, between = difference of two table values.",
        "الدرجات بمتوسط 70 وانحراف 12: اليسار من الجدول مباشرة، اليمين 1 ناقص الجدول، وبين قيمتين نطرح قيمتين من الجدول.")
    # inverse top 5%
    sx, sy, cv = curve(60, 640, 170, 130)
    g = [shade(sx, sy, 170, -3.4, 1.645, "f1"), shade(sx, sy, 170, 1.645, 3.4, "f4"), cv, L(50, 170, 650, 170, "ln"),
         L(sx(1.645), 170, sx(1.645), 60, "ln dash"), T(sx(0), 130, "area 0.95", "sm b t1"), T(sx(2.4), 150, "0.05", "sm b t4"),
         L(sx(0), 170, sx(0), 175, "ln"), T(sx(0), 188, "70", "m"), T(sx(1.645), 188, "X = ?", "m b"), T(sx(1.645), 52, "z = 1.645", "sm b"),
         T(690, 60, "1. top 5% → left area 0.95", "sm", "start"), T(690, 84, "2. table backwards → z = 1.645", "sm", "start"),
         T(690, 108, "3. X = μ + zσ", "sm", "start"), T(690, 132, "   = 70 + 1.645(12) = 89.74", "sm b t4", "start")]
    F["inv"] = fig(900, 200, "\n".join(g), "Inverse normal problem: the cut-off for the top 5 percent of marks",
        "Inverse problem: the area is given, X is asked. Convert \"top 5%\" to the area on the LEFT (0.95), read z from the table margins, then X = μ + zσ.",
        "المسألة العكسية: المساحة معطاة والمطلوب X. حوّل «أعلى 5%» إلى مساحة يسار 0.95، ثم اقرأ z من أطراف الجدول، ثم {{X = μ + zσ}}.")
    # CLT: population vs sample means
    sx0 = scale(15, 35, 40, 780); base = 200; import math
    se = 3 / math.sqrt(20)
    def dens(mu, s, h):
        pts = [(sx0(15 + 20 * i / 200), base - h * math.exp(-((15 + 20 * i / 200 - mu) / s) ** 2 / 2)) for i in range(201)]
        return P(pts, "ln thick")
    g = [dens(25, 3, 60), dens(25, se, 170), L(30, base, 790, base, "ln")]
    for v in range(16, 35, 2): g += [L(sx0(v), base, sx0(v), base + 5, "ln"), T(sx0(v), base + 18, str(v), "m soft")]
    g += [T(sx0(29.5), 140, "one child X: σ = 3", "sm b t3"), T(sx0(25), 22, f"mean of 20 children x̄: σ/√n = 3/√20 = {se:.2f}", "sm b t1"),
          L(sx0(26.3), base, sx0(26.3), 40, "ln dash"), T(sx0(26.3) + 6, 60, "26.3", "sm b", "start")]
    F["clt"] = fig(820, 226, "\n".join(g), "Two normal curves with the same centre: individuals (wide) and sample means (narrow)",
        "CLT (Ex 6-13): the sample mean has the same centre μ = 25 but a spread of only σ/√n. A value like 26.3 is ordinary for one child and rare for a mean of 20.",
        "نظرية النهاية المركزية: متوسط العينة له نفس المركز μ لكن تشتته أصغر بكثير {{σ/√n}}. القيمة 26.3 عادية لطفل واحد لكنها نادرة لمتوسط 20 طفلًا.")
    # PC scale
    sx = scale(-3, 3, 40, 780)
    g = [R(sx(-3), 40, sx(-1) - sx(-3), 30, "wash4 ln s4", 3), R(sx(-1), 40, sx(1) - sx(-1), 30, "wash2 ln s2", 3), R(sx(1), 40, sx(3) - sx(1), 30, "wash4 ln s4", 3),
         T(sx(-2), 60, "PC ≤ −1: significantly left-skewed", "sm b t4"), T(sx(0), 60, "−1 < PC < 1: not significantly skewed", "sm b t2"), T(sx(2), 60, "PC ≥ 1: significantly right-skewed", "sm b t4")]
    g += axis(sx, -3, 3, 82, [-3, -2, -1, 0, 1, 2, 3])
    for v, lab, dy in ((0.15, "6-11 inventory: 0.15", 0), (-0.99, "Ex 42 runs: −0.99", 0)):
        g += [C(sx(v), 82, 5, "fA"), L(sx(v), 87, sx(v), 118, "ln"), T(sx(v), 132, lab, "sm b tA")]
    F["pc"] = fig(820, 142, "\n".join(g), "Number line of the Pearson coefficient with three zones",
        "PC = 3(x̄ − median)/s. Both slide data sets fall inside (−1, 1): not significantly skewed. Also check the histogram shape and outliers.",
        "معامل بيرسون للالتواء: إذا وقع بين −1 و 1 فالبيانات ليست ملتوية التواءً معنويًا. ونتحقق أيضًا من شكل المدرج والقيم الشاذة.")
    return F
