"""Finite checks for dd-moving-intermediate.md and dd-moving-final-pair.md."""

from fractions import Fraction as F
from math import comb, gcd

from moving_crossings import divide_f2, multiply_f2, square_f2


def intermediate():
    count = 0
    for l in range(1, 27):
        power = (1 << (8*l)) | 1
        low = l//2+1
        for mask in range(1 << (l-low)):
            p = (1 << l) | (mask << low) | 1
            if not divide_f2(power, square_f2(p))[1]:
                assert p == (1 << l) | 1
            count += 1
    return count


def rows():
    # All indices here are divided by m, and differences of weights
    # are multiplied by m. Start with the two reduced pairs (u,v).
    for N, K in [(1, 0), (2, 1)]:
        J = 12*N-F(3, 2)
        n, b, d, e0 = J/2, J-2*N, 2*J-1, J/3
        l, c = b/2, N+K
        gamma, delta = F(3, 2)/J, 1/(2*b)
        eta = gamma-delta
        assert l+N == n and l+K == n-1
        assert 4*b == d+J+e0 and (d+e0-b)/c == (15 if N == 1 else 11)
        assert J*eta == 1-N/b and F(1, 2) < J*eta < 1
        assert 4*b*eta > 1 and 2*J*gamma == 3
        assert n*gamma == F(3, 4) and e0*gamma == F(1, 2)
        assert b*delta == F(1, 2) and l*delta == F(1, 4)
        assert (2*J/c).denominator == 1 and 2*J/c % 2 == 1
        assert (d, gamma, delta, eta) == (
            (20, F(1, 7), F(1, 17), F(10, 119)) if N == 1
            else (44, F(1, 15), F(1, 37), F(22, 555)))
        for r in range(-31, 32, 2):
            t = r*J+F(3, 2)
            if t % 4 == 3:
                assert r % 8 == 7
                assert (l*r+F(1, 4)).denominator == 1
                assert ((d+e0)*r+F(1, 2)).denominator == 1
                assert (n*r+F(1, 4)).denominator == 1

        tau = (N+c)*delta
        assert tau == (2*c-K)*delta < F(1, 4)
        assert tau/gamma < c and l-N-c > 0
        assert c*delta/8+n*eta/2 < F(1, 4)
        assert (c/8+l-n/2)*delta < tau
        assert c*delta/eta+c < l
        assert c*delta < F(1, 4)
        assert (N == c or N+F(c, 8) < c)
        # Independently solve for each possible minimum in (15).
        trials = [(N+F(c, 8))*delta/eta, 8*N*delta/(7*eta)]
        sol = {j for j in trials if 8*(j*eta-N*delta) == min(c*delta, j*eta)}
        assert len(sol) == 1
        j, = sol
        i = l-N-j
        if c*delta < j*eta:
            mismatch = (8*(l-i)+c)/l
            assert (d, j, mismatch) == (20, F(63, 80), F(18, 5))
        else:
            assert j*eta < c*delta
            mismatch = (8*(l-i)-j)/l
            assert (d, j, mismatch) == (44, F(120, 77), F(32, 11))
        assert mismatch.denominator > 1
        yield N, K, l, c, gamma, delta, eta


def supports():
    count = 0
    assert all(comb(8, k) % 2 == 0 for k in range(1, 8))
    for N, K, l, c, gamma, delta, eta in rows():
        for m in range(8, 513, 8):
            L, Cdeg, N0 = int(l*m), c*m, N*m
            lo, hi = L-N0-Cdeg, L+K*m
            assert hi-lo == 2*Cdeg
            assert len({i % (2*Cdeg) for i in range(lo+1, hi)}) == hi-lo-1
            C = (1 << Cdeg) | 1
            p = 1 if not K else (1 << (K*m)) | 1
            q = p ^ (1 << N0)
            assert multiply_f2(p, q) == C
            # Reconstruct (8) before dividing by z^n, including H^2.
            for j in range(1, Cdeg):
                if j*gamma >= (N+c)*delta*m:
                    break
                i = L-N0-j
                assert lo < i < i+Cdeg < hi
                H = C << i
                Y = multiply_f2((p << L) ^ H, (q << L) ^ H)
                rhs = (C << (2*L)) ^ (C << (2*L-j))
                assert not divide_f2(Y ^ rhs, square_f2(C))[1]
                w = j*gamma/m
                assert w-(L-i)*delta/m == j*eta/m-N*delta
                assert w-(L-i-Cdeg)*delta/m == j*eta/m-N*delta+c*delta
                count += 1

            # At both comparison weights a single congruence class
            # of indices supplies the full dyadic root multiplicity.
            for r in (7, 15, -1, -9):
                J = int((2*l+2*N)*m)
                t = F(J*r, m)+F(3, 2)
                assert t.denominator == 1 and t % 2 == 1
                for deg, num, den in [(Cdeg, r, m), (J, int(t), J)]:
                    step = den//gcd(num, den)
                    assert step % (deg & -deg) == 0
    return count


if __name__ == "__main__":
    print(f"Two paired rows, {intermediate()} intermediate binomials, "
          f"{supports()} weight and remainder comparisons passed.")
