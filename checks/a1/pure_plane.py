"""Pure A1 checks from proofs/a1-pure-plane.md. Run with SageMath and fpylll.

    sage checks/a1/pure_plane.py 1 23
    sage checks/a1/pure_plane.py 24 43 near
    sage checks/a1/pure_plane.py 1 3 test

Modes are all (default), near (delta <= g+1), far (delta > g+1)
and test (synthetic controls). Endpoints are inclusive.
"""
import sys
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path

from fpylll import IntegerMatrix, LLL
from sage.all import Mod, ZZ, prime_range

INERT = tuple(int(p) for p in prime_range(3, 250) if p % 4 == 3)


@lru_cache(maxsize=128)
def factors(n):
    pairs = [(int(p), int(t)) for p, t in ZZ(n).factor(proof=True)]
    value = 1
    for p, t in pairs:
        value *= p**t
    if value != n:
        raise ArithmeticError("incomplete factorization")
    return pairs


def divisors(n):
    values = [1]
    for p, t in factors(n):
        values = [d*p**i for d in values for i in range(t+1)]
    return sorted(values)


def profiles(e):
    """Combine both delta <= g rows, keeping the larger k interval."""
    E = 10**e
    for j in divisors(10*E + 1):
        if j == 1 or (1 + 2*j) % 9 in (3, 6):
            continue
        L = e + len(str(j))
        for g in range(e + 2*L + 1):
            if L == 2*g:
                continue
            if L > 2*g:
                residues = (1, 9) if g and L == 2*g+2 else (11, 19)
                if L % 2 or j % 20 not in residues:
                    continue
                depth = L//2
            else:
                depth = g
            top = (6 if g else 60)*E*j
            kmin, kmax = 1, len(str(top - 1)) - 1 + g + depth
            if g >= L + e + 2:
                kmin, kmax = g - L - e, min(kmax, L)
            extra = len(str(top - 1)) - 1 + L if g < L < 2*g else 0
            yield j, L, g, depth, kmin, kmax, extra


@lru_cache(maxsize=1)
def hints():
    """Optional prime divisors of the norm, verified on use."""
    path = Path(sys.argv[0]).resolve().with_name("pure_plane_primes.txt")
    rows = {}
    if path.exists():
        for line in path.read_text(encoding="ascii").splitlines():
            e, j, g, k, *primes = map(int, line.split())
            rows[e, j, g, k] = primes
    return rows


@lru_cache(maxsize=256)
def partial(e, j, g, k, n):
    """Any subset of the primes suffices. Leftovers go to the square sieve."""
    parts = []
    primes = set(hints().get((e, j, g, k), ()))
    primes.update(int(p) for p, _ in ZZ(n).factor(limit=100000) if ZZ(p).is_prime(proof=True))
    for p in primes:
        if not ZZ(p).is_prime(proof=True) or n % p:
            raise ArithmeticError("bad factor")
        t = 1
        while not n % p**(t+1):
            t += 1
        parts.append((p, t))
    return sorted(parts, reverse=True)


@lru_cache(maxsize=256)
def root_of_unity(m):
    t = int(Mod(-1, m).sqrt())
    if (t*t+1) % m:
        raise ArithmeticError("invalid square root")
    return t


def reject(delta):
    if delta <= 0:
        raise ArithmeticError("nonpositive discriminant")
    if (delta//(delta & -delta)) % 4 == 3:
        return True
    return any(delta % p == 0 and delta % (p*p) for p in INERT)


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return y*w-z*v, z*u-x*w, x*v-y*u


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]


def det3(rows):
    return dot(rows[0], cross(rows[1], rows[2]))


def multiply(U, V):
    cols = tuple(zip(*V))
    return [tuple(dot(u, c) for c in cols) for u in U]


