"""Exact finite calculations in proofs/dd-last-share.md.

Run with Python and SymPy. This checks the polynomial identities, the
three bases and their weight sums, and the final coefficient comparisons.
It does not check the Subspace Theorem or passage to limiting exponents.
"""

from fractions import Fraction as F

import sympy as sp


def check_translates():
    B, b, x, y, u, h, J, A, m, d, v, l, R, Q0, U = sp.symbols(
        "B b x y u h J A m d v l R Q0 U"
    )
    # m and d stand for 10^m2 and 10^(n3-2*m3).
    Q = m * B + b
    norm = b**2 * x**2 + B**2 * y**2
    D = 2 * u * B * b * d * A * h * J - Q**2 * norm
    # The word and sphere after multiplication by (u*J/10^m3)^2.
    raw = 2 * u * h * l * v * J**2 * d * A - (l * v * J * Q)**2 * norm / (B * b)**2
    assert sp.cancel((raw - D).subs(l, B * b / (J * v))) == 0
    K = sp.cancel((D + b**4 * x**2) / B)
    Z = m * b**3 * x**2
    common = 2 * u * b * d * A * h * J
    first = common - m * Q * b**2 * x**2 - B * Q**2 * y**2
    second = common - B * (m**2 * b**2 * x**2 + Q**2 * y**2)
    assert sp.expand(K + Z - first) == 0
    assert sp.expand(K + 2 * Z - second) == 0
    assert sp.cancel(first.subs({u: R * U, m: (Q0 * U - b) / B}) / U).is_polynomial(U)
    assert sp.cancel(second.subs(J, B * b / (l * v)) / B).is_polynomial(B)


def check_bases(k):
    # Dehomogenize v and Z. Ranks test all the basis changes, including
    # the last two rows of the dyadic basis where lambda is less than 2.
    t, y = sp.symbols("t y")
    real, two, five = [], [], []
    i_real = i_two = h_real = k_real = z_real = y_two = z_two = 0
    for i in range(k + 1):
        h = max(0, 2 - i)
        for a in range(3 - h):
            real.append(t**i * (y - 1)**h * (y - 2)**a)
            five.append(t**i * (y - 1)**h * y**a)
            i_real += i
            h_real += h
            k_real += a
            z_real += 2 - h - a
        lam = min(2, k - i)
        for a in range(lam + 1):
            two.append((t + 2)**i * t**lam * y**a * (y - 1)**(2 - lam))
            i_two += i
            y_two += a
            z_two += lam - a

    for forms in (real, two, five):
        rows = []
        for form in forms:
            poly = sp.Poly(form.subs(y, y + 1), t, y)
            assert all(i <= k and a <= 2 and i + a >= 2 for i, a in poly.monoms())
            rows.append([
                poly.nth(i, a) for i in range(k + 1) for a in range(3) if i + a >= 2
            ])
        assert len(rows) == 3 * k
        assert sp.Matrix(rows).det() != 0
    assert h_real == 4
    assert k_real == z_real == y_two == z_two == 3 * k - 2
    D, W, T = sp.symbols("D W T")
    xi, sigma = 1 + D - W, 1 + 2 * D - W - T
    direct = 3 * k**2 * D + i_real * (1 - W) - i_two * T - 6 * k * xi
    predicted = (3 * k**2 - 3 * k + 2) * sigma / 2 - (3 * k + 2) * xi
    assert sp.expand(direct - predicted) == 0


def log_bounds(n):
    t = F(n - 1, n + 1)
    lower = 2 * sum(t**i / i for i in range(1, 200, 2))
    return lower, lower + 2 * t**201 / (201 * (1 - t**2))


def check_coefficients():
    lo2, hi2 = log_bounds(2)
    lo10, hi10 = log_bounds(10)
    for alpha in (lo2 / hi10, hi2 / lo10):
        assert F("0.3010299") < alpha < F("0.3010301")
        A0 = 2 - 4 * (1 - alpha) / 3
        lam = (2 - 2 * (1 - alpha) / 3) / A0
        assert F("1.43629") < lam < F("1.43630")
        assert F("2.80888") < 3 / A0 < F("2.80889")
        assert F("1.30888") < 3 * (lam - 1) < F("1.30889")
        assert F("6.30888") < 2 + 3 * lam < F("6.30889")
        assert F("0.4") * alpha / (1 - 2 * alpha / A0) > F("0.27")

    # Coordinates are L, E5, f, g, sigma, 1-rho, j. All comparisons are
    # affine in lambda, so it suffices to check the two rational endpoints.
    c = (F(4, 20) + F(4, 23)) / 2
    d = (F(92, 40) + F(128, 46)) / 2
    assert c < F("0.187") and d < F("2.542")
    for lam in (F("1.43629"), F("1.43630")):
        mu = lam - 1
        budget = [2 * lam - 1, (4 * lam - 2) / 3, lam + 1, lam, lam, 2, 1]
        omega = [1 - 2 * mu, (1 - 4 * mu) / 3, 1 - mu, -mu, -mu, 0, 0]
        main = [0, 0, 3, 1, 1, 4, 2]
        prefix = [1, 0, 0, F(1, 3), 2, F(5, 3), 0]
        for i, (price, term) in enumerate(zip(budget, omega)):
            assert prefix[i] + term <= F("1.09") * price
            assert F(8, 7) * main[i] + term <= F(16, 7) * price
            last = (1 + c) * main[i] + (d if i == 4 else 0) + term
            assert last <= F("2.374") * price
    pi, delta = F("0.69111"), F("0.289")
    assert F("1.09") * delta < pi - F(1, 3)
    assert F(16, 7) * delta < pi
    assert F("2.374") * delta < F("0.687") < pi


if __name__ == "__main__":
    check_translates()
    for degree in (2, 6, 7):
        check_bases(degree)
    check_coefficients()
    print("DD translates, three bases at k = 2, 6, 7, and rational comparisons passed.")
