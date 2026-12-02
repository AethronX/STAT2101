"""Chapter 7 numeric core: z and t critical values, intervals and sample sizes. Every number in the Chapter 7 files comes from here."""
import math
from statistics import NormalDist, mean, stdev
N = NormalDist()

# Bluman's z_{alpha/2} values (the ones on the slides and in Table F's z row, rounded as the textbook does)
ZB = {80: 1.28, 90: 1.65, 95: 1.96, 98: 2.33, 99: 2.58}

def phi(z):
    """Table E: z rounded to 2 decimals, area to 4 decimals."""
    return round(N.cdf(round(z, 2)), 4)

def _betacf(a, b, x):
    MAXIT, EPS, FPMIN = 300, 3e-14, 1e-300
    qab, qap, qam = a + b, a + 1, a - 1
    c, d = 1.0, 1 - qab * x / qap
    d = 1 / (d if abs(d) > FPMIN else FPMIN); h = d
    for m in range(1, MAXIT + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d; d = 1 / (d if abs(d) > FPMIN else FPMIN)
        c = 1 + aa / c; c = c if abs(c) > FPMIN else FPMIN; h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d; d = 1 / (d if abs(d) > FPMIN else FPMIN)
        c = 1 + aa / c; c = c if abs(c) > FPMIN else FPMIN
        de = d * c; h *= de
        if abs(de - 1) < EPS: break
    return h

def _ibeta(a, b, x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    lb = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)
    if x < (a + 1) / (a + b + 2):
        return math.exp(lb) * _betacf(a, b, x) / a
    return 1 - math.exp(lb) * _betacf(b, a, 1 - x) / b

def tcdf(t, df):
    x = df / (df + t * t)
    p = 0.5 * _ibeta(df / 2, 0.5, x)
    return 1 - p if t > 0 else p

def tpdf(t, df):
    return math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi) * (1 + t * t / df) ** (-(df + 1) / 2)

def tcrit(df, conf):
    """Two-sided t_{alpha/2} for confidence conf (percent), rounded to 3 decimals like Table F."""
    target = 1 - (1 - conf / 100) / 2
    lo, hi = 0.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if tcdf(mid, df) < target: lo = mid
        else: hi = mid
    return round((lo + hi) / 2, 3)

def ci_z(xbar, sigma, n, conf, z=None):
    z = ZB[conf] if z is None else z
    E = z * sigma / math.sqrt(n)
    return dict(z=z, se=sigma / math.sqrt(n), E=E, lo=xbar - E, hi=xbar + E)

def ci_t(xbar, s, n, conf):
    t = tcrit(n - 1, conf)
    E = t * s / math.sqrt(n)
    return dict(t=t, df=n - 1, se=s / math.sqrt(n), E=E, lo=xbar - E, hi=xbar + E)

def ci_p(x, n, conf, phat=None):
    p = x / n if phat is None else phat
    z = ZB[conf]
    E = z * math.sqrt(p * (1 - p) / n)
    return dict(p=p, q=1 - p, z=z, E=E, lo=p - E, hi=p + E, np=n * p, nq=n * (1 - p))

def n_mean(z, sigma, E):
    raw = (z * sigma / E) ** 2
    return raw, math.ceil(raw - 1e-9)

def n_prop(z, E, p=0.5):
    raw = p * (1 - p) * (z / E) ** 2
    return raw, math.ceil(raw - 1e-9)

def f(x, d=2):
    """fixed decimals, minus sign typographic"""
    s = f"{x:.{d}f}"
    return s.replace("-", "−")

if __name__ == "__main__":
    for df, c, want in ((21, 95, 2.080), (11, 95, 2.201), (6, 99, 3.707), (14, 90, 1.761), (29, 95, 2.045), (9, 99, 3.250), (24, 90, 1.711)):
        print(df, c, tcrit(df, c), want)

def qt(prob, df):
    """exact t quantile (what R's qt returns)"""
    lo, hi = -100.0, 100.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if tcdf(mid, df) < prob: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def sig(x, k=4):
    """R-style significant digits"""
    return f"{x:.{k}g}"
