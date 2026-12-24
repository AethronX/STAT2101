"""Chapter 5 numeric core: discrete distributions, mean/variance/expectation, binomial (exact and Table B).
Every number in the Chapter 5 files comes from here."""
import math
from fractions import Fraction as Fr

def binom(n, x, p):
    """exact binomial probability"""
    return math.comb(n, x) * p ** x * (1 - p) ** (n - x)

def tb(n, x, p):
    """Table B value: 3 decimals (blank in the table when it rounds to 0.000)"""
    return round(binom(n, x, p) + 1e-12, 3)

def dist_stats(xs, ps):
    """mean, sum X^2 P, variance, sd of a discrete distribution"""
    mu = sum(x * p for x, p in zip(xs, ps))
    ex2 = sum(x * x * p for x, p in zip(xs, ps))
    var = ex2 - mu * mu
    return dict(mu=mu, ex2=ex2, var=var, sd=math.sqrt(var), xp=[x * p for x, p in zip(xs, ps)], x2p=[x * x * p for x, p in zip(xs, ps)])

def bstats(n, p):
    return dict(mu=n * p, var=n * p * (1 - p), sd=math.sqrt(n * p * (1 - p)))

def valid(ps):
    """(sum, all in [0,1], is distribution)"""
    s = sum(ps)
    return s, all(0 <= p <= 1 for p in ps), abs(s - 1) < 1e-9 and all(0 <= p <= 1 for p in ps)

def f(x, d=3):
    return f"{x:.{d}f}".replace("-", "−")

if __name__ == "__main__":
    print("5-8 batteries", dist_stats([2, 4, 6, 8], [.2, .4, .32, .08]))
    print("5-10 balls", dist_stats([3, 4, 5], [.4, .2, .4]))
    print("Ex2 suits", dist_stats([19, 20, 21, 22, 23], [.2, .2, .3, .2, .1]))
    print("5-12", 749 / 1000 - 999 / 1000)
    print("5-17", binom(10, 3, .2), "5-18", [tb(5, k, .3) for k in (3, 4, 5)], binom(5, 3, .3) + binom(5, 4, .3) + binom(5, 5, .3))
    print("5-21", [tb(15, k, .7) for k in range(10, 16)], sum(tb(15, k, .7) for k in range(10, 16)), sum(binom(15, k, .7) for k in range(10, 16)))
    print("5-23", bstats(560, 1 / 8), "5-24", bstats(1000, .65))
    print("UFO", [tb(10, k, .1) for k in range(4)], 1 - binom(10, 0, .1) - binom(10, 1, .1))
    print("Ex17", [bstats(*a) for a in ((100, .75), (300, .3), (20, .5), (10, .8))])
    print("Q31", binom(7, 2, .14), binom(7, 3, .14), "Q28", bstats(200, .32))
    for e, ps in (("5-4a", [.3, .4, .1, .2, .1]), ("7", [.2, .5, .7, -.8]), ("8", [.6, .8, -.4]), ("9", [.1, .3, .2, .3, .1]), ("10", [.05, .35, .4, .2]), ("11", [.3, .4, .3, .1])):
        print(e, valid(ps))
