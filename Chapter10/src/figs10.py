"""Chapter 10 diagrams."""
import sys, random
sys.path.insert(0, "/home/user/STAT2101/common"); sys.path.insert(0, "/home/user/STAT2101/Final-Review/src")
import chapset  # noqa
from figsF import box
from ch3lib import *
from calc10 import X, Y

def build():
    F = {}
    # scatter + line + residual
    sx = scale(0, 16, 70, 560); sy = scale(40, 100, 300, 30)
    g = [L(70, 300, 570, 300, "ln"), L(70, 300, 70, 25, "ln")]
    for v in range(0, 17, 2): g += [L(sx(v), 300, sx(v), 305, "ln"), T(sx(v), 318, str(v), "m soft")]
    for v in range(40, 101, 10): g += [L(65, sy(v), 70, sy(v), "ln"), T(60, sy(v) + 4, str(v), "m soft", "end")]
    a, b = 102.493, -3.622
    g.append(L(sx(0), sy(a), sx(16), sy(a + 16 * b), "ln thick t1", 'stroke="#1f4e79"'))
    for x, y in zip(X, Y):
        g.append(C(sx(x), sy(y), 5, "f1"))
    g += [L(sx(15), sy(43), sx(15), sy(a + 15 * b), "ln dash", 'stroke="#b5481d" stroke-width="2"'), C(sx(15), sy(a + 15 * b), 4, "f4"),
          T(sx(15) - 10, sy(41), "residual = 43 − 48.2 ≈ −5", "sm b t4", "end"), T(sx(15) + 8, sy(53), "y′ = 48.2", "sm t4", "start"),
          T(sx(3.2), sy(98), "y′ = 102.493 − 3.622x", "sm b t1", "start"), T(315, 340, "number of absences x", "sm"),
          T(20, 165, "final grade y", "sm", "middle", 'transform="rotate(-90 20 165)"')]
    g += box(600, 40, 260, 62, "1", "r = −0.944", "strong negative linear", "relationship")
    g += box(600, 115, 260, 62, "2", "r² = 0.891", "89.1% of the variation in grades", "is explained by absences")
    g += box(600, 190, 260, 62, "4", "slope b = −3.622", "each extra absence lowers the", "predicted grade by 3.6 points")
    F["scatter"] = fig(880, 350, "\n".join(g), "Scatter plot of absences and grades with the regression line and one residual",
        "Example 10-2/10-5: seven students. The points fall around a downward line; the dashed segment at x = 15 is the residual y − y′.",
        "مثال الغياب والدرجات: النقاط حول خط هابط، والقطعة المتقطعة عند x = 15 هي البواقي: القيمة الفعلية ناقص المتوقعة.")
    # four patterns
    random.seed(3); g = []
    pats = [("(a) positive linear", lambda t: t, "1"), ("(b) negative linear", lambda t: 1 - t, "4"), ("(c) curvilinear", lambda t: 1 - 3.6 * (t - .5) ** 2 - .05, "2"), ("(d) no relationship", None, "3")]
    for k, (lab, f, tone) in enumerate(pats):
        x0 = 20 + k * 215; g += [L(x0, 170, x0 + 190, 170, "ln"), L(x0, 170, x0, 20, "ln")]
        for i in range(16):
            t = (i + .5) / 16
            v = random.random() if f is None else f(t) + random.uniform(-.09, .09)
            g.append(C(x0 + 10 + t * 170, 160 - max(0, min(1, v)) * 130, 3.5, "f" + tone))
        g.append(T(x0 + 95, 192, lab, "sm b t" + tone))
    F["patterns"] = fig(880, 205, "\n".join(g), "Four scatter plot patterns", "The four pictures on the 10-1 slide. r measures only the linear ones: a curve can have r near 0 and still a strong relationship.",
        "الأنماط الأربعة: موجب، سالب، منحنٍ، ولا علاقة. معامل الارتباط r يقيس العلاقة الخطية فقط.")
    # r number line
    s = scale(-1, 1, 60, 820); g = [L(60, 70, 820, 70, "ln thick")]
    for v, lab in [(-1, "−1"), (-.5, "−0.5"), (0, "0"), (.5, "+0.5"), (1, "+1")]:
        g += [L(s(v), 62, s(v), 78, "ln"), T(s(v), 94, lab, "m")]
    for v, lab in [(-.8, "strong negative"), (-.3, "weak / moderate"), (0, ""), (.3, "weak / moderate"), (.8, "strong positive")]:
        g.append(T(s(v), 112, lab, "sm soft"))
    g += [C(s(-.944), 70, 7, "f4"), L(s(-.944), 62, s(-.944) + 40, 36, "ln"), T(s(-.944) + 44, 34, "r = −0.944 (absences data)", "sm b t4", "start"),
          T(s(0), 40, "no linear relationship", "sm soft")]
    F["rline"] = fig(880, 120, "\n".join(g), "Number line for r from minus 1 to 1", "The sign gives the direction, the distance from 0 the strength.", "الإشارة تحدد الاتجاه، والقرب من ±1 يحدد القوة.")
    return F
