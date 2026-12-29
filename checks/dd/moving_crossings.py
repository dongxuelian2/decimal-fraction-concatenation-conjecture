"""Recheck the DD moving-divisor crossings, roots, indices and slope gap.

The bit at i encodes the coefficient of x^i in F_2[x]. In the
second crossing x denotes the inverse of the rescaled variable.
These finite checks do not verify the hypothesis (V).
"""

from fractions import Fraction
from math import gcd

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
    assert sp.expand(2*(N - 1)*(1 + E) - F**2 - E**2) == sphere
    assert sp.expand((N - G)**2 + 2*G*(N - G) - 1 - F**2) == sphere
    E, W = (N - G)/(2*G), F/(2*G)
    assert sp.cancel(4*G**2*(E**2 + E - W**2 - 1/(4*G**2)) - sphere) == 0
    K = (G/(sp.I*F) - 1)/2
    assert sp.cancel(4*F**2*(K**2 + K) + N**2 - 1 - sphere) == 0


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


def check_discs() -> None:
    U, V, W, B = sp.symbols("U V W B")
    Q = U*W - V*B
    assert sp.expand(((1 - U**2)*W + U*V*B)**2 - (V*B)**2
                     - (1 - U**2)*(W**2 - Q**2)) == 0
    # When a remainder of order i occurs, the lower weight terms
    # must have a tied minimum order to cancel below degree 2*j.
    cases = 0
    for j in range(1, 31):
        for i in range(j):
            for a in range((j + 1)//2):
                for t in range(1, 19):
                    for b in range(5, 12):
                        # Weights in quarters of the valuation of 2.
                        weights = (2*t, 4 + t, 2*b)
                        orders = (2*i, j + i, 2*a)
                        low = [u for w, u in zip(weights, orders) if w == min(weights)]
                        assert min(low) < 2*j and low.count(min(low)) == 1
                        cases += 1
    print(f"Disc remainder: {cases} weight and order comparisons.")


def check_paired_degrees() -> None:
    cases = {(a, u, v) for a in (3, 5) for u in range(2, 9) for v in range(1, u)
             if gcd(u, v) == 1 and u + v <= gcd(8, a*u + v)}
    assert cases == {(3, 5, 1), (5, 3, 1)}
    for k in range(1, 10):
        for _, u, _ in cases:
            for P in range((1 << k) + 1, 1 << (k + 1), 2):
                assert divide_f2((1 << (8*k)) + 1, (1 << (k*u)) + P)[1]
    slopes = set()
    for u in range(1, 101):
        for v in range(u):
            if gcd(u, v) > 1 or (u - v) % 2 == 0:
                continue
            g = 4
            N, k = g*u, g*v
            m = N - k
            J = 12*N - 3*m//2
            b = J - 2*N
            e0 = J - 8*N + m
            d = 2*J - m
            L = d + e0 - b
            assert 3*e0 == J and d + J + e0 == 4*b
            assert L == 3*b - J == 18*N - 3*m
            assert gcd(4*J, L) == 3*g
            if N + k > 3*g:
                continue
            P = 1 ^ ((1 << k) if k else 0)
            C = square_f2(P) ^ (P << N)
            assert not divide_f2((1 << (4*J)) + 1, C)[1]
            assert not divide_f2((1 << L) + 1, C)[1]
            slopes.add((u, v, Fraction(m, d)))
    assert slopes == {(1, 0, Fraction(1, 20)), (2, 1, Fraction(1, 44))}
    print("Paired slopes at z0 = 3:", sorted(slopes))


def check_negative_first() -> None:
    # Eliminate Q from (6) and (7) in the opposite crossing order.
    d, h, r, m, eta = sp.symbols("d h r m eta")
    lower = (2*h + 1 + eta)*(r + m)
    upper = (1 - eta)*(d - 2*r - m)
    assert sp.expand(upper - lower - ((1 - eta)*d - (2*h + 3 - eta)*r
                                      - (2*h + 2)*m)) == 0
    counts = [0, 0]
    for h in (1, 2):
        for d in range(2, 101):
            for r in range(1, d):
                for m in range(1, r + 1):
                    if (2*h + 3)*r + (2*h + 2)*m >= d:
                        continue
                    for eta in (Fraction(1, 16), Fraction(1, 4), Fraction(1, 2)):
                        if (2*h + 3 - eta)*r + (2*h + 2)*m > (1 - eta)*d:
                            continue
                        a = d*(2*h + 1 + eta)/(d - 2*r - m)
                        b = d*(1 - eta)/(r + m)
                        assert a <= b
                        assert Fraction(m, d) <= (1 - eta)/(4*h + 5 - eta) < Fraction(1, 4*h + 5)
                        assert (2*h + 3)*r < d
                        for Q in (a, b):
                            p = -Q
                            w = h - (d - r)*Q/d
                            assert 1 < 1 + eta + m*Q/d <= min(2, p - 2*w)
                            assert eta + (r + m)*Q/d <= 1
                            assert 1 + eta + m*Q/d < 2
                            assert w - p > 1
                        counts[h - 1] += 1
    assert min(counts) > 0
    print("Negative first valuation (h = 1, 2):", counts)


def multiply_f2(a: int, b: int) -> int:
    product = 0
    while a:
        product ^= b << ((a & -a).bit_length() - 1)
        a &= a - 1
    return product


def check_last_disc() -> None:
    def coprime(a: int, b: int) -> bool:
        while b:
            a, b = b, divide_f2(a, b)[1]
        return a == 1

    # K = a/b. In lowest terms K^2 + K cannot be a nonzero
    # constant divided by a nonconstant polynomial.
    count = 0
    for a in range(1, 1 << 7):
        for b in range(2, 1 << 7):
            if not coprime(a, b):
                continue
            num, den = multiply_f2(a, a ^ b), square_f2(b)
            assert num == square_f2(a) ^ multiply_f2(a, b)
            assert coprime(num, den) and num.bit_length() > 1
            count += 1
    assert count
    # K = 1/S gives Y/X = (S+1)/S^2 with Y | X^2 but Y not
    # dividing X. The comparison at every residue root matters.
    X, Y = 0b1100, 0b101
    assert not divide_f2(square_f2(X), Y)[1] and divide_f2(X, Y)[1]
    assert multiply_f2(Y, 0b100) == multiply_f2(X, 0b11)
    print("Last disc, reduced fractions over F_2:", count)


def check_cubic() -> None:
    # Test membership in K^2+K by stripping the highest monomial.
    # A polynomial right side allows only polynomial K.
    def in_image(poly: int) -> bool:
        while poly:
            degree = poly.bit_length() - 1
            if degree == 0 or degree % 2:
                return False
            poly ^= (1 << degree) ^ (1 << (degree//2))
        return True

    cubics = comparisons = 0
    for u in range(2, 1 << 14):
        square = square_f2(u)
        assert in_image(square ^ u)
        for e in (0, 1):
            assert not in_image(multiply_f2(square, u ^ e))
            cubics += 1
    for h in range(1, 25):
        for ell in range((h + 1)//2, 3*h + 1):
            b = Fraction(2*ell + 2*h + 1, 3)
            r = ell + h - b
            assert b > h and b - 1 == 2*r > 0
            assert (2*h < b) == (ell >= 2*h)
            for z in (1, 2, 5):
                for y in (-2*b, -z - 1, -z, -z + Fraction(1, 6), 0, r - Fraction(1, 12)):
                    x = min(b, b + z + y)
                    assert y < r and min(2*x, 1 + x) > 2*y
                    comparisons += 1
    print(f"Inner discs: {cubics} cubics, {comparisons} strict comparisons.")


def check_depths() -> None:
    comparisons = lists = 0
    for H in range(3, 25):
        for i in range(1, 4*(2*H - 3)):
            depth = Fraction(i, 12)
            w = depth + Fraction(1, 48)
            assert H - w > 1 + min(depth, (1 + depth)/2)
            for y in (-2*w - 3, -1, 0):
                x = min(depth, w + 1 + y)
                assert min(2*x, 1 + x) > 2*y
                comparisons += 1
    for J in range(2, 101, 2):
        for t in range(1 - J, J, 2):
            r = gcd(2*t + 1, J)
            theta = Fraction(2*t + 1, 2*J)
            assert (J//2*theta - Fraction(3, 4)).denominator == 1
            for c in range(J):
                assert ((c*theta/2).denominator == 1) == (c % (4*J//r) == 0)
            for j in range((r + 3)//4):
                c = 4*j*J//r
                assert 0 <= c < J
                for h in (1, 3, 5):
                    mu = 1 + Fraction((2*h - 1)*r, r - 4*j)
                    assert (J - c)*mu + c == 2*h*J
                    top = (3*mu + 3)//2 - h
                    for ell in range(top - 2, top + 2):
                        H = h + ell
                        assert (2*H - 3 <= 3*mu < 2*H + 1) == (ell in (top - 1, top))
                    assert top >= 2*h + 1 and (c or top == 2*h + 1)
                    lists += 1
    print(f"Depths: {comparisons} comparisons, {lists} two-integer lists.")


if __name__ == "__main__":
    check_sphere()
    check_first()
    check_second()
    check_roots()
    check_binomial_gap()
    check_slope_gap()
    check_discs()
    check_paired_degrees()
    check_negative_first()
    check_last_disc()
    check_cubic()
    check_depths()
    print("DD moving divisor checks passed.")
