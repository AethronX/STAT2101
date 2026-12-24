"""Chapter 8 diagrams."""
import sys
sys.path.insert(0, "/home/user/STAT2101/common"); sys.path.insert(0, "/home/user/STAT2101/Final-Review/src")
import chapset  # noqa
import figsF
from figsF import curve, shade
from ch3lib import *

def test_panel(x0, w, base, h, tail, cv, tv, title, sub, tone="4", pshade=False):
    """tail: 'L','R','2'; cv critical value (positive number); tv test value"""
    sx, sy, c = curve(x0, x0 + w, base, h, -3.6, 3.6)
    g = []
    if tail in ("R", "2"): g.append(shade(sx, sy, base, cv, 3.6, "f4"))
    if tail in ("L", "2"): g.append(shade(sx, sy, base, -3.6, -cv, "f4"))
    if pshade:
        a, b = (tv, 3.6) if tv > 0 else (-3.6, tv)
        g.append(shade(sx, sy, base, a, b, "f1"))
    g += [c, L(x0, base, x0 + w, base, "ln"), L(sx(0), base, sx(0), base + 5, "ln"), T(sx(0), base + 18, "0", "m")]
    for v in ([cv] if tail == "R" else [-cv] if tail == "L" else [-cv, cv]):
        g += [L(sx(v), base, sx(v), base + 5, "ln"), T(sx(v), base + 18, f"{v:+.3g}".replace("+", "+") if tail == "2" else f"{v:.3g}", "m t4")]
    tvx = sx(max(-3.5, min(3.5, tv)))
    g += [L(tvx, base - h - 6, tvx, base, "ln dash"), T(tvx, base - h - 12, f"test {tv:.2f}", "sm b tA")]
    g += [T(x0 + w / 2, 14, title, "sm b"), T(x0 + w / 2, base + 38, sub, "sm b t" + tone)]
    return g

def build():
    F = {k: v for k, v in figsF.build().items() if k in ("tails",)}
    g = test_panel(60, 520, 150, 100, "2", 2.58, 3.04, "Example 8-5 · two-tailed, α = 0.01", "3.04 > 2.58 → in the critical region → reject H₀")
    g += [T(680, 60, "critical region = the shaded tails", "sm", "start"), T(680, 80, "each tail = α/2 = 0.005", "sm", "start"), T(680, 100, "non-critical region in between", "sm", "start")]
    F["cr85"] = fig(900, 200, "\n".join(g), "Two-tailed test with critical values plus and minus 2.58 and a test value of 3.04",
        "Method I (Example 8-5): the test value 3.04 falls beyond +2.58, inside the critical region, so H₀ is rejected.",
        "الطريقة الأولى: قيمة الاختبار 3.04 أكبر من 2.58 فهي داخل منطقة الرفض، إذن نرفض H₀.")
    g = test_panel(60, 520, 150, 100, "R", 1.65, 2.28, "Example 8-6 · right-tailed, α = 0.05", "P-value 0.0113 ≤ 0.05 → reject H₀", pshade=True)
    g += [T(680, 60, "orange: α = 0.05 (beyond 1.65)", "sm t4", "start"), T(680, 80, "blue: P-value = area beyond 2.28", "sm t1", "start"), T(680, 100, "= 1 − 0.9887 = 0.0113", "sm b", "start"),
          T(680, 124, "P-value smaller than α ⇔ test value", "sm", "start"), T(680, 140, "beyond the critical value", "sm", "start")]
    F["pv86"] = fig(900, 200, "\n".join(g), "Right-tailed test showing alpha and the smaller P-value area",
        "Method II (Example 8-6): the P-value is the area beyond the test value. It is smaller than α, so the two methods agree: reject H₀.",
        "الطريقة الثانية: القيمة الاحتمالية هي المساحة بعد قيمة الاختبار. إذا كانت أصغر من α أو تساويها نرفض H₀، والطريقتان تعطيان نفس القرار دائمًا.")
    g = test_panel(5, 270, 140, 96, "2", 2.262, 2.46, "8-12 · t, d.f. 9, α 0.05", "2.460 > 2.262 → reject", "4")
    g += test_panel(285, 270, 140, 96, "L", 2.33, -1.75, "8-19 · z, left, α 0.01", "−1.75 > −2.33 → do not reject", "2")
    g += test_panel(565, 270, 140, 96, "R", 1.65, 2.12, "8-20 · z, right, α 0.05", "P = 0.0170 < 0.05 → reject", "4", pshade=True)
    F["three8"] = fig(840, 190, "\n".join(g), "Three hypothesis tests from the slides drawn as shaded curves",
        "Always draw it: shade the critical region from H₁ (left, right or both), mark the test value, and the decision reads itself off the picture.",
        "ارسم دائمًا: ظلّل منطقة الرفض حسب H₁، وضع قيمة الاختبار، والقرار يظهر من الرسم مباشرة.")
    return F
