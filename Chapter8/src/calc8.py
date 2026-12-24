import sys, math
sys.path.insert(0, "/home/user/STAT2101/common")
from chapset import zt, tcrit, tcdf
def zstat(xb, mu, s, n): return (xb - mu) / (s / math.sqrt(n))
def pstat(x, n, p0): return (x / n - p0) / math.sqrt(p0 * (1 - p0) / n)
if __name__ == "__main__":
    z = zstat(26343, 24672, 3251, 35); print("8-5", z)
    z = zstat(5950, 5700, 659, 36); print("8-6", z, 1 - zt(z))
    print("8-9", tcrit(24, 98), "8-10", tcrit(18, 90))
    t = zstat(17.7, 16.3, 1.8, 10); print("8-12", t, tcrit(9, 95))
    print("8-14 df10", tcrit(10, 90), tcrit(10, 95), 1 - tcdf(2.056, 10))
    print("8-15 df5", tcrit(5, 95), tcrit(5, 98), 2 * (1 - tcdf(2.983, 5)))
    t = zstat(40.6, 36.7, 6, 15); print("8-16", t, tcrit(14, 95), tcrit(14, 98), 1 - tcdf(t, 14))
    print("8-19", pstat(55, 80, .77)); z = pstat(63, 200, .25); print("8-20", z, 1 - zt(z))
    print("board z", zstat(11.2, 12.4, 2, 15), "t", zstat(42.1, 36, 5.3, 24), tcrit(23, 99), "p", pstat(26, 50, .6))
