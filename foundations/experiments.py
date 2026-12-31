#!/usr/bin/env python3
"""Six experiments on the open problems in core.md. Results: experiments.md.

A. Probability (O1)   B. Quantum structure (O5)   C. Forgetting (O8)   D. Selves (O3)
E. How a shared world forms (O5)   F. Which chances are possible (O1)
Standard library only. Random choices use fixed seeds, so every run is the same.
Run: python3 foundations/experiments.py [A B C D E F]
"""
import cmath, math, random, sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from multiprocessing import Pool


# ---------- A. Probability ----------

def near70(n, p):
    """Share of all n-place paths whose proportion of 1s is 65-75%, if 1 has share p."""
    lo, hi = -(-65 * n // 100), 75 * n // 100
    lg = lambda k: (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
                    + k * math.log(p) + (n - k) * math.log(1 - p))
    return sum(math.exp(lg(k)) for k in range(lo, hi + 1))


def grouped(b):
    """Read b equally common 0/1 places as a number; call it 'yes' if below 70%."""
    return F(sum(10 * v < 7 * 2 ** b for v in range(2 ** b)), 2 ** b)


def logadd(v):
    m = max(v)
    return m if m == -math.inf else m + math.log(sum(math.exp(a - m) for a in v))


def log_common(x, K, open_places):
    """Log share of paths beginning with x, over look-up rules of memory 0..K with
    simplicity weights 2^-(k+1), plus half the weight on paths with no rule.
    Closed rules: each remembered situation fixes the next place.
    Open rules: with weight 1/2 it is fixed; with weight 1/2 it is left open, and
    every split between 0 and 1 is then equally common (Laplace)."""
    terms = [math.log(.5) - len(x) * math.log(2)]
    for k in range(K + 1):
        if len(x) <= k:
            terms.append(math.log(.5) - (k + 1) * math.log(2) - len(x) * math.log(2))
            continue
        seen = defaultdict(lambda: [0, 0])
        for i in range(k, len(x)):
            seen[x[i - k:i]][x[i] == "1"] += 1
        s = -k * math.log(2)
        for a, b in seen.values():
            fixed = .5 * ((a == 0) + (b == 0))
            if open_places:
                split = math.exp(math.lgamma(a + 1) + math.lgamma(b + 1) - math.lgamma(a + b + 2))
                fixed = .5 * fixed + .5 * split
            s += math.log(fixed) if fixed else -math.inf
        terms.append(math.log(.5) - (k + 1) * math.log(2) + s)
    return logadd(terms)


def next_one(x, K, open_places):
    a, b = (log_common(x + c, K, open_places) for c in "10")
    return 1 / (1 + math.exp(b - a))


def _predict(job):
    p, n, seed = job
    r = random.Random(seed)
    x = "".join("1" if r.random() < p else "0" for _ in range(n))
    return next_one(x, 12, False), next_one(x, 12, True)


# Shares written with b binary digits (1/2, then 1/4 and 3/4, ...), simpler ones more common.
SHARES = [(a / 2 ** b, 2.0 ** -b / 2 ** (b - 1)) for b in range(1, 9) for a in range(1, 2 ** b, 2)]
SHARES = [(math.log(p), math.log(1 - p), math.log(w / (1 - 2 ** -8))) for p, w in SHARES]


def log_mirror(x, mirror, simple, K=12):
    """Open rules again. mirror: with weight 1/2 a rule treats opposites alike.
    simple: simpler shares are more common, instead of all shares alike."""
    ln2, n = math.log(2), len(x)
    terms = [math.log(.5) - n * ln2]
    for k in range(K + 1):
        base = math.log(.5) - (k + 1) * ln2 - min(k, n) * ln2
        if n <= k:
            terms.append(base)
            continue
        kinds = (0, 1) if mirror and k else (0,)
        for m in kinds:
            seen = defaultdict(lambda: [0, 0])
            for i in range(k, n):
                s, b = x[i - k:i], int(x[i])
                if m and s[0] == "1":
                    s, b = s.translate({48: 49, 49: 48}), 1 - b
                seen[s][b] += 1
            total = base - math.log(len(kinds))
            for a, b in seen.values():
                share = (logadd([w + b * p + a * q for p, q, w in SHARES]) if simple else
                         math.lgamma(a + 1) + math.lgamma(b + 1) - math.lgamma(a + b + 2))
                fixed = (a == 0) + (b == 0)
                total += logadd([math.log(.25 * fixed) if fixed else -math.inf, math.log(.5) + share])
            terms.append(total)
    return logadd(terms)


def _mirror(job):
    mirror, simple = job
    f = lambda x: log_mirror(x, mirror, simple)
    go = lambda p, n: math.exp(f((p * 40)[:n + 8]) - f((p * 40)[:n]))
    learned = []
    for s in range(12):
        r = random.Random(s)
        x = "".join("1" if r.random() < .7 else "0" for _ in range(300))
        learned.append(1 / (1 + math.exp(f(x + "0") - f(x + "1"))))
    return job, [go("01", n) for n in (8, 16, 24, 40)], [go("001", n) for n in (8, 16, 24, 40)], sum(learned) / 12


def exp_a(pool):
    print("A. PROBABILITY")
    print("  A1. share of paths with 65-75% ones, all paths equally common:",
          {n: f"{near70(n, .5):.2g}" for n in (20, 100, 1000)})
    print("  A2. grouping equally common paths: share of 'yes' from b places:",
          {b: f"{float(grouped(b)):.4f}" for b in (3, 6, 10, 16)})
    print("      ...then share of paths with 65-75% 'yes' over n trials:",
          {n: f"{near70(n, .7):.4f}" for n in (20, 100, 1000)})
    print("  A3. chance given to the next 1, after n irregular places (mean of 60 paths)")
    for p in (.5, .7, .9):
        for n in (30, 100, 300):
            res = pool.map(_predict, [(p, n, 1000 * n + s) for s in range(60)])
            c, o = (sum(v) / len(v) for v in zip(*res))
            print(f"      true {p:.0%}, past {n:3}: closed rules {c:.3f}   open rules {o:.3f}")
    print("  A4. does order still carry forward with open rules? 0101..., next 8 places")
    for n in (4, 8, 12, 16, 24):
        alt = "01" * 40
        v = [math.exp(log_common(alt[:n + 8], 12, o) - log_common(alt[:n], 12, o)) for o in (False, True)]
        print(f"      past {n:2}: closed {v[0]:.4f}   open {v[1]:.4f}")
    flip = str.maketrans("01", "10")
    r = random.Random(4)
    xs = ["".join(r.choice("0111") for _ in range(40)) for _ in range(50)]
    print("  A5. adding a mirror symmetry, and simplicity for shares: next 8 places, past 8, 16, 24, 40")
    for (m, s), alt, three, l in pool.map(_mirror, [(0, 0), (1, 0), (0, 1), (1, 1)], 1):
        print(f"      mirror {m} simple shares {s}: 0101 " + " ".join(f"{v:.3f}" for v in alt)
              + "   001 " + " ".join(f"{v:.3f}" for v in three) + f"   true 70% learned as {l:.3f}")
    print("      opposites equally common:", all(abs(log_common(x, 12, True) - log_common(x.translate(flip), 12, True)) < 1e-9 for x in xs))


# ---------- B. Quantum structure ----------

I2, X, Z = [[1, 0], [0, 1]], [[0, 1], [1, 0]], [[1, 0], [0, -1]]
Y = [[0, -1j], [1j, 0]]
kron = lambda A, B: [[a * b for a in r for b in s] for r in A for s in B]
mul = lambda A, B: [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
SQUARE = [kron(X, I2), kron(I2, X), kron(X, X),
          kron(I2, Z), kron(Z, I2), kron(Z, Z),
          kron(X, Z), kron(Z, X), kron(Y, Y)]
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)]


