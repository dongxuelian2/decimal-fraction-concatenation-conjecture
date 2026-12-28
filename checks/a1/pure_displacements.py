"""Algebra and finite checks for the larger-depth A1 proofs.

This checks the polynomial computations and characteristic-two recursions.
It does not verify the height hypotheses or establish finiteness by search.
"""

from fractions import Fraction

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


def check_word_weights() -> None:
    # Completing the square in (3) of the positive-difference proof.
    m, Q, j, B, P, U, y = sp.symbols("m Q j B P U y")
    V = m * U / j
    q = Q * j * (x**2 + y**2) - 2 * P * (B * x + y) * U + (Q * m**2 / j + 2) * U**2
    rhs = x*y + V*(x+y) + (P*(B*x+y)*U - U**2)/(Q*j)
    assert sp.cancel(((x + y + V)**2 - 2*rhs) * Q*j - q) == 0

    # Sample admissible weights before irrational perturbation.
    # The strict inequalities in the proof persist by continuity.
    cases = [0, 0, 0]
    for q0 in range(3, 36, 2):
        for l in range(q0 + 1, 2*q0, 2):
            for r in sp.divisors(q0):
                if 2*r > 2*q0 - l or r > l - q0:
                    continue
                for D in (1, 3):
                    d, f = q0*D, l*D//2
                    for p in (1, f, 4*f):
                        n = d + f + p
                        N = Fraction(2*n, D)
                        assert N > 2*l
                        assert n > 2*f + p
                        assert n - 2*f > r*D
                        for R in range(-2*q0, 4, 2):
                            # A tie, a strict B crossing and strict W
                            # crossings including the endpoint omega=1.
                            alpha_w = Fraction(1 - R, l)
                            for offset in (-1, 0, Fraction(1, 3), 1):
                                z0 = (1 - R + offset - N*alpha_w)/2
                                alpha_b = (1 - R - 2*z0)/N
                                star = max(alpha_w, alpha_b)
                                if 2*r*star < 1 or z0 > 0:
                                    continue
                                if alpha_w > alpha_b:
                                    alpha = -2*z0/(N - l)
                                    assert R < 0
                                    cases[2] += 1
                                else:
                                    alpha = star
                                    cases[int(alpha_w == alpha_b)] += 1
                                W = R + l*alpha
                                PB = (R + 2*z0 + N*alpha)/2
                                assert 0 < PB < min(2, W, (r + 1)*alpha)
    assert min(cases) > 0
    print("Weight checks (B first, tie, W first):", cases)


def check_other_depths() -> None:
    # Eliminate the third coordinate, then complete the square.
    A, D, C, U, y = sp.symbols("A D C U y")
    t = D*x + A*y - (1 + C)*U
    sphere = x**2 + y**2 - U*(2*t + U)
    rhs = x*y + U*(x + y) + U*(D*x + A*y - C*U)
    assert sp.expand((x + y + U)**2 - 2*rhs - sphere) == 0

    d, f, l, h, i = sp.symbols("d f l h i")
    # Formula (5) in a1-pure-bound.md when delta=g.
    for shift in (l, 2*d):
        k = f + i  # position in V
        index_z = k + f - shift
        assert sp.expand(l - h - index_z) == l + shift - 2*f - h - i
    # The second sphere difference and the high term of Bx.
    p = sp.Symbol("p")
    for u in (f, l - f):
        deg_H, deg_z = l + u + f + p - h, l + u - f - h
        deg_mjx = u + (l - d) + (d + f - h)
        deg_V = deg_H - u
        assert sp.expand(2*deg_mjx - deg_H) == l + u + f - p - h
        assert sp.expand(deg_mjx - deg_z) == 2*f
        assert sp.expand(f + deg_V - l) == 2*f + p - h
        assert sp.expand(f - u + deg_z) == l - h
        high = d + f + p + (f + i - l/2)
        assert sp.expand(high - (2*f + p - h)) == d - l/2 + h + i
        assert sp.expand(high - l) == sp.expand((d - l/2) + (2*f - l) + p + i)

    # Verify the real comparison and the sign of the gap on [1, 2].
    ell, gamma, kappa = sp.symbols("ell gamma kappa")
    gap = (5 + ell)/4 - gamma*kappa/(1 + kappa)
    lower = gap.subs({gamma: 1 + ell/2, kappa: 2 + 2*ell})
    assert sp.cancel(4*(3 + 2*ell)*lower) == 7 + ell - 2*ell**2
    assert sp.expand(1 + (2 - ell)*(3 + 2*ell)) == 7 + ell - 2*ell**2
    assert sp.cancel(2*(1 + gamma/(1 + kappa)) - (2*gamma - (ell + 1)/2) - 2*gap) == 0
    # Constants used for T and log_10(sqrt(2)) in the first two tests.
    assert 2**10 > 10**3 and 2**100 < 10**31
    assert Fraction(7, 30) < Fraction(24, 100)
    assert Fraction(231, 400) < Fraction(58, 100)
    assert Fraction(24, 100) + Fraction(31, 200) < Fraction(1, 2)
    assert Fraction(58, 100) + Fraction(31, 200) < 1


