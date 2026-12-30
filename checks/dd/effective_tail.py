"""Exact identities and bounds in proofs/dd-effective-tail.md."""

from fractions import Fraction as F
from itertools import product

import sympy as sp


def identities():
    B, b, x, y, u, v, h, A, l, m, n, t = sp.symbols("B b x y u v h A l m n t")
    # m,n,t denote the powers 10^m, 10^n, 10^s.
    Q = t*B + b
    c = m*Q*v/u
    J = B*b/(l*v)
    H = (l*v*n*A - v*h)/u
    z = (H-h)/l
    norm = (x/B)**2 + (y/b)**2
    assert sp.cancel((m*Q+c)*H - l*c*(n*A+z)) == 0
    sphere = h*(2*H-h) - (l*c)**2 * norm
    D = u*(u+2*v)*(h*J/m)**2
    rhs = 2*u*B*b*n*A*h*J/m**2 - Q**2*(b**2*x**2+B**2*y**2)
    assert sp.cancel(rhs - D - (u*J/m)**2*sphere) == 0
    K = 2*u*b*n*A*h*J/m**2 - (t**2*B+2*t*b)*b**2*x**2 - B*Q**2*y**2
    assert sp.cancel(B*K-rhs-b**4*x**2) == 0
    real = Q*(Q+2*c/m)*(B*b*norm/(H/(l*c)+z/c))**2
    assert sp.cancel(real.subs(y**2, b**2*(h*(2*H-h)/(l*c)**2-(x/B)**2))-D) == 0


def local_checks():
    # Work in ordinary integer orders. If the word denominator is a
    # nonunit, hJ may only be estimated from J. Include ties in the prefix.
    count = 0
    for a, b, v, m, i in product(range(6), range(6), range(6), range(1, 9), range(5)):
        e = max(a, b)-v
        if e < m+i:
            continue
        c = m+i+v
        ell = max(0, max(a, b)-c)
        J = a+b-ell-v
        assert ell == e-m-i and J >= m+i
        count += 1
    # At 2 in (12) either prefix denominator can have greatest order.
    for a, b, s in product(range(21), range(21), range(1, 11)):
        if max(a, b) >= s:
            assert a + 2*min(s+a, b) >= s
            count += 1
    return count


def comparisons():
    lo, hi = F(301, 1000), F(302, 1000)
    assert 10**301 < 2**1000 < 10**302
    slope, const = F(183, 25), 7
    # (S+1)/a < 4S+2 for S >= 2. The assumed lower bound on n
    # implies (3), d>2S+2, and the last dyadic estimate in (12).
    assert 4*lo > 1 and lo*(4*2+2) > 3
    assert (slope-2)*(1-hi) > 3 and (const-2)*(1-hi) > F(3, 2)
    assert (slope-F(1, 3))*lo > 2 and (const-3)*lo > 1
    assert 3/(1-hi)+2 < slope and 2+1/(1-hi) < const
    assert 6 < slope and 4+hi < const
    # Bound each term in the direction that enlarges the right side.
    M, C = 6/(1+2*lo), (3+3*hi)/(1+2*lo)
    j = 2*(1-lo)/(3*lo)
    assert 1 < 2*(1-hi)/(3*hi) < j
    cases = [
        (M+F(10, 3), C+2, "7.08", "4.45"),
        (4+2*j+(j-1)/3, 3+2*hi+j*(1+3*hi), "7.29", "6.57"),
        (M+4-3*lo/(1+2*lo), C+2, "7.19", "4.45"),
        (M+F(7, 2), C+2+(1+hi)/2, "7.25", "5.11"),
        (M+2+2*(4-lo)/(5-lo), C+2+2*(3+hi)/(5-hi), "7.32", "5.86"),
    ]
    for s, c, bound_s, bound_c in cases:
        assert s < F(bound_s) <= slope and c < F(bound_c) < const
    a, r, s = sp.symbols("a r s")
    assert sp.cancel(2*(r+(4-a)*s+3+a) + (3-a)*2*r
                     - 2*(4-a)*(r+s) - 2*(3+a)) == 0
    return len(cases)


if __name__ == "__main__":
    identities()
    print(f"DD tail identities, {local_checks()} local checks and {comparisons()} bounds passed.")
