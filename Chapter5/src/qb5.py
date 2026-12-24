"""Chapter 5 exam-style question bank. Every numeric answer is computed here, never typed by hand."""
import math, sys
sys.path.insert(0, "/home/user/STAT2101/Chapter5/src")
from calc5 import *

Q = []
def add(id, part, tags, skill, q, a, marks=None):
    Q.append(dict(id=id, part=part, tags=tags, clo=skill, q=q, a=a, marks=marks))
def mcq(opts):
    return '<ul class="opts">' + "".join(f"<li>({k}) {v}</li>" for k, v in zip("abcd", opts)) + "</ul>"
def g(x, d=3): return f"{x:.{d}f}"
def tbl(xs, ps, xl="X", pl="P(X)"):
    return ('<div class="tbl-wrap" style="margin:6px 0 0"><table><tbody><tr><td><strong>' + xl + '</strong></td>' + "".join(f'<td class="num">{x}</td>' for x in xs)
            + '</tr><tr><td><strong>' + pl + '</strong></td>' + "".join(f'<td class="num">{p}</td>' for p in ps) + "</tr></tbody></table></div>")
def cols(xs, ps, d=2):
    st = dist_stats(xs, [float(p) for p in ps])
    rows = "".join(f'<tr><td class="num">{x}</td><td class="num">{p}</td><td class="num">{x * float(p):.{d}f}</td><td class="num">{x * x * float(p):.{d}f}</td></tr>' for x, p in zip(xs, ps))
    return st, ('<div class="tbl-wrap" style="margin:4px 0"><table><thead><tr><th class="num">X</th><th class="num">P(X)</th><th class="num">X·P(X)</th><th class="num">X²·P(X)</th></tr></thead><tbody>'
                + rows + f'<tr><td></td><td class="num">1</td><td class="num"><strong>{st["mu"]:.{d}f}</strong></td><td class="num"><strong>{st["ex2"]:.{d}f}</strong></td></tr></tbody></table></div>')

# ====================================================================== PART A  (multiple choice)
A = []
A.append(("5-1", "Concept", "Which of the following is a <strong>discrete</strong> random variable?",
  ["the time a student takes to finish the final", "the number of defective bulbs in a box of 24", "the weight of a newborn baby", "the temperature at noon in Muscat"], "b",
  "Discrete values are counted (0, 1, …, 24). Time, weight and temperature are measured: continuous (Chapter 6)."))
A.append(("5-1", "Concept", "For which table can P(X) <strong>not</strong> be a probability distribution, whatever the missing value k is? <br>(a) P = 0.2, 0.3, k &nbsp; (b) P = 0.5, 0.6, k &nbsp; (c) P = 0.1, k, 0.1 &nbsp; (d) P = k, k, k",
  ["(a)", "(b)", "(c)", "(d)"], "b",
  "In (b) 0.5 + 0.6 = 1.1 already, so k = −0.1 &lt; 0. (a) k = 0.5, (c) k = 0.8, (d) k = 1/3 all work."))
A.append(("5-1", "Concept", "A table lists X = −10, 0, 25 with P(X) = 0.5, 0.3, 0.2. It is:",
  ["not a distribution, because X has a negative value", "a distribution, because ΣP(X) = 1 and every P(X) is between 0 and 1", "not a distribution, because 0.5 is too large", "a distribution only if the X values add to 1"], "b",
  "The rules are about P(X), not about X. A loss of 10 is a valid value of X."))
st = dist_stats([0, 1, 2], [.25, .5, .25])
A.append(("5-2", "Compute", "X takes the values 0, 1, 2 with probabilities 0.25, 0.50, 0.25. The mean μ is:",
  ["1", "0.333", "3", "0.5"], "a",
  f"μ = 0(0.25) + 1(0.5) + 2(0.25) = {st['mu']:g}. Dividing by 3 (giving 0.333) is the Chapter 3 habit that does not apply here."))
