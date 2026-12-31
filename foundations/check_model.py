"""Finite checks of the theorems in core.md. Exhaustive for small sizes; the
proofs in core.md cover the general case. Run: python3 check_model.py"""
import itertools as it, math, random

N = 5
X = list(it.product((0, 1), repeat=N))
P = list(it.product((0, 1, None), repeat=N))          # None = undetermined
C = {p: frozenset(x for x in X if all(a is None or a == b for a, b in zip(p, x))) for p in P}
size = lambda p: sum(a is not None for a in p)
empty = (None,) * N
flip = lambda x, f: tuple(a if a is None else a ^ b for a, b in zip(x, f))
extends = lambda p, q: all(a is None or a == b for a, b in zip(p, q))   # q keeps all of p
agree = lambda p, q: all(a is None or b is None or a == b for a, b in zip(p, q))

def t1(): return [p for p in P if len(C[p]) == len(X)] == [empty]
def t2(): return [p for p in P if all(frozenset(flip(x, f) for x in C[p]) == C[p] for f in X)] == [empty]
def t3():  # power-set algebras: an element equal to its complement only when 0 = 1
    return all(any(s == (2**n - 1) ^ s for s in range(2**n)) == (2**n == 1) for n in range(8))
def t4():
    return all(extends(p, q) == (C[q] <= C[p]) for p in P for q in P) and \
           all(len(C[p]) / len(X) == 2.0 ** -size(p) for p in P)
def t5(): return all(agree(p, q) == bool(C[p] & C[q]) for p in P for q in P)
def t6():  # dropping the fixed places maps C_p one-to-one onto all shorter sequences
    for p in P:
        rest = [tuple(b for a, b in zip(p, x) if a is None) for x in C[p]]
        if sorted(rest) != sorted(it.product((0, 1), repeat=N - size(p))): return False
    return True
def t7():  # no map from A onto all two-valued functions on A
    for n in range(4):
        F = list(it.product((0, 1), repeat=n))
        if any(set(f) == set(F) for f in it.product(F, repeat=n)): return False
    return True
def t8(): return [p for p in P if flip(p, (1,) * N) == p] == [empty]
def t9(): return not [x for x in X if all(flip(x, f) == x for f in X)] and \
                 all({flip(x, f) for x in X} == set(X) for f in X)
def t10():  # any weight that is equal for a path and its opposite, not only the uniform one
    rng = random.Random(0)
    for _ in range(200):
        w = {}
        for x in X: w[x] = w.get(flip(x, (1,) * N), rng.randrange(1, 1000))
        if any(sum(w[x] if x[i] else -w[x] for x in X) for i in range(N)): return False
    return True
def t11():
    c = [sum((1, 1) not in zip(s, s[1:]) for s in it.product((0, 1), repeat=n)) for n in range(1, 16)]
    return c[:6] == [2, 3, 5, 8, 13, 21] and all(c[i] == c[i-1] + c[i-2] for i in range(2, 15)) \
        and abs(c[-1] / c[-2] - (1 + math.sqrt(5)) / 2) < 1e-5
def t12(): return all(sum(2**m for m in range(n - k)) / 2**n < 2.0**-k for n in range(1, 40) for k in range(n))
def t13():  # count paths directly for all 16 rules, over 400 steps
    phi, seen = (1 + math.sqrt(5)) / 2, set()
    for a, b, c, d in it.product((0, 1), repeat=4):  # is 00, 01, 10, 11 allowed?
        z, o, totals = 1, 1, []
        for _ in range(400):
            z, o = a * z + b * o, c * z + d * o
            totals.append(z + o)
        g = (totals[-1] / totals[-3]) ** 0.5 if totals[-1] else 0
        near = [v for v in (0, 1, phi, 2) if abs(g - v) < 5e-3]
        if not near: return False
        seen.add(near[0])
    return seen == {0, 1, phi, 2}
def t14():  # signed swaps of three coordinates; members in one orbit get equal shares
    rng = random.Random(1)
    even = lambda v: (v[1], v[2], v[0])
    sign = lambda v: tuple(-a for a in v)
    for g, only_zero in ((even, False), (sign, True)):
        for _ in range(200):
            total, nonzero = [0, 0, 0], False
            for _ in range(5):
                v, share = tuple(rng.randrange(-9, 10) for _ in range(3)), rng.randrange(1, 9)
                orbit = [v]
                while g(orbit[-1]) != v: orbit.append(g(orbit[-1]))
                for u in orbit: total = [t + share * a for t, a in zip(total, u)]
            if g(tuple(total)) != tuple(total) or (only_zero and any(total)): return False
    return True
def t15():
    rng, opp = random.Random(2), (1,) * N
    # (a) the 0/1 model: every perspective against all the paths it excludes, with equal
    #     shares and with any shares that are equal for a path and its opposite
    for trial in range(20):
        w = {}
        for x in X: w[x] = w.get(flip(x, opp), 1 if trial == 0 else rng.randrange(1, 1000))
        tot = lambda S: [sum(w[x] * (2 * x[i] - 1) for x in S) for i in range(N)]
        for p in P:
            self_, rest = tot(C[p]), tot([x for x in X if x not in C[p]])
            if any(a != -b for a, b in zip(self_, rest)): return False
            if any(self_) != (p != empty) and trial == 0: return False
    # (b) an even whole that is not zero: only the one-sided parts are inverse
    swap = lambda v: v[::-1]
    side = lambda v: tuple(a - b for a, b in zip(v, swap(v)))
    for _ in range(200):
        half = [tuple(rng.randrange(0, 50) for _ in range(4)) for _ in range(4)]
        vs = half + [swap(v) for v in half]
        for i, v in enumerate(vs):
            rest = tuple(map(sum, zip(*(vs[:i] + vs[i+1:]))))
            if any(a != -b for a, b in zip(side(v), side(rest))): return False
    # (c) it must fail when the whole is not balanced
    return side(tuple(map(sum, zip((1, 0), (3, 1))))) != (0, 0)
def t16():  # the group "number below p" has share p, to within one path in 2^b
    return all(abs(sum(v < p * 2**b for v in range(2**b)) / 2**b - p) <= 2**-b
               for b in range(1, 12) for p in (.1, .3, .5, .7, .95))
def t17():  # a self with 2^m states, on any path, repeats a state within 2^m + 1 moments
    rng = random.Random(3)
    return all(len({rng.randrange(2**m) for _ in range(2**m + 1)}) <= 2**m for m in range(8) for _ in range(20))
def t18():  # nine answers in a square: rows multiply to +1, columns to +1, +1, -1
    return not any(all(v[3*i] * v[3*i+1] * v[3*i+2] == 1 for i in range(3)) and
                   [v[j] * v[j+3] * v[j+6] for j in range(3)] == [1, 1, -1]
                   for v in it.product((1, -1), repeat=9))

if __name__ == "__main__":
    bad = 0
    for i, t in enumerate((t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15, t16, t17, t18), 1):
        ok = t(); bad += not ok
        print(f"T{i:<3}{'ok' if ok else 'FAILED'}")
    raise SystemExit(bad)
