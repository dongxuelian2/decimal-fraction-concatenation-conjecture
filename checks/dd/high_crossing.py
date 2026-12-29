"""Crossings at one and the parity of the middle length, over F_2."""

from math import gcd

from moving_crossings import square_f2
from moving_descent import degree, derivative, times


def order(f):
    assert f
    return (f & -f).bit_length()-1


def weight_one():
    tested = exact = top = zero = 0
    for r in range(1, 9):
        for m in range(1, r+1):
            for D in range(1 << r, 2 << r):
                for f in range(1 << (r-m), 2 << (r-m)):
                    diff = D ^ (f << m)
                    d = r+1
                    M = d+m
                    tested += 1
                    # Both sides have the same comparison for every d>r.
                    word = square_f2(D) ^ (times(D, diff) << d)
                    if diff:
                        assert degree(word) == d+r+degree(diff)
                        if degree(word) <= M:
                            assert r == m and diff == 1 and degree(word) == M
                            top += 1
                    else:
                        assert word == square_f2(D) and order(f) < 2*order(D)
                        exact += 1
                    if D & 1:
                        U = D ^ (diff << d)
                        L = times(square_f2(D), square_f2(U) ^ U)
                        assert degree(L) == 2*(r+d+degree(diff))
                        if degree(L) <= 2*M:
                            assert r == m and diff == 1 and degree(L) == 2*M
                            zero += 1
    assert min(exact, top, zero)
    print(f"{tested} initial pairs, {exact} cancellations, {top} top degrees, "
          f"{zero} top degrees with unit constant term.")


def highest():
    total = kept = 0
    for D in range(3, 1 << 14, 2):
        total += 1
        rhs = times(square_f2(D), square_f2(D) ^ D)
        if derivative(rhs):
            continue
        kept += 1
        B = sum(1 << (k//2) for k in range(0, degree(D)+1, 2) if (D >> k) & 1)
        assert square_f2(B) == D and square_f2(times(times(D, B), B ^ 1)) == rhs
    assert kept == 63
    print(f"{total} highest denominator forms, {kept} squares in the scaled variable.")


def parity_at_one():
    tested = matched = 0
    for d in range(1, 14):
        for a in range(1-d, d+2):
            b = d//gcd(d, 1-a)
            for D in range(1, 1 << d):
                i = order(D)
                mask = sum(1 << k for k in range(i, d, b))
                if D & ~mask:
                    continue
                tested += 1
                word = D ^ (D << d)
                assert word.bit_count() == 2*D.bit_count()
                allowed = sum(1 << k for k in range(i, 2*d, 2*b))
                passes = i % 2 == 0 and not word & ~allowed
                assert passes == (not d % 2 and a % 2 == 1 and
                                  not derivative(D) and not D & ~allowed)
                if passes:
                    matched += 1
                    assert all((d*j+a-1) % 2 == 0 for j in range(-2, 3))
    assert matched
    print(f"{tested} pairs of supports and weights, {matched} square supports.")


if __name__ == "__main__":
    weight_one()
    highest()
    parity_at_one()