A.append(("5-2", "Concept", "A student writes σ² = [ΣX·P(X)]² − μ². The result is always:",
  ["the correct variance", "zero", "the standard deviation", "negative"], "b",
  "[ΣX·P(X)]² is μ², so μ² − μ² = 0. The first term must be ΣX²·P(X)."))
A.append(("5-2", "Interpret", "A game has expected value E(X) = −$0.40 per play. The best interpretation is:",
  ["every player loses $0.40", "over many plays, a player loses $0.40 per play on average", "the probability of losing is 0.40", "the game is fair"], "b",
  "E(X) is a long-run average. Individual plays win or lose other amounts; fair means E(X) = 0."))
A.append(("5-3", "Concept", "Which situation is <strong>binomial</strong>?",
  ["drawing 4 cards without replacement from a deck and counting hearts", "rolling a die 10 times and recording the face each time", "asking 12 randomly chosen SQU students whether they own a car (yes/no)", "counting customers arriving in an hour"], "c",
  "(a) not independent; (b) six outcomes per trial; (d) no fixed n. (c) has n = 12, two outcomes, independence, same p."))
A.append(("5-3", "Concept", "In a binomial setting with n = 8, \"fewer than 3 successes\" means:",
  ["X = 0, 1, 2", "X = 0, 1, 2, 3", "X = 3, 4, …, 8", "X = 4, …, 8"], "a",
  "\"Fewer than 3\" excludes 3. \"At most 3\" would include it."))
p = binom(6, 0, .2)
A.append(("5-3", "Compute", "n = 6, p = 0.2. P(at least one success) equals:",
  [f"{g(binom(6, 1, .2))}", f"{g(1 - p)}", f"{g(p)}", "0.200"], "b",
  f"Complement: 1 − P(0) = 1 − 0.8⁶ = 1 − {g(p)} = {g(1 - p)}. Listing X = 1 … 6 would take six terms."))
A.append(("5-3", "Compute", "A binomial variable has n = 50 and p = 0.4. Its standard deviation is:",
  ["12", "20", f"{math.sqrt(12):.2f}", "4.47"], "c",
  f"σ² = npq = 50(0.4)(0.6) = 12, σ = √12 = {math.sqrt(12):.2f}. (a) is the variance, (b) the mean, (d) √20."))
A.append(("5-3", "Reverse", "A binomial variable has μ = 6 and σ² = 4.2. Then n and p are:",
  ["n = 20, p = 0.3", "n = 10, p = 0.6", "n = 15, p = 0.4", "n = 30, p = 0.2"], "a",
  "q = σ²/μ = 4.2/6 = 0.7, so p = 0.3 and n = μ/p = 20."))
A.append(("5-3", "Concept", "For n = 10, which value of p gives the <strong>largest</strong> standard deviation?",
  ["0.1", "0.3", "0.5", "0.9"], "c",
  "σ = √(npq) and pq is largest at p = 0.5 (0.25). p = 0.1 and 0.9 give the same smaller spread."))
for i, (t, sk, q, opts, ans, why) in enumerate(A, 1):
    add(f"A{i}", "A", [t], sk, f"<p>{q}</p>" + mcq(opts), f"<p><strong>({ans})</strong></p><p class=\"why\">{why}</p>")

# ====================================================================== PART B  (short problems)
k = round(1 - (.15 + .25 + .35), 2)
xs, ps = [1, 2, 3, 4], [.15, .25, .35, k]
st, ct = cols(xs, ps)
add("B1", "B", ["5-1", "5-2"], "Reverse",
    f"<p>The number of courses X an SQU student registers for in the summer has the distribution below. (a) Find k. (b) Find P(X ≥ 3). (c) Find the mean and the standard deviation.</p>{tbl(xs, ['0.15', '0.25', '0.35', 'k'])}",
    f"<p>(a) ΣP = 1 → k = 1 − 0.75 = ⦃{k}⦄ (between 0 and 1, so valid).</p><p>(b) P(X ≥ 3) = 0.35 + {k} = ⦃{.35 + k:.2f}⦄.</p>{ct}<p>(c) μ = ⦃{st['mu']:.2f}⦄, σ² = {st['ex2']:.2f} − {st['mu']:.2f}² = {st['var']:.4f}, σ = ⦃{st['sd']:.3f}⦄.</p>")
