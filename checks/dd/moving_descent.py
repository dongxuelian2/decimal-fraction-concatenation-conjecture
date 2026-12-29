"""Finite checks for dd-moving-descent, dd-moving-outer-touch and dd-moving-middle.

Bits encode polynomials over F_2. These checks include the simultaneous
equalities and examples showing why the equation from the word matters.
"""
from moving_crossings import check_sphere, divide_f2, square_f2


def times(a, b):
    result = 0
    while a:
        t = a & -a
        result ^= b << (t.bit_length()-1)
        a ^= t
    return result


def gcd_poly(a, b):
    while b:
        a, b = b, divide_f2(a, b)[1]
    return a


def degree(f):
    return f.bit_length()-1


def derivative(f):
    return (f & 0xAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA) >> 1


def descent():
    pairs = side = 0
    for b in range(2, 1 << 10):
        x = square_f2(b)
        num = 1 ^ square_f2(x)
        for a in range(1, 1 << degree(b)):
            if gcd_poly(a, b) != 1:
                continue
            pairs += 1
            y = times(a, a ^ b)
            assert 2*degree(y) >= degree(x) > degree(y)
            q, r = divide_f2(num, y)
            if r:
                continue
            side += 1
            # The side divisibility is possible, but the extra congruence
            # from the word would require q = a^2 mod b^2.
            assert divide_f2(q ^ square_f2(a), x)[1]
    assert side > 0
    print(f"{pairs} reduced pairs, {side} pass the side condition, no descent identity.")


def outer():
    count = 0
    # Check the finite zero count used for a separable K = A/B.
    for b in range(1, 1 << 8):
        for a in range(1, 1 << 8):
            if gcd_poly(a, b) != 1 or not (times(derivative(a), b) ^ times(derivative(b), a)):
                continue
            f = times(times(a, b), a ^ b)
            # Remove the root at zero. The derivative quotient only counts
            # odd multiplicities, so first compute the full radical.
            f >>= (f & -f).bit_length()-1
            prod = 1
            while f != 1:
                g = gcd_poly(f, derivative(f))
                t, rem = divide_f2(f, g)
                assert not rem
                prod = divide_f2(times(prod, t), gcd_poly(prod, t))[0]
                # All multiplicities of g are even.
                f = sum(1 << (i//2) for i in range(0, degree(g)+1, 2) if g >> i & 1)
                assert square_f2(f) == g
            assert degree(prod) >= max(degree(a), degree(b))
            count += 1
    print(f"{count} separable rational maps in the outer degree check.")


def switches():
    count = switch = middle = 0
    for d in range(1, 11):
        for D in range(2, 1 << (d+1)):
            j = degree(D)
            for m in range(1, j+1):
                for f in range(1 << (j-m), 1 << (j-m+1)):
                    count += 1
                    g = times(D, D ^ (f << m)) << d
                    if g and degree(g) <= d+m:
                        assert D == 1 ^ (1 << m) and f == 1
                        switch += 1
                    if j > m and degree(g ^ f) <= d+m:
                        assert g == 0 and D == f << m
                        middle += 1
    assert switch and middle
    print(f"{count} coefficient systems, {switch} switches and {middle} middle equalities.")


def last_weight():
    total = 0
    for d in range(1, 15):
        for D in range(1, 1 << (d+1), 2):
            f = 1 ^ D ^ (D << d)
            if f and (f & -f).bit_length()-1 > d:
                assert D == 1 ^ (1 << d)
            total += 1
    print(f"{total} leading denominator forms at weight one.")


if __name__ == "__main__":
    check_sphere()
    descent()
    outer()
    switches()
    last_weight()
