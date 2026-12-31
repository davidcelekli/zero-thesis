#!/usr/bin/env python3
"""Why do questions behave like directions? Checks for T22 and T23 in core.md.

Part 1: the shape of a single distinction.
Part 2: in which dimensions can two distinctions be gradually joined?
Needs numpy. Fixed random seeds. Run: python3 geometry.py [largest dimension, default 6]
"""
import sys
import numpy as np


def part1():
    """T22 says: complete + balanced + one question at a time => a ball, share (1 + cos)/2.
    Drop a condition and the rule should break."""
    print("1. ONE DISTINCTION: share of answer q for a state that has settled p")
    ang = np.radians([0, 30, 60, 90, 120, 180])
    def shares(point, normal, start):
        out = []
        for t in ang:                                      # question whose 'yes' state sits at angle start+t
            n = normal(start + t)
            top = point(start + t) @ n                     # largest value; smallest is minus that, by symmetry
            out.append((1 + (point(start) @ n) / top) / 2)
        return out
    disc = lambda t: np.array([np.cos(t), np.sin(t)])
    def sq_point(t):                                       # a smooth, rounded square: complete, but not balanced
        c, s = np.cos(t), np.sin(t)
        return np.array([c, s]) / (c ** 4 + s ** 4) ** .25
    def sq_normal(t):
        x = sq_point(t); return x ** 3
    print("   angle                       ", "  ".join(f"{np.degrees(a):5.0f}" for a in ang))
    for name, p, n, st in (("ball, any starting point     ", disc, disc, .3),
                           ("rounded square, from a side  ", sq_point, sq_normal, 0),
                           ("rounded square, from a corner", sq_point, sq_normal, np.pi / 4)):
        print("  ", name, "  ".join(f"{v:5.1%}" for v in shares(p, n, st)))


def sphere(r, d, n):
    if d == 1:
        return r.choice([-1., 1.], size=(n, 1))
    v = r.normal(size=(n, d))
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def constraints(d, r, batch):
    """A gradual swap is exp(tX). A share that is zero may not become negative for t > 0
    or for t < 0, so its rate of change must vanish. These conditions are linear in X."""
    one = np.ones((batch, 1))
    a, b, c = (sphere(r, d, batch) for _ in range(3))
    up = lambda v, s=1: np.hstack([one, s * v])
    pair = lambda x, y: np.einsum("ni,nj->nij", x, y).reshape(batch, -1)
    state = pair(up(a), up(b))
    for e in (pair(up(a, -1), up(c)), pair(up(c), up(b, -1))):
        yield np.einsum("ni,nj->nij", e, state).reshape(batch, -1)


