"""Finite algebra checks for proofs/dd-moving-endpoint.md.

The coefficient tests use synthetic input at the indicated precisions.
They do not assume that any of the input examples gives a DD identity.
"""

from math import gcd
from random import Random

import sympy as sp


def check_word() -> None:
    B, C, Y, N, G, Z = sp.symbols("B C Y N G Z")
    R, Rp = Y*(N - G), Y*(N + G)
    lhs = 4*((B/2 + C)*Y*N - B*Z*Y*G/2)
    assert sp.expand(lhs - (B + 2*C)*(R + Rp) + Z*B*(Rp - R)) == 0
    F, D, H, X, g, f = sp.symbols("F D H X g f")
    sphere = N**2 - 1 - G**2 - F**2
    assert sp.expand(R*Rp - Y**2*(1 + F**2) - Y**2*sphere) == 0
    cleared = (D*X*Y)**2*sphere.subs({N: H/(X*Y), F: f/(D*X), G: g/(D*Y)})
    assert sp.expand(cleared - (D*H)**2 + (X*g)**2 + (Y*f)**2 + (D*X*Y)**2) == 0


def check_binomials() -> None:
    x = sp.Symbol("x")
    cases = 0
    for m in range(1, 41):
        Y = sp.Poly(1 + x**m, x, modulus=2)
        for e in (0, 2*m):
            for f in (1 + x**(5*m + e), x**(2*m - e)*(1 + x**(3*m + e))):
                quotient, remainder = sp.Poly(f, x, modulus=2).div(Y)
                assert remainder.is_zero and quotient.gcd(Y).degree() == 0
                cases += 1
    print("Coprime binomial quotients:", cases)


# Work in Z[sqrt(2)] modulo 8. Coefficients are pairs (a,b) for a+b*sqrt(2).
# Vanishing at weight > 2 requires a = 0 mod 8 and b = 0 mod 4.
def add(p, q):
    return ((p[0] + q[0]) % 8, (p[1] + q[1]) % 8)


def mul(p, q):
    a, b = p
    c, d = q
    return ((a*c + 2*b*d) % 8, (a*d + b*c) % 8)


def scale(p, a):
    return {i: mul(v, (a, 0)) for i, v in p.items()}


def plus(p, q):
    out = p.copy()
    for i, v in q.items():
        out[i] = add(out.get(i, (0, 0)), v)
    return out


def product(p, q):
    out = {}
    for i, v in p.items():
        for j, w in q.items():
            k = i + j
            out[k] = add(out.get(k, (0, 0)), mul(v, w))
    return out


def inverse(p, degree, step):
    """Inverse at zero or infinity, with an odd rational constant term."""
    c, b = p[0]
    assert c % 2 and not b
    out = {0: (c, 0)}
    for n in range(1, degree + 1):
        v = (0, 0)
        for j, a in p.items():
            if 0 < step*j <= n:
                v = add(v, mul(a, out[n*step - j]))
        out[n*step] = mul((-c, 0), v)
    return out


def evaluate(m, B, Y, X0, t2, c, R, Z):
    # 2C = (2+2t B X0)/Y. Only nonnegative powers occur.
    # The inverse of R is computed at infinity. Terms beyond -4m
    # vanish modulo 8 since all negative coefficients have weight >= 3/2.
    numerator = plus({0: (2, 0)}, product({3*m: (t2, 0)}, product(B, X0)))
    C2 = product(numerator, inverse(Y, 7*m, 1))
    Rp = product(product(Y, Y), inverse(R, 4*m, -1))
    word = plus(product(plus(B, C2), plus(R, Rp)),
                scale(product(B, plus(Rp, scale(R, -1))), -Z))
    return scale(word, c)


def check_coefficients() -> None:
    rng = Random(90237)
    odd = (1, 3, 5, 7)
    counts = [0, 0]
    for m in range(1, 9):
        for paired in (False, True):
            for e in (0, 2*m):
                for _ in range(25):
                    a, u, c = [rng.choice(odd) for _ in range(3)]
                    Z = rng.choice((2, 4, 6, 8))
                    t2 = rng.choice(odd)*(1 if paired else 2)
                    # Lower terms of valuation >= 1, allowing fractional weights.
                    def error():
                        return (2*rng.randrange(4), 2*rng.randrange(4))

                    B = {i: error() for i in range(1, 2*m)}
                    B.update({0: (4, 0), 2*m: (a, 0)})
                    Y = {i: error() for i in range(1, m)}
                    Y.update({0: (1, 0), m: (u, 0)})
                    X0 = {i: error() for i in range(e + int(paired)*m + 1)}
                    X0[0] = (1 if e == 0 else 2, 0)
                    X0[e] = (1, 0)
                    if paired:
                        X0[e + m] = (1, 0)
                    R = {-i: (4*rng.randrange(2), 2*rng.randrange(4)) for i in range(1, 2*m)}
                    R[0] = (c, 0)

                    B[m] = (2, 0)
                    high = evaluate(m, B, Y, X0, t2, c, R, Z)[3*m]
                    assert high[0] % 4 == 2 and not high[1] % 2
                    B[m] = (4*rng.randrange(2), 0)
                    low = evaluate(m, B, Y, X0, t2, c, R, Z)[2*m]
                    assert low[0] == (2*a + 2*u*u + 4) % 8 and not low[1] % 4
                    # A pole term of weight exactly two at -2m would change the test.
                    R[-2*m] = (4, 0)
                    changed = evaluate(m, B, Y, X0, t2, c, R, Z)[2*m]
                    assert changed[0] == (low[0] + 4) % 8
                    counts[int(paired)] += 1
    print("Coefficient systems (unpaired, paired):", counts)


def check_units() -> None:
    count = 0
    for x in range(65):
        for y in range(65):
            if gcd(x, y) != 1:
                continue
            n = x*x + y*y
            unit = n//(n & -n)
            assert unit % 4 == 1
            for delta in (6, 14, 22):
                assert (delta//2*unit + 1 + delta) % 4 == 2
                count += 1
    print("Conflicting residues:", count)


if __name__ == "__main__":
    check_word()
    check_binomials()
    check_coefficients()
    check_units()
    print("DD endpoint checks passed.")