def line_sign(line):
    M = mul(mul(SQUARE[line[0]], SQUARE[line[1]]), SQUARE[line[2]])
    s = round(complex(M[0][0]).real)
    assert all(abs(M[i][j] - (s if i == j else 0)) < 1e-12 for i in range(4) for j in range(4))
    for a, b in combinations(line, 2):
        assert mul(SQUARE[a], SQUARE[b]) == mul(SQUARE[b], SQUARE[a])
    return s


def singlet(a, b):
    """Correlation of spins measured at angles a and b, from the state itself."""
    S = lambda t: [[math.cos(t), math.sin(t)], [math.sin(t), -math.cos(t)]]
    v = [0, 2 ** -.5, -2 ** -.5, 0]
    M = kron(S(a), S(b))
    return sum(v[i] * M[i][j] * v[j] for i in range(4) for j in range(4))


def exp_b(pool=None):
    print("\nB. QUANTUM STRUCTURE")
    best = max(abs(a * b + a * d + c * b - c * d) for a, c, b, d in product((1, -1), repeat=4))
    q = abs(singlet(0, math.pi / 4) + singlet(0, -math.pi / 4)
            + singlet(math.pi / 2, math.pi / 4) - singlet(math.pi / 2, -math.pi / 4))
    print(f"  B1. Bell-CHSH: best of all 16 fixed-answer paths {best}; quantum theory {q:.4f}")
    signs = [line_sign(l) for l in LINES]
    good = Counter(sum(v[a] * v[b] * v[c] == s for (a, b, c), s in zip(LINES, signs))
                   for v in product((1, -1), repeat=9))
    print(f"  B2. Mermin square: line products {signs}; of 512 complete answer sheets, lines satisfied: {dict(good)}")
    # Perspectives: answers to questions that can be asked together (within one line).
    full = [dict(zip(l, v)) for l, s in zip(LINES, signs) for v in product((1, -1), repeat=3) if math.prod(v) == s]
    persp = {frozenset(c) for f in full for r in range(4) for c in combinations(f.items(), r)}
    fits = lambda p, f: all(f.get(k) == v for k, v in p)
    C = {p: [i for i, f in enumerate(full) if all(f.get(k, v) == v for k, v in p)] for p in persp}
    flips = [f for f in product((1, -1), repeat=9) if all(f[a] * f[b] * f[c] == 1 for a, b, c in LINES)]
    turn = lambda p, f: frozenset((k, v * f[k]) for k, v in p)
    fixed = [p for p in persp if all(turn(p, f) == p for f in flips)]
    closed = all(turn(p, f) in persp for p in persp for f in flips)
    everything = [p for p in persp if len(C[p]) == len(full)]
    tot = lambda S: [sum(full[i].get(k, 0) for i in S) for k in range(9)]
    inverse = all(tot(C[p]) == [-t for t in tot(set(range(len(full))) - set(C[p]))] for p in persp)
    print(f"  B3. same questions, asked only together when they can be: {len(persp)} perspectives, {len(full)} largest")
    print(f"      swaps of opposites that respect the rules: {len(flips)}; they keep the set of perspectives: {closed}")
    print(f"      perspectives that exclude nothing: {len(everything)} (the empty one: {everything == [frozenset()]})")
    print(f"      perspectives equal to their own opposite: {len(fixed)} (the empty one: {fixed == [frozenset()]})")
    print(f"      whole adds to zero: {not any(tot(range(len(full))))}; everything else is the inverse: {inverse}")


