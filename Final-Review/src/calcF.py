"""Every number quoted in the final-review files, computed here."""
import sys, math, statistics as st
sys.path.insert(0, "/home/user/STAT2101/Chapter7/src"); sys.path.insert(0, "/home/user/STAT2101/Chapter5/src")
from calc7 import phi, tcrit, tcdf
from calc5 import binom
def zt(z): return round(phi(round(z, 2)), 4)          # Table E lookup (z to 2 dp)
def pc(xs): return 3 * (st.mean(xs) - st.median(xs)) / st.stdev(xs)
if __name__ == "__main__":
    m, s = 70, 12
    print("marks", zt((40-m)/s), 1-zt((40-m)/s), zt((85-m)/s), 1-zt(1.25), zt(1.25)-.5, zt(1.25)-zt(-2.5), "A cut", m+1.645*s, m+1.65*s)
    print("6-7", zt(1.5)-zt(-.5), 1-zt(1.1), "6-8", 100*zt(-1.33))
    print("teachers", zt((45000-47750)/5680), zt((35000-47750)/5680), zt(-.48)-zt(-2.24), 1-zt((40000-47750)/5680), (40000-47750)/5680)
    print("ex36", 85+1.78*6)
    inv=[5,29,34,44,45,63,68,74,74,81,88,91,97,98,113,118,151,158]; runs=[30,59,69,50,58,71,55,43,66,52,56,62,36,13,29,17,3]
    for d in (inv, runs): print("PC", st.mean(d), st.median(d), st.stdev(d), pc(d))
    print("6-13", (26.3-25)/(3/math.sqrt(20)), 1-zt(1.94)); print("6-14", zt(1.33)-zt(-2))
    sd=math.sqrt(200*.25*.75); print("6-16", sd, (61.5-50)/sd, (62.5-50)/sd, zt(2.04)-zt(1.88), "exact", binom(200,62,.25))
    sd=math.sqrt(400*.22*.78); print("15", sd, (92.5-88)/sd, zt((92.5-88)/sd))
    sd=math.sqrt(200*.1*.9); print("6-17", sd, (9.5-20)/sd, 1-zt((9.5-20)/sd))
    print("coin100", zt(.1)-zt(-.1), 1-zt(-.1))
    p=1-.711; mu=150*p; sd=math.sqrt(150*p*(1-p)); print("16", mu, sd, (50.5-mu)/sd, 1-zt((50.5-mu)/sd))
    print("8-5", (26343-24672)/(3251/math.sqrt(35)), "8-6", (5950-5700)/(659/6), 1-zt(2.28))
    print("8-12", (17.7-16.3)/(1.8/math.sqrt(10)), tcrit(9,.95), "8-16", (40.6-36.7)/(6/math.sqrt(15)), 1-tcdf(2.517,14))
    print("8-19", (55/80-.77)/math.sqrt(.77*.23/80)); z=(63/200-.25)/math.sqrt(.25*.75/200); print("8-20", z, 1-zt(z))
    print("board z", (11.2-12.4)/(2/math.sqrt(15)), "board t", (42.1-36)/(5.3/math.sqrt(24)), tcrit(23,.99), "board p", (26/50-.6)/math.sqrt(.24/50))
    x=[6,2,15,9,12,5,8]; y=[82,86,43,74,58,90,78]; n=7
    Sx,Sy,Sxy,Sx2,Sy2=sum(x),sum(y),sum(a*b for a,b in zip(x,y)),sum(a*a for a in x),sum(b*b for b in y)
    r=(n*Sxy-Sx*Sy)/math.sqrt((n*Sx2-Sx**2)*(n*Sy2-Sy**2)); a=(Sy*Sx2-Sx*Sxy)/(n*Sx2-Sx**2); b=(n*Sxy-Sx*Sy)/(n*Sx2-Sx**2)
    print("ch10", Sx,Sy,Sxy,Sx2,Sy2, r, a, b, a+b*15, r*r, r*math.sqrt((n-2)/(1-r*r)), tcrit(5,.95))
    print("ch7", 54-1.96*6/math.sqrt(50), 54+1.96*6/math.sqrt(50))

def scenario():
    """One story asked as a Ch6, 6-3, 7 and 8 question: Moodle minutes per day, mu 52, sigma 10."""
    mu, sg, n, xbar = 52, 10, 25, 55
    se = sg / math.sqrt(n)
    return dict(ind_z=(60 - mu) / sg, ind_p=1 - zt((60 - mu) / sg), se=se, mean_z=(xbar - mu) / se, mean_p=1 - zt((xbar - mu) / se),
                ci=(xbar - 1.96 * se, xbar + 1.96 * se), E=1.96 * se, test_z=(xbar - mu) / se, pval=1 - zt((xbar - mu) / se),
                t_crit_ci=tcrit(24, 95), t_E=tcrit(24, 95) * se, t_crit_test=tcrit(24, 90), cut=mu + 1.28 * sg,
                ph=14 / 40, pci=(14/40 - 1.96 * math.sqrt(.35 * .65 / 40), 14/40 + 1.96 * math.sqrt(.35 * .65 / 40)),
                pz=(14/40 - .5) / math.sqrt(.25 / 40), approx_z=(14.5 - 20) / math.sqrt(10), approx_p=zt((14.5 - 20) / math.sqrt(10)),
                nsize=math.ceil((1.96 * 10 / 3) ** 2))
if __name__ == "__main__":
    for k, v in scenario().items(): print(k, v)

def drill():
    r = {}
    r[1] = ((490-500)/8, zt(-1.25)); r[2] = ((497-500)/(8/4), zt(-1.5))
    E = 1.96*8/math.sqrt(40); r[3] = (E, 498-E, 498+E)
    t = (497-500)/(6/math.sqrt(12)); r[4] = (t, tcrit(11, 90))
    r[5] = ((2.58*8/2)**2, math.ceil((2.58*8/2)**2))
    E = 1.65*math.sqrt(.23*.77/200); r[6] = (E, .23-E, .23+E)
    z = (.23-.2)/math.sqrt(.16/200); r[7] = (z, 1-zt(z))
    sd = math.sqrt(200*.2*.8); z = (50.5-40)/sd; r[8] = (sd, z, 1-zt(z))
    r[9] = 500+1.96*8; r[10] = binom(8, 1, .1)
    return r
def ch4():
    return dict(two_aces=4/52*3/51, kh=16/52, atleast=1-.9**3, committee=10*4/84,
                f_given_s=40/100, s_given_f=40/110, f_or_s=(110+100-40)/200)
if __name__ == "__main__":
    for k, v in drill().items(): print(k, v)
    print(ch4())
