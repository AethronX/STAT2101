"""Every Chapter 6 number used in the set."""
import sys, math, statistics as st
sys.path.insert(0, "/home/user/STAT2101/common")
from chapset import zt, zinv, binom, phi
def pc(xs): return 3 * (st.mean(xs) - st.median(xs)) / st.stdev(xs)
INV = [5, 29, 34, 44, 45, 63, 68, 74, 74, 81, 88, 91, 97, 98, 113, 118, 151, 158]
RUNS = [30, 59, 69, 50, 58, 71, 55, 43, 66, 52, 56, 62, 36, 13, 29, 17, 3]
def approx(n, p, lo=None, hi=None):
    """normal approx with continuity-corrected bounds (lo, hi may be None). returns mu, sd, zlo, zhi, prob"""
    mu = n * p; sd = math.sqrt(n * p * (1 - p))
    zl = None if lo is None else round((lo - mu) / sd, 2); zh = None if hi is None else round((hi - mu) / sd, 2)
    pr = (zt(zh) if zh is not None else 1) - (zt(zl) if zl is not None else 0)
    return mu, sd, zl, zh, pr
def exact(n, p, ks): return sum(binom(n, k, p) for k in ks)
if __name__ == "__main__":
    print("marks", zt(-2.5), 1 - zt(-2.5), zt(0) - zt(-2.5), zt(1.25), 1 - zt(1.25), zt(1.25) - .5, zt(1.25) - zt(-2.5), 70 + 1.645 * 12)
    print("6-7", zt(1.5) - zt(-.5), 1 - zt(1.1), "6-8", zt(-1.33), 100 * zt(-1.33))
    print("teach", zt(-.48), zt(-2.24), zt(-.48) - zt(-2.24), (40000 - 47750) / 5680, 1 - zt(-1.36))
    print("ex36", zinv(.0375), 85 + 1.78 * 6)
    for d in (INV, RUNS): print("PC", st.mean(d), st.median(d), st.stdev(d), pc(d))
    print("6-13", (26.3 - 25) / (3 / math.sqrt(20)), 1 - zt(1.94), "6-14", 1.8 / 6, zt(1.33) - zt(-2))
    for nm, a in (("6-16", approx(200, .25, 61.5, 62.5)), ("15", approx(400, .22, None, 92.5)), ("6-17", approx(200, .10, 9.5, None)),
                  ("coin=", approx(100, .5, 49.5, 50.5)), ("coin>=", approx(100, .5, 49.5, None)), ("16", approx(150, .289, 50.5, None))):
        print(nm, a)
    print("exact 6-16", binom(200, 62, .25), "15", exact(400, .22, range(93)), "6-17", 1 - exact(200, .1, range(10)), "coin", binom(100, 50, .5), exact(100, .5, range(50, 101)), "16", exact(150, .289, range(51, 151)))
    print("ex7", [(n, p, n * p, n * (1 - p)) for n, p in ((20, .5), (10, .6), (40, .9))])
    print("lang", binom(15, 5, .789), exact(15, .789, range(5, 16)), "≥9 not", exact(15, .211, range(9, 16)), 15 * .211)
    print("zinv", zinv(.95), zinv(.90), zinv(.975), zinv(.10), zinv(.80), zinv(.25), zinv(.75))
