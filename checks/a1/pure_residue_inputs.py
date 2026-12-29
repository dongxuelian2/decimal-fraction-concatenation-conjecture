"""Rows for the zero-displacement conic in a1-pure-residue-test.md.

Generate reciprocal divisors with constant multiplicity at roots of
each order.  No assumed factorization of a decimal integer is used.
"""

import argparse
from itertools import product

from sympy import Poly, cyclotomic_poly, divisors, symbols


def divisors_at_degree(d):
    t = symbols("t")
    q = Poly(t**d + 1, t, modulus=5)
    two_part = d & -d
    odd = d // two_part
    multiplicity = 1
    while odd % 5 == 0:
        odd //= 5
        multiplicity *= 5
    factors = [Poly(cyclotomic_poly(2*two_part*i, t), t, modulus=5)
               for i in divisors(odd)]
    check = Poly(1, t, modulus=5)
    for factor in factors:
        check *= factor**multiplicity
    assert check == q

    def coefficients(poly):
        assert poly.all_coeffs() == poly.all_coeffs()[::-1]
        return "".join(str(int(x) % 5) for x in poly.all_coeffs()[::-1])

    for powers in product(range(multiplicity + 1), repeat=len(factors)):
        j = Poly(1, t, modulus=5)
        for factor, power in zip(factors, powers):
            j *= factor**power
        l = d + j.degree()
        if d < l < 2*d:
            assert not l % two_part
            yield d, l, coefficients(j), coefficients(q.exquo(j))


def rows(bound):
    # The degree can double once. In a doubled row the exponent of Z
    # is even. Keep a single full range when both kinds of row occur.
    steps = {}
    for r in range(1, bound+1):
        for d, l, j, h in divisors_at_degree(r):
            steps[d, l, j, h] = 1
            steps.setdefault((2*d, 2*l, "0".join(j), "0".join(h)), 2)
    for (d, l, j, h), step in sorted(steps.items()):
        yield d, l, step, 3*l, step, j, h


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int)
    args = parser.parse_args()
    if args.bound < 3:
        parser.error("The first nonempty degree is 3.")
    for values in rows(args.bound):
        print(*values)
