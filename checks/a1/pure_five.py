"""Algebra and finite degree checks for proofs/a1-pure-five.md."""

import sympy as sp


def identities():
    M, Z, W, G, j, m = sp.symbols("M Z W G j m", nonzero=True)
    x, y, z, H, E = sp.symbols("x y z H E")
    Q, h0 = 1+M, (1+M)/j
    V, P = (H-z)/m, z/m
    U, t = V/j, P/j
    X, D = j*x, j*y
    C, K, T = W*h0, W*M*Z/j, W/(G*j)
    old = (M*Z*x + y/G)/Q - ((1 + 1/C)*U + t)
    assert sp.cancel(K*X+T*D-(1+C)*V-C*P - W*Q*old) == 0
    assert sp.cancel(X**2+D**2-V*(V+2*P)
                     - ((m*j)**2*(x*x+y*y)+z*z-H*H)/m**2) == 0
    assert sp.cancel(X**2+(V+E)**2-V*(V+2*P)
                     - (X**2+E**2-2*V*(P-E))) == 0
    assert sp.cancel(V*(H+z) - m*j**2*(y+sp.I*x)*(y-sp.I*x)
                     - (H**2-z*z-(m*j)**2*(x*x+y*y))/m) == 0


def degree_bounds():
    count = 0
    for d in range(1, 29):
        for l in range(d, 2*d, 2):
            for f in range(l//2+1, l+1):
                for u in (f, l-f):
                    for h in {0, 1, max(0, f-d), l+u-f}:
                        for p in {1, max(1, d-f-h), max(1, d-f-h+1), 2*d}:
                            n = d+l+p
                            top = l-f-h
                            assert n-u > 2*top
                            for t in (l, 2*d):
                                if t == 2*d and f+p+h <= d:
                                    continue
                                assert t+top < n
                                # At the first weight the lowest exponent
                                # of P is at least -u and at least u-t.
                                assert top-max(-u, u-t) < t
                            for i in {0, f-d-h}:
                                if not 0 <= i <= f-d-h:
                                    continue
                                r = n+i
                                for bj in {0, l-d}:
                                    assert 2*(i+bj)-r < f-2*d < 0
                                    if -u < f-2*d:
                                        assert u == f
                                    if i+bj <= top and r <= bj+d+f+p-h:
                                        assert i == h == 0 and f+bj == l
                                        assert 2*(d+f+p) > l+u+f+p
                            count += 1
    return count


def conjugates():
    s = sp.Symbol("s")
    # In F_5 either square root of -1 may be chosen. Include degrees
    # divisible by the characteristic. No squarefreeness is needed.
    count = 0
    for n in range(1, 41):
        for i in (2, -2):
            for sign in (-1, 1):
                x = 3
                y = 4*s**n + sign*i*x
                factors = [sp.Poly(y+u*i*x, s, modulus=5) for u in (-1, 1)]
                assert sorted(len(f.terms()) for f in factors) == [1, 2]
                assert all(f.degree() == n for f in factors)
                assert sp.gcd(*factors).degree() == 0
                count += 1
    return count


if __name__ == "__main__":
    identities()
    print(f"Pure A1 at 5 passed on {degree_bounds()} degree cases "
          f"and {conjugates()} conjugate pairs.")
