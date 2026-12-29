"""Dyadic endpoints, conjugate factors and reversed words in pure A1.

Polynomials over F_2 are encoded by bits with the constant bit first.
The finite loops cross-check an argument without a degree cutoff.
"""

import sympy as sp


def identities():
    X, D, P, V = sp.symbols("X D P V")
    U = (X+D-V)/(2*V)
    assert sp.cancel(4*V**2*(U**2+U-P/(2*V)-X*D/(2*V**2))) == (
        X**2+D**2-2*P*V-V**2
    )
    b, c, r, u, w = sp.symbols("b c r u w")
    plus, minus = b+r*c, b-r*c
    assert sp.expand(minus**2*w-plus**2*u-minus**2*(w-u)+4*r*b*c*u) == 0

    # A group which splits over Q(sqrt(10)). Both signs reduce to
    # the same factor, and the two squares agree after division by 2
    # and reduction of their difference.
    S = sp.Symbol("S")
    root = sp.sqrt(10)
    phi = sp.cyclotomic_poly(40, S)
    factors = sp.factor_list(phi, S, extension=root)[1]
    assert len(factors) == 2 and all(e == 1 for _, e in factors)
    a, b = (q for q, _ in factors)
    assert sp.expand(a*b-phi) == sp.expand(a.subs(root, -root)-b) == 0
    assert sp.Poly(sp.expand((a**2-b**2)/(4*root)), S, domain=sp.ZZ)


def product(a, b):
    result = 0
    while a:
        low = a & -a
        result ^= b << (low.bit_length()-1)
        a ^= low
    return result


def divide(a, b):
    assert b
    q = 0
    while a.bit_length() >= b.bit_length():
        k = a.bit_length()-b.bit_length()
        q |= 1 << k
        a ^= b << k
    return q, a


def coprime(a, b):
    while b:
        a, b = b, divide(a, b)[1]
    return a == 1


def reverse(a):
    return int(bin(a)[:1:-1], 2)


def divisors(d):
    # Use every reciprocal divisor, allowing repeated factors.
    Q = (1 << d) | 1
    for t in range(1, d//2+1):
        for a in range(1 << ((t-1)//2)):
            b = 1 | (a << 1)
            for k in range(1, (t-1)//2+1):
                b |= ((a >> (k-1)) & 1) << (t-k)
            b |= 1 << t
            for J in ([b, b ^ (1 << (t//2))] if t % 2 == 0 else [b]):
                H, rem = divide(Q, J)
                if rem == 0:
                    assert reverse(J) == J and reverse(H) == H
                    yield J, H
                    if 2*t < d:
                        yield H, J


def allocations(J, H, parts):
    # Only entire coprime factors can be used for the second sign.
    for J1 in parts:
        J0, rem = divide(J, J1)
        if rem == 0 and coprime(J1, product(J0, H)):
            yield J0, J1


def words(bound):
    shapes = cases = gaps = unsplit = mixed = 0
    rows = [0, 0, 0]
    for d in range(2, bound+1):
        Q = (1 << d) | 1
        pairs = list(divisors(d))
        parts = [1] + [J for J, _ in pairs]
        for J, H in pairs:
            t = J.bit_length()-1
            l = d+t
            n = d-t
            shapes += 1
            splits = list(allocations(J, H, parts))
            divisor = J ^ (Q << l)
            for X in range(1, 1 << ((n+1)//2), 2):
                w = X.bit_length()-1
                assert 2*w < n
                x = reverse(X) << (d-1-w)
                # At fixed A and X the original dividend is independent
                # of m0, since p increases exactly as deg x decreases.
                initial = X ^ (X << d) ^ (product(1 ^ J, X) << (2*d))
                assert product(initial, Q ^ (J << (2*d))) % (1 << (3*d)) == X
                for A in range(2*d+t+1):
                    cases += 1
                    p = A+t+1
                    a, rem = divide(x << (d+p), divisor)
                    assert a.bit_length()-1 == A
                    assert reverse(a) == initial % (1 << (A+1))
                    if not (a & 1):
                        continue
                    rows[A//d] += 1
                    z, leftover = divide(rem, H)
                    gap = rem.bit_length() <= 2*d
                    assert gap == (not ((initial >> (A+1)) &
                                       ((1 << min(t, 3*d-A-1))-1))
                                   and not (A+t >= 3*d))
                    if not gap:
                        continue
                    gaps += 1
                    B = reverse(a)
                    assert (not leftover) == (not divide(X ^ product(J, B), H)[1])
                    if leftover:
                        continue
                    assert z & 1 and z.bit_length() <= l
                    for J0, J1 in splits:
                        if J1 == 1:
                            unsplit += 1
                        else:
                            mixed += 1
                        assert divide(a, J0)[1] or divide(x, J1)[1]
    assert min(rows) and unsplit and mixed
    return shapes, cases, rows, gaps, unsplit, mixed


def bounds():
    count = 0
    for d in range(2, 52):
        for l in range(d+1, 2*d):
            t = l-d
            for f in range(l//2+1, l+1):
                for u in (f, l-f):
                    start = max(-u, u-l)
                    assert start == f-l
                    for h in (0, l-f):
                        B = l-f-h
                        for i in range(start, B+1):
                            m0 = f+h+i
                            assert m0 >= 2*f-l+h > 0
                            assert l+i > B
                            assert l+u+f-h-t-m0 <= 2*d+t-2*h
                            count += 1
    return count


if __name__ == "__main__":
    identities()
    print("degree bounds", bounds())
    print("shapes, divisions, nonzero endpoints, gaps, divisor tests", words(21))
