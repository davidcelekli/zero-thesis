#!/usr/bin/env python3
"""Memory rules on 0/1 paths, with and without simplicity weighting.

Part 1 asks what different kinds of memory produce.
Part 2 asks whether an orderly past makes an orderly future likely.
Standard library only. Nothing is random: every rule in range is enumerated.
Run: python3 foundations/simulation.py      (one to three minutes, four processes)
"""
from collections import Counter, defaultdict
from itertools import product
from multiprocessing import Pool

PHI = (1 + 5 ** 0.5) / 2


def words(lo, hi):
    return ["".join(w) for n in range(lo, hi + 1) for w in product("01", repeat=n)]


def fib_word(n):
    a, b = "0", "01"
    while len(b) < n:
        a, b = b, b + a
    return b[:n]


# ---------- 1A. Limits: memory k forbids some words of length k+1 ----------

def charpoly(edges, n):
    """Exact characteristic polynomial of the 0/1 transfer matrix."""
    M = [[0] * n for _ in range(n)]
    c = [1]
    for step in range(1, n + 1):
        for i in range(n):
            M[i][i] += c[-1]
        N = [[0] * n for _ in range(n)]
        for i, j in edges:                       # N = A * M
            row, src = N[i], M[j]
            for t in range(n):
                row[t] += src[t]
        c.append(-sum(N[i][i] for i in range(n)) // step)
        M = N
    return tuple(c)


def growth(c):
    """Largest root, by Newton's method from above (0 if paths die out)."""
    c = list(c)
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    if len(c) == 1:
        return 0.0
    x = 2.5
    for _ in range(400):
        p = d = 0.0
        for a in c:
            d = d * x + p
            p = p * x + a
        if d == 0 or p <= 0:
            break
        x -= p / d
    return x


def golden_factor(c):
    c = list(c)
    for i in range(len(c) - 2):                  # divide by x^2 - x - 1
        c[i + 1] += c[i]
        c[i + 2] += c[i]
    return c[-1] == c[-2] == 0


def limits(k):
    states = 2 ** k
    out, cache, values = Counter(), {}, Counter()
    for mask in range(2 ** (2 * states)):
        edges = [(w >> 1, w & (states - 1)) for w in range(2 * states) if mask >> w & 1]
        c = charpoly(edges, states)
        if c not in cache:
            g = growth(c)
            cache[c] = ("dies out" if g == 0 else "frozen" if g < 1.03 else
                        "free" if g > 1.999 else
                        "golden" if golden_factor(c) and abs(g - PHI) < 1e-3 else
                        "other", round(g, 3))
        out[cache[c][0]] += 1
        values[cache[c]] += 1
    return out, values


# ---------- 1B. Short memory that fixes the next step ----------

def longest_cycle(k):
    """Longest repeat over every rule 'next = f(last k)' and every start."""
    best, size = 0, 2 ** k
    for f in range(2 ** size):
        nxt = [((s << 1) & (size - 1)) | (f >> s & 1) for s in range(size)]
        for s in range(size):
            when, t = {}, s
            while t not in when:
                when[t] = len(when)
                t = nxt[t]
            best = max(best, len(when) - when[t])
    return best


# ---------- 1C. Whole memory: the path re-reads its own past ----------
# A rule is (seed, d, w0, w1). Read a place in the path. If it is 0, add w0 to
# the end; if it is 1, add w1. Move the reading place forward by d. Repeat.

def reread(seed, d, w0, w1, n):
    x, i = seed, 0
    out = [seed]
    x = list(seed)
    w0, w1 = list(w0), list(w1)
    while len(x) < n:
        if i >= len(x) or (not w0 and not w1):
            return None                          # memory runs out
        x += w1 if x[i] == "1" else w0
        i += d
        if i > 8 * n:
            return None
    return "".join(x[:n])


def period(x):
    """Smallest p for which the last half of x repeats at least twice, or None."""
    t = x[len(x) // 2:]
    for p in range(1, len(t) // 2 + 1):
        if t[p] == t[0] and t.startswith(t[p:]):
            return p
    return None


def repeats(x, longer):
    """Does the path settle into a repeat? Two copies prove little: the Fibonacci
    word is full of them. So the same period must also hold over the last half of
    a path eight times as long. 'longer' builds that path."""
    p = period(x)
    if p is None:
        return False
    y = longer(8 * len(x))
    if y is None:
        return False
    t = y[len(y) // 2:]
    return t.startswith(t[p:])


def variety(x, n):
    """Number of different n-place words in the last half of x."""
    t = x[len(x) // 2:]
    return len({t[i:i + n] for i in range(len(t) - n + 1)})


def golden_reread(d, w0, w1):
    """Exact test for d = 1: does the path lengthen by a power of phi per pass?"""
    if d != 1:
        return False
    a, b, c, e = w0.count("0"), w1.count("0"), w0.count("1"), w1.count("1")
    if b == 0 or c == 0:
        return False
    tr, det = a + e, a * e - b * c
    l0, l1, m = 2, 1, 1
    while l1 <= tr:
        if l1 == tr and det == (-1) ** m:
            return True
        l0, l1, m = l1, l0 + l1, m + 1
    return False


def reread_rules(maxw=4, maxseed=2, steps=(1, 2, 3)):
    for d in steps:
        for w0 in words(0, maxw):
            for w1 in words(0, maxw):
                for seed in words(1, maxseed):
                    bits = d + sum(2 * len(w) + 1 for w in (w0, w1, seed))
                    yield seed, d, w0, w1, bits


# Telling order from irregularity. In a path with d = 1 the number of different
# n-place words grows no faster than n squared (Ehrenfeucht, Lee & Rozenberg,
# 1975), so going from n = 10 to n = 30 multiplies it by about 9 at most. In a
# coin-toss path it grows exponentially. "Irregular" here means more than 9.
# A finite sample can only miss some words, so this tends to undercount.

def classify_reread(d, N=4096):
    rows = []
    for seed, _, w0, w1, bits in reread_rules(steps=(d,)):
        x = reread(seed, d, w0, w1, N)
        ratio = moved = None
        if x is None:
            kind = "stops"
        elif repeats(x, lambda n: reread(seed, d, w0, w1, n)):
            kind = "repeats"
        else:
            ratio = variety(x, 30) / variety(x, 10)
            kind = "irregular" if ratio > 9 else "ordered, never repeats"
            if kind == "irregular":
                y = reread(("1" if seed[0] == "0" else "0") + seed[1:], d, w0, w1, N)
                if y:
                    h = N // 2
                    moved = sum(a != b for a, b in zip(x[h:], y[h:])) / h
        gold = kind == "ordered, never repeats" and golden_reread(d, w0, w1)
        rows.append((kind, d, bits, seed, w0, w1, ratio, gold, moved))
    return rows


# ---------- 2A. Order test, exact, over look-up rules of every memory length ----------
# Memory k has 2^(2^k) rules 'next = f(last k)'. Writing one down takes about
# 2^k + k + 1 binary digits. H1 weights a rule by 2^-(digits). 'strength' s
# replaces that by 2^-(s * digits): s = 1 is H1, s = 0 treats all rules alike.

def share(x, k):
    """Share of (start, rule) pairs of memory k whose path begins with x."""
    if len(x) <= k:
        return 2.0 ** -len(x)
    seen = {}
    for i in range(k, len(x)):
        if seen.setdefault(x[i - k:i], x[i]) != x[i]:
            return 0.0
    return 2.0 ** -(k + len(seen))


def memory_weights(strength, K):
    logs = [(1 - strength) * 2 ** k - strength * (k + 1) for k in range(K + 1)]
    top = max(logs)
    w = [2.0 ** max(l - top, -1000) for l in logs]
    return [a / sum(w) for a in w]


def common(x, weights, norule):
    """How common paths beginning with x are, if a share 'norule' follow no rule."""
    r = sum(w * share(x, k) for k, w in enumerate(weights) if w > 0)
    return norule * 2.0 ** -len(x) + (1 - norule) * r


def continues(path, n, m, weights, norule):
    return common(path[:n + m], weights, norule) / common(path[:n], weights, norule)


# ---------- 2B. The same test over the re-reading rules ----------

def reread_prefixes(n):
    table = []
    for seed, d, w0, w1, bits in reread_rules():
        x = reread(seed, d, w0, w1, n)
        if x:
            table.append((x, bits))
    return table


def continues_reread(table, path, n, m, simple, norule):
    tot = a = b = 0.0
    for x, bits in table:
        w = 2.0 ** -bits if simple else 1.0
        tot += w
        if x.startswith(path[:n]):
            a += w
            if x.startswith(path[:n + m]):
                b += w
    past = norule * 2.0 ** -n + (1 - norule) * a / tot
    both = norule * 2.0 ** -(n + m) + (1 - norule) * b / tot
    return both / past


# ---------- Report ----------

def check_labels():
    """Known cases must land in the right box before anything is reported."""
    fib = lambda n: reread("0", 1, "01", "0", n)
    alt = lambda n: reread("0", 1, "01", "01", n)
    assert not repeats(fib(4096), fib) and golden_reread(1, "01", "0")
    assert repeats(alt(4096), alt)
    assert not golden_reread(1, "01", "10")          # Thue-Morse: doubles, not golden


def main():
    check_labels()
    pool = Pool(4)
    jobs = [pool.apply_async(classify_reread, (d,)) for d in (1, 2, 3)]
    big = pool.apply_async(limits, (3,))
    print("1A. LIMITS: what may follow the last k places")
    for k in (1, 2, 3):
        out, values = big.get() if k == 3 else limits(k)
        total = sum(out.values())
        print(f"  memory {k}: {total} rules ", {a: f"{b} ({b/total:.1%})" for a, b in out.most_common()})
        between = sorted({g for (kind, g) in values if kind in ("golden", "other")})
        print(f"    in-between growth rates: {len(between)}", between[:12])

    print("\n1B. SHORT MEMORY that fixes the next step")
    for k in (1, 2, 3, 4):
        print(f"  memory {k}: every path repeats; longest repeat {longest_cycle(k)} (ceiling {2**k})")

    print("\n1C. WHOLE MEMORY: the path re-reads its own past")
    rows = [r for j in jobs for r in j.get()]
    n, tw = len(rows), sum(2.0 ** -r[2] for r in rows)
    print(f"  {n} rules")
    for kind in ("stops", "repeats", "ordered, never repeats", "irregular"):
        g = [r for r in rows if r[0] == kind]
        best = min(g, key=lambda r: r[2])
        print(f"  {kind:23} {len(g):6}  equal {len(g)/n:6.2%}  simplicity {sum(2.0**-r[2] for r in g)/tw:7.3%}"
              f"  for step 1,2,3: {[sum(r[1] == d for r in g) for d in (1, 2, 3)]}"
              f"  shortest: {best[2]} digits, seed {best[3]}, step {best[1]}, 0->{best[4] or '-'}, 1->{best[5] or '-'}")
    g = [r for r in rows if r[7]]
    print(f"  golden (exact, step 1)  {len(g):6}  equal {len(g)/n:6.2%}  simplicity {sum(2.0**-r[2] for r in g)/tw:7.3%}")
    print("    word pairs:", sorted({r[4:6] for r in g}, key=lambda p: (len(p[0] + p[1]), p)))
    print("    largest variety ratio with step 1:", round(max(r[6] for r in rows if r[1] == 1 and r[6]), 2))
    m = sorted(r[8] for r in rows if r[8] is not None)
    print(f"  irregular paths, first place flipped: median {m[len(m)//2]:.0%} of later places differ ({len(m)} paths)")
    x = reread("1", 2, "1", "110", 60000)
    print("  longer check of one irregular rule (step 2, 0->1, 1->110), words of 10,20,30,40:",
          [variety(x, k) for k in (10, 20, 30, 40)], "repeats:", period(x) is not None)
    print("  the Fibonacci word, same lengths:", [variety(fib_word(60000), k) for k in (10, 20, 30, 40)])

    paths = {"constant 0000": "0" * 80, "alternating 0101": "01" * 40,
             "period three 001": "001" * 27, "Fibonacci word": fib_word(80)}
    irregular = "0110100010111001"
    print("\n2A. ORDER TEST: chance that the next 8 places keep the pattern (look-up rules)")
    print("    half of all weight is given to paths with no rule")
    settings = [("all paths equal", None, 0), ("all rules equal, memory <= 4", 0.0, 4),
                ("all rules equal, memory <= 10", 0.0, 10), ("all rules equal, memory <= 20", 0.0, 20),
                ("simplicity (H1)", 1.0, 40)]
    for name, s, K in settings:
        print(" ", name)
        w = memory_weights(s, K) if s is not None else [1.0]
        for pname, p in paths.items():
            vals = [continues(p, n, 8, w, 0.5 if s is not None else 1.0) for n in (4, 8, 12, 16, 24, 40)]
            print(f"    {pname:18} past 4,8,12,16,24,40:", " ".join(f"{v:7.4f}" for v in vals))

    print("\n    strength of the preference (alternating, past 16, next 8)")
    for K in (6, 12, 20):
        print(f"    memory <= {K:2}:", " ".join(
            f"s={s}:{continues(paths['alternating 0101'], 16, 8, memory_weights(s, K), .5):.4f}"
            for s in (0, .5, .9, .99, 1, 1.1, 2)))

    print("\n    share of paths with no rule (simplicity, alternating, next 8)")
    w = memory_weights(1.0, 40)
    for r in (.5, .99, .999999, 1 - 1e-9):
        need = next(n for n in range(2, 70) if continues(paths["alternating 0101"], n, 8, w, r) > .9)
        print(f"    no-rule share {r}: past needed for 90%: {need}")

    print("\n    every past of 14 places, not just chosen ones (simplicity, next place)")
    groups = defaultdict(list)
    for x in words(14, 14):
        bits = min(2 * k + 1 - (0 if share(x, k) else -99) +
                   (0 if not share(x, k) else len({x[i-k:i] for i in range(k, 14)})) for k in range(14))
        c = common(x, w, .5)
        p1 = common(x + "1", w, .5) / c
        groups[bits].append((c, max(p1, 1 - p1)))
        assert abs(c - common(x.translate({48: 49, 49: 48}), w, .5)) < 1e-15   # A5: opposites equal
    for b in sorted(groups):
        g = groups[b]
        print(f"    rule needs {b:2} digits: {len(g):6} pasts, weighted share {sum(c for c, _ in g):6.1%}, "
              f"mean confidence in next place {sum(q for _, q in g)/len(g):.3f}")

    print("\n2B. SAME TEST with re-reading rules")
    table = reread_prefixes(32)
    for name, simple, r in (("all paths equal", 0, 1.0), ("all rules equal", 0, .5), ("simplicity (H1)", 1, .5)):
        print(" ", name)
        for pname, p in paths.items():
            print(f"    {pname:18} past 4,8,12,16,24:", " ".join(
                f"{continues_reread(table, p, n, 8, simple, r):7.4f}" for n in (4, 8, 12, 16, 24)))
    print("  rule-following paths that begin with the irregular past", irregular, ":",
          sum(x.startswith(irregular) for x, _ in table))


if __name__ == "__main__":
    main()
