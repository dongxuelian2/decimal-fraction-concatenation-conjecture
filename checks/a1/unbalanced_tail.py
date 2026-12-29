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


if __name__ == "__main__":
    word()
    print("depths", depths())
    print("weights", weights())
    print("degrees", degrees())