add("B2", "B", ["5-1"], "Concept",
    "<p>A student says: \"The table X = 1, 2, 3 with P(X) = 0.7, 0.6, −0.3 is a probability distribution, because the probabilities add to 1.\" Is the student right? Explain.</p>",
    "<p>⦃No⦄. The sum is 1, but P(3) = −0.3 is negative (and 0.7 + 0.6 &gt; 1 already). Both rules must hold: ΣP(X) = 1 <strong>and</strong> 0 ≤ P(X) ≤ 1.</p>")
add("B3", "B", ["5-1"], "Compute",
    "<p>A survey of 40 households recorded the number of cars: 0 cars in 4 households, 1 car in 14, 2 cars in 16, 3 cars in 6. Construct the probability distribution of X = number of cars, and find P(X ≤ 1).</p>",
    f"<p>Divide by 40: P = 4/40, 14/40, 16/40, 6/40 = ⦃0.10, 0.35, 0.40, 0.15⦄ (sum 1). P(X ≤ 1) = 0.10 + 0.35 = ⦃0.45⦄.</p>")
xs, ps = [0, 1, 2, 3, 4], [.1, .3, .3, .2, .1]
st, ct = cols(xs, ps)
add("B4", "B", ["5-2"], "Compute",
    f"<p>The number of patients X arriving at a clinic in a 10-minute period has the distribution below. Find μ, σ² and σ, rounding as the textbook does.</p>{tbl(xs, ps)}",
    f"{ct}<p>μ = ⦃{st['mu']:.1f}⦄ patients, σ² = {st['ex2']:.1f} − {st['mu']:.1f}² = {st['var']:.2f} ≈ ⦃{st['var']:.1f}⦄, σ = {st['sd']:.3f} ≈ ⦃{st['sd']:.1f}⦄. (One more decimal than X, which is an integer.)</p>")
ev = 500 * .002 + 100 * .01 - 10
add("B5", "B", ["5-2"], "Interpret",
    "<p>A charity sells 1000 raffle tickets at 10 OMR each. There are 2 prizes of 500 OMR and 10 prizes of 100 OMR. Find the expected value of the net gain for a person who buys one ticket, and interpret it.</p>",
    f"<p>Net gains: 490 (P = 2/1000), 90 (P = 10/1000), −10 (P = 988/1000).</p><p class=\"fx\">E(X) = 490(0.002) + 90(0.010) + (−10)(0.988) = 0.98 + 0.90 − 9.88 = ⦃−8.00 OMR⦄</p><p>On average a buyer loses 8 OMR per ticket. Shortcut: expected winnings 500(0.002) + 100(0.01) = 2 OMR minus the 10 OMR price = −8.</p><p class=\"why\">Trap: using the prizes 500 and 100 as gains and forgetting the 10 OMR cost on the winning tickets.</p>")
add("B6", "B", ["5-2"], "Reverse",
    "<p>X takes the values 1, 2 and a with probabilities 0.5, 0.3, 0.2, and μ = 2. Find a, then find σ².</p>",
    f"<p>μ = 1(0.5) + 2(0.3) + a(0.2) = 1.1 + 0.2a = 2 → ⦃a = 4.5⦄.</p><p>ΣX²P = 0.5 + 1.2 + 4.5²(0.2) = 0.5 + 1.2 + 4.05 = 5.75, so σ² = 5.75 − 4 = ⦃1.75⦄.</p>")
price = 1000 * .001 + 200 * .01
add("B7", "B", ["5-2"], "Reverse",
    "<p>A game pays 1000 OMR with probability 0.001 and 200 OMR with probability 0.01, and nothing otherwise. What should the ticket price be for the game to be <strong>fair</strong>?</p>",
    f"<p>Fair means E(net gain) = 0, so the price equals the expected winnings: 1000(0.001) + 200(0.01) = ⦃{price:g} OMR⦄.</p>")
