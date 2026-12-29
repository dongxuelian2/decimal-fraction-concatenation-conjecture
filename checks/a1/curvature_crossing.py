"""Exact checks for proofs/a1-curvature-crossing.md.

The expansions are polynomial identities over Q. The degree and residue
tests are finite regressions. None of the tests assumes or verifies (V).
"""

from itertools import product

import sympy as sp


def check_square() -> None:
    # Subtract the squares of the word and the complementary linear form.
    J, U, R, Z = sp.symbols("J U R Z")
    word = (J + U)*R - U*Z
    K = (J + U)*Z - U*R
    assert sp.expand(word**2 - K**2 - J*(J + 2*U)*(R**2 - Z**2)) == 0
    assert sp.expand((J + U)*K - J*(J + 2*U)*Z + U*word) == 0

    # In the reduction of Section 4, V = (R + Z) / Y.
    h, V, Y = sp.symbols("h V Y")
    r, z = Y*(V + 1/V)/2, Y*(V - 1/V)/2
    assert sp.cancel(r**2 - z**2 - Y**2) == 0
    assert sp.cancel(2*V*((1 + h + U)*r - U*z - Y)/Y
                     - ((1 + h)*V**2 - 2*V + 1 + h + 2*U)) == 0


def check_expansion() -> None:
    e, q, f, t, d, c, u = sp.symbols("eps q f delta D C U")
    J = 1 + q - e/2
    A = J - t
    X, Y = J + f + c - d, 1 + f - e/2
    square = (X + d*Y)**2 - J*(J + 2*u)*(Y**2 + e*(X/A)**2)
    B0 = c - e*t - u - e**2/8
    B1 = d - q**2 + e*q - e*t - u - e**2/8
    B2 = (c*(q - 3*e/2) + e*d/2 - e*q*t - q*u - e**2*q/4
          - 3*e*t**2/2 + e**2*t/2 + e*u/2 + e**3/8)
    approx = B0 - q*f + B2 + B1*f - f*(q*f - B0)
    # Inspect every omitted monomial after clearing the unit denominator.
    diff = sp.Poly(sp.cancel((square/2 - approx)*A**2), e, q, f, t, d, c, u)
    for powers, _ in diff.terms():
        weight = sum(powers[:4]) + 2*sum(powers[4:])
        assert weight >= 4 and powers[4] <= 2
    rhs = q*(B0 + B2) + B1*B0
    assert sp.expand(q**2*f - rhs + q*approx - (B1 - q*f)*(q*f - B0)) == 0

    # Compare the terms of first order at w_H in (10).
    h, F, r = sp.symbols("h F r")
    local = square.subs({q: h + e/2, f: F + e/2}, simultaneous=True)
    local = local.subs(t, h).subs({k: r*k for k in (e, c, u, d, F)})
    linear = sp.diff(local, r).subs(r, 0)
    assert sp.expand(linear - 2*(1 + h)*(-h*F + e*(1 - (1 + h)**3)/2 + c - u)) == 0

    # Specialize (6) independently of the displayed F_0,F_1 in (14).
    l, theta, v, d1 = sp.symbols("l theta v d1")
    kappa = sp.Rational(3, 10)
    actual = (rhs - q**2*e/2).subs({
        c: kappa*e**2, u: e**2*v, q: e*l, d: e*d1, t: e*theta
    })/(kappa*e**3)
    F0 = ((d1 + l)*(7 - 40*theta - 40*v) + 20*l*(d1 - l))/12
    F1 = (-5*l**2/12 - 5*l*theta**2 - 5*l*theta/3 - 5*l*v/3 - l/2
          + 10*theta**2/3 + 20*theta*v/3 - theta/6
          + 10*v**2/3 - v/6 - sp.Rational(7, 96))
    assert sp.cancel(actual - F0 - e*F1) == 0
    for error in (F0 - l - d1, F1 + l/2 + theta + v + sp.Rational(1, 8)):
        for coeff in sp.Poly(error, l, theta, d1, v).coeffs():
            assert coeff.p % 5 == 0 and coeff.q % 5 != 0
    print("Curvature square and both expansions passed.")


