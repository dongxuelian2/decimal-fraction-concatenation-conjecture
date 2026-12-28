"""Algebra and finite checks for the larger-depth A1 proofs.

This checks the polynomial computations and characteristic-two recursions.
It does not verify the height hypotheses or establish finiteness by search.
"""

import sympy as sp

x = sp.Symbol("x")


def check_divisors() -> None:
    candidates = [j for j in range(10, 100) if j % 20 in (11, 19)]
    for j, power in ((31, 15), (71, 35), (79, 13)):
        assert pow(10, power, j) == 1
    assert [
        j
        for j in candidates
        if j % 3
        and sp.n_order(10, j) % 2 == 0
        and (1 + 2 * j) % 9 not in (3, 6)
        and (1 - 2 * j) % 9 not in (3, 6)
    ] == [59]

    # The positive displacement with slope 3/4, modulo 11.
    q = 1 + 10 * x**4
    f = sp.Poly(1 + 10**6 * x**18 - 100 * x**4 * q**2 - 118 * q, x)
    for root, derivative in ((2, 9), (-2, 2)):
        assert f.eval(root) % 11 == 0
        assert f.diff().eval(root) % 11 == derivative


def check_degrees() -> None:
    d, f, p, h = sp.symbols("d f p h", positive=True)
    deg_j, deg_m, deg_W = 2 * f - d, f, 2 * f
    n = d + f + p
    deg_x, deg_y, deg_z = d + f - h, n - h, 2 * f - h
    deg_H = sp.expand(deg_m + deg_j + deg_y)
    assert deg_H == 4 * f + p - h
    assert sp.expand(deg_H - deg_m - deg_j - deg_x) == p
    assert sp.expand(deg_H - deg_z) == 2 * f + p
    assert sp.expand(deg_H - deg_W) == 2 * f + p - h
    assert sp.expand(2 * deg_H - deg_W - 2 * deg_j - 2 * deg_y) == 0
    assert sp.expand(2 * deg_y - 2 * (2 * f + p)) == 2 * (d - f - h)


def check_reflection() -> None:
    B, P, W, j, h = sp.symbols("B P W j h")
    X, Y, U, X1, Y1, U1 = sp.symbols("X Y U X1 Y1 U1")
    A = h * j**2
    disc = P**2 * (1 + B**2) - W * (h * j) ** 2 - 2 * A

    def r(a, b, c):
        return sp.Matrix([A * a - P * B * c, A * b - P * c])

    q = A * (X**2 + Y**2) - 2 * P * (B * X + Y) * U + (h * W + 2) * U**2
    R, S = r(X, Y, U), r(X1, Y1, U1)
    assert sp.expand(R.dot(R) - disc * U**2 - A * q) == 0
    H = (P * (B * X + Y) - U) / h
    H1 = (P * (B * X1 + Y1) - U1) / h
    z, z1 = H - W * U, H1 - W * U1
    I = (H * H1 - z * z1) / (W * j**2) - X * X1 - Y * Y1
    assert sp.cancel(R.dot(S) + A**2 * I - disc * U * U1) == 0


def check_integer_gap() -> None:
    # Eliminate the y-coordinate in (7) of the fourth-depth argument.
    m, M, j, Z, P, V, U, y = sp.symbols("m M j Z P V U y")
    Q = 1 + M
    F = Q * m**2 + j - P * m
    word = F * y - m**2 * M * Z * x - U + Q * m * V / j
    sphere = 2 * V * (j * y - U) - m * (j**2 * x**2 + U**2)
    E = F * j * x - 2 * m * M * Z * V
    identity = j * x * E + F * U**2 + 2 * (m * Q - P) * V * U + 2 * Q * V**2
    assert sp.expand(m * identity - (2 * j * V * word - F * sphere)) == 0

    t, h = sp.symbols("t h")
    d, f = 3 * t, 2 * t
    assert sp.expand(d + 4 * f - 2 * h - (3 * f - h)) == 5 * t - h
    u, j0 = sp.symbols("u j0")
    fixed = {m: u**2 / 10, M: u**3, P: 10**4, j: j0 * (1 + u)}
    a = sp.expand(100 * (F * j).subs(fixed) / j0)
    assert a == sp.expand((1 + u) * (u**4 + u**7 + 100 * j0 * (1 + u) - 10**5 * u**2))
    a2 = sp.Poly(a.subs(j0, 1), u, modulus=2)
    matrix = sp.Matrix(6, 6, lambda i, k: a2.nth(6 + i - k))
    assert matrix.det() % 2 == 1

    # Worst endpoints in the real comparison for a_* >= 7, 5, and 3.
    R = sp.Rational
    for v in (2, 3, 4):
        upper = v + R(151, 1000)
        assert upper < 4 + R(v - 1, 3)
        assert upper < R(1, 2) + R(25, 8) + R(v - 1, 3)
        assert upper < 3 + R(2 * v - 2, 5)
        assert upper < R(1, 2) + R(15, 4) + R(v - 1, 3)
        if v < 4:
            assert upper < R(1, 2) + R(9, 4) + R(v - 1, 3)
    assert R(3091, 1000) < R(9, 4) + R(6, 1) / R(20, 3)
    assert R(3091, 1000) < R(9, 4) + R(7, 1) / R(22, 3)


def product_f2(a: set[int], b: set[int]) -> set[int]:
    out = set()
    for k in a:
        out.symmetric_difference_update(k + i for i in b)
    return out


def check_crossing() -> None:
    # Enumerate reciprocal divisors of 1+t^q and test the degree
    # comparison in the final odd equation, with both choices of u.
    tested = 0
    for q in range(1, 32, 2):
        polys = [{0}]
        for m in sp.divisors(q):
            if m == q == 1:
                continue
            cyclo = sp.Poly(sp.cyclotomic_poly(2 * m, x), x, modulus=2)
            terms = {k for (k,), _ in cyclo.terms()}
            polys += [product_f2(f, terms) for f in polys]
        for J in polys:
            if max(J) >= q:
                continue
            F = product_f2({0, q}, J)
            l = max(F)
            even = {i for i in F if i % 2 == 0}
            odd = F - even
            assert odd and even
            if l > q and l % 2 == 0:
                # QJ = H*J^2. The first odd term of H divides q.
                r = min(odd)
                assert q % r == 0
                assert r <= min(l - q, (2 * q - l) // 2)
                if q == 3 * r:
                    assert l == 4 * r and J == {0, r}
            for h in range(1, 6):
                scale = 2**h
                D = 2 * scale
                for diff in (1, 3, 7):
                    # N=(2q+l)+diff/scale and N-u*beta odd integral.
                    n = (2 * q + l) * scale + diff
                    u = -diff + (l % 2) * scale
                    assert u % 2
                    choices = []
                    for a in (u, u + D):
                        numerator = n - a * (2 * scale - 1)
                        assert numerator % D == 0
                        W = numerator // D
                        B = {i // 2 - a for i in even}
                        if (W + max(B) + l) % 2:
                            continue
                        choices.append(a)

                        def step(V):
                            prod = product_f2(F, V)
                            return {i // 2 - a for i in prod if i % 2 == 0}

                        L = product_f2({(i - a) // 2 for i in odd}, B)
                        for _ in range(h + 1):
                            L = step(L)
                        R = step({W + i for i in B})
                        assert R and (not L or max(R) > max(L))
                        tested += 1
                    assert len(choices) == 1
    print(f"Checked {tested} characteristic-two degree comparisons.")


if __name__ == "__main__":
    check_divisors()
    check_degrees()
    check_reflection()
    check_integer_gap()
    check_crossing()
    print("A1 reflection and divisor checks passed.")