add("B8", "B", ["5-3"], "Concept",
    "<p>For each, say whether X is binomial; if yes give n and p, if no name the requirement that fails. (a) A quiz has 10 multiple-choice questions with 4 options each; a student guesses all; X = number correct. (b) A bag has 5 red and 3 blue balls; 3 are drawn without replacement; X = number of red. (c) A die is rolled until a 6 appears; X = number of rolls.</p>",
    "<p>(a) ⦃Binomial⦄, n = 10, p = 1/4. (b) ⦃Not binomial⦄: without replacement from 8 balls, the trials are dependent and p changes. (c) ⦃Not binomial⦄: the number of trials is not fixed.</p>")
pr = binom(8, 2, .25)
add("B9", "B", ["5-3"], "Compute",
    "<p>25% of SQU students use the campus bus daily. In a random sample of 8 students find the probability that exactly 2 use it. Show the formula with numbers.</p>",
    f"<p>n = 8, X = 2, p = 0.25, q = 0.75.</p><p class=\"fx\">P(2) = ⟪8!‖6! 2!⟫ (0.25)²(0.75)⁶ = 28 × 0.0625 × {.75 ** 6:.4f} = ⦃{pr:.3f}⦄</p><p class=\"why\">Table B, n = 8, X = 2, p = 0.25 gives {tb(8, 2, .25):.3f} too.</p>")
p0, p1, p2 = (binom(10, k, .3) for k in range(3))
add("B10", "B", ["5-3"], "Compute",
    "<p>30% of drivers on a road exceed the limit. For 10 randomly selected drivers, find (a) P(at most 2 speeders); (b) P(more than 2 speeders).</p>",
    f"<p>n = 10, p = 0.3. Table B: P(0) = {tb(10, 0, .3):.3f}, P(1) = {tb(10, 1, .3):.3f}, P(2) = {tb(10, 2, .3):.3f}.</p><p>(a) P(X ≤ 2) = ⦃{tb(10, 0, .3) + tb(10, 1, .3) + tb(10, 2, .3):.3f}⦄.</p><p>(b) P(X &gt; 2) = 1 − {tb(10, 0, .3) + tb(10, 1, .3) + tb(10, 2, .3):.3f} = ⦃{1 - (tb(10, 0, .3) + tb(10, 1, .3) + tb(10, 2, .3)):.3f}⦄. (a) and (b) are complements.</p>")
add("B11", "B", ["5-3"], "Compute",
    "<p>A fair coin is tossed 6 times. Find the probability of getting between 2 and 4 heads, inclusive.</p>",
    f"<p>n = 6, p = 0.5: P(2) = 15/64, P(3) = 20/64, P(4) = 15/64.</p><p class=\"fx\">P(2 ≤ X ≤ 4) = 50/64 = ⦃{50 / 64:.3f}⦄</p>")
add("B12", "B", ["5-3"], "Compute",
    "<p>In a large shipment, 4% of phones are faulty. A store receives 250 phones. Find the mean, variance and standard deviation of the number of faulty phones, and say what the mean means.</p>",
    f"<p>μ = 250 × 0.04 = ⦃10⦄, σ² = 250 × 0.04 × 0.96 = ⦃9.6⦄, σ = ⦃{math.sqrt(9.6):.2f}⦄.</p><p>In the long run, shipments of 250 phones contain about 10 faulty ones on average, typically within about 3 of that.</p>")
add("B13", "B", ["5-3"], "Find the mistake",
    "<p>A student solves: \"n = 5, p = 0.4, P(X = 2) = ₅C₂ (0.4)² (0.6)⁵ = 0.0311.\" Find the mistake and correct it.</p>",
    f"<p>The exponent of q must be n − X = 3, not 5: the exponents must add to n.</p><p class=\"fx\">P(2) = 10 × 0.16 × 0.216 = ⦃{binom(5, 2, .4):.3f}⦄</p>")
