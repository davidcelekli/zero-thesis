#!/usr/bin/env python3
"""Checks the rebuilt model in core.md, where not all questions can be settled together.

A system is a list of questions, groups that can be settled together, and for some
groups a rule on how the answers combine. The Mermin square and several hundred random
systems are checked in full. Standard library only. Run: python3 check_worlds.py
"""
import math, random
from itertools import combinations, product

SQUARE = (9, [((0, 1, 2), 1), ((3, 4, 5), 1), ((6, 7, 8), 1), ((0, 3, 6), 1), ((1, 4, 7), 1), ((2, 5, 8), -1)])
FREE = (4, [((0, 1, 2, 3), None)])                    # every question together: the old model


def random_system(r):
    n = r.randrange(3, 7)
    groups = [(tuple(sorted(r.sample(range(n), r.randrange(2, min(n, 4) + 1)))), r.choice((1, -1, None)))
              for _ in range(r.randrange(2, 5))]
    return n, groups


class System:
    def __init__(self, n, groups):
        # paths: as much as can be settled together, with nothing more to add
        full = {frozenset(zip(g, v)) for g, s in groups for v in product((1, -1), repeat=len(g))
                if s is None or math.prod(v) == s}
        self.paths = [f for f in full if not any(f < h for h in full)]
        self.persp = {frozenset(c) for f in self.paths for k in range(len(f) + 1) for c in combinations(f, k)}
        self.C = {p: frozenset(i for i, f in enumerate(self.paths) if p <= f) for p in self.persp}
        # what p settles, including answers it implies
        self.cl = {p: frozenset.intersection(*(self.paths[i] for i in self.C[p])) for p in self.persp}
        self.used = sorted({q for f in self.paths for q, _ in f})
        P = set(self.paths)
        self.flips = [s for s in product((1, -1), repeat=n) if {self.turn(f, s) for f in P} == P]
        # the allowed swaps are part of the description: any group of flips that reverses every question
        self.swaps = {(1,) * n}
        for s in random.Random(n * len(P)).sample(self.flips, len(self.flips)):
            if all(any(t[q] < 0 for t in self.swaps) for q in self.used): break
            self.swaps |= {tuple(a * b for a, b in zip(s, t)) for t in self.swaps}
        # completeness: whatever can be settled one way can be settled the other
        self.complete = all((frozenset([(q, -a)]) in self.persp) for f in self.paths for q, a in f)
        self.balanced = all(any(s[q] < 0 for s in self.swaps) for q in self.used)
        if n == 4 and groups == FREE[1]: self.swaps = {(1,) * 4, (-1,) * 4}   # the simple case: only the mirror

    @staticmethod
    def turn(p, s): return frozenset((q, a * s[q]) for q, a in p)
    def meet(self, *ps): return bool(frozenset.intersection(*(self.C[p] for p in ps)))
    @staticmethod
    def agree(p, q): return not any((x, -a) in q for x, a in p)


def check(S, r):
    P, C, cl, E = list(S.persp), S.C, S.cl, frozenset()
    out = {}
    out["T1  only settling nothing excludes nothing"] = [p for p in P if len(C[p]) == len(S.paths)] == [E]
    out["T4  settling more = including less"] = all((cl[p] <= cl[q]) == (C[q] <= C[p]) for p in P for q in P)
    out["T5  those who meet agree"] = all(S.agree(p, q) for p in P for q in P if S.meet(p, q))
    out["T19 a meeting contains only lived perspectives"] = all(frozenset(c) in S.persp for p in P for k in range(len(p)) for c in combinations(p, k))
    if S.balanced:
        out["T2  only the empty one is balanced"] = [p for p in P if all(S.turn(p, s) == p for s in S.swaps)] == [E]
        out["T9  no path is balanced, all together are"] = not any(all(S.turn(f, s) == f for s in S.swaps) for f in S.paths)
        P_all = set(S.paths)
        out["T31 no path or perspective contains every other"] = not any(all(q <= x for q in P) for x in S.paths + P)
        out["T31 leaving out any one path breaks the balance"] = all(
            any({S.turn(f, s) for f in P_all - {gone}} != P_all - {gone} for s in S.swaps) for gone in S.paths)
        for _ in range(3):                                   # weights that no allowed swap changes
            w = {}
            for f in S.paths:
                if f not in w:
                    x = r.randrange(1, 100)
                    for s in S.swaps: w[S.turn(f, s)] = x
            tot = lambda I: [sum(w[S.paths[i]] * a for i in I for x, a in S.paths[i] if x == q) for q in S.used]
            allp = set(range(len(S.paths)))
            out["T10 the whole averages to zero"] = not any(tot(allp))
            out["T15 the rest is the inverse"] = all(tot(C[p]) == [-t for t in tot(allp - C[p])] for p in P)
        # T20: if an allowed swap keeps p and reverses q, then q is 50:50 for p
        ok = True
        for p in P:
            for q in S.used:
                if S.balanced and any(s[q] < 0 and S.turn(p, s) == p for s in S.swaps):
                    ok &= sum(w[S.paths[i]] * a for i in C[p] for x, a in S.paths[i] if x == q) == 0
        out["T20 a swap that keeps p makes q even"] = ok
    return out


