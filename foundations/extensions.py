#!/usr/bin/env python3
"""Illustrates T24 to T29 in core.md (the proofs are there), and runs experiments H to M in experiments.md.

Needs numpy. Fixed random seeds. All parts take a few seconds.
Run: python3 extensions.py [one letter from H to M]
"""
import itertools
import sys
import numpy as np

OK = lambda good: "ok" if good else "FAILED"


def exp_h():
    """T24: a whole that never changes, seen from within by a clock reading."""
    print("H. TIME INSIDE A WHOLE THAT DOES NOT CHANGE")
    N, steps = 16, np.array([0, 3, 5])                     # clock readings; turning rates of a three-way system
    w = np.exp(2j * np.pi / N)
    U = np.diag(w ** steps)
    start = np.array([1, 1, 1]) / 3 ** .5
    whole = np.array([np.linalg.matrix_power(U, t) @ start for t in range(N)]) / N ** .5
    tick = lambda s: np.roll(s, 1, axis=0) @ U.T           # move the clock on by one AND the system by one
    print("   the whole after one tick of everything differs by", f"{abs(tick(whole) - whole).max():.0e}", OK(np.allclose(tick(whole), whole)))
    ask = np.ones(3) / 3 ** .5
    seen = [abs(ask @ (whole[t] * N ** .5)) ** 2 for t in range(N)]
    print("   share of 'yes' for one question, by clock reading:", " ".join(f"{v:.0%}" for v in seen[:9]), "...")
    marginal = sum(abs(ask @ whole[t]) ** 2 for t in range(N))
    print(f"   the same share for a view that has not settled the clock: {marginal:.1%}, at all times")
    F = np.array([[w ** (-j * k) for k in range(N)] for j in range(N)]) / N ** .5
    amount = abs(F @ whole) ** 2                           # clock's own rate j against system's rate
    total = {int((j - s) % N) for j in range(N) for i, s in enumerate(steps) if amount[j, i] > 1e-12}
    print("   total rate of clock and system, in every part of the whole:", sorted(total), "(one value; calling it 0 is a convention)", OK(len(total) == 1))
    extra = whole * (w ** (2 * np.arange(N)))[:, None]     # the same whole, with the clock's own rate shifted by 2
    print("   control: with an extra constant rate on the clock the whole is still unchanged, apart from a phase:", OK(abs(abs(np.vdot(extra, tick(extra))) - 1) < 1e-12))
    lone = np.zeros_like(whole); lone[0] = start           # control: a whole with only one clock reading
    print("   control, a 'whole' holding a single moment: changes by", f"{abs(tick(lone) - lone).max():.2f}", OK(not np.allclose(tick(lone), lone)))


PAULI = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def exp_i():
    """T25: the reversible changes that keep all shares at 0 or above are the Lorentz transformations."""
    print("\nI. THE CONE OF SHARES")
    r = np.random.default_rng(1)
    eta, worst, stays = np.diag([1., -1, -1, -1]), 0, True
    for _ in range(2000):
        A = r.normal(size=(2, 2)) + 1j * r.normal(size=(2, 2)); A /= np.sqrt(np.linalg.det(A) + 0j)
        L = np.array([[np.trace(P @ A @ Q @ A.conj().T).real / 2 for Q in PAULI] for P in PAULI])
        worst = max(worst, abs(L.T @ eta @ L - eta).max() / abs(L).max() ** 2)
        v = r.normal(size=3); v = np.r_[np.linalg.norm(v), v]
        out = L @ v
        stays &= abs(out[0] - np.linalg.norm(out[1:])) < 1e-6 * out[0]
    print(f"   2,000 random reversible changes of one distinction: t2-x2-y2-z2 kept to {worst:.0e}", OK(worst < 1e-9))
    print("   settled answers stay on the edge of the cone:", OK(stays))
    # solve for all gradual changes that keep the edge of the cone, without assuming them
    for d in range(1, 6):
        D, rows = d + 1, []
        for _ in range(6 * D * D):
            v = r.normal(size=d); v /= np.linalg.norm(v)
            rows.append(np.outer(np.r_[1, -v], np.r_[1, v]).ravel())
        free = D * D - np.linalg.matrix_rank(np.array(rows), tol=1e-9)
        lorentz = D * (D - 1) // 2
        print(f"   dimension {d}: {free} independent gradual changes = {lorentz} of Lorentz type ({d*(d-1)//2} turns + {d} boosts) + 1 overall scale", OK(free == lorentz + 1))