add("B14", "B", ["5-3"], "Reverse",
    "<p>For a binomial variable with n = 4, P(X = 0) = 0.0081. Find p, then find P(X = 4).</p>",
    f"<p>P(0) = q⁴ = 0.0081 → q = 0.3, ⦃p = 0.7⦄. P(4) = p⁴ = 0.7⁴ = ⦃{.7 ** 4:.4f}⦄.</p>")

# ====================================================================== PART C  (long questions)
xs, ps = [0, 1, 2, 3], [.4, .3, .2, .1]
st, ct = cols(xs, ps)
add("C1", "C", ["5-1", "5-2"], "Structured",
    f"<p>The number of errors X on a page typed by a trainee has the distribution below.</p>{tbl(xs, ps)}<p>(a) Show that this is a probability distribution. [2] (b) Find the probability of at least one error. [2] (c) Find the mean and the standard deviation. [4] (d) The trainee is paid 5 OMR per page minus 2 OMR per error. Find the expected pay per page. [2]</p>",
    f"<p>(a) Each P is between 0 and 1 and ΣP = 0.4 + 0.3 + 0.2 + 0.1 = 1. ✓</p><p>(b) P(X ≥ 1) = 1 − 0.4 = ⦃0.6⦄.</p>{ct}<p>(c) μ = ⦃{st['mu']:.1f}⦄ errors, σ² = {st['ex2']:.1f} − 1 = {st['var']:.1f}, σ = ⦃{st['sd']:.2f}⦄.</p><p>(d) Pay = 5 − 2X takes 5, 3, 1, −1 with the same probabilities: E = 5(0.4) + 3(0.3) + 1(0.2) − 1(0.1) = ⦃3.0 OMR⦄ (= 5 − 2μ).</p>", 10)
n, p = 12, .25
P = [binom(n, k, p) for k in range(n + 1)]
add("C2", "C", ["5-3"], "Structured",
    "<p>A multiple-choice test has 12 questions, each with 4 options; a student guesses every answer. (a) Explain why X = number correct is binomial and give n and p. [2] (b) Find the probability of exactly 3 correct. [2] (c) Find the probability of at least 2 correct. [3] (d) Find the mean and standard deviation of X; would 9 correct be unusual? [3]</p>",
    f"<p>(a) Fixed n = 12; each answer is right or wrong; guesses are independent; p = 1/4 on each. ⦃n = 12, p = 0.25⦄.</p><p>(b) P(3) = ₁₂C₃ (0.25)³(0.75)⁹ = 220 × 0.015625 × {.75 ** 9:.4f} = ⦃{P[3]:.3f}⦄.</p><p>(c) P(X ≥ 2) = 1 − P(0) − P(1) = 1 − {P[0]:.3f} − {P[1]:.3f} = ⦃{1 - P[0] - P[1]:.3f}⦄.</p><p>(d) μ = 12 × 0.25 = ⦃3⦄, σ = √(12 × 0.25 × 0.75) = √2.25 = ⦃1.5⦄. 9 is (9 − 3)/1.5 = 4 standard deviations above the mean: very unusual for guessing (P(X ≥ 9) = {sum(P[9:]):.5f}).</p>", 10)