# ---------- C. Forgetting ----------

def _forget(job):
    """Look-up rules of memory k: weight of paths showing 0101... (either phase)
    in places t..t+m, and of those that continue for 8 more."""
    k, lo, hi, cases = job
    size, mask = 2 ** k, 2 ** k - 1
    longest = max(t + m for t, m in cases) + 8
    out = [[0, 0] for _ in cases]
    for f in range(lo, hi):
        for s in range(size):
            x, state = s, s
            for _ in range(longest - k):
                b = f >> state & 1
                x = x << 1 | b
                state = (state << 1 | b) & mask
            for c, (t, m) in enumerate(cases):
                w = x >> (longest - t - m - 8) & ((1 << (m + 8)) - 1)
                alt = int(("01" * 40)[:m + 8], 2)
                if w >> 8 == alt >> 8:
                    out[c][0] += 1
                    out[c][1] += w == alt
    return k, out


def exp_c(pool):
    print("\nC. FORGETTING (look-up rules, memory up to 4, simplicity weights, half the weight has no rule)")
    cases = [(0, 16), (0, 8), (0, 4), (8, 8), (16, 8), (8, 4), (16, 4), (16, 16)]
    jobs = [(k, 0, 2 ** 2 ** k, cases) for k in range(4)]
    jobs += [(4, a, a + 4096, cases) for a in range(0, 65536, 4096)]
    tot = {k: [[0, 0] for _ in cases] for k in range(5)}
    for k, out in pool.imap_unordered(_forget, jobs):
        for c in range(len(cases)):
            for j in (0, 1):
                tot[k][c][j] += out[c][j]
    W = [2.0 ** -(k + 1) for k in range(5)]
    for c, (t, m) in enumerate(cases):
        r = [sum(w * tot[k][c][j] / 2 ** (2 ** k + k) for k, w in enumerate(W)) / sum(W) for j in (0, 1)]
        ans = (.5 * r[1] + .5 * 2.0 ** -(m + 8)) / (.5 * r[0] + .5 * 2.0 ** -m)
        print(f"  first {t:2} places forgotten, last {m:2} remembered: chance the pattern continues {ans:.4f}")


