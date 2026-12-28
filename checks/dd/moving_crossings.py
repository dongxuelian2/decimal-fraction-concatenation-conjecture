"""Recheck the algebra of proofs/dd-moving-crossings.md.

The bit at i encodes the coefficient of x^i in F_2[x]. In the
second crossing x denotes the inverse of the rescaled variable.
These finite checks do not verify the hypothesis (V).
"""

from fractions import Fraction

import sympy as sp


def divide_f2(poly: int, divisor: int) -> tuple[int, int]:
    assert divisor
    quotient = 0
    while poly.bit_length() >= divisor.bit_length():
        shift = poly.bit_length() - divisor.bit_length()
        quotient ^= 1 << shift
        poly ^= divisor << shift
    return quotient, poly


def square_f2(poly: int) -> int:
    result = 0
    while poly:
        term = poly & -poly
        result |= term * term
        poly ^= term
    return result


def check_sphere() -> None:
    N, F, G = sp.symbols("N F G")
    sphere = N**2 - F**2 - G**2 - 1
    pairs = F + G + F*G
    assert sp.expand((N + 1 + F + G)**2 - 2*(N**2 + N*(1 + F + G) + pairs)) == -sphere
    E = N - 1 - G
    assert sp.expand(E**2 - F**2 + 2*G + 2*(1 + G)*E) == sphere
    assert sp.expand((N - G)**2 + 2*G*(N - G) - 1 - F**2) == sphere


def check_first() -> None:
    counts = [0, 0, 0]
    for n in range(2, 29):
        # List polynomials V with odd exponents and deg(V) < n.
        for mask in range(1, 1 << (n//2)):
            V = square_f2(mask) << 1
            Q, remainder = divide_f2(1 + (1 << n), 1 ^ V)
            if remainder:
                continue
            U = Q ^ 1
            assert U and not (U & 1)
            a, b = U.bit_length() - 1, V.bit_length() - 1
            assert a + b == n and a >= b
            if n % 2:
                assert a > b and divide_f2(U, 1 ^ V)[1] == 0
            if a == b:
                assert a % 2 and U == V == 1 << a
            counts[int(n % 2)] += 1
            counts[2] += int(U.bit_count() > 1 or V.bit_count() > 1)
    assert min(counts) > 0
    print("First crossing (even n, odd n, multiple indices):", counts)


def check_second() -> None:
    count = endpoint = 0
    for K in range(2, 1 << 15, 2):
        W = square_f2(K) ^ K
        low, high = (W & -W).bit_length() - 1, W.bit_length() - 1
        assert 2*low <= high
        # Necessary condition on the support of W at a given d,m.
        for m in {low, max(1, low - 1)}:
            for M in (2*high, 2*high + 1, 3*high):
                d = M - m
                assert 3*m <= d
                count += 1
                if 3*m == d:
                    assert W == (1 << (2*m)) ^ (1 << m)
                    assert Fraction(d, 2*m) == Fraction(3, 2)
                    endpoint += 1
    assert endpoint > 0
    print(f"Second crossing: {count} support checks, {endpoint} at equality.")


if __name__ == "__main__":
    check_sphere()
    check_first()
    check_second()
    print("DD moving divisor checks passed.")