def bounds(V, images, scale):
    """U only suggests a basis. All coefficient bounds use integer arithmetic."""
    common = gcd(scale, *(t for row in images for t in row))
    images = [[x//common for x in row] for row in images]
    scale //= common
    U = IntegerMatrix.identity(3)
    LLL.reduction(IntegerMatrix.from_matrix(images), U, delta=0.76)
    U = [tuple(row) for row in U]
    if abs(det3(U)) != 1:
        raise ArithmeticError("not unimodular")
    R = multiply(U, images)
    volume = abs(det3(R))
    box = []
    for i in range(3):
        n = sum(map(abs, cross(R[i-1], R[i-2])))
        box.append((scale*n//volume, i))
    box.sort()
    if not box[2][0]:
        return None
    b, order = zip(*box)
    return b, multiply([U[i] for i in order], V)


def intersect(V, coeffs, m):
    """Intersect with one linear condition at a prime power."""
    a = [sum(s*t for s, t in zip(row, coeffs)) % m for row in V]
    h, i = min((gcd(t, m), i) for i, t in enumerate(a))
    if h == m:
        return V
    step = m//h
    inv = pow(a[i]//h, -1, step)
    W = []
    for l, row in enumerate(V):
        if l == i:
            W.append(tuple(t*step for t in row))
        else:
            t = a[l]//h * inv % step
            W.append(tuple(x-t*y for x, y in zip(row, V[i])))
    return W


SMALL_PRIMES = tuple(int(p) for p in prime_range(3, 138))


def sieve(A, B, C, n, m):
    """Sieve primitive pairs by the square condition on the binary discriminant."""
    if n*(2*m+1) < 8000:
        for u in range(1, n+1):
            for v in range(-m, m+1):
                if gcd(u, v) == 1:
                    yield u, v
        return
    width = min(2*m+1, 65536)
    tables = []
    for p in SMALL_PRIMES:
        # An ordinary quadratic modulo p, with about half the directions left.
        a, b, c = A % p, B % p, C % p
        if (b*b-4*a*c) % p == 0:
            continue
        squares = {t*t % p for t in range(p)}
        good = [t for t in range(p) if (a+b*t+c*t*t) % p in squares]
        unit = (1 << p)-1
        # Two extra periods cover arbitrary offsets at the end of a chunk.
        repeat = ((1 << ((width//p + 2)*p)) - 1)//unit
        # For u = 0 (mod p), primitivity rules out v = 0 (mod p).
        table = [repeat*(unit-1) if c in squares else 0]
        for u in range(1, p):
            table.append(repeat*sum(1 << (t*u % p) for t in good))
        tables.append((p, table))
        if len(tables) >= 16 or (1 << len(tables)) > 2*width:
            break
    full = (1 << width)-1
    for v0 in range(-m, m+1, width):
        start = full if v0+width <= m+1 else (1 << (m+1-v0))-1
        masks = [(p, [mask >> (v0 % p) for mask in table]) for p, table in tables]
        for u in range(1, n+1):
            keep = start
            for p, table in masks:
                keep &= table[u % p]
                if not keep:
                    break
            while keep:
                bit = keep & -keep
                v = v0+bit.bit_length()-1
                if gcd(u, v) == 1:
                    yield u, v
                keep -= bit


def roots(V, b, d):
    """All rational lines needed for a box. The third coefficient is free."""
    def pair(v, w):
        return v[3]*w[3] - v[2]*w[2] - d*d*(v[0]*w[0]+v[1]*w[1])

    R, S, T = V
    a = pair(T, T)
    if not a:
        yield T
    if not b[1]:
        return
    p, q = 2*pair(R, T), 2*pair(S, T)
    f, h, l = pair(R, R), 2*pair(R, S), pair(S, S)

    def at(u, v):
        B = p*u + q*v
        C = (f*u+h*v)*u+l*v*v
        if not a:
            if B:
                yield tuple(B*(u*x+v*y)-C*z for x, y, z in zip(R, S, T))
            elif not C:
                raise ArithmeticError("isotropic plane")
            return
        disc = B*B-4*a*C
        if disc < 0:
            return
        r = isqrt(disc)
        if r*r == disc:
            for t in {r-B, -r-B}:
                yield tuple(2*a*(u*x+v*y)+t*z for x, y, z in zip(R, S, T))

    # The first two coordinates determine a projective pair up to sign.
    yield from at(0, 1)
    A, B, C = p*p-4*a*f, 2*p*q-4*a*h, q*q-4*a*l
    for u, v in sieve(A, B, C, b[0], b[1]):
        yield from at(u, v)


def lift(row, E, G, A, B, j, d, depths):
    """Use the primitive representative in the original numerator coordinates."""
    x, y, z, H = row
    if H*H != d*d*(x*x+y*y) + z*z:
        raise ArithmeticError("off conic")
    if x < 0:
        x, y, z = -x, -y, -z
    if min(x, y, z) <= 0:
        return None
    for depth, stretch in depths:
        point = (x*stretch, y*stretch, z)
        content = gcd(*point)
        u, v, w = (t//content for t in point)
        if gcd(u*v*w, 10) != 1 or gcd(w, j) != 1:
            continue
        low = max((a+t-1)//t for a, t in zip((E*G, B//10, A//(10*stretch)), (u, v, w)))
        high = min((a-1)//t for a, t in zip((11*E*G, B, A//stretch), (u, v, w)))
        while low <= high and gcd(low, 10*j) != 1:
            low += 1
        if low <= high:
            return depth, low*u, low*v, low*w
    return None


def check(e, j, L, g, depth, k):
    E, G, Z = 10**e, 10**g, 10**k
    Q0, M = 10*E+1, 10**depth
    P, h = M//G, Q0//j
    # The common norm is integral at all three depths.
    delta = (10*E*M*Z)**2 - (M*Q0)**2 + P*P - 2*j*Q0*10**(2*depth-L)
    if reject(delta):
        return
    d = M*j
    F = 1 + h*10**L
    X = E*G*d
    A, B = 10**L*P, 10*E*G*Z
    T, beta = A*B, d*F
    S = beta**2-A**2
    J = T*T-S
    if J+d*d != 10**(2*L)*delta:
        raise ArithmeticError("norm identity")
    K = 1 + 100*X*beta*d*B//(S*A*A)
    r = isqrt(K*K*J)
    scale = 11*K*S*A*A*E*G*(1 if g else 2)
    w = E*G*X*(20 if g else 11)
    c = (K*J*d, -r*beta*d, K*T*d, r*A)
    wx, wz = scale//(11*E*G), scale//A
    depths = [(depth, 1)]
    if g < L < 2*g:
        depths.append((L-g, 10**(2*g-L)))

    def refine(V, stage=0):
        # Apply at most one more prime split before recomputing the box.
        images = [(wx*x, wz*z, w*(c[0]*x+c[1]*y+c[2]*z+c[3]*H))
                  for x, y, z, H in V]
        result = bounds(V, images, scale)
        if not result:
            return
        b, V = result
        if depth == g and b[0]:
            raise ArithmeticError("plane not obtained")
        if b[0]*(2*b[1]+1) > 500 and depth > g:
            if stage < len(factors(j)):
                p, a = sorted(factors(j), reverse=True)[stage]
                for sign in (-1, 1):
                    W = intersect(V, (0, 0, sign, 1), p**(2*a))
                    refine(W, stage+1)
                return
            level = stage - len(factors(j))
            parts = partial(e, j, g, k, delta)
            for p, a in parts:
                if p % 4 == 3 and a % 2:
                    return
            splits = [(p, a) for p, a in parts if p % 4 == 1 and Q0 % p]
            if level < len(splits):
                p, a = splits[level]
                t = root_of_unity(p**a)
                D = Q0*j

                def impose(W, s, power):
                    # M^2 times X' + s Y' in the norm identity.
                    return intersect(W, (M*M*D, M*M*D*s, P*(B+s), -P*(B+s)), power)

                for i in range(a+1):
                    W = impose(impose(V, t, p**i), -t, p**(a-i))
                    refine(W, stage+1)
                return
        for row in roots(V, b, d):
            if F*row[3] != T*row[0]+A*row[1]+row[2]:
                raise ArithmeticError("off word")
            hit = lift(row, E, G, A, B, j, d, depths)
            if hit:
                raise RuntimeError(("lift", e, j, g, k, hit))

    refine([(1, 0, -T, 0), (0, 1, -A, 0), (0, 0, F, 1)])


def scan(e, mode):
    counts = [0, 0, 0, 0]
    for j, L, g, depth, lo, hi, extra in profiles(e):
        if (mode == "near" and depth > g+1) or (mode == "far" and depth <= g+1):
            continue
        for k in range(lo, hi+1):
            counts[0 if depth > g+1 else 1 if depth > g else 2] += 1
            counts[3] += k <= extra
            check(e, j, L, g, depth, k)
    print(e, *counts, flush=True)


def verify_sieve():
    """Compare with a direct square test, including singular binary forms."""
    total = hits = 0
    for A, B, C in [(1, 0, 1), (1, 2, 1), (-1, 0, 2), (7, 9, 3),
                    (0, 10, 0), (18, 3, -7), (-2, 13, 0)]:
        for n, m in [(48, 98), (1, 33021)]:
            direct = set()
            for u in range(1, n+1):
                for v in range(-m, m+1):
                    if gcd(u, v) == 1:
                        total += 1
                        d = A*u*u+B*u*v+C*v*v
                        if d >= 0 and isqrt(d)**2 == d:
                            direct.add((u, v))
            retained = set(sieve(A, B, C, n, m))
            if not direct <= retained:
                raise ArithmeticError("sieve lost a square")
            hits += len(direct)
    print(f"Sieve retained all {hits} squares among {total} coprime pairs.")


def controls():
    verify_sieve()
    for row, depth, last in [((1001, 10517, 203, 1056453), 2, 203),
                             ((1001, 12861, 990, 1289990), 1, 99)]:
        X = (1, 0, 0, 0)
        Y = (0, 1, 0, 0)
        for V in [(X, Y, row), (X, row, Y), (row, X, Y)]:
            hits = [lift(v, 10, 100, 1000, 100000, 1, 100, [(2, 1), (1, 10)])
                    for v in roots(V, (1, 1, 1), 100)]
            if (depth, row[0], row[1], last) not in hits:
                raise ArithmeticError("missed control")
    print("Both synthetic depths recovered in all three positions.")


def main():
    mode = sys.argv[3] if len(sys.argv) == 4 else "all"
    if mode == "test":
        controls()
        return
    if len(sys.argv) not in (3, 4) or mode not in ("all", "near", "far"):
        raise SystemExit("usage: pure_plane.py start end [all|near|far|test]")
    start, end = map(int, sys.argv[1:3])
    if not 1 <= start <= end:
        raise ValueError("invalid range")
    print("e far next equal lower", flush=True)
    for e in range(start, end+1):
        scan(e, mode)


# Sage may execute the script inside sage.all.
if __name__ in ("__main__", "sage.all"):
    main()