# ---------- D. What makes a part of a path a self? ----------

NODES = 6
STATES = list(range(2 ** NODES))
SPLITS = [m for m in range(1, 2 ** (NODES - 1))]          # one side of each two-way split


def network(r, readers):
    """Each node's next value is a random function of the nodes it reads."""
    nxt = [0] * len(STATES)
    for i, reads in enumerate(readers):
        while True:
            table = [r.randrange(2) for _ in range(2 ** len(reads))]
            if 0 < sum(table) < len(table):
                break
        for s in STATES:
            nxt[s] |= table[sum((s >> j & 1) << a for a, j in enumerate(reads))] << i
    return nxt


def entropy(counts):
    n = sum(counts)
    return -sum(c / n * math.log2(c / n) for c in counts if c)


def leak(nxt, m):
    """Digits per step by which each side is steered by the other."""
    total = 0
    for side in (m, ~m & (len(STATES) - 1)):
        given = defaultdict(Counter)
        for s in STATES:
            given[s & side][nxt[s] & side] += 1
        total += sum(entropy(c.values()) for c in given.values()) / len(given)
    return total


def best(nxt, how):
    score = {}
    for m in SPLITS:
        small = min(bin(m).count("1"), NODES - bin(m).count("1"))
        if how == "equal halves" and small != NODES // 2:
            continue
        score[m] = leak(nxt, m) / (small if how == "per place" else 1)
    low = min(score.values())
    return {m for m, v in score.items() if v < low + 1e-9}


