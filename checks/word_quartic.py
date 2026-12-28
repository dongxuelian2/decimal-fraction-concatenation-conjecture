"""Exact algebra checks for word-square-values and the three quartic notes.

Run from the repository root with python checks/word_quartic.py.
The height comparison, ramification, and geometry are arguments in the notes.
"""

from itertools import product

import sympy as sp


def zero(expression):
    assert sp.cancel(expression) == 0, expression


def check_weights():
    # Collect the height comparison without assuming any monomial choices.
    n, x1, x3, y1, y3, h = sp.symbols("n x1 x3 y1 y3 h")
    v, u = sp.symbols("v1:4"), sp.symbols("u1:4")
    E, J, U = sp.symbols("E1:4"), sp.symbols("J1:4"), sp.symbols("U1:4")
    A = sp.Symbol("A")
    x2, y2 = n - x1 - x3, n - y1 - y3
    a, b, c = x1, n - x3 - y1, y3
    r, s, m = [E[i] + A + U[i] + sum(J) - J[i] for i in range(3)]
    lower = x1 * (r + s) + x2 * s + n * E[2]
    lower -= y1 * (s + m + E[0]) + y2 * (m + E[1]) + y3 * E[2]
    upper = sum(U[i] * u[i] + (h + v[i]) * J[i] for i in range(3))
    upper -= n * (m - E[2] - A)
    formula = (a - y1) * E[0] + (b - y2) * E[1] + (a + b + c - n) * A
    for i, w in enumerate((a, b, c)):
        formula += (w - u[i]) * U[i] + (a + b + c - w - v[i] - h) * J[i]
    zero(lower - upper - formula)

    def row(X, Y, vertex, power):
        ix, _, kx = map(int, X)
        iy, jy, ky = map(int, Y)
        degree = sum(map(int, X))
        assert degree == sum(map(int, Y))
        data = {n: degree, x1: ix, x3: kx, y1: iy, y3: ky, h: power}
        data.update(zip(v, vertex))
        data.update(dict.fromkeys(u, 0))
        f = sp.expand(formula.subs(data))
        return tuple(f.coeff(t) for t in (E[0], E[1], A, *U, *J))

    for v2, v3 in product(range(3), repeat=2):
        Y = ("004", "013", "022")[v3]
        assert row("220", Y, (2, v2, v3), 4 - v3)[-3:] == (2, 2 - v2, 2)
        if v3 < 2:
            assert row("202", Y, (2, 0, v3), 4 - v3)[-3:] == (0, 2, 0)
        assert row("400", "202", (0, v2, 2), 4) == (
            2, 2, 4, 4, 2, 2, 0, 2 - v2, 0
        )
    assert row("202", "031", (2, 0, 2), 2) == (2, -1, 1, 2, 2, 1, -1, 1, 0)
    assert row("040", "031", (2, 0, 2), 2) == (0, 1, 1, 0, 4, 1, 1, -1, 0)
    assert row("202", "022", (2, 0, 2), 2) == (2, 0, 2, 2, 2, 2, 0, 2, 0)


def check_circle():
    t, x, y, N, alpha, b, P, D, q = sp.symbols("t x y N alpha b P D q")
    c, gamma = -t * N / (2 - t), 2 * N / (2 - t)
    # After removing the factor x+1 in word-quartic-vertices (4).
    B = alpha * x - b + gamma * y
    double = -t * alpha * x + 2 * b + 2 * c * y
    diff = t * B * double - (x + 1) * ((q**2 - D) * x + P + 2 * q * y)
    diff = sp.Poly(sp.expand(diff).subs(y**2, -1 + P * x - D * x**2), x, y)
    zero(diff.coeff_monomial(x * y) + 2 * (q + t**2 * gamma * alpha))
    zero(diff.coeff_monomial(y) + 2 * (q - t * (gamma - c) * b))
    zero(diff.coeff_monomial(x**2) + q**2 + t**2 * alpha**2 - D * (1 + t**2 * gamma**2))
    zero(diff.coeff_monomial(1) + 2 * t * (b**2 + c * gamma) + P)
    zero((-t**2 * gamma * alpha) / (t * (gamma - c)) + 2 * t * alpha / (2 + t))


def check_cover():
    t, h, J, L, N, x, y, u, z = sp.symbols("t h J L N x y u z")
    f = sp.Poly(J * (h**2 - 1) - ((x + 1) * h + (h - L) * t) ** 2, t)
    a, b, c = f.all_coeffs()
    R = b / (2 * a * (x + 1))
    zero(R - h / (h - L))
    zero(c / a - (x + 1) ** 2 * R**2 + J * (R**2 - (R - 1) ** 2 / L**2))

    D, B, M = (L**2 - 1) * x**2 - 2 * x, x + 1, L**2 + 1
    R0 = -2 * (1 - L**2 * x)
    C = 2 * L**2 * x - 2 * M
    zero(x * R0 - B * C - 2 * M)
    zero(R0**2 - 4 * B**2 - 4 * M * D)
    cover = -x**2 * t**2 + C * t - 1
    zero(-4 * B**2 * cover.subs(t, D / (2 * B)) - (x * D - R0) ** 2)

    plane = (-u**2 + 2 * L**2 * u * z - z**2 - y**2) / (2 * M)
    X, Y, Z = u * z**3, plane * z**2, plane**2
    zero(cover.subs({x: X / Y, t: Z / Y}) - y**2 / z**2)
    zero(plane.diff(y) + y / M)

    # The nonsplitting test used before (7) at N=10^(-g).
    for k in range(1, 60):
        for g in range(1, 60):
            rad = 10 ** (2 * (k + g)) - 10 ** (2 * k) + 1
            assert not sp.integer_nthroot(rad, 2)[1]


def check_costs():
    j, d, p, p1, q, q1 = sp.symbols("j d p p1 q q1")
    cost = d * (sp.S.Half + j) - p / 2 - j * (p1 + q + q1)
    lower = cost - j * (d - 2 * (q + q1))
    zero(lower - ((d - p) / 2 + j * (q + q1 - p1)))
    zero(lower.subs({d: 2*p + 2, p1: p - 1, q: 0, q1: 0})
         - (1 + j + (sp.S.Half - j) * p))
    zero(cost.subs({j: sp.S.Half, p1: d - 1 - p - q, q1: d/4})
         - (3*d/8 + sp.S.Half))


if __name__ == "__main__":
    check_weights()
    check_circle()
    check_cover()
    check_costs()
    print("Word square-value coefficients, conics and quartic plane checks passed.")
