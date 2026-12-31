#!/usr/bin/env python3
"""Checks the calculable examples in balance-examples.md. Standard library only."""
import cmath, itertools as it, math
from fractions import Fraction as F

near = lambda a, b=0: abs(a - b) < 1e-9
def vsum(vs): return [sum(c) for c in zip(*vs)]
def zero(vs): return all(near(c) for c in vsum(vs))
def minus_one(vs):  # leave one member out: the rest must be its exact inverse
    return all(near(a, -b) for i, v in enumerate(vs)
               for a, b in zip(vsum(vs[:i] + vs[i+1:]), v))
def roots(n): return [(z.real, z.imag) for z in (cmath.exp(2j*math.pi*k/n) for k in range(n))]
def mobius(n):
    m, p = 1, 2
    while n > 1:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            m = -m
        p += 1
    return m
def parity(p): return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))
def sphere(l, m, x):  # |Y_lm|^2 at cos(theta) = x, from associated Legendre polynomials
    pmm = 1.0
    for i in range(1, m + 1): pmm *= -(2*i - 1) * math.sqrt(1 - x*x)
    a, b = pmm, x * (2*m + 1) * pmm
    if l == m: p = a
    else:
        for ll in range(m + 2, l + 1): a, b = b, ((2*ll - 1)*x*b - (ll + m - 1)*a) / (ll - m)
        p = b
    return (2*l + 1) / (4*math.pi) * math.factorial(l - m) / math.factorial(l + m) * p * p

phi = (1 + 5**.5) / 2
tetra = [(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)]
icosa = [v for a in (1,-1) for b in (phi,-phi) for v in ((0,a,b), (a,b,0), (b,0,a))]
# one generation: name, copies (3 for colour), electric charge
generation = [("neutrino", 1, F(0)), ("electron", 1, F(-1)), ("up", 3, F(2,3)), ("down", 3, F(-1,3))]
# left-handed fields: copies, hypercharge (Q = T3 + Y)
hyper = [(6, F(1,6)), (3, F(-2,3)), (3, F(1,3)), (2, F(-1,2)), (1, F(1))]
faces = [((p[1]*q[2]-p[2]*q[1]), (p[2]*q[0]-p[0]*q[2]), (p[0]*q[1]-p[1]*q[0]))
         for a, b, c in (((0,0,0),(0,3,0),(2,0,0)), ((0,0,0),(2,0,0),(0,1,5)), ((0,0,0),(0,1,5),(0,3,0)), ((2,0,0),(0,3,0),(0,1,5)))
         for p, q in [([b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)])]]
N = 360
checks = {
 "n-th roots of unity add to zero": all(zero(roots(n)) for n in range(2, 40)),
 "leave one root out: the rest is its inverse": all(minus_one(roots(n)) for n in range(2, 20)),
 "tetrahedron and icosahedron corners add to zero": zero(tetra) and zero(icosa),
 "even and odd subsets are equally many": all(sum((-1)**k*math.comb(n,k) for k in range(n+1)) == 0 for n in range(1, 30)),
 "even and odd orderings are equally many": all(sum(map(parity, it.permutations(range(n)))) == 0 for n in range(2, 8)),
 "Moebius values over all divisors add to zero": all(sum(mobius(d) for d in range(1, n+1) if n % d == 0) == 0 for n in range(2, 300)),
 "0 and 1 are equally common over all strings": all(sum(2*b-1 for s in it.product((0,1), repeat=n) for b in s) == 0 for n in range(1, 12)),
 "1 to p-1 add to zero on a clock of odd size p": all(sum(range(1, p)) % p == 0 for p in range(3, 99, 2)),
 "deviations from the average add to zero": near(sum(x - 37/7 for x in (1, 4, 9, 2, 6, 7, 8))),
 "outward faces of a closed solid add to zero": zero(faces),
 "corner gaps of every Platonic solid add to 720 degrees": all(near(v*(360 - k*a), 720) for v, k, a in ((4,3,60), (8,3,90), (6,4,60), (20,3,108), (12,5,60))),
 "charges of one full generation add to zero": sum(n*q for _, n, q in generation) == 0,
 "same, without quark colour, fails": sum(q for _, _, q in generation) != 0,
 "hypercharge and its cube add to zero": sum(n*y for n, y in hyper) == 0 == sum(n*y**3 for n, y in hyper),
 "a full electron subshell is a perfect sphere": all(near(sum((1 if m == 0 else 2)*sphere(l, m, x) for m in range(l+1)), (2*l+1)/(4*math.pi)) for l in range(5) for x in (-.9, -.3, 0, .5, .99)),
 "a part-filled p subshell is not": not near(sphere(1, 0, 0), sphere(1, 0, .9)),
 "three-phase currents add to zero at every moment": all(near(sum(math.sin(math.radians(t + s)) for s in (0, 120, 240))) for t in range(N)),
 "one wave in all phases gives silence": all(near(sum(math.sin(t + 2*math.pi*k/N) for k in range(N))) for t in range(10)),
 "all tones in the same phase give a spike, not silence": sum(math.cos(0*k) for k in range(100)) == 100 and abs(sum(math.cos(1.0*k) for k in range(100))) < 3,
}
if __name__ == "__main__":
    for name, ok in checks.items(): print("ok    " if ok else "FAILED", name)
    raise SystemExit(sum(not v for v in checks.values()))
