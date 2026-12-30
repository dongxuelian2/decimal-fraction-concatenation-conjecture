"""Exact checks of the pencil substitution and the normalized area estimates."""

from fractions import Fraction as F
from math import comb
from random import Random


def pencils():
    # f(t,T) = (T-1)^h T^j + t^r (T-1)^s T^k + t^d T^l.
    # Clear negative T degrees first, then substitute T = 1+t xi.
    rng = Random(401)
    for _ in range(1200):
        h = rng.randrange(3, 25)
        d = rng.randrange(1, h)
        r, s = rng.randrange(1, d+1), rng.randrange(h+1)
        j, k, l = [rng.randrange(-h, h) for _ in range(3)]
        low = min(j, k, l)
        terms = {}
        for i, m, e in [(j, h, 0), (k, s, r), (l, 0, d)]:
            for a in range(m+1):
                pair = (i+a-low, e)
                terms[pair] = terms.get(pair, 0) + (-1)**(m-a)*comb(m, a)
        B = {}
        for (i, e), coeff in terms.items():
            for a in range(i+1):
                pair = (e+a, a)
                B[pair] = B.get(pair, 0) + coeff*comb(i, a)
        support = [(e, a) for (e, a), coeff in B.items() if coeff]
        assert min(e for e, _ in support) == min(h, r+s, d)
        assert max(e for e, _ in support) == max(i+e for (i, e), c in terms.items() if c)
        assert max(a for e, a in support if e == h) == h and B[h, h] == 1
    print("1200 translated pencil polynomials.")


def costs():
    rng = Random(402)
    for _ in range(10000):
        # Scale all degrees by h, leave the orders integral.
        h = rng.randrange(3, 60)
        d = F(rng.randrange(1, h), h)
        M = F(rng.randrange(1, int(d*h)+1), h)
        N = 1-M+F(rng.randrange(0, int(M*h)+1), h)
        p = max(N, N/(1-M+N))
        lam, b = rng.randrange(1, 90), rng.randrange(1, 90)
        k = b+rng.randrange(90)
        bound = p*k+(1-p)*M*lam
        if b < lam:
            assert min(b, M*lam)+N*(k-b) <= bound
            assert d*b+N*(k-b) <= p*k+max(0, d-p)*lam
        else:
            assert min(M*k, M*lam+N*k) <= bound
        eps = F(1, h)
        delta = rng.choice([0, eps])
        q = max(F(1, 2), 2*eps, d+delta)
        root = 1-delta
        if root > q:
            # At the crossing of the two upper bounds in b.
            assert (root-q)/(root-delta) <= 1-q
    print("10000 comparisons of local orders.")


def supports():
    rng = Random(403)
    cases = 0
    for _ in range(30000):
        a, c = rng.randrange(1, 15), rng.randrange(1, 15)
        u, v, w, g = [rng.randrange(5) for _ in range(4)]
        b = rng.randrange(16)
        if b < 2*v or b+u+w > a+c:
            continue
        W = a+c+2*v
        r, s, l = b+c+u+g, a+c+v+g, a+b+w+g
        A, O = max(0, r-s), l-s
        h = rng.randrange(3, 24)
        ell = rng.randrange(h, 3*h//2+1)
        points = [(0, 0), (ell, ell)]
        for _ in range(4):
            i = rng.randrange(-h, 2*h)
            points.append((i, i+rng.randrange(1, h)))
        d = max(k-i for i, k in points)
        X, Y = max(k for _, k in points)-h, -min(i for i, _ in points)
        vertical = max(k for i, k in points if i == -Y)+Y

        def H(x, z):
            return max(i*x+k*z for i, k in points)

        base = H(a, 0)+H(v, v)+H(0, c)+H(-u, 0)+H(-b, -b)+H(0, -w)+H(r, -s)
        C = base+H(-s, l)
        assert C >= ell*W+h*(A+max(O, 0))
        assert C >= h*(W+A)+c*X+(W+r-s)*Y+(a+g)*vertical
        if O >= 0:
            assert C >= ell*W+h*A+s*d
        else:
            assert C >= h*(W+A+O)+s*d
        rho = rng.randrange(a+g+1)
        assert base+H(-s, l-rho)+H(0, rho) >= h*(W+A+rho)+c*(X+Y)
        opp = rng.randrange(min(s, l)+1)
        split = base+H(-s+opp, l-opp)+H(-opp, opp)
        assert split >= ell*W+h*(A+max(O, 0))+d*opp
        assert split >= h*(W+A)+c*X+d*opp
        cases += 1
    print(f"{cases} support comparisons with split normals.")


def final_bounds():
    opposite = single = 0
    # Normalized lengths multiplied by h. For p>2/3 and after
    # excluding the vertical axis, the necessary inequality is
    # p d Z + (1-p)(d-M) <= (3p-2)(1-d) in normalized units.
    for h in range(3, 41):
        for d in range(1, h):
            for dt in (0, 1):
                ell = h+h % 2+2*dt
                if 2*ell > 3*h or (ell+2*dt)*d > h*h:
                    continue
                q = max(F(h, 2), d+dt, 2)
                assert q < h and ell*h > q*(2*h-d)
                if q > h/2 and q > d:
                    assert q == d+1 and ell >= h+1
                if q >= F(2*h, 3) and (q > F(2*h, 3) or ell == h):
                    assert d*(ell+q+1) > h*h
                    opposite += 1
                # In the remaining orientation ell-h <= h B' < h/2.
                if 3*q <= 2*h or 2*ell >= 3*h:
                    continue
                assert 2*d > h
                for M in range(1, d+1):
                    for Z in range(ell-h, h*(h-d)//d+1):
                        for delta in (0, 1):
                            n = h+Z-M+delta
                            p = min(q, max(2, F(h, 2), n, F(h*n, h-M+n)))
                            if 3*p <= 2*h:
                                continue
                            lhs = p*d*Z+h*(h-p)*(d-M)
                            rhs = h*(3*p-2*h)*(h-d)
                            assert lhs > rhs or (lhs == rhs and Z == 0 and delta == 1)
                            single += 1
    print(f"{opposite} opposite-edge and {single} single-orientation degree checks.")


if __name__ == "__main__":
    pencils()
    costs()
    supports()
    final_bounds()
