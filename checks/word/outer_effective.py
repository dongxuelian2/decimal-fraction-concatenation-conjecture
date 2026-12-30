"""Algebra and finite comparisons for the effective outer bounds.

The ideal factorization and the logarithmic theorem are used in the proof.
This checks the transformations and constants, not either external result.
"""

from fractions import Fraction
from itertools import product
from math import comb, gcd

import sympy as sp


def identities():
    X, Y, F, u, a, b, M, Z, e, d, D, C, G, K = sp.symbols(
        "X Y F u a b M Z e d D C G K"
    )
    assert sp.expand((F*X-u*Y)**2 - (F*Y-u*X)**2 + (F**2-u**2)*(Y**2-X**2)) == 0
    P, Q, delta = a*b*Z-d*e, a**2*Z**2-d, b**2-d*e**2
    assert sp.expand((a*M*Z+b)**2-d*(M+e)**2-Q*M**2-2*P*M-delta) == 0
    assert sp.expand(P**2-delta*Q-d*(a*e*Z-b)**2) == 0
    W = K*(M+e)**2/(G*M+C)
    assert sp.cancel(G**2*W-K*(G*M+2*G*e-C+(G*e-C)**2/(G*M+C))) == 0
    J, root, U, V = sp.symbols("J root U V")
    norm = (delta+P*M+root*J)*(delta+P*M-root*J)
    norm = sp.expand(norm).subs({root**2: delta, J**2: Q*M**2+2*P*M+delta})
    assert sp.expand(norm-(P**2-delta*Q)*M**2) == 0
    reduced = (U-P-V)*(U-P+V)-2*delta*U/M
    assert sp.expand(reduced).subs(V**2, delta*Q).expand() == sp.expand(
        U**2-2*(P+delta/M)*U+(P**2-delta*Q)
    )
    T = sp.symbols("T")
    second = (a*b-D*T)/a/sp.sqrt(1-d*T**2/a**2)
    assert sp.simplify(sp.series(second, T, 0, 3).removeO() -
                       (b-D*T/a+b*d*T**2/(2*a**2))) == 0
    for eps in (0, 1):
        scaled = (4*M*(Q*M+2*P))/(M/10**eps)
        assert sp.cancel(scaled-10**eps*(8*P+4*Q*M)) == 0


def expansions():
    for n in range(1, 65):
        assert sp.binomial(Fraction(1, 2), n)*4**n == (-1)**(n-1)*2*comb(2*n-2, n-1)//n
    for k, t in product(range(1, 41), range(1, 301)):
        j = (t+k)//(2*k)
        r = (2*j+1)*k-t
        assert 0 < r <= 2*k and (j == 0 or t-(2*j-1)*k >= 0)
        # The boundary r=k is exactly where the retained tail has order 1/Z.
        assert (r == k) == (t == 2*j*k)
    # An exact first cancellation in a truncated expansion. The next
    # coefficient is nonzero even in this case.
    a, b, d, R, S = 1, 3, -8, -8, -8
    c2 = -Fraction(d**2, 8*a**3)
    assert c2 == Fraction(R, a)
    z = sp.symbols("z")
    m = z**2
    polynomial = (a*m*z+b)**2-d*m**2-2*R*m-S
    approx = a*m*z+b-Fraction(d, 2*a)*z
    assert sp.expand(polynomial-approx**2) == b*d*z/a-S


def heights():
    # The power of X in each denominator or height estimate.
    q, w, T, Bc = 2, 1, 1, 1
    theta = q+w+T+Bc
    assert theta == 5 and q+w+T+4 == 8
    assert 2*(theta+6) <= 22 and 2*(theta+4) <= 22
    assert 2*theta+2+7+2 == 21 and 2*145 < 100**3
    assert 40*(24*2)+2*24 == 1968 < 2000
    assert 24*(5*40+1) == 4824 < 5000
    assert 2**10 > 10**3 and Fraction(10, 3)*48+4 < Fraction(7, 2)*48
    # Field degree at most four, at most six logarithms.
    assert (2**(6*6+20))*16*3 < 2**62
    assert 6+6+7+9 == 28 and 400*2**62 < (10**10)**3
    # log(H) < sqrt(H) for H >= 10^10.
    assert 53 < (10**10)**7 and 40*4 < 10**5


def local_products():
    checked = 0
    for delta, t, p, P, Q in product(range(-20, 21), range(6, 12), (2, 5),
                                    range(-3, 4), range(-3, 4)):
        if not delta or P*P == delta*Q:
            continue
        M = 10**t
        power = p**t
        assert gcd(2*(delta+P*M), power) == gcd(2*delta, power) < power
        assert (delta+P*M)**2-delta*(Q*M*M+2*P*M+delta) == (P*P-delta*Q)*M*M
        checked += 1
    return checked


if __name__ == "__main__":
    identities()
    expansions()
    heights()
    print(f"Outer square identities, expansion and height checks, {local_products()} local products passed.")
