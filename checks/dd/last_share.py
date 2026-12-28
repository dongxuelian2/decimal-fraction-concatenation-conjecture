"""Exact finite calculations in proofs/dd-last-share.md.

Run with Python and SymPy. This checks the polynomial identities, the
three bases in small cases, the exponent counts in the large case, and
all the coefficient comparisons in the table and final step.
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


def check_bases(k, h, q, full_rank=True):
    # The dyadic indices are also the distinct lowest exponent pairs
    # in t+2,w. For small examples check the whole matrices as well.
    assert 1 <= q <= min(k, h)
    t, w = sp.symbols("t w")
    real, two, five = [], [], []
    i_real = i_two = h_real = k_real = z_real = y_two = z_two = 0
    at_infinity, at_two = set(), set()
    for i in range(k + 1):
        hi = max(0, q - i)
        for a in range(h + 1 - hi):
            at_infinity.add((i, a))
            if full_rank:
                real.append(t**i * (w - 1)**hi * (w - 2)**a)
                five.append(t**i * (w - 1)**hi * w**a)
            i_real += i
            h_real += hi
            k_real += a
            z_real += h - hi - a
        j = min(q, k - i)
        lam = h - q + j
        assert i + j <= k and j + h - lam == q
        for a in range(lam + 1):
            at_two.add((i, a))
            if full_rank:
                two.append((t + 2)**i * t**j * w**a * (w - 1)**(h - lam))
            i_two += i
            y_two += a
            z_two += lam - a

    shifts = [max(0, a + q - h) for a in range(h + 1)]
    counts = [k + 1 - d for d in shifts]
    n = sum(counts)
    assert n == (k + 1) * (h + 1) - q * (q + 1) // 2
    assert len(at_infinity) == len(at_two) == n
    assert all(i >= shifts[a] for i, a in at_infinity)
    assert all(i < counts[a] for i, a in at_two)
    if full_rank:
        for forms in (real, two, five):
            rows = []
            for form in forms:
                poly = sp.Poly(form.subs(w, w + 1), t, w)
                assert all(i <= k and a <= h and i + a >= q for i, a in poly.monoms())
                rows.append([
                    poly.nth(i, a) for i in range(k + 1) for a in range(h + 1)
                    if i + a >= q
                ])
            assert len(rows) == n
            assert sp.Matrix(rows).det() != 0
    L0 = sum(count * (q - d) for count, d in zip(counts, shifts))
    L1 = sum(d * (h + 1 - d) for d in shifts)
    L2 = (n * h - L1) // 2
    L3 = sum(count * (count - 1) // 2 for count in counts)
    assert h_real == L1
    assert k_real == z_real == y_two == z_two == L2
    D, W, T = sp.symbols("D W T")
    xi, sigma = 1 + D - W, 1 + 2 * D - W - T
    direct = n * k * D + i_real * (1 - W) - i_two * T - n * q * xi
    assert sp.expand(direct - L3 * sigma + L0 * xi) == 0
    if h == q == 2:
        assert (L0, L1, L2, L3) == (3*k + 2, 4, 3*k - 2, (3*k*k - 3*k + 2)//2)
    return n, L0, L1, L2, L3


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
        assert F("0.382") * alpha / (1 - 2 * alpha / A0) > F("0.26")
        assert 2 - 6 * alpha < F("0.194")
        assert 2 + 3 * (2 - 2 * alpha / 3) / (2 - 4 * alpha / 3) + F("0.194") < F("5.58")

    # L, E5, f, g, sigma, s, j-2*a0, a0. For the prefix comparison
    # use r in place of s. These comparisons are affine in lambda.
    delta, pi = F("0.30889"), F("0.69111")
    assert F("1.09") * delta < pi - F(1, 3)
    assert F("2.235") * delta < pi
    assert F("0.072") + 2 * delta < pi
    high = check_bases(263, 100, 70, full_rank=False)
    assert high == (24179, 1153285, 134190, 1141855, 2909916)
    n, L0, L1, L2, L3 = high
    assert F(L1, L0) < F("0.1164") and L2 < L0 and F(L3, L0) < F("2.524")
    for lam in (F("1.43629"), F("1.43630")):
        mu = lam - 1
        prices = [2 * lam - 1, (4 * lam - 2) / 3, lam + 1, lam, lam, 2, 1, 2]
        omega = [1 - 2 * mu, (1 - 4 * mu) / 3, 1 - mu, -mu, -mu, 0, 0, 0]
        prefix = [1, 0, 0, F(1, 3), 2, F(5, 3), 0, 0]
        G = [0, 0, 3, 1, 1, 1, 2, 0]
        Z = [0, 0, 0, 0, 0, 4, 0, 2]
        C = [0, 0, 3, 1, 1, 4, 2, 2]
        main = [0, 0, 3, 1, 1, 4, 2, 4]
        s = [0, 0, 0, 0, 0, 1, 0, 0]
        v0 = [0, 0, 0, F(3, 2), 0, F("0.3010301"), 0, 2]
        last = [-(5 * x + 2 * (i < 2)) * F(1, 7) for i, x in enumerate(omega)]
        for i, (price, term) in enumerate(zip(prices, omega)):
            assert prefix[i] + term <= F("1.09") * price
            assert G[i] + s[i] + v0[i] - F("0.3010301") * s[i] + term <= 2 * price
            assert 3 * max(G[i], Z[i]) + int(i < 2) <= 6 * price
            upper = (1 + F("0.1164")) * main[i] + (F("2.524") if i == 4 else 0)
            assert upper + term <= F("2.234") * price

        # Each table row after substituting the stated upper bound for E2.
        for Y in (G, Z):
            row = [v + F(3, 5) * y for v, y in zip(v0, Y)]
            for V, weights, bound in (
                (s, (0, 1, 0), "2.10"),
                (row, (0, 3, 2) if Y is G else (0, 0, 1), "2.228" if Y is G else "2.235"),
                (last, (1, 7, 0), "2"),
            ):
                c = sum(F(4 * w, 3*k + 2) for k, w in enumerate(weights, 5)) / sum(weights)
                d = sum(F((3*k*k - 3*k + 2)*w, 6*k + 4)
                        for k, w in enumerate(weights, 5)) / sum(weights)
                if V is last:
                    assert c * (F(9, 5) - 3 * mu) * F(5, 7) < F("0.072")
                for i, cost in enumerate(prices):
                    lhs = c*(Y[i] + V[i]) + (1 - c)*C[i] + omega[i] + d*(i == 4)
                    assert lhs <= F(bound) * cost, (weights, i, lhs, cost)


if __name__ == "__main__":
    check_translates()
    for degree in (2, 5, 6, 7):
        check_bases(degree, 2, 2)
    check_bases(6, 4, 3)
    check_coefficients()
    print("DD translates, small basis matrices, 24,179 leading pairs and rational comparisons passed.")
