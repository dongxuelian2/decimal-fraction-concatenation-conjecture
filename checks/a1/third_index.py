"""Finite verifications for the A1 relative index three exclusion.

Run with Python and SymPy. The mod-3 tests are exhaustive for the
systems in a1-third-linear.md. The characteristic-two examples test
the recurrence in a1-third-intermediate.md, whose proof is general.
"""

from fractions import Fraction
from itertools import product

import sympy as sp


w = sp.Symbol("w")


def poly(expr):
    return sp.Poly(expr, w, modulus=3)


def discriminant(n, t, j0):
    u = w**t
    return poly(1 + w**(2*n) - u**4 * (1 + u)**6 + j0 * (1 + u)**4)


def check_odd_factors():
    cubic = poly(w**3 - w**2 - w - 1)
    assert cubic.is_irreducible
    for n, t, j0, factor in [
        (8, 1, 1, cubic),
        (8, 1, 2, poly(w - 1)),
        (16, 3, 2, poly(w - 1)),
    ]:
        d = discriminant(n, t, j0)
        assert (d % factor).is_zero and not (d % (factor**2)).is_zero


def fourth_root_of_one(g):
    """Return a root of X^2+1 in F_3[w]/g, checking the defining equation."""
    for i in range(20):
        a = poly(w**i + w + 1)
        result = poly(1)
        exponent = (3**g.degree() - 1) // 4
        while exponent:
            if exponent & 1:
                result = result * a % g
            a = a * a % g
            exponent //= 2
        if ((result**2 + poly(1)) % g).is_zero:
            return result
    raise AssertionError("No root among the trial elements")


def rank_mod_three(columns):
    rows = [list(row) for row in zip(*columns)]
    assert len(rows) == 64 and len(columns) == 60
    rank = 0
    for j in range(len(columns)):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[pivot], rows[rank] = rows[rank], rows[pivot]
        scale = rows[rank][j]  # Each nonzero residue is its own inverse.
        normalized = [scale * a % 3 for a in rows[rank]]
        for i in range(rank + 1, len(rows)):
            if rows[i][j]:
                c = rows[i][j]
                rows[i] = [(a - c*b) % 3 for a, b in zip(rows[i], normalized)]
        rank += 1
    return rank


def check_ranks():
    factors = discriminant(16, 3, 1).factor_list()[1]
    assert sorted((g.degree(), m) for g, m in factors) == [(4, 1), (4, 1), (24, 1)]
    roots = [(g, fourth_root_of_one(g)) for g, _ in factors]
    h, qj, B = (1 + w)**6, (1 + w)**12, w**16
    # Each tuple gives a column block size and the multipliers of the
    # corresponding variable in the word, R1 and R2.
    blocks = [
        (16, B, qj, 0),
        (17, 1, 0, qj),
        (13, -h, 0, 0),
        (14, -1 - w**12*h, -B, -1),
    ]
    columns = [
        tuple(poly(w**i * c) for c in (word, r1, r2))
        for size, word, r1, r2 in blocks
        for i in range(size)
    ]
    ranks = []
    for signs in product((1, -1), repeat=3):
        matrix = []
        for word, r1, r2 in columns:
            assert word.degree() < 32
            data = [int(word.nth(i)) % 3 for i in range(32)]
            for sign, (g, a) in zip(signs, roots):
                rem = (r1 - sign*a*r2) % g
                data.extend(int(rem.nth(i)) % 3 for i in range(g.degree()))
            matrix.append(data)
        ranks.append(rank_mod_three(matrix))
    assert ranks == [60] * 8
    print("Ranks for the eight sign choices:", ranks)


def multiply(a, b):
    """Laurent monomials in the coefficient variable and s over F_2."""
    out = set()
    for i, j in a:
        out.symmetric_difference_update((i + u, j + v) for u, v in b)
    return out


def check_intermediate(k, z0, t0, y_coeff):
    # Work directly with integer weights in units of 1/(4t*denominator).
    h = 1 + 2**k
    t = h * t0
    n = 2**k * z0 * t0
    c = Fraction(1, 2**(k - 1) * (z0 - 2) - 1)
    a = (1 + c) / 4
    v_coeff, remainder = divmod(2**(k - 2) * (4*z0*y_coeff + z0 - 2), h)
    if remainder:
        return False
    weight_s = (-a - y_coeff) / t
    assert v_coeff + n * weight_s == -2*a

    target = {(0, 0), (1 + 4*y_coeff, 4*t), (1 + y_coeff, t), (1 + 2*v_coeff, 2*n)}
    A, B = set(), set()
    for _ in range(100):
        difference = target ^ multiply(A, A)
        other = multiply(B, B) ^ multiply(A, B)
        difference.symmetric_difference_update((i + 1, j) for i, j in other)
        assert difference
        low = min(i + j*weight_s for i, j in difference)
        assert low < 1 - c
        initial = {(i, j) for i, j in difference if i + j*weight_s == low}
        if any(j % 2 for _, j in initial):
            return True
        for i, j in initial:
            dest = B if i % 2 else A
            dest.symmetric_difference_update({(i // 2, j // 2)})
    raise AssertionError("The expected odd term did not occur")


def check_examples():
    tested = 0
    for k in range(2, 9):
        for z0 in range(7, 20, 2):
            for t0 in (1, 3):
                for y in range(1 + 2**k):
                    tested += check_intermediate(k, z0, t0, y)
    assert tested
    print(f"Checked {tested} intermediate-weight examples.")


if __name__ == "__main__":
    check_odd_factors()
    check_ranks()
    check_examples()
