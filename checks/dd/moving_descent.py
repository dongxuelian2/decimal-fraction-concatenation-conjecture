"""Check the DD outer descent, middle interval, slope and cancellation.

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


def initial_parity():
    # Work in V. Only the term at M can evade the parity of U below M.
    cases = multiple = 0
    for mask in range(1, 1 << 10):
        u = square_f2(mask) << 1
        assert gcd_poly(1 ^ u, derivative(u)) == 1
        d = (u & -u).bit_length()-1
        for M in range(degree(u)+1, 2*d+1):
            f = 1 ^ u ^ (1 << M)
            # A square Y dividing f must divide f' as well.
            g = gcd_poly(f, derivative(f))
            assert degree(g) < M-d and not divide_f2(u, g)[1]
            cases += 1
            multiple += g != 1
    assert multiple
    print(f"{cases} top terms, {multiple} with a repeated root.")


def slope_bounds():
    cases = equal = 0
    for d in range(1, 45):
        for j in range(d):
            for e in range(d-j+1):
                for l in range(j+1):
                    for m in range((d+3*j+e+1)//2, d+2*l):
                        # Test the bounds on B by cross multiplication.
                        cases += 1
                        den = 2*m+d-j-e
                        assert 2*m*(2*d+2*j) >= (d+3*j)*den
                        assert 2*(d-m+2*l) <= d+j
                        if 2*m*d <= (d-m+2*l)*den:
                            assert e == l == j == 0 and 2*m == d
                            equal += 1
    assert equal == 22
    print(f"{cases} slope bounds, {equal} equalities.")


def half_slope():
    count = 0
    for m in range(1, 18):
        # The right side has degree 2m in 1/S. Enumerate all possible
        # nonconstant parts of K, and then recover the reversed D'.
        for k in range(1 << m, 2 << m, 2):
            rhs = square_f2(k) ^ k
            if rhs & ((1 << m)-1) == 0:
                assert rhs ^ (1 << m) == 1 << (2*m)
            count += 1
    print(f"{count} Artin-Schreier polynomials in the half slope check.")


def cancellation():
    pairs = ruled = 0
    # Run backwards from K=U/V at z=0. For the nonzero part of K
    # check the strict inequalities in (4) of dd-moving-cancellation.
    for m in range(1, 14):
        for v in range(1, 1 << ((m+3)//4), 2):
            den = square_f2(v)
            b = degree(den)
            assert 2*b < m
            for u in range(0, 1 << m, 1 << (m//2+1)):
                if gcd_poly(u, v) != 1:
                    continue
                pairs += 1
                num = times(u, u ^ v) ^ (den << m)
                assert num and gcd_poly(num, den) == 1
                r = (num & -num).bit_length()-1
                a = degree(num)-r
                if r-b > a and r+a < 2*m:
                    assert u == 0 and den == 1 and r == m
                else:
                    ruled += 1
    assert pairs-ruled == 13
    print(f"{pairs} rational functions, only the {pairs-ruled} cancellations remain.")


def first_change():
    counts = [0, 0]
    for n in range(1, 9):
        for a in range(1 << n, 2 << n):
            for b in range(1 << n, 2 << n):
                if a == b or gcd_poly(a, b) != 1:
                    continue
                # Phi=a/b. A rational function is a square iff its
                # derivative vanishes in F_2(S).
                jump = (a & -a).bit_length() - (b & -b).bit_length()
                if not jump:
                    continue
                for parity in (0, 1):
                    u, v = a ^ b, a << parity
                    if times(derivative(u), v) != times(u, derivative(v)):
                        continue
                    counts[parity] += 1
                    if parity:
                        assert jump > 0 and jump % 2 and gcd_poly(b, derivative(b)) == 1
                    else:
                        assert derivative(a) == derivative(b) == 0
    assert min(counts) > 0
    print(f"First change with {counts[0]} even and {counts[1]} odd cases.")


if __name__ == "__main__":
    check_sphere()
    descent()
    outer()
    switches()
    last_weight()
    initial_parity()
    slope_bounds()
    half_slope()
    cancellation()
    first_change()