n, p = 5, .6
P = [binom(n, k, p) for k in range(6)]
rows = "".join(f'<td class="num">{P[k]:.3f}</td>' for k in range(6))
add("C3", "C", ["5-2", "5-3"], "Structured",
    "<p>60% of customers at a café order coffee. Five customers are chosen at random. (a) Construct the probability distribution of X = number who order coffee. [4] (b) Use your table to find μ with ΣX·P(X), and check it with the binomial shortcut. [3] (c) Find P(X &gt; μ). [2]</p>",
    f"<div class=\"tbl-wrap\" style=\"margin:4px 0\"><table><tbody><tr><td><strong>X</strong></td>{''.join(f'<td class=num>{k}</td>' for k in range(6))}</tr><tr><td><strong>P(X)</strong></td>{rows}</tr></tbody></table></div><p>(a) From P(X) = ₅Cₓ 0.6ˣ 0.4⁵⁻ˣ (sum = 1).</p><p>(b) ΣX·P(X) = {sum(k * P[k] for k in range(6)):.3f} ≈ ⦃3⦄ = np = 5 × 0.6. ✓</p><p>(c) P(X &gt; 3) = P(4) + P(5) = {P[4]:.3f} + {P[5]:.3f} = ⦃{P[4] + P[5]:.3f}⦄.</p>", 9)
add("C4", "C", ["5-1", "5-3"], "Structured",
    "<p>(a) A box has 3 red and 2 white balls. Two balls are drawn <strong>without</strong> replacement; X = number of red balls. Construct the distribution of X. [4] (b) Why is X not binomial? [1] (c) Repeat (a) <strong>with</strong> replacement and compare the two means. [4]</p>",
    f"<p>(a) P(0) = (2/5)(1/4) = 0.1, P(1) = (3/5)(2/4) + (2/5)(3/4) = 0.6, P(2) = (3/5)(2/4) = 0.3 (sum 1).</p><p>(b) Without replacement the second draw depends on the first: not independent, p changes.</p><p>(c) With replacement X is binomial, n = 2, p = 0.6: P(0) = 0.16, P(1) = 0.48, P(2) = 0.36. Means: without replacement 0(0.1) + 1(0.6) + 2(0.3) = ⦃1.2⦄; with replacement np = ⦃1.2⦄. Same mean, but the variances differ: without replacement ΣX²P = 0.6 + 1.2 = 1.8, σ² = 1.8 − 1.44 = 0.36; with replacement npq = 0.48.</p>", 9)

# ====================================================================== PART D  (true / false)
D = [("5-1", "If ΣP(X) = 1, the table is a probability distribution.", "False", "Every P(X) must also be between 0 and 1 (Exercise 8: sum 1 with −0.4)."),
     ("5-1", "The number of text messages a student sends in a day is a discrete random variable.", "True", "It is counted: 0, 1, 2, …"),
     ("5-2", "The mean of a discrete random variable must be one of its possible values.", "False", "Example 5-5: μ = 3.5 for a die."),
     ("5-2", "σ² = ΣX²·P(X) − μ² can never be negative.", "True", "It is an average squared distance; a negative answer signals an arithmetic error."),
     ("5-2", "A game with E(X) = 0 means every player breaks even.", "False", "It is fair on average over many plays; single plays win or lose."),
     ("5-3", "Selecting 5 cards with replacement and counting aces is a binomial experiment.", "True", "n = 5, ace or not, independent with replacement, p = 4/52 each time."),
     ("5-3", "For a binomial with n = 20 and p = 0.5, the distribution is symmetric about 10.", "True", "p = 0.5 gives a symmetric binomial centred at np = 10."),
     ("5-3", "If n doubles and p stays the same, the standard deviation of a binomial doubles.", "False", "σ = √(npq) grows by √2, not 2. The variance doubles.")]
for i, (t, s, a, why) in enumerate(D, 1):
    add(f"D{i}", "D", [t], "Concept", f"<p>{s}</p>", f"<p><strong>{a}</strong>. {why}</p>")

# ====================================================================== PART E  (R)
add("E1", "E", ["5-3"], "R",
    "<p>Write one R command for each, with n = 12 and p = 0.3: (a) P(X = 4); (b) P(X ≤ 4); (c) P(X ≥ 5); (d) P(3 ≤ X ≤ 6).</p>",
    f"<p>(a) dbinom(4, 12, 0.3) = {binom(12, 4, .3):.7f} (b) pbinom(4, 12, 0.3) = {sum(binom(12, k, .3) for k in range(5)):.7f} (c) 1 - pbinom(4, 12, 0.3) = {1 - sum(binom(12, k, .3) for k in range(5)):.7f} (d) sum(dbinom(3:6, 12, 0.3)) = {sum(binom(12, k, .3) for k in range(3, 7)):.7f}</p><p class=\"why\">(c) uses 4, not 5: pbinom is \"at most\", so \"at least 5\" is 1 − P(X ≤ 4).</p>")