def exp_j():
    """T26: which dimension gives every question exactly one turn that keeps it?"""
    print("\nJ. WHAT A CHANGE LEAVES ALONE")
    r = np.random.default_rng(2)
    for d in range(1, 8):
        pairs = list(itertools.combinations(range(d), 2))
        gens = []
        for i, j in pairs:
            g = np.zeros((d, d)); g[i, j], g[j, i] = -1, 1; gens.append(g)
        n = r.normal(size=d); n /= np.linalg.norm(n)
        keep = len(pairs) - (np.linalg.matrix_rank(np.array([g @ n for g in gens])) if gens else 0)
        g = sum((r.normal() * x for x in gens), np.zeros((d, d)))
        kept = d - np.linalg.matrix_rank(g, tol=1e-9)
        print(f"   dimension {d}: turns that keep a given question: {keep}; directions kept by a typical turn: {kept}"
              + ("   <- one each way" if keep == 1 == kept else ""), OK((keep == 1) == (d == 3)))
    # control: in four dimensions, allow only some rotations (the group U(2))
    real = lambda A: np.block([[A.real, -A.imag], [A.imag, A.real]])
    some = [real(1j * P) for P in PAULI]
    n = r.normal(size=4)
    keep = 4 - np.linalg.matrix_rank(np.array([g @ n for g in some]))
    print(f"   control, dimension 4 with only some rotations allowed: every point still reachable, turns that keep a question: {keep}", OK(keep == 1))
    print("   so the number 3 follows only if EVERY rotation is allowed")


def exp_k():
    """T27: simplicity may rank laws. It may not rank outcomes."""
    print("\nK. SIMPLICITY AND QUANTUM CHANCES")
    r = np.random.default_rng(3)
    # (a) a blend of laws is even-handed: the shares of any three exclusive answers add up to 1, and each depends only on itself
    laws = [np.outer(v, v.conj()) for v in (r.normal(size=(20, 3)) + 1j * r.normal(size=(20, 3)))]
    laws = [m / np.trace(m).real for m in laws]
    w = 2. ** -np.arange(1, 21); w /= w.sum()
    blend = sum(a * m for a, m in zip(w, laws))
    err = 0
    for _ in range(500):
        q, _ = np.linalg.qr(r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3)))
        by_law = np.array([sum(a * (q[:, i].conj() @ m @ q[:, i]).real for a, m in zip(w, laws)) for i in range(3)])
        single = np.array([(q[:, i].conj() @ blend @ q[:, i]).real for i in range(3)])
        err = max(err, abs(by_law - single).max(), abs(by_law.sum() - 1))
    print(f"   (a) weights on laws: the blend is again a quantum state (error {err:.0e})", OK(err < 1e-12))
    # (b) weights on outcomes: pairs of particles, joint results favoured if they have few changes
    n = 6
    seqs = np.array(list(itertools.product(range(4), repeat=n)))
    a, b = seqs // 2, seqs % 2
    changes = (np.diff(a, axis=1) != 0).sum(1) + (np.diff(b, axis=1) != 0).sum(1) + (a != b).sum(1)
    alone = (np.diff(a, axis=1) != 0).sum(1)
    def alice(angle, strength, cost=changes, side=a):
        same = np.sin(angle / 2) ** 2 / 2                  # opposite-spin pairs: chance of each equal result
        p = np.where(a == b, same, .5 - same).prod(1) * 2. ** (-strength * cost)
        p /= p.sum()
        return np.bincount(side @ (2 ** np.arange(n)), p, 2 ** n)
    print("   (b) weights on outcomes: how far one side's results shift when the OTHER side turns its device")
    for s in (0, .1, .5, 1):
        shift = abs(alice(0, s) - alice(np.pi / 2, s)).sum() / 2
        print(f"       strength {s}: {shift:.1%}", OK((shift < 1e-12) == (s == 0)))
    print("       and if only ONE side's results are weighted, when that side turns its device:")
    for s in (0, .1, .5, 1):
        own = abs(alice(0, s, alone) - alice(np.pi / 2, s, alone)).sum() / 2
        far = abs(alice(0, s, alone, b) - alice(np.pi / 2, s, alone, b)).sum() / 2
        print(f"       strength {s}: its own results {own:.1%}, the far side's {far:.1%}", OK(own < 1e-12 and (far < 1e-12) == (s == 0)))
    # (c) learning a law from results, with simpler angles weighted more
    grid, bits = [], []
    for m in range(1, 9):
        for k in range(1, 2 ** m, 2):
            grid.append(k / 2 ** m); bits.append(2 * m)    # m binary places, stated in 2m digits
    chance = (1 + np.cos(np.pi * np.array(grid))) / 2
    prior = 2. ** -np.array(bits, float); prior /= prior.sum()
    true = grid.index(3 / 8)
    T, worst, late = 1000, 0, []
    for _ in range(200):
        x = r.random(T) < chance[true]
        step = np.where(x[:, None], np.log(chance), np.log(1 - chance))
        run = np.vstack([np.zeros(len(grid)), step.cumsum(0)]) + np.log(prior)
        top = run.max(1); total = top + np.log(np.exp(run - top[:, None]).sum(1))
        worst = max(worst, (run[:, true] - np.log(prior[true]) - total).max() / np.log(2))
        post = np.exp(run[-1] - total[-1]); late.append(post @ chance)
    print(f"   (c) true chance {chance[true]:.1%}; expected after {T} results: {np.mean(late):.1%} (200 runs, spread {np.std(late):.1%})")
    print(f"       most ever lost by not knowing the law: {worst:.2f} binary digits; the limit is {-np.log2(prior[true]):.2f}", OK(worst <= -np.log2(prior[true]) + 1e-9))


