"""Small exact checks for the covering and recovery in word-denominator-planes.md."""

from itertools import permutations, product
from math import gcd, isqrt, prod


def vectors(radii):
    return product(*(range(-r, r + 1) for r in radii))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def covering(widths):
    # T rounded up, with exact dyadic subdivisions.  Keep track of
    # the normals actually obtained as differences in the text.
    T = isqrt(100 * prod(widths) - 1) + 1
    scale = 1
    while prod(2*(T//(2*scale*w)) + 1 for w in widths) > 6*T + 1:
        scale *= 2
    radii = tuple(T//(scale*w) for w in widths)
    candidates = list(vectors(radii))
    assert len(candidates) > 6*T + 1
    assert prod(2*(r//2)+1 for r in radii) <= 6*T + 1
    normals = set()
    count = 0
    for d in product(*(range(1, w+1) for w in widths)):
        seen = {}
        for n in candidates:
            t = dot(d, n)
            assert abs(t) <= 3*T
            if t in seen:
                P = tuple(a-b for a, b in zip(n, seen[t]))
                assert any(P) and dot(P, d) == 0
                normals.add(P)
                break
            seen[t] = n
        else:
            raise AssertionError(d)
        count += 1
    assert len(normals) <= prod(4*r+1 for r in radii) <= 8**3 * (6*T + 1)
    return count


def recovery():
    # An instance of (2) with all six factors nontrivial.
    # No sphere or exact lift is assumed.
    u, v, B = (3, 7, 11), (13, 29, 17), (1, 4, 1)
    d = [u[i]*prod(v)//v[i] for i in range(3)]
    b = [di*bi for di, bi in zip(d, B)]
    m = [len(str(bi)) for bi in b]
    A = [B[i]*10**sum(m[i+1:]) for i in range(3)]
    beta = int(''.join(map(str, b)))
    assert dot(A, d) == beta and beta % prod(u) == 0
    assert all(gcd(a, b) == 1 for a, b in permutations(u+v, 2))
    Q, rem = divmod(10**m[1]*B[0]*d[0] + B[1]*d[1], v[2]*u[2])
    assert not rem and 10**m[2]*v[2]*Q+B[2]*v[0]*v[1] == beta//u[2]
    Q, rem = divmod(10**m[2]*B[1]*d[1] + B[2]*d[2], v[0]*u[0])
    assert not rem and v[0]*Q+A[0]*v[1]*v[2] == beta//u[0]

    def check(P, zeros, minors):
        assert dot(P, d) == 0 and P.count(0) == zeros
        delta = [A[j]*P[k]-A[k]*P[j] for j, k in ((1, 2), (2, 0), (0, 1))]
        assert delta.count(0) == minors
        assert all(P[i] % v[i] == delta[i] % u[i] == 0 for i in range(3))

    for i, j, k in permutations(range(3)):
        P = [0, 0, 0]
        P[j], P[k] = d[k], -d[j]
        check(P, 1, 0)
        mod = u[j]*u[k]
        coeff = A[j]*u[j]*v[k]+A[k]*u[k]*v[j]
        assert coeff % u[i] == 0 and gcd(coeff, mod) == 1
        assert v[i] == -A[i]*d[i]*pow(coeff, -1, mod) % mod
        P = [a*d[i] for a in A]
        P[i] -= beta
        check(P, 0, 1)
    check([d[1]+d[2], -d[0], -d[0]], 0, 0)


if __name__ == "__main__":
    recovery()
    total = sum(covering(box) for box in ((1, 1, 1), (4, 5, 6), (2, 3, 200), (1, 1, 777)))
    print(f"{total} points covered, both plane cases and both end quotients passed.")