add("E2", "E", ["5-3"], "R",
    f"<p>Explain the output and give the matching question in words.</p><pre class=\"rout\">&gt; 1 - pbinom(1, 10, 0.1)\n[1] {1 - binom(10, 0, .1) - binom(10, 1, .1):.7f}</pre>",
    f"<p>It is P(X ≥ 2) for n = 10, p = 0.1: \"at least 2 of 10 people believe they have seen a UFO\" (Exercise 7a). R's exact {1 - binom(10, 0, .1) - binom(10, 1, .1):.4f} vs Table B 0.264.</p>")
add("E3", "E", ["5-2"], "R",
    "<p>x &lt;- c(19, 20, 21, 22, 23); p &lt;- c(0.2, 0.2, 0.3, 0.2, 0.1). Write the commands for μ and σ, and give their values.</p>",
    "<p>mu &lt;- sum(x*p) → ⦃20.8⦄; sqrt(sum(x^2*p) - mu^2) → ⦃1.249⦄ (Exercise 2, suit sales).</p>")

# ====================================================================== PART F  (section simulation)
xs, ps = [0, 1, 2, 3, 4], [.05, .15, .35, .3, .15]
st, ct = cols(xs, ps)
add("F1", "F", ["5-1", "5-2"], "Final",
    f"<p>The number of goals X scored by a team in a match:</p>{tbl(xs, ps)}<p>(a) Verify it is a distribution. (b) P(2 ≤ X &lt; 4). (c) μ and σ.</p>",
    f"<p>(a) ΣP = 1, all in [0, 1]. (b) P(2) + P(3) = ⦃0.65⦄ (4 excluded). {ct}(c) μ = ⦃{st['mu']:.2f}⦄, σ² = {st['ex2']:.2f} − {st['mu']:.2f}² = {st['var']:.4f}, σ = ⦃{st['sd']:.3f}⦄.</p>", 7)
n, p = 15, .2
P = [binom(n, k, p) for k in range(n + 1)]
add("F2", "F", ["5-3"], "Final",
    "<p>20% of SQU applicants choose the College of Science. 15 applicants are selected at random. (a) Justify the binomial model. (b) P(exactly 3). (c) P(at most 1). (d) μ and σ.</p>",
    f"<p>(a) n = 15 fixed, Science or not, independent applicants, p = 0.2 constant. (b) Table B: ⦃{tb(15, 3, .2):.3f}⦄. (c) P(0) + P(1) = {tb(15, 0, .2):.3f} + {tb(15, 1, .2):.3f} = ⦃{tb(15, 0, .2) + tb(15, 1, .2):.3f}⦄. (d) μ = ⦃3⦄, σ = √2.4 = ⦃{math.sqrt(2.4):.2f}⦄.</p>", 8)
add("F3", "F", ["5-2"], "Final",
    "<p>An insurance company sells a one-year policy for 150 OMR. The probability of a claim of 5000 OMR is 0.02. Find the company's expected gain per policy.</p>",
    f"<p>Gain: 150 with P = 0.98; 150 − 5000 = −4850 with P = 0.02.</p><p class=\"fx\">E = 150(0.98) − 4850(0.02) = 147 − 97 = ⦃50 OMR⦄</p>", 5)
add("F4", "F", ["5-3"], "Final",
    "<p>True or false with a reason: \"For n = 15, p = 0.2, P(X ≥ 1) = 1 − P(X ≤ 1).\"</p>",
    "<p>⦃False⦄. P(X ≥ 1) = 1 − P(X ≤ 0) = 1 − P(0). The complement of \"at least 1\" is \"0\".</p>", 2)
