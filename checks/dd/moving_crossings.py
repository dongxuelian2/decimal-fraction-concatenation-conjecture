"""Recheck the DD moving-divisor crossings, roots, indices and slope gap.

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
            if U.bit_count() == 1:
                assert U == V and 2*a == n and a % 2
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


def check_roots() -> None:
    ratios = set()
    factorizations = 0
    for m in range(1, 17):
        Y = 1 ^ (1 << m)
        for C in range(1, 1 << (m + 1), 2):
            Cp, remainder = divide_f2(Y, C)
            if remainder:
                continue
            factorizations += 1
            for e0 in range(2*m + 1):
                TA = C << (5*m + e0)
                for weight in (-1, 0):
                    initial = TA ^ int(weight == 0)
                    if divide_f2(initial, Y)[1]:
                        continue
                    if weight == -1:
                        assert C == Y and Cp == 1
                    else:
                        assert C == 1
                    gap = 1 + weight + Fraction(e0, 2*m)
                    if gap.denominator != 1:
                        continue
                    assert e0 in (0, 2*m)
                    e = e0 + C.bit_length() - 1
                    ratios.add((Fraction(2*m + e, 3*m), gap))
    assert ratios == {(Fraction(2, 3), 1), (1, 0), (Fraction(4, 3), 2), (Fraction(5, 3), 1)}
    print(f"Root assignments: {factorizations} factorizations, {len(ratios)} alternatives.")


def check_binomial_gap() -> None:
    total = exceptions = 0
    for n in range(1, 51):
        for P in range(1, 1 << ((2*n - 1)//9 + 1), 2):
            k = P.bit_length() - 1
            divisor = (1 << n) ^ P
            residue = 1
            for L in range(1, 8*n - k):
                residue <<= 1
                if residue >> n:
                    residue ^= divisor
                total += 1
                exceptional = n == 5*k and L == 21*k and P == (1 << k) ^ 1
                assert (residue == 1) == ((not k and L % n == 0) or exceptional)
                if exceptional:
                    exceptions += 1
                    C = square_f2(P) ^ (P << n)
                    assert not divide_f2(1 ^ (1 << L), C)[1]
    assert exceptions == 10
    print(f"Binomial divisors: {total} tests, {exceptions} exceptional.")


def check_slope_gap() -> None:
    counts = [0, 0, 0]
    for n in range(1, 151):
        J = 2*n
        for m in range(7*n//9 + 1, n):
            d = 4*n - m
            # p_sigma = 0.
            for e0 in range(m, J + 1, n):
                c = n - m
                assert n - e0 < m
                assert (c + e0) % n == 0
                assert 0 < Fraction(c, J) + Fraction(c, d + e0 - n) < Fraction(1, 2)
                counts[0] += 1
            # r_sigma = 0. Degree of Y fixes N0 and b in either case.
            for exception in (False, True):
                if exception and m % 4:
                    continue
                N0 = 5*m//4 if exception else m
                b = J - 2*N0
                if b < 0:
                    continue
                assert b < m and b <= 2*(n - m)
                k0 = N0 - m
                assert 9*k0 < 2*N0
                assert d + J - b < 8*N0 - k0
                for e0 in range(J + 1):
                    L = d + e0 - b
                    if (L != 21*k0 if exception else L % N0 != 0):
                        continue
                    if not b:
                        assert exception and 2*e0 == J
                        continue
                    j, remainder = divmod(e0 + b, N0)
                    assert remainder == 0 and 1 <= j <= 3
                    assert (j + 2)*b == j*J - 2*e0
                    gap = Fraction(1, d + J + e0 - 2*b)
                    assert (d + J + e0)*gap == 1 + 2*b*gap
                    diff = (1 + b*gap)/J - gap
                    assert 0 < (j + 2)*b*diff < 1
                    counts[1 + int(exception)] += 1
    assert min(counts) > 0
    print("Slope gap (p, r, exceptional r):", counts)


if __name__ == "__main__":
    check_sphere()
    check_first()
    check_second()
    check_roots()
    check_binomial_gap()
    check_slope_gap()
    print("DD moving divisor checks passed.")
