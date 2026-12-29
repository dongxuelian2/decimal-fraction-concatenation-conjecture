"""Checks for the A1 pure-prefix comparisons at 5, overlap and copied terms."""

from fractions import Fraction
from itertools import product
from math import gcd

import sympy as sp


def identities():
    M, Z, W, G, j, m = sp.symbols("M Z W G j m", nonzero=True)
    x, y, z, H, E = sp.symbols("x y z H E")
    Q, h0 = 1+M, (1+M)/j
    V, P = (H-z)/m, z/m
    U, t = V/j, P/j
    X, D = j*x, j*y
    C, K, T = W*h0, W*M*Z/j, W/(G*j)
    old = (M*Z*x + y/G)/Q - ((1 + 1/C)*U + t)
    assert sp.cancel(K*X+T*D-(1+C)*V-C*P - W*Q*old) == 0
    assert sp.cancel(X**2+D**2-V*(V+2*P)
                     - ((m*j)**2*(x*x+y*y)+z*z-H*H)/m**2) == 0
    assert sp.cancel(X**2+(V+E)**2-V*(V+2*P)
                     - (X**2+E**2-2*V*(P-E))) == 0
    assert sp.cancel(V*(H+z) - m*j**2*(y+sp.I*x)*(y-sp.I*x)
                     - (H**2-z*z-(m*j)**2*(x*x+y*y))/m) == 0


