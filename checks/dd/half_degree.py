"""Check the first-crossing expansion and power sums in dd-moving-half-degree.md."""

from fractions import Fraction

import sympy as sp

from moving_crossings import divide_f2, multiply_f2, square_f2


def expansion():
    c, P, Q, r, F = sp.symbols("c P Q r F")
    R = P**2*(c+r)
    Rp = Q**2*(1+F**2)/(c+r)
    for sign in (-1, 1):
        exact = c*(Rp + sign*R)
        terms = Q**2+sign*P**2 + sign*(c**2-1)*P**2
        terms += (sign*c*P**2-Q**2/c)*r
        terms += Q**2*(r**2/c+c*F**2)/(c+r)
        assert sp.cancel(exact-terms) == 0
    assert sp.expand(P**2+Q**2-(Q-P)**2-2*P*Q) == 0

    a, b, d, S, y, X = sp.symbols("a b d S y X")
    # X is z^J, b is u^2. Remove the term in z^(2J).
    A, U2, Y = a*X+d, b*X+S, 1+y
    lhs = (A+1/Y)*(Y+U2)-1-a*b*X**2
    approximation = (a+b)*X + (1+X+y+S)*(d+S) - S**2 + U2*y**2/Y
    error = (a-b)*X*y + (b-1)*X*d + (a-1)*X*S - 2*S*y
    assert sp.cancel(lhs-approximation-error) == 0


def supports():
    tests = 0
    for n in range(1, 65):
        for t in range(1, 4*n, 2):
            theta = Fraction(t, 2*n)
            seen = {}
            # Before the reduction each normalized square has weight
            # 2*(integer + i*theta) minus 1 for S and minus 0 for y.
            for shift in (0, 1):
                for i in range(1, n):
                    if not shift and 2*i > n:
                        continue
                    v = (2*i*theta-shift) % 2
                    if not 0 < v <= Fraction(1, 2):
                        continue
                    key = v, 2*i % n
                    assert key not in seen, (n, t, shift, i, seen.get(key))
                    seen[key] = i, shift
                    tests += 1
                    if 2*i == n:
                        assert v == Fraction(1, 2)
                        assert t % 4 == 1 + 2*shift
                        if shift:
                            assert (i*(theta-Fraction(1, 2*n))) % 1 == Fraction(1, 2)
            if t % 4 == 3:
                for i in range(n+1):
                    if (i*(theta-Fraction(1, 2*n))).denominator == 1:
                        assert i % (n & -n) == 0
    return tests


def sums(B, count):
    """Newton sums for prod(1-gamma_i*x), with multiplicities in F_2."""
    assert B & 1
    terms = [i for i in range(1, B.bit_length()) if B & (1 << i)]
    s = [0]
    for j in range(1, count+1):
        s.append((j*((B >> j) & 1) + sum(s[j-i] for i in terms if i < j)) % 2)
    return s


def power_sums():
    cases = 0
    for n in range(3, 24, 2):
        first = n//2+1
        for bits in range(1, 1 << (n-first)):
            p = (bits << first)+1
            k = p.bit_length()-1
            if not k % 2:
                continue
            B = square_f2(p) ^ (p << n)
            assert B == multiply_f2(p, p ^ (1 << n))
            s = sums(B, 4*n)
            assert s[n] == s[2*n] == s[4*n] == 1
            assert sum(s[:n+first]) == 1
            for eps in (0, 1):
                L = (5+2*eps)*n+k
                assert 4*n-L//2 == (1-eps)*n+(n-k)//2
                assert not s[4*n-L//2]
                assert divide_f2((1 << L)+1, B)[1]
                cases += 1

    # The multiplicity convention matters. Squaring the polynomial
    # annihilates all the sums. A short gap can also give another one.
    assert not any(sums(square_f2(0b1011), 32))
    small = 1 + (1 << 2) + (1 << 3)
    s = sums(multiply_f2(small, small ^ (1 << 7)), 28)
    assert s[9] == s[7] == s[28] == 1
    return cases


if __name__ == "__main__":
    expansion()
    print(f"Word expansion, {supports()} square terms and {power_sums()} power sum tests passed.")
