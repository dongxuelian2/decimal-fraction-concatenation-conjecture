"""A1 with m1=m3=1. See proofs/a1-outer-digits.md. Python 3.9+."""

from math import gcd

PERIODS = (1, 2, 6, 12, 60, 120, 360, 2520)
MODULI = (
    3, 7, 11, 13, 19, 29, 31, 37, 41, 43, 61, 71, 73, 101, 127, 137,
    181, 211, 239, 241, 271, 281, 421, 631, 1009, 1933, 2161, 2521,
    2689, 3169, 3541, 4649, 7841, 9091, 9901, 10837, 23311, 27961,
    29611, 45613, 52579, 98641, 110881, 123551, 131041, 134401,
    226549, 238681, 333667,
)


def depth(a, p):
    if a <= 0:
        raise ValueError(a)
    w = 0
    while a % p == 0:
        a //= p
        w += 1
    return w


def squares(m):
    table = bytearray(m)
    for a in range(m):
        table[a * a % m] = 1
    return table


def denominator(B, c, h, v):
    """Return a necessary class (i, L) for t, or None."""
    w = v
    for p in (2, 5):
        a, r, s = depth(B, p), depth(c, p), depth(v, p)
        if s > r:
            return
        w //= p**s
        b = r + depth(h, p) - s
        e, f, g = sorted((a, b, r), reverse=True)
        word = r - s + depth(v + 10*h, p)
        if (e > f and word < e) or (r and word > e):
            return
        if p == 2 and e:
            if e == f or not r or (e >= 2 and f == e-1 and g != f):
                return

    norm = -20*h*v*c*c
    j = depth(-norm, 2)
    if j + 2 <= 8 + depth(c, 2) and (norm >> j) % 4 != 1:
        return

    for p in (3, 7):
        a, r = depth(B, p), depth(c, p)
        if a != r and (v % p == 0 or (v + 10*h) % p**abs(a-r)):
            return
        w *= p**min(a, r)

    start = a = 10*B % w
    i = None
    for j in range(w):
        if (a+c) % w == 0:
            i = j
        a = 10*a % w
        if a == start:
            return (i, j+1) if i is not None else None
    raise ArithmeticError("multiplication by 10 must permute the residues")


def candidates():
    for B in range(1, 10):
        for c in range(1, 10):
            m = 2**(8 + depth(c, 2))
            n = 5**(7 + depth(c, 5))
            sq2, sq5 = squares(m), squares(n)
            for h in ((1, 5) if B == 5 and c != 5 else (1,)):
                for v in range(10*B*h+1, 100*B*h+1):
                    if gcd(h, v) != 1:
                        continue
                    pair = denominator(B, c, h, v)
                    if pair is None:
                        continue
                    for z in range(1, 10):
                        if gcd(c, z) != 1:
                            continue
                        for x in range(1, 11*(B+1)+1):
                            if gcd(B, x) != 1 or v > 100*h*x:
                                continue
                            if (10*x*B*c*h)**2 >= (B+1)**2 * (
                                    (x*c*h)**2 + (v*c)**2 + (B*z*h)**2):
                                continue
                            D = v*(v+20*h)*((c*x)**2 + (B*z)**2)
                            delta = (v*B*c*z)**2 - D*c*c
                            if sq2[delta % m] and sq5[delta % n]:
                                yield B, c, h, v, x, z, D, pair


def main():
    tests = {d: [] for d in PERIODS}
    for p in MODULI:
        d = next(d for d in PERIODS if pow(10, d, p) == 1)
        tests[d].append((p, [pow(10, i, p) for i in range(d)], squares(p)))

    total = 0
    rows = [0]*len(PERIODS)
    classes = [0]*len(PERIODS)
    for B, c, h, v, x, z, D, (i, L) in candidates():
        total += 1
        A, F = 10*v*B*c*x, v*B*c*z
        old, prev = [(0, 0)], 1
        for j, d in enumerate(PERIODS):
            new = []
            g = gcd(d, L)
            for u, r in old:
                for t in range(u, d, prev):
                    if (t-i) % g:
                        continue
                    for k in range(r, d, prev):
                        for p, X, sq in tests[d]:
                            value = (A*X[t]*X[k]+F)**2 - D*(10*B*X[t]+c)**2
                            if not sq[value % p]:
                                break
                        else:
                            new.append((t, k))
            if not new:
                break
            rows[j] += 1
            classes[j] += len(new)
            old, prev = new, d
        else:
            raise ArithmeticError("survivor", B, c, h, v, x, z, old)
    print("inputs", total)
    print("period moduli rows classes")
    for j, d in enumerate(PERIODS):
        print(d, len(tests[d]), rows[j], classes[j])
    if total != 14296 or classes[-2:] != [163, 0]:
        raise ArithmeticError("unexpected counts")


if __name__ == "__main__":
    main()