def degree_bounds():
    count = 0
    for d in range(1, 29):
        for l in range(d, 2*d, 2):
            for f in range(l//2+1, l+1):
                for u in (f, l-f):
                    for h in {0, 1, max(0, f-d), l+u-f}:
                        for p in {1, max(1, d-f-h), max(1, d-f-h+1), 2*d}:
                            n = d+l+p
                            top = l-f-h
                            assert n-u > 2*top
                            for t in (l, 2*d):
                                if t == 2*d and f+p+h <= d:
                                    continue
                                assert t+top < n
                                # At the first weight the lowest exponent
                                # of P is at least -u and at least u-t.
                                assert top-max(-u, u-t) < t
                            for i in {0, f-d-h}:
                                if not 0 <= i <= f-d-h:
                                    continue
                                r = n+i
                                for bj in {0, l-d}:
                                    assert 2*(i+bj)-r < f-2*d < 0
                                    if -u < f-2*d:
                                        assert u == f
                                    if i+bj <= top and r <= bj+d+f+p-h:
                                        assert i == h == 0 and f+bj == l
                                        assert 2*(d+f+p) > l+u+f+p
                            count += 1
    return count


def conjugates():
    s = sp.Symbol("s")
    # In F_5 either square root of -1 may be chosen. Include degrees
    # divisible by the characteristic. No squarefreeness is needed.
    count = 0
    for n in range(1, 41):
        for i in (2, -2):
            for sign in (-1, 1):
                x = 3
                y = 4*s**n + sign*i*x
                factors = [sp.Poly(y+u*i*x, s, modulus=5) for u in (-1, 1)]
                assert sorted(len(f.terms()) for f in factors) == [1, 2]
                assert all(f.degree() == n for f in factors)
                assert sp.gcd(*factors).degree() == 0
                count += 1
    return count


def overlap_degrees():
    count = possible = 0
    for d in range(2, 85, 2):
        for l in range(d, 2*d, 2):
            t = l-d
            for f in range(l//2+1, d):
                for u in (f, l-f):
                    assert max(-u, u-l) == f-l
                    for h in {0, d-f-1, d-f, l-f}:
                        B = l-f-h
                        assert B <= u < d
                        # At R=0 the two order bounds must intersect.
                        assert (l-(l-f) <= 2*B+(l-f)) == (4*f+2*h <= 3*l)
                        for p in {1, d-f-h}:
                            if p <= 0 or f+p+h > d:
                                continue
                            A = t+p
                            n = l+d+p
                            assert A <= B and l+B < n and l+f+p-h < n
                            assert 2*B-A < d < 2*d-u
                            # Early equality gives a Laurent multiple of
                            # degree-t j with width strictly below t.
                            gap = 2*f-l+h
                            assert B-d-(f-l) == t-gap < t
                            # Equality at the crossing instead costs
                            # at least twice gap in the gcd.
                            r = d-B
                            width = l-f-r
                            assert r > 0 and width == t-gap
                            assert 2*t-2*width == 2*gap
                            if width >= 0 and 2*gap <= 2*d-l:
                                assert 0 < gap <= min(t, Fraction(2*d-l, 2))
                                possible += 1
                            count += 1
    assert 0 < possible < count
    return count


def factors_at_five():
    # Check the rational degrees and the reduction after substituting
    # s=5^(-a/d)*S. The surviving coefficients are rational 5-units.
    s = sp.Symbol("s")
    count = shared = 0
    for d in range(1, 33):
        for a in (0, 1, 2, 5, 10):
            q = gcd(d, a)
            minimum = (q & -q)*(d//q)
            factors = sp.factor_list(1 + 10**a*s**d, s)[1]
            reductions = []
            for factor, multiplicity in factors:
                poly = sp.Poly(factor, s)
                assert multiplicity == 1 and poly.degree() % minimum == 0
                residue = 0
                for (i,), value in poly.terms():
                    val, unit = 0, int(value)
                    while unit % 5 == 0:
                        val, unit = val+1, unit//5
                    assert val*d >= a*i
                    if val*d == a*i:
                        residue += unit*s**i
                reduced = sp.Poly(residue, s, modulus=5)
                assert reduced.degree() == poly.degree() and reduced.TC() != 0
                for other in reductions:
                    if sp.gcd(reduced, other).degree() > 0:
                        assert q % 5 == 0
                        shared += 1
                reductions.append(reduced)
                count += 1
    assert shared
    return count, shared


def real_margins():
    # Use rational lower bounds raised to integer powers.
    assert 10**3 < 2**10  # 10^0.15 < sqrt(2)
    a, b, c = Fraction(446, 1000), Fraction(724, 1000), Fraction(999, 1000)
    assert a**20*10**7 < 1 and b**50*10**7 < 1
    assert (1+a)**2 > 2 and c*(1+a)*b > 1
    assert (2+2*c)**5 > 10**3


def copied_terms():
    # In odd characteristic the constant term fixes the two choices of
    # square root. Build each possible E coefficient by coefficient.
    def degree(F):
        return max(i for i, x in enumerate(F) if x)

    checked = found = 0
    for d in range(2, 5):
        for r in range(1, d):
            for B in range(d-r, d):
                m = B+r-d
                for A in range(1, B+1):
                    for tail in product(range(5), repeat=B+r):
                        P = (1,)+tail
                        U = P[:A+r]+(0,)*(B-A+1)
                        # Test E^2=-2c U(P-S^d E) with a_1^2=-2c.
                        for a in (1, 2, 3, 4):
                            checked += 1
                            E = [a]
                            for i in range(1, m+1):
                                rhs = a*a*sum(U[j]*P[i-j] for j in range(i+1))
                                cross = sum(E[j]*E[i-j] for j in range(1, i))
                                E.append((rhs-cross)*pow(2*a, -1, 5) % 5)
                            if any(U[m+1:]):
                                # U Q = E^2, Q=P-S^d E. Check the
                                # degree obstruction without truncating U.
                                Q = P[:d]+tuple((p-e) % 5 for p, e in zip(P[d:], E))
                                assert degree(U)+degree(Q) > 2*degree(E)
                                continue
                            assert all((e-a*u) % 5 == 0 for e, u in zip(E, U))
                            want = U[:d]+tuple(E)
                            if P == want:
                                assert A+r <= d
                                found += 1
    assert found > 0
    return checked, found


def precision():
    j, h, dj, dh = sp.symbols("j h dj dh")
    assert sp.expand((dj*h+j*dh)**2-h*(dj**2*h+2*j*dj*dh)-j**2*dh**2) == 0
    for j0, a, R in product((1, 2, 3, 4), range(-6, 7), range(1, 11)):
        if R % 2:
            assert (Fraction(-R, 2)-a).denominator == 2
            continue
        c = pow(2, R+2*a, 5)*pow(j0, -1, 5)
        assert ((-2*c) % 5 in (1, 4)) == (j0 in (2, 3))
    for e in range(2, 17, 2):
        for j in sp.divisors(10**(e+1)+1):
            if j % 4 == 3 and j % 5 in (2, 3):
                assert j % 8 == 7


if __name__ == "__main__":
    identities()
    real_margins()
    precision()
    checked, found = copied_terms()
    print(f"Two copies at 5: {checked} coefficient cases, {found} matches.")
    factors, shared = factors_at_five()
    print(f"Overlap at 5: {overlap_degrees()} degree cases, {factors} "
          f"rational factors and {shared} pairs with common residue roots.")
    print(f"Pure A1 at 5 passed on {degree_bounds()} degree cases "
          f"and {conjugates()} conjugate pairs.")
