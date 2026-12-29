"""Finite polynomial checks for dd-moving-high.md, over F_2."""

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


if __name__ == "__main__":
    weight_one()
    highest()
