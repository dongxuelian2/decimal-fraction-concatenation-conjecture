"""Check the coefficient tests in proofs/dd-moving-unpaired.md over F_2."""

from fractions import Fraction
from math import gcd

from moving_crossings import divide_f2, multiply_f2, square_f2


def gcd_f2(a, b):
    while b:
        a, b = b, divide_f2(a, b)[1]
    return a


def order(a):
    return (a & -a).bit_length() - 1


def reciprocal(a, degree):
    # Invert modulo x^(degree+1) by doubling the precision.
    assert a & 1
    x = 1
    mask = (2 << degree) - 1
    for _ in range(degree.bit_length()):
        x = multiply_f2(square_f2(x), a) & mask
    assert multiply_f2(x, a) & mask == 1
    return x


def check_correction(n, p):
    y = multiply_f2(p, p ^ (1 << n))
    inv = reciprocal(y, 2*n)
    # The corrections in (8) for all coefficients below 2n.
    corr = (y ^ inv) & ((1 << (2*n)) - 1)
    assert (multiply_f2(corr, y) ^ square_f2(y) ^ 1) % (1 << (2*n)) == 0
    l = order(y ^ 1)
    if l < n:
        assert order(corr) == 2*l
    else:
        assert corr == 0
    b = order(p ^ 1)
    if 2*l <= n:
        assert 1 + Fraction(2*l, n) <= 2 and 4*b <= n
        return 0
    assert 4*b > n
    if 3*b <= n:
        assert l == 2*b and n < 4*b < 2*n
        assert order(corr) == 4*b
        assert 0 < Fraction(4*b, n) - 1 <= Fraction(1, 3)
        return 1
    # At the last step the correction times Y has zero coefficient at 2n.
    assert (inv >> (2*n)) == ((y >> n) & 1)
    assert not ((multiply_f2(corr, y) >> (2*n)) & 1)
    return 2


def check_support():
    cases = [0, 0, 0]
    failures_without_gap = 0
    for n in range(2, 16):
        for p in range(3, 1 << n, 2):
            branch = check_correction(n, p)
            cases[branch] += 1
            y = multiply_f2(p, p ^ (1 << n))
            if (reciprocal(y, 2*n) >> (2*n)) != ((y >> n) & 1):
                assert branch != 2
                failures_without_gap += 1
    assert min(cases) and failures_without_gap
    print("Two root tests and last coefficient:", cases)
    print("Failures of (14) before the root tests:", failures_without_gap)


def check_overlap():
    seen = set()
    for n in range(2, 18):
        for p in range(3, 1 << n, 2):
            k = p.bit_length() - 1
            y = multiply_f2(p, p ^ (1 << n))
            for a in (5, 7):
                L = a*n + k
                c, r = divide_f2((1 << L) ^ 1, y)
                if r:
                    continue
                overlap = gcd_f2(y, c)
                if overlap != 1:
                    assert (n - k) % 2 == 0
                seen.add((n, p, overlap != 1))
                # Squaring preserves the coprimality condition.
                assert gcd_f2(square_f2(y), square_f2(c)) == square_f2(overlap)
    assert (2, 3, False) in seen
    assert (16, 0b110010010010001, True) in seen
    for k in range(1, 41):
        y = (1 << (3*k)) ^ 1
        c, r = divide_f2((1 << (15*k)) ^ 1, y)
        assert not r and gcd_f2(y, c) == 1
        assert gcd(2*k, k) == k
    print("Binomial patterns, including repeated factors:", len(seen))


if __name__ == "__main__":
    check_support()
    check_overlap()
    print("DD unpaired checks passed.")