def check_zero_weight() -> None:
    X, Y, P, B, T, Q, j = sp.symbols("X Y P B T Q j")
    conic = X**2 + Y**2 + P**2 - 2*(B*X + Y - T*Q*j)
    rhs = X*Y + P*(X + Y) + B*X + Y - T*Q*j
    assert sp.expand((X + Y + P)**2 - 2*rhs - conic) == 0

    # The reduced denominator at beta=0 detects the valuation inequality.
    for t in range(2, 80, 2):
        for g2_L in range(1, 80):
            slope = 3 - Fraction(g2_L, t)
            even = slope.denominator % 2 == 0
            assert even == ((g2_L & -g2_L) < (t & -t))

    # The two weight intervals and the order of K at zero.
    for d in range(1, 42):
        for l in range(d + d % 2, 2*d, 2):
            for f in range(l//2 + 1, l + 1):
                for p in (1, d, 3*d):
                    assert l - f < d + p
                    for h in (0, 1, d):
                        if f < d + h:
                            assert l + d + p > l + f + p - h
                    assert d + f + p - l > d - l//2


def product_f2(a: set[int], b: set[int]) -> set[int]:
    out = set()
    for k in a:
        out.symmetric_difference_update(k + i for i in b)
    return out


def check_strict_crossing() -> None:
    # Parities in s = 2^a s' for the bases of the four summands.
    for d in range(3, 36, 2):
        for a in range(-d, d + 1):
            q = int(sp.gcd(a, d))
            A, D = a//q, d//q
            assert (A + a*D) % 2 == 0
        for l in range(d + 1, 2*d, 2):
            N = l//2
            for L in (1, 3, 17):
                for shift in (-5, 0, 8):
                    assert (L + shift*l - 1) % 2 == 0
            for r in range(1, min(d - N, l - d) + 1, 2):
                assert 3*r <= d and r < N
                for p in (1, d, 4*d):
                    m = d + p + N
                    assert m > 2*N
                    for tie in (False, True):
                        # The top coefficients determine the only possible
                        # Xi in (7). The residual low polynomial never vanishes.
                        F = {0, m, N} if tie else {0, m}
                        E = {r, m, 2*N, N, m + N} if tie else {r, m}
                        candidate = {i - m for i in E if i >= m}
                        residual = E ^ product_f2(candidate, F ^ candidate)
                        assert residual == ({r, 2*N, N} if tie else {r})
                        assert residual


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
                H = {0}
                # Recover H from J*H = 1+t^q over F_2.
                for i in range(1, 2*q - l + 1):
                    if i in product_f2(J, H):
                        H.add(i)
                assert product_f2(J, H) == {0, q}
                r0 = min(k for k in H if k % 2)
                assert r0 == min(odd)
                # Odd powers in (10) and (11) of the zero weight test.
                assert -l + r0 < -l//2
                assert r0 in product_f2({0, q - l//2 + 1}, H)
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
    check_word_weights()
    check_other_depths()
    check_zero_weight()
    check_strict_crossing()
    check_crossing()
    print("A1 reflection and divisor checks passed.")