def main():
    r, fails, n, nb, tried = random.Random(1), {}, 0, 0, 0
    systems = [("square", System(*SQUARE)), ("free", System(*FREE))]
    while len(systems) < 302:
        tried += 1
        S = System(*random_system(r))
        if S.complete: systems.append(("random", S))
    for name, S in systems:
        n += 1; nb += S.balanced
        for k, ok in check(S, r).items():
            fails.setdefault(k, 0); fails[k] += not ok
    print(f"{n} complete systems checked (of {tried} drawn at random, plus two chosen); {nb} have swaps for every question")
    for k in sorted(fails, key=lambda k: int(k[1:3])): print("ok    " if not fails[k] else f"FAILED {fails[k]}", k)
    # Control: if one question has only one possible answer, completeness fails, and T1 must fail too.
    odd = System(3, [((0,), 1), ((1, 2), None)])
    odd.paths = [frozenset({(0, 1), (1, a), (2, b)}) for a in (1, -1) for b in (1, -1)]
    odd.persp = {frozenset(c) for f in odd.paths for k in range(4) for c in combinations(f, k)}
    odd.C = {p: frozenset(i for i, f in enumerate(odd.paths) if p <= f) for p in odd.persp}
    lost = [p for p in odd.persp if len(odd.C[p]) == 4] != [frozenset()]
    print("ok    " if lost else "FAILED", "control: T1 fails when a possibility is left out"); fails["control"] = not lost
    for name, S in systems[:2]:
        P = [p for p in S.persp if S.cl[p] == p]
        pairs = [(p, q) for p, q in combinations(P, 2) if S.agree(p, q)]
        chain = trip = all3 = 0
        one = [p for p in P if len(p) == 1]
        for a, b, c in combinations(one, 3):
            m = [S.meet(a, b), S.meet(b, c), S.meet(a, c)]
            chain += sum(m) == 2 and S.agree(a, b) and S.agree(b, c) and S.agree(a, c)
            if all(m): trip += 1; all3 += S.meet(a, b, c)
        print(f"{name}: {len(S.paths)} paths, {len(P)} perspectives once implied answers count as settled; "
              f"{len(pairs)} pairs agree, {sum(S.meet(*x) for x in pairs)} can meet; single answers: "
              f"{chain} chains where A meets B, B meets C, nobody disagrees, but A cannot meet C; "
              f"{trip} trios that meet in pairs, {all3} of them all together")
    S = systems[0][1]
    openq = [(p, q) for p in S.persp for q in S.used if q not in dict(S.cl[p])]
    forced = [(p, q) for p, q in openq if any(s[q] < 0 and S.turn(p, s) == p for s in S.flips)]
    now = sum(any(p <= f and q in dict(f) for f in S.paths) for p, q in forced)
    print(f"square, all {len(S.flips)} flips allowed: {len(forced)} of {len(openq)} open questions are evened out by a swap that keeps the perspective;")
    print(f"   {now} of them can be settled along with it, and {len(forced) - now} can only be asked later (this needs H7)")
    # Why the allowed swaps must be chosen: simplicity weights on 4 places survive the mirror, not single flips
    w = {f: 2. ** -sum(a != b for a, b in zip(f, f[1:])) for f in product((1, -1), repeat=4)}
    mirror = all(w[f] == w[tuple(-a for a in f)] for f in w)
    single = all(w[f] == w[f[:3] + (-f[3],)] for f in w)
    after = w[1, 1, 1, 1] / (w[1, 1, 1, 1] + w[1, 1, 1, -1])
    print("ok    " if mirror and not single else "FAILED", f"simple paths may be more common under the mirror alone, not if every single flip is allowed (1,1,1 is followed by 1 in {after:.0%})")
    fails["choice"] = not (mirror and not single)
    return sum(map(bool, fails.values()))


if __name__ == "__main__":
    raise SystemExit(main())
