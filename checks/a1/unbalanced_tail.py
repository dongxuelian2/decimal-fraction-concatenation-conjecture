"""Local signs and degree estimates for arbitrary A1 tails at equal powers."""

from fractions import Fraction

import sympy as sp


def word():
    H, z, W, j, x, y, M, Z, G, m, r = sp.symbols(
        "H z W j x y M Z G m r", nonzero=True)
    Q = 1+M
    B = M*G*Z
    z3 = H-z-W*m/G*(B*x+y)+H*W*Q/(j/r)
    # W*m is 10^m3 in both presentations.
    for factor in (1, r):
        m5 = m/factor
        W5 = W*factor
        j5 = j*factor/r
        V = (H-z)/m5
        P = z/m5
        X, D = j5*x, j5*y
        C = W5*Q/j5
        K = W5*M*Z/j5
        T = W5/G/j5
        assert sp.cancel(m5*((1+C)*V+C*P-K*X-T*D)-z3) == 0
        assert sp.cancel(m5**2*(V*(V+2*P)-X**2-D**2)
                         - (H**2-z**2-(m*j/r)**2*(x**2+y**2))) == 0


def depths():
    count = [0, 0, 0]
    for m3 in range(3, 71):
        for g in range(m3):
            n = m3-g
            for d2 in range(1, m3-1):
                L = m3-d2
                v = min(L, n)
                if d2 == g:
                    if 2*d2 <= v:
                        continue
                elif v > 1 and 2*d2 != v:
                    continue
                for d5 in range(1, m3):
                    if d5 != g and 2*d5 > min(n, m3-d5):
                        continue
                    if d5 == g and 2*d5 < n:
                        continue
                    if d2 > g:
                        assert L == 2*d2 and d5 <= d2
                        count[0] += 1
                    elif d2 < g:
                        assert n in (1, 2*d2) and L < 2*g
                        assert d5 <= d2 or d5 == g
                        count[1] += 1
                    else:
                        assert L < 2*g and d5 <= d2
                        if d5 < g:
                            assert 2*d5 <= L
                        count[2] += 1
    assert all(count)
    return count


def weights():
    count = 0
    for d in range(2, 15):
        for l in range(d, 2*d):
            for p in (1, d-1, d, 3*d):
                def q(x):
                    return Fraction(p, d)*x+max(x, 0)

                def zero(R):
                    return Fraction(-R*d, l) if R < 0 else Fraction(-R, 2)

                for R in range(-8, 8):
                    for r in range(1, 13):
                        low, high = zero(R+r), zero(R)
                        assert low < high and q(low) < q(high)
                        for x, w in [(low, R+r), (high, R)]:
                            assert w+Fraction(l, d)*x+Fraction(2*d-l, d)*min(x, 0) == 0
                        count += 1
    return count


def degrees():
    zero = positive = 0
    for d in range(2, 80):
        for l in range(d, 2*d):
            t = l-d
            for f in range(l//2+1, l+1):
                u = l-f
                for h in {0, u//2, u}:
                    B = u-h
                    assert l-u > B and l+B < d+l+1
                    assert d+l+1-u > 2*B
                    if l-2*u <= 2*B:
                        assert 4*f+2*h <= 3*l
                        zero += 1
                    if f+h+1 > d:
                        continue
                    assert B >= t+1 and f < d and 2*(d-f-h) < d
                    if d-B <= u:
                        # The weakest precision is at the smallest rho.
                        rho = d-B
                        assert t+rho >= f+h and t+u < 2*d
                        assert u-rho == t-(2*f-l+h)
                        # Subtract the upper bound on Y/R5 and compare
                        # to (2*gamma-1)/8 after multiplying by 8d.
                        assert 4*(t+rho)-(d+2*f) >= 2*f-d > 0
                        positive += 1
    assert positive and zero
    return zero, positive


def higher():
    signs = intervals = 0
    for v in range(1, 10):
        for x in range(1, 16, 2):
            for y in range(1, 16, 2):
                for z in range(1, 16, 2):
                    units = [j for j in range(1, 8, 2)
                             if (j**3*((x*x+y*y)//2)-z*(j*10**v*y-z)) % 4 == 0]
                    assert units == ([1, 5] if v == 1 else [3, 7])
                    signs += 1
    for d in range(2, 90):
        for f in range((d+1)//2, d):
            l = 2*f
            for p in {1, d-f, d-f+1, d}:
                for h in {0, 1, f}:
                    B = f-h
                    n = d+l+p
                    assert l < 2*d and n-f-2*B == d-f+p+2*h > 0
                    assert f-d-h < 0 and 2*f+p-h < d+f+p
                    if f+p+h > d:
                        assert 2*d+B < n
                    elif l == d:
                        assert 0 < p <= B <= f
                        assert d-B >= f and 2*B-p < d
                    else:
                        assert 2*p < d
                        assert 2*(2*d-l) < 2*d+l+2*p
                        assert 2*(d+p) > l
                    intervals += 1
    return signs, intervals


def lower():
    from math import gcd
    parity = divisors = 0
    for r in range(1, 21):
        for j in range(3, 400, 4):
            if j % 5 == 0:
                continue
            # The Jacobi symbol comparison for even e.
            if (j % 5 in (1, 4)) != (j % 8 == 3):
                continue
            if (-pow(2, 1-r, 5)*pow(j, -1, 5)) % 5 not in (1, 4):
                continue
            assert (j*pow(5, -r, 8)) % 8 == 7
            assert (j % 8 == 3) == (r % 2 == 1)
            parity += 1
    for q in range(3, 60, 2):
        for D in range(1, 15):
            d = q*D
            for l in range(d+D, 2*d, D):
                t = l-d
                for R in range(2, 12):
                    if (R+l//D) % 2 == 0:
                        continue
                    for a in range(1, D+1):
                        if gcd(a, D) != 1:
                            continue
                        # A monomial of E/V of value (1-R)/2.
                        for m in range(D):
                            if (2*a*m+(1-R)*D) % (2*D) == 0:
                                assert (l+2*m) % (2*D) == 0
                    assert l > max(t, 2*d-l)
                    assert ((t//D) % 2) != (((2*d-l)//D) % 2)
                    divisors += 1
    # Integer comparisons for the constants of the real test.
    assert 10**7 * 44**20 < 100**20
    assert 999**50 * 144**50 > 10**7 * 100000**50
    assert 3998**5 > 1000**5 * 1000
    return parity, divisors


if __name__ == "__main__":
    word()
    print("depths", depths())
    print("weights", weights())
    print("degrees", degrees())
    print("higher", higher())
    print("lower", lower())
