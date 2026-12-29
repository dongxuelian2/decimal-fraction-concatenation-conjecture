"""Exact checks for the A1 displacement equality, reflection and zero pair.

The degree loops and finite-field tests check steps in the proofs, without
assuming that these ranges cover all possible polynomial specializations.
"""

from fractions import Fraction
from math import gcd

import sympy as sp


def identities():
    X, D, V, P = sp.symbols("X D V P")
    E = X+D-V
    assert sp.expand(E**2-2*(V*P+X*D-V*E)
                     - (X**2+D**2-V*(V+2*P))) == 0

    # Two independent vectors on the same word plane.
    x, u, t, a, v, z, B, G, Q, j, W = sp.symbols("x u t a v z B G Q j W")
    y = G*Q*(u+t) + G*j*u/W - B*x
    b = G*Q*(v+z) + G*j*v/W - B*a
    I = (u+t)*(v+z)-t*z-x*a-y*b
    R1, R2 = G*Q*x-B*u, G*Q*y-u
    S1, S2 = G*Q*a-B*v, G*Q*b-v
    delta = 1+B**2-G**2*Q**2-2*G**2*Q*j/W
    assert sp.cancel(R1*S1+R2*S2-delta*u*v+(G*Q)**2*I) == 0


def degrees():
    negative = positive = earlier = 0
    for d in range(2, 51):
        for l in range(d+1, 2*d, 2):
            t = l-d
            for f in range(l//2+1, d):
                for p in (1, max(d-f, 1), 2*d):
                    n = d+l+p
                    for h in (0, max(0, d-f-p), l-f):
                        B = l-f-h
                        deg = l+f+p-h
                        assert l+B < n and deg < n
                        # Negative sign. Test the width comparison with
                        # every possible lowest index of the Laurent P.
                        assert n-deg+t > t
                        for i in range(f-l, B+1):
                            if (deg-l-i)+(B-i) >= 2*t:
                                assert 2*(n-l-i) >= l+p+2*h > t
                                negative += 1
                        if f+p+h > d:
                            continue
                        # Positive sign at lambda_*.
                        assert B-p-d+l-f == t-(2*f-l+h+p) < t
                        positive += 1
                        # At the last earlier equality, both conjugates
                        # have index <= B on the right.
                        A = t+p
                        assert 0 < A <= B < d
                        for i in range(A, B+1):
                            assert 2*B-i < d
                            for u in (f, l-f):
                                assert u+p > B
                                assert (2*B-i+i)//2 <= B
                                assert 2*d-u > d > A
                            earlier += 1
    return negative, positive, earlier


def reciprocal():
    # The full cofactor may have repeated roots at 5 even when the
    # reduction modulo 2 is squarefree.
    t = sp.Symbol("t")
    count = repeated = square = 0
    for r in range(3, 64, 2):
        polys = [sp.cyclotomic_poly(2*a, t, polys=True) for a in sp.divisors(r)]
        opts = [sp.Poly(1, t)]
        for poly in polys:
            opts += [p*poly for p in opts]
        for H in opts:
            J, rem = sp.div(sp.Poly(1+t**r, t), H)
            assert rem.is_zero and J.all_coeffs() == J.all_coeffs()[::-1]
            if J.degree() and J.degree() % 2 == 0:
                assert any(int(J.nth(i)) % 2 for i in range(1, J.degree()//2+1, 2))
                count += 1
            H = H.set_modulus(5)
            if H.degree() and sp.gcd(H, H.diff()).degree():
                repeated += 1
                if all(n % 2 == 0 for _, n in H.sqf_list()[1]):
                    assert H.degree() % 2 == 0
                    assert (r+J.degree()) % 2 == 0
                    square += 1
    assert count and repeated > square > 0
    return count, repeated, square


def descent():
    count = 0
    for d in range(2, 61, 2):
        for l in range(d, 2*d, 2):
            for f in range(l//2+1, d):
                for p in range(1, d-f+1):
                    N = 2*d+l+2*p
                    assert 2*(d+f+p)-(2*f-l) == N > 2*(d-f)
                    assert 1+Fraction(f+p, d) < Fraction(N, d)
                    for odd in range(1, 64, 2):
                        # Weight of s^2 on the two-term edge.
                        val = Fraction(odd, N//2)
                        assert val.numerator % 2 == (N//2//val.denominator) % 2 == 1
                        count += 1
    return count


def constant():
    count = 0
    # Laurent expansions in F_2 up to the order relevant to the constant.
    for d in range(1, 100):
        for p in range(1, 151):
            inv = 1
            for i in range(1, 2*d+1):
                if (inv << (2*p)) >> i & 1:
                    inv |= 1 << i
            assert (inv ^ (inv << (2*p))) & ((1 << (2*d+1))-1) == 1
            assert bool(1 ^ (inv >> (2*d) & 1)) == bool(d % p)
            count += 1
    # Exact numerical comparisons, avoiding floating point logarithms.
    assert 10**3 < 2**10
    assert 10**7 * 44**20 < 100**20 and 144**2 > 2*100**2
    assert (2+4*Fraction(999, 1000))**5 > 100*2**5
    return count


def exact_lengths():
    x = Fraction(2, 5)
    bound = x*x*((1+x)**2+2*(1+x)*Fraction(999, 1000)/x-100*x**4)
    assert bound == Fraction(102288, 100000) > 1
    assert 10*x**2 > 1
    count = 0
    for d in range(2, 161, 2):
        for a in range(-2*d, 2*d+1):
            D = d//gcd(a, d)
            if D % 4 == 0:
                assert (d//2)//gcd(a, d//2) == D//2
                assert all(i % 2 == 0 for i in range(0, d+1, D//2))
            v = Fraction(-1-2*a, d)
            assert v.numerator % 2 == (d//v.denominator) % 2 == 1
            assert 2*a+d*v == -1
            count += 1
    return count


if __name__ == "__main__":
    identities()
    print("Word, square and reflected cross products passed.")
    print("Degree cases (negative, positive, earlier):", degrees())
    print("Reciprocal, repeated and square factors:", reciprocal())
    print("Two-term root counts:", descent())
    print("Constant coefficients:", constant())
    print("Half-weight edges and real margin:", exact_lengths())