def joining(d, seed=0, even=True):
    r, D = np.random.default_rng(seed), (d + 1) ** 2
    M = np.zeros((D * D, D * D))
    for _ in range(4):                                     # four times as many conditions as unknowns
        for R in constraints(d, r, D * D // 2 + 50):
            M += R.T @ R
    for j in range(D):                                     # total share stays 1
        M[j, j] += D * D
        if even: M[j * D, j * D] += D * D                  # the fully even state stays as it is
    w, V = np.linalg.eigh(M)
    k = int((w < 1e-7 * w[-1]).sum())
    return k, w[k - 1] / w[-1] if k else 0, w[k] / w[-1], V[:, :k]


def expm(A):
    n = max(0, int(np.ceil(np.log2(max(1e-9, np.abs(A).sum(1).max())))) + 4)
    B, out, term = A / 2 ** n, np.eye(len(A)), np.eye(len(A))
    for i in range(1, 16):
        term = term @ B / i; out = out + term
    for _ in range(n):
        out = out @ out
    return out


def undoable(d, V):
    """Swaps that can be undone never stretch anything, for some way of measuring size.
    Balance leaves only the relative sizes of parts and joint answers free. Try many."""
    D, best = (d + 1) ** 2, {}
    if not V.shape[1]:
        return {1.: V, 2.: V}
    T = V.T.reshape(-1, D, D)
    part = [i for i in range(1, D) if i <= d or i % (d + 1) == 0]
    for size in sorted({.1, .2, .25, 1 / 3, .5, 1., 2., 3., 4., 5., float(d), 1 / d}):
        m = np.ones(D); m[part] = size
        Q = np.array([(m[:, None] * t + (m[:, None] * t).T).ravel() for t in T]).reshape(len(T), -1)
        w, u = np.linalg.eigh(Q @ Q.T)
        best[size] = V @ u[:, w < 1e-10]
    return best


def turn(d, i, j):
    R = np.zeros((d + 1, d + 1)); R[i, j], R[j, i] = -1, 1
    return R


def steer(d, k):
    S = np.zeros((d + 1, d + 1)); S[0, k] = S[k, 0] = 1
    return S


def kinds(d):
    """First kind: the second part steers a turn of the first. Second kind: the reverse."""
    planes = [(i, j) for i in range(1, d + 1) for j in range(i + 1, d + 1)]
    first = [np.kron(turn(d, *p), steer(d, k)) for p in planes for k in range(1, d + 1)]
    second = [np.kron(steer(d, k), turn(d, *p)) for p in planes for k in range(1, d + 1)]
    return first, second


def quantum():
    """The nine joinings of two quantum distinctions, from the quantum operators."""
    s = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    B = [np.kron(p, q) for p in s for q in s]
    return [np.array([[np.trace(P @ (-1j * (H @ Q - Q @ H))).real / 4 for Q in B] for P in B])
            for H in (np.kron(s[i], s[j]) for i in (1, 2, 3) for j in (1, 2, 3))]


def lowest(X, d=3, seed=5, n=4000):
    """Lowest share that any pair of separate questions gets while X acts."""
    r, low = np.random.default_rng(seed), 1
    up = lambda v: np.hstack([np.ones((n, 1)), v])
    for t in (.1, .3, .6, 1., 1.5):
        T = expm(t * X)
        a, b, c, e = (sphere(r, d, n) for _ in range(4))
        S = np.einsum("ni,nj->nij", up(a), up(b)).reshape(n, -1) @ T.T
        # best question on the second part for each question on the first
        S = S.reshape(n, d + 1, d + 1)
        for q in (c, e, a, -a):
            v = np.einsum("ni,nij->nj", up(q), S) / 4
            low = min(low, (v[:, 0] - np.linalg.norm(v[:, 1:], axis=1)).min())
    return low


def part2(top):
    print("\n2. TWO DISTINCTIONS: gradual swaps of a pair, by the dimension of the ball")
    for d in range(1, top + 1):
        n, inside, outside, V = joining(d)
        sizes = undoable(d, V)
        extra = {round(z, 2): W.shape[1] - d * (d - 1) for z, W in sizes.items()}
        W = sizes[1.]
        first, second = kinds(d)
        line = (f"   dimension {d}: joinings that pass the first conditions: {extra[1.0]} "
                f"(with other measures of size: {max(v for z, v in extra.items() if z != 1)})")
        if d > 1:
            err = max(np.linalg.norm(g.ravel() - W @ (W.T @ g.ravel())) for g in first + second)
            both = np.linalg.matrix_rank(np.array([g.ravel() for g in first + second]))
            line += (f"; made of two mirror kinds, {len(first)} + {len(second)} (independent: {both}, error {err:.0e})"
                     f"; lowest share with one kind alone: {lowest(first[0], d):+.3f}, {lowest(second[0], d):+.3f}")
        print(line)
    print("   dimension 3 only: the two kinds can be matched one to one, and mixed. Lowest share by mixture:")
    axis = {1: (2, 3), 2: (3, 1), 3: (1, 2)}
    T = lambda a: turn(3, *axis[a])
    r = np.random.default_rng(3); w = r.normal(size=(3, 3)); w /= np.linalg.norm(w)
    out = []
    for deg in (0, 15, 30, 40, 45, 50, 60, 90, 120, 135, 150):
        c, z = np.cos(np.radians(deg)), np.sin(np.radians(deg))
        X = sum(w[a-1, b-1] * (c * np.kron(T(a), steer(3, b)) + z * np.kron(steer(3, a), T(b)))
                for a in (1, 2, 3) for b in (1, 2, 3))
        out.append(f"{deg}: {lowest(X * 2 ** .5):+.3f}")
    print("     " + "  ".join(out))
    G = np.array([g.ravel() for g in quantum()])
    E = np.array([(np.kron(T(a), steer(3, b)) + np.kron(steer(3, a), T(b))).ravel() for a in (1, 2, 3) for b in (1, 2, 3)])
    print("     the equal mixture (45) is quantum theory's own set of joinings:",
          np.linalg.matrix_rank(np.vstack([G, E]), tol=1e-9) == np.linalg.matrix_rank(G) == 9)


if __name__ == "__main__":
    part1()
    part2(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