def check_residues() -> None:
    squares = {x*x % 5 for x in range(5)}
    assert all(x % 5 not in squares for x in (-3, -2, 3*pow(4, -1, 5)))
    half, eighth = pow(2, -1, 5), pow(8, -1, 5)
    # Constant l in (11), with the coefficient of P at L equal to -1.
    solutions = [(l, v) for l, v in product(range(1, 5), range(5))
                 if (l*l - l*half - eighth - v) % 5 == 0
                 and (not v or l == half)]
    assert solutions == [(half, -eighth % 5)]

    # The first two corrections cancel at degree 2a. The cubic does not.
    x = sp.symbols("x")
    candidates = []
    for b, c, d in product(range(5), repeat=3):
        l = half + x
        V = -eighth + b*x + c*x**2 + d*x**3
        err = sp.Poly(-l**2 + l*half + x + eighth + V, x, modulus=5)
        if err.is_zero:
            candidates.append((b, c, d))
            V2 = sp.Poly(V**2, x, modulus=5)
            assert V2.nth(2) == 0 and V2.nth(3) != 0
    assert candidates == [(-half % 5, 1, 0)]
    print("Lift at 5, normalized coefficients through degree three:", candidates)


def check_square_gap() -> None:
    # For R = a*x^j and the allowed orders, Y starts as 1 - a*x^j.
    # Exhaust all later coefficients through degree 2j-1 over F_5.
    def is_square(poly: list[int], prime: int) -> bool:
        poly = [v % prime for v in poly]
        while poly and not poly[-1]:
            poly.pop()
        if not poly:
            return True
        c = next(i for i, v in enumerate(poly) if v)
        if c % 2 or len(poly) % 2 == 0:
            return False
        poly = poly[c:]
        roots = [v for v in range(1, prime) if v*v % prime == poly[0]]
        if not roots:
            return False
        root = [roots[0]]
        inverse = pow(2*root[0], -1, prime)
        for i in range(1, len(poly)):
            term = sum(root[k]*root[i-k] for k in range(1, i))
            root.append((poly[i] - term)*inverse % prime)
            if 2*i >= len(poly) and root[-1]:
                return False
        return True

    def rhs(j: int, a: int, tail: tuple[int, ...]) -> list[int]:
        y = [1] + [0]*(j - 1) + [-a] + list(tail)
        p = [1] + [0]*(2*len(y) + j - 2)
        for i, b in enumerate(y):
            for k, d in enumerate(y):
                p[i+k] -= b*d
                p[i+k+j] -= 2*a*b*d
        return p

    # Characteristic 3 really is different, K = x^3 works.
    assert is_square(rhs(2, 1, ()), 3)
    count = 0
    for j in range(1, 7):
        for a in range(1, 5):
            for tail in product(range(5), repeat=j - 1):
                assert not is_square(rhs(j, a, tail), 5)
                count += 1
    print("Monomial square gap over F_5:", count)


def check_degrees() -> None:
    counts = [0, 0]
    for a in range(1, 17):
        for tau in range(2*a//3 + 1):
            for c in range(2*a//3 + 1):
                if 3*(tau + c) >= 2*a:
                    continue
                for p in range(3*a + tau, (16*a - 5*tau - 9*c - 4)//3 + 1):
                    m, L = p - tau - c, 2*(p - a)
                    N, d, s = 3*p - a, p - 3*a, p + a + tau
                    assert L - 2*d == 4*a and 2*N == 3*L + 4*a
                    assert max(m + 2*L, N + 2*p - c) < 2*N
                    for r in range(a if s == L else L - p, L - p + 1):
                        alpha, b0 = p + tau + r - L, L - p - r
                        assert 0 <= alpha <= tau and 0 <= b0 <= d
                        assert alpha < r < 4*a and alpha + m < L
                        assert 4*L - 2*b0 >= 2*N and 5*L - 2*b0 >= 4*L + 4*a
                        for R in range(1, min(r + 1, 2*a - 2*tau - 2*c)):
                            M = L + R
                            # The worst bounds after eliminating the degree of D.
                            assert 2*N - 3*m - alpha - M > 0
                            assert 3*L - 4*m + R > 0
                            assert 2*m - M + 2*r + s - L - 4*a < p
                            counts[int(s == L)] += 1
                        if s == L:
                            assert 3*r < L + 2*alpha and 2*r <= L//2 + alpha
                            assert 2*r < 4*a and p < 4*a and m > a
                            assert a + m <= L and 3*a < L
    assert min(counts) > 0
    print("Degree tests on the two sides of curvature:", counts)


if __name__ == "__main__":
    check_square()
    check_expansion()
    check_residues()
    check_square_gap()
    check_degrees()
    print("A1 curvature crossing checks passed.")
