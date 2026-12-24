import sys, math
sys.path.insert(0, "/home/user/STAT2101/common")
from chapset import tcrit
def sums(x, y):
    n = len(x); return n, sum(x), sum(y), sum(a*b for a, b in zip(x, y)), sum(a*a for a in x), sum(b*b for b in y)
def reg(x, y):
    n, sx, sy, sxy, sxx, syy = sums(x, y)
    r = (n*sxy - sx*sy) / math.sqrt((n*sxx - sx**2) * (n*syy - sy**2))
    a = (sy*sxx - sx*sxy) / (n*sxx - sx**2); b = (n*sxy - sx*sy) / (n*sxx - sx**2)
    t = r * math.sqrt((n - 2) / (1 - r*r))
    return dict(n=n, sx=sx, sy=sy, sxy=sxy, sxx=sxx, syy=syy, r=r, a=a, b=b, t=t)
X = [6, 2, 15, 9, 12, 5, 8]; Y = [82, 86, 43, 74, 58, 90, 78]
if __name__ == "__main__":
    R = reg(X, Y); print(R, R["r"]**2, tcrit(5, 95), tcrit(5, 99))
    ybar = sum(Y)/7; yp = [102.502 - 3.624*x for x in X]
    print("SSR", sum((v-ybar)**2 for v in yp), "SST", sum((v-ybar)**2 for v in Y), ybar)