def lab(hexcode):
    c = np.array([int(hexcode[i:i+2], 16) for i in (0, 2, 4)]) / 255
    c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    xyz = np.array([[.4124564, .3575761, .1804375], [.2126729, .7151522, .0721750], [.0193339, .1191920, .9503041]]) @ c
    f = xyz / np.array([.95047, 1, 1.08883])
    f = np.where(f > (6/29) ** 3, np.cbrt(f), f / (3 * (6/29) ** 2) + 4/29)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])


def exp_l():
    """T28: relations fix a quality exactly up to the swaps that preserve them."""
    print("\nL. CAN RELATIONS PIN DOWN A QUALITY?")
    def study(D):
        n = len(D); P = np.array(list(itertools.permutations(range(n))))
        iu = np.triu_indices(n, 1)
        diff = abs(D[P[:, iu[0]], P[:, iu[1]]] - D[iu]).mean(1)
        return P, diff
    ring = np.array([[min((i - j) % 8, (j - i) % 8) for j in range(8)] for i in range(8)], float)
    P, diff = study(ring)
    sw = P[diff < 1e-9]
    print(f"   an even ring of 8 qualities: {len(sw)} swaps keep every relation; qualities pinned down: {sum(len(set(sw[:, i])) == 1 for i in range(8))}", OK(len(sw) == 16))
    names = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "pink"]
    hexes = ["FF0000", "FF8000", "FFFF00", "00FF00", "00FFFF", "0000FF", "8000FF", "FF80C0"]
    X = np.array([lab(h) for h in hexes])
    print("   control, distance from white to black:", round(float(np.linalg.norm(lab("FFFFFF") - lab("000000"))), 1), "(should be 100)")
    D = np.linalg.norm(X[:, None] - X[None], axis=2)
    P, diff = study(D)
    sw = P[diff < 1e-9]
    order = np.argsort(diff)
    size = D[np.triu_indices(8, 1)].mean()
    print(f"   eight colours by measured similarity: {len(sw)} swap keeps every relation (changing nothing); pinned down: {sum(len(set(sw[:, i])) == 1 for i in range(8))}", OK(len(sw) == 1))
    b = order[1]
    print(f"   nearest thing to a hidden swap: {', '.join(f'{names[i]}->{names[j]}' for i, j in enumerate(P[b]) if i != j)}; "
          f"average mismatch {diff[b]:.1f} units (just noticeable: about 2.3; average distance {size:.0f})")
    full = [k for k in order if all(P[k] != np.arange(8))][0]
    print(f"   best swap that moves every colour: average mismatch {diff[full]:.1f} units")


def exp_m():
    """T29: expectation that favours nothing without a reason follows shares."""
    print("\nM. WHAT SHOULD A PERSPECTIVE EXPECT?")
    n, k = 10, 7
    def solve(swaps):
        rows = [np.eye(n)[i] - np.eye(n)[j] for i, j in swaps]
        rank = np.linalg.matrix_rank(np.array(rows)) if rows else 0
        return n - 1 - rank                                # freedom left after the total is set to 1
    every = list(itertools.combinations(range(n), 2))
    inside = [(i, j) for i, j in every if (i < k) == (j < k)]
    print(f"   ten equal parts, 7 of them 'yes'. Freedom left if no part may be favoured: {solve(every)}, so 'yes' must be 7/10", OK(solve(every) == 0))
    print(f"   control: if 'yes' parts and 'no' parts may be treated differently: {solve(inside)} number left free", OK(solve(inside) == 1))
    # two outcomes, unequal shares, no division: no swap relates them
    amp = np.sqrt([.7, .3])
    print(f"   control: undivided 70:30 outcomes are not related by a swap (exchange changes the state by {np.linalg.norm(amp - amp[::-1]):.2f})")


if __name__ == "__main__":
    parts = {"H": exp_h, "I": exp_i, "J": exp_j, "K": exp_k, "L": exp_l, "M": exp_m}
    for letter in ([sys.argv[1].upper()] if len(sys.argv) > 1 else parts):
        parts[letter]()