def _selves(job):
    kind, seed = job
    r = random.Random(f"{kind}-{seed}")
    if kind == "random":
        readers = [r.sample(range(NODES), 2) for _ in range(NODES)]
    else:                                                  # two groups of three, plus cross links
        readers = [[j for j in range(3 * (i // 3), 3 * (i // 3) + 3)] for i in range(NODES)]
        for i in r.sample(range(NODES), kind):
            readers[i][r.randrange(3)] = r.choice([j for j in range(NODES) if j // 3 != i // 3])
    nxt = network(r, readers)
    return kind, [best(nxt, h) for h in ("plain", "per place", "equal halves")]


def exp_d(pool):
    print("\nD. SELVES: can the self/world line be found from the path alone? (300 worlds of 6 places each)")
    planted = 0b000111
    for kind in (0, 1, 2, 4, 6, "random"):
        rows = [b for _, b in pool.imap_unordered(_selves, [(kind, s) for s in range(300)], 10)]
        n = len(rows)
        line = f"  cross links {kind!s:6}: "
        if kind != "random":
            line += "built-in line is the single best: " + ", ".join(
                f"{h} {sum(b[i] == {planted} for b in rows)/n:.0%}" for i, h in enumerate(("plain", "per place", "halves"))) + "; "
        line += f"one single best line: plain {sum(len(b[0]) == 1 for b in rows)/n:.0%}, per place {sum(len(b[1]) == 1 for b in rows)/n:.0%}"
        line += f"; the two measures share an answer: {sum(bool(b[0] & b[1]) for b in rows)/n:.0%}"
        print(line)


# ---------- E. How a shared world forms ----------
# A system answers one question, both ways, equally. Each piece of its surroundings
# takes a faint copy: the two states of a piece overlap by c (0 = perfect copy, 1 = none).
# An observer reads m pieces in the best way quantum theory allows (Helstrom).

def reads_right(c, m):
    return (1 + math.sqrt(1 - c ** (2 * m))) / 2


def by_state(c, m):
    """The same agreement for two observers, from the full quantum state (8 numbers)."""
    o = c ** m                                             # m pieces act as one piece with overlap c^m
    t = math.acos(o) / 2
    e = [(math.cos(t), math.sin(t)), (math.cos(t), -math.sin(t))]
    h = 2 ** -.5
    read = [(h, h), (h, -h)]                               # the best reading for two equal states
    same = 0
    for s in (0, 1):
        for r in (0, 1):
            amp = 2 ** -.5 * (e[s][0] * read[r][0] + e[s][1] * read[r][1]) ** 2
            same += amp ** 2
    return same


def exp_e(pool=None):
    print("\nE. SHARED WORLD: two observers read separate pieces of the surroundings")
    for c in (.99, .9, .5):
        row = []
        for m in (1, 5, 20, 100, 400):
            p = reads_right(c, m)
            two, ten = p * p + (1 - p) ** 2, p ** 10 + (1 - p) ** 10
            assert abs(two - by_state(c, m)) < 1e-9
            row.append(f"{m}: {two:.1%} / {ten:.1%}")
        print(f"  overlap {c}: pieces read: two agree / ten all agree   " + "   ".join(row))
    # Perfect copies, but both observers put a different question, turned by an angle.
    # Unread copies elsewhere leave the pair in an equal mix of 00 and 11.
    out = []
    for deg in (0, 30, 60, 90):
        t = math.radians(deg) / 2
        v = {1: (math.cos(t), math.sin(t)), -1: (-math.sin(t), math.cos(t))}
        out.append(f"{deg} degrees: {sum(.5 * v[a][s] ** 4 for a in v for s in (0, 1)):.0%}")
    print("  perfect copies, both ask a question turned by", ", ".join(out))
    print("  each answer, over the whole: 50%, whatever is read")


# ---------- F. Which chances are possible? ----------
# In quantum theory each answer is a direction, and answers that exclude one another are
# at right angles. A chance rule gives every direction a share. H2 says the share does not
# depend on which other answers are asked about with it, so the shares of any full set of
# directions at right angles have the same total.

PRIME = 2 ** 61 - 1


def rank(rows):
    """Exact rank, in whole-number arithmetic modulo a large prime."""
    rows, rk = [r[:] for r in rows], 0
    for c in range(len(rows[0])):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], -1, PRIME)
        top = [v * inv % PRIME for v in rows[rk]]
        rows[rk] = top
        for i in range(rk + 1, len(rows)):
            f = rows[i][c]
            if f:
                rows[i] = [(a - f * b) % PRIME for a, b in zip(rows[i], top)]
        rk += 1
    return rk


def frame(r, dim):
    """A random full set of directions at right angles, with exact fractions mod PRIME."""
    if dim == 2:
        a, b = r.randrange(1, 10 ** 6), r.randrange(1, 10 ** 6)
        n = pow(a * a + b * b, -1, PRIME)
        c, s = (a * a - b * b) * n % PRIME, 2 * a * b * n % PRIME
        return [(c, s), (-s % PRIME, c)]
    a, b, c, d = (r.randrange(1, 10 ** 6) for _ in range(4))
    n = pow(a * a + b * b + c * c + d * d, -1, PRIME)
    return [tuple(v * n % PRIME for v in row) for row in (
        (a*a + b*b - c*c - d*d, 2 * (b*c - a*d), 2 * (b*d + a*c)),
        (2 * (b*c + a*d), a*a - b*b + c*c - d*d, 2 * (c*d - a*b)),
        (2 * (b*d - a*c), 2 * (c*d + a*b), a*a - b*b - c*c + d*d))]


def allowed_rules(dim, degree):
    """How many independent rules, among all polynomials up to 'degree' on the circle or
    sphere, give every full set of right-angled directions the same total."""
    powers = [e for e in product(range(degree + 1), repeat=dim) if sum(e) <= degree and e[-1] <= 1]
    r = random.Random(dim)
    rows = []
    for _ in range(len(powers) + 20):
        row = [0] * len(powers)
        for v in frame(r, dim):
            for i, e in enumerate(powers):
                t = 1
                for x, k in zip(v, e):
                    t = t * pow(x, k, PRIME) % PRIME
                row[i] = (row[i] + t) % PRIME
        rows.append(row + [PRIME - 1])                     # last unknown: the common total
    return len(powers), len(powers) + 1 - rank(rows)


def exp_f(pool=None):
    print("\nF. WHICH CHANCES ARE POSSIBLE?")
    print("  F1. a 70:30 question; the 30 is then divided into more and more equal parts.")
    print("      chance of the 70 answer if shares follow (amplitude)^r:")
    for r in (0, 1, 2, 3, 4):
        row = []
        for parts in (1, 2, 3, 10):
            a, b = .7 ** (r / 2), parts * (.3 / parts) ** (r / 2)
            row.append(f"{a / (a + b):.1%}")
        print(f"      r = {r}{' (count outcomes)' if r == 0 else ''}: undivided, 2, 3, 10 parts: " + "  ".join(row))
    print("  F2. all rules that do not depend on what else is asked (polynomials up to the given degree)")
    for dim, born in ((3, 6), (2, 3)):
        for degree in (2, 4, 6, 8):
            n, k = allowed_rules(dim, degree)
            print(f"      {dim} answers, degree {degree}: {k} of {n} independent rules survive; the quantum rule has {born}")
    # F3. seven of ten: swapping two equal parts here is undone by a swap in the surroundings
    parts = [("yes" if j < 7 else "no", j) for j in range(10)]
    state = {(p, p[1]): 1 for p in parts}
    undone = all({((parts[b] if s == parts[a] else parts[a] if s == parts[b] else s),
                   (b if e == a else a if e == b else e)): v for (s, e), v in state.items()} == state
                 for a, b in combinations(range(10), 2))
    yes = sum(s[0] == "yes" for s, _ in state)
    print(f"  F3. ten equal parts, every swap can be undone from outside: {undone}; 'yes' has {yes} of {len(state)}")
    print(f"      a 70% chance needs an angle of {math.degrees(math.acos(math.sqrt(.7))):.1f} degrees between what is settled and what is asked")


if __name__ == "__main__":
    want = [a.upper() for a in sys.argv[1:]] or list("ABCDEF")
    with Pool(4) as pool:
        for name, f in zip("ABCDEF", (exp_a, exp_b, exp_c, exp_d, exp_e, exp_f)):
            if name in want:
                f(pool)
                sys.stdout.flush()
