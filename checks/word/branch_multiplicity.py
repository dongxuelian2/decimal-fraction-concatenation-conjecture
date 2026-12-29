"""Checks for the auxiliary curves and the mixed area comparison.

No floating point calculations. Exponents are in the inverted variables U,V.
"""

from math import comb, gcd
from random import Random


def support(R, x, y):
    return max(i*x+k*y for i, k in R)


def cyclic(R):
    return zip(R, R[1:]+R[:1])


def area(R):
    return sum(i*v-k*u for (i, k), (u, v) in cyclic(R))


def auxiliary():
    # Sum (1-U)^a(1-V)^b coefficientwise and change coordinates back
    # at (1,1). Check the multiplicity and the primitive endpoints.
    for j in range(1, 33):
        f = {(0, 0): 1}
        for a in range(j):
            for b in range(j-a):
                for i in range(a+1):
                    for k in range(b+1):
                        c = -(-1)**(i+k)*comb(a, i)*comb(b, k)
                        key = i+1, k+1
                        f[key] = f.get(key, 0)+c
        assert f[1, j] and f[j, 1] and all(i+k <= j+1 for i, k in f)
        assert support(f, -j, 1) == support(f, 1, -j) == 0
        shift = {}
        for (i, k), c in f.items():
            for x in range(i+1):
                for y in range(k+1):
                    shift[x, y] = shift.get((x, y), 0)+c*comb(i, x)*comb(k, y)
        assert min(i+k for (i, k), c in shift.items() if c) == j
        # The auxiliary itself fails the inequality by exactly one.
        assert (j-1)*support(f, 1, 1) == j*j-1
    print("32 auxiliary curves, including the primitive segment.")


def mixed(R, a, b, c, u, v, w, e, f, G):
    T = a+c
    r, s = b+c+e+G+u, T+f+G+v
    t, l = T+e+G+v, a+b+f+G+w
    normals = [(a, 0), (v, v), (0, c), (-t, l), (-u, 0), (-b, -b), (0, -w), (r, -s)]
    assert sum(x for x, _ in normals) == sum(y for _, y in normals) == 0
    directly = sum(support(R, -x, -y) for x, y in normals)
    I, K = support(R, 1, 0), support(R, 0, 1)
    h, h0 = support(R, 1, 1), -support(R, -1, -1)
    calc = b*h+u*I+w*K-v*h0+support(R, -r, s)+support(R, t, -l)
    assert directly == calc
    return calc


def inequality():
    rng = Random(731)
    tested = strict = 0
    for _ in range(50000):
        a, c = rng.randrange(1, 10), rng.randrange(1, 10)
        T = a+c
        b = rng.randrange(7*T)
        j, rem = 1+b//T, b % T
        u, v, w, G, f = (rng.randrange(4) for _ in range(5))
        e = f if not rem else rng.randrange(4)
        if rem and not (-c < e-f < a and abs(e-f) < T-rem):
            continue
        R = [(0, rng.randrange(15)), (rng.randrange(15), 0)]
        R.extend((rng.randrange(15), rng.randrange(15)) for _ in range(5))
        I, K, h = support(R, 1, 0), support(R, 0, 1), support(R, 1, 1)
        p, q = support(R, -j, 1), support(R, 1, -j)
        M = min(I, K, ((j-1)*h+p+q)//j)
        C = mixed(R, a, b, c, u, v, w, e, f, G)
        d = h-M
        gain = rem-max(0, rem-a+max(e-f, 0))-max(0, rem-c+max(f-e, 0))
        assert C-M*(T+b) >= gain*d >= 0
        if rem:
            assert gain > 0 and C > M*(T+b)
            strict += 1
        tested += 1
    print(f"{tested} support comparisons, {strict} with nonintegral ratio.")


def equality():
    tested = 0
    for j in range(1, 23):
        for alpha in range(1, 18):
            for beta in range(1, 18):
                d, g = alpha+beta, gcd(alpha, beta)
                M = j*d
                R = [(0, 0), (beta, 0), (M, d), (d, M), (0, alpha)]
                assert area(R) == M**2
                assert sum(gcd(x-u, y-v) for (x, y), (u, v) in cyclic(R)) == M+2*g
                assert mixed(R, alpha, (j-1)*d, beta, 0, 0, 0, 0, 0, 0) == M*M
                assert support(R, -j, 1) == alpha and support(R, 1, -j) == beta
                for n in ([j-1, j] if j > 1 else [1]):
                    assert ((n-1)*support(R, 1, 1) + support(R, -n, 1)
                            + support(R, 1, -n)) == n*M
                assert (area(R)-(M+2*g)-M*(M-1))//2 + 1 == 1-g
                if not M % 2 and not (M-alpha) % 2 and not (M-beta) % 2:
                    assert g > 1
                tested += 1
    print(f"{tested} equality polygons, with both consecutive indices when available.")


if __name__ == "__main__":
    auxiliary()
    inequality()
    equality()
