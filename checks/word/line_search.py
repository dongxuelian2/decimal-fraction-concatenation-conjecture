"""Exact search at fixed b1 b2 b3 n1 n2 n3. See proofs/word-line-search.md.

Run without arguments for algebraic and local coverage checks. With six
arguments print all projective solutions and their multiplier conditions.
The factorization of the scaled determinant can be expensive.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, isqrt, lcm, prod
import sys

from sympy import factorint, sqrt_mod


AXES = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]


def add(x, k, y):
    return tuple(u + k*v for u, v in zip(x, y))


def mul(k, x):
    return tuple(k*u for u in x)


def dot(x, y):
    return sum(u*v for u, v in zip(x, y))


def evaluate(matrix, x):
    return tuple(dot(row, x) for row in matrix)


def pair(matrix, x, y):
    return dot(x, evaluate(matrix, y))


def cross(x, y):
    return tuple(x[i]*y[j] - x[j]*y[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def det(matrix):
    return dot(matrix[0], cross(matrix[1], matrix[2]))


def order(x, p):
    if not x:
        return float("inf")
    n, d = x.numerator, x.denominator
    t = 0
    while n % p == 0:
        t += 1
        n //= p
    while d % p == 0:
        t -= 1
        d //= p
    return t


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def blocks(matrix, p):
    """Orthogonal splitting by completing squares over Z_(p).

    Return (depth, matrix at that depth, list of coordinate forms) per block.
    """
    g = [list(map(F, row)) for row in matrix]
    forms = AXES.copy()
    result = []
    while forms:
        indices = range(len(forms))
        depth, i, j = min((order(g[i][j], p), i, j) for i in indices for j in indices)
        pivot = next((k for k in indices if order(g[k][k], p) == depth), None)
        if pivot is None and p != 2:
            # Replace basis vector i by e_i + e_j.
            forms[j] = add(forms[j], -1, forms[i])
            g[i] = list(add(g[i], 1, g[j]))
            for row in g:
                row[i] += row[j]
            pivot = i
        chosen = [pivot] if pivot is not None else [i, j]
        rest = [k for k in indices if k not in chosen]
        size = range(len(chosen))
        block = [[g[i][j] for j in chosen] for i in chosen]
        if len(chosen) == 1:
            inv = [[1/block[0][0]]]
        else:
            (a, b), (_, c) = block
            d = a*c - b*b
            inv = [[c/d, -b/d], [-b/d, a/d]]
        shifts = [[sum(inv[i][j]*g[chosen[j]][k] for j in size)
                   for k in rest] for i in size]
        local = []
        for i in size:
            x = forms[chosen[i]]
            for k, t in zip(rest, shifts[i]):
                x = add(x, t, forms[k])
            local.append(x)
        result.append((depth, block, local))
        g = [[g[i][j] - sum(g[i][chosen[k]]*shifts[k][l] for k in size)
              for l, j in enumerate(rest)] for i in rest]
        forms = [forms[k] for k in rest]
    return result


def binary_two(block, depth, forms, length):
    """Conditions for a binary 2-adic block, after removing its depth."""
    if length <= 1:
        return [[]]
    length -= 1
    x, y = forms
    m = 2**length
    a = residue(block[0][0]/2**(depth+1), m)
    b = residue(block[0][1]/2**depth, m)
    c = residue(block[1][1]/2**(depth+1), m)
    assert b % 2
    if a % 2 and c % 2:
        return [[(x, (length+1)//2), (y, (length+1)//2)]]
    if c % 2:
        a, c, x, y = c, a, y, x
    if a % 2 == 0:
        y = add(y, -1, x)
        a, b = a+b+c, b+2*c
    roots = []
    for r in (0, 1):
        for e in range(1, length):
            if (a*r*r+b*r+c) % 2**(e+1):
                r += 2**e
        assert (a*r*r+b*r+c) % m == 0
        roots.append(add(x, -r, y))
    return [[(roots[0], t), (roots[1], length-t)] for t in range(length+1)]


def local_choices(matrix, p):
    """Each list of (form, exponent) pairs specifies one submodule."""
    split = blocks(matrix, p)
    c = split[-1][0]
    a, first, (x, *rest) = split[0]
    if a == c:
        return [[]]
    if rest:
        return binary_two(first, a, [x, *rest], c-a)
    b, second, (y, *rest) = split[1]
    if rest or (b-a) % 2:
        return [[(x, (c-a+1)//2), (y, (c-b+1)//2)]]
    s, length = (b-a)//2, c-b
    if not length:
        return [[(x, s)]]
    d = -second[0][0]/(first[0][0]*p**(b-a))
    modulus = p**max(length, 3 if p == 2 else 1)
    root = sqrt_mod(residue(d, modulus), modulus)
    if root is None:
        h = max(0, (length+1)//2 - (p == 2))
        return [[(x, s+h), (y, h)]]
    r = p**s * int(root)
    return [[(x, s), (add(x, r, y), s+t), (add(x, -r, y), s+length-t)]
            for t in range(length+1)]


def intersect(basis, p, conditions):
    basis = list(basis)
    for form, exponent in conditions:
        if not exponent:
            continue
        m = p**exponent
        residues = [residue(dot(form, row), m) for row in basis]
        d, k = min((gcd(m, r), k) for k, r in enumerate(residues))
        if d == m:
            continue
        step = m//d
        inv = pow(residues[k]//d, -1, step)
        for j, r in enumerate(residues):
            if j != k:
                t = r//d * inv % step
                basis[j] = add(basis[j], -t, basis[k])
        basis[k] = mul(step, basis[k])
    return basis


def lattices(matrix):
    data = [(int(p), local_choices(matrix, int(p))) for p in factorint(det(matrix))]
    for choice in product(*(options for p, options in data)):
        basis = AXES
        for (p, _), conditions in zip(data, choice):
            basis = intersect(basis, p, conditions)
        yield basis


def thin_box(t, beta, b, excess, sign):
    """Return integral rows of T with a common denominator, using intervals."""
    i, j = (1, 2) if excess[1] >= excess[2] else (2, 1)
    h = F(10)**excess[i]
    u = F(10)**excess[j]
    lam2 = t[0]**2 + t[i]**2 - beta**2
    delta = lam2 + t[j]**2
    if lam2 <= 0:
        raise ValueError("invalid plane for this test")
    scale = 16
    while True:
        lam = F(isqrt(lam2*scale**2), scale)
        rad = F(isqrt(delta*scale**2), scale)
        dx = F(1, scale)
        mu = beta*t[j]/(lam+dx)
        lower = 2048*min(delta*u*u/((lam+dx)*h), rad*u)
        upper = 2048*min(delta*u*u/(lam*h), (rad+dx)*u)
        if 20*h*dx + 10*u*(beta*t[j]/lam-mu) + upper-lower <= lower/4:
            break
        scale *= scale
    R = tuple(F(t[k], b[k]*beta) for k in range(3))
    rj = mul(F(1, b[j]), AXES[j])
    e = add(mul(F(t[0], b[i]), AXES[i]), -F(t[i], b[0]), AXES[0])
    L = add(add(mul(sign, e), -lam, R), -mu, rj)
    rows = [mul(1/(20*h), R), mul(1/(10*u), rj), mul(1/lower, L)]
    s = lcm(*(x.denominator for row in rows for x in row))
    return [tuple(int(x*s) for x in row) for row in rows], s


def reduce_basis(basis, T):
    """Integer reductions with delta=3/4, keeping the original vectors."""
    v = list(basis)
    a = [evaluate(T, x) for x in v]

    def swap(i, j):
        v[i], v[j] = v[j], v[i]
        a[i], a[j] = a[j], a[i]

    def subtract(i, j, num, den):
        k = (2*num+den)//(2*den)
        v[i] = add(v[i], -k, v[j])
        a[i] = add(a[i], -k, a[j])

    while True:
        g = dot(a[0], a[0])
        subtract(1, 0, dot(a[0], a[1]), g)
        h = dot(a[1], a[1])
        if h < g:
            swap(0, 1)
            continue
        f = dot(a[0], a[1])
        k = g*h-f*f
        subtract(2, 1, g*dot(a[1], a[2])-f*dot(a[0], a[2]), k)
        subtract(2, 0, dot(a[0], a[2]), g)
        if 4*(g*dot(a[2], a[2])-dot(a[0], a[2])**2) >= 3*k:
            return v, a
        swap(1, 2)


def directions(matrix, basis, T, scale, small):
    """A single candidate in the thin regime, finite fallback otherwise."""
    v, a = reduce_basis(basis, T)
    if dot(a[0], a[0]) > 36*scale**2:
        return
    if small:
        yield v[0]
        return
    # For smaller inputs use inverse columns and the radius 5/4 in T.
    d = abs(det(a))
    bounds = [5*scale*sum(map(abs, cross(a[i-2], a[i-1])))//(4*d)
              for i in range(3)]
    (h, x), (k, y), (_, z) = sorted(zip(bounds, v))
    leading = pair(matrix, z, z)
    if not leading:
        yield z
    if k == 0:
        return
    for i in range(h+1):
        for j in (range(-k, k+1) if i else (1,)):
            w = add(mul(i, x), j, y)
            linear = 2*pair(matrix, w, z)
            const = pair(matrix, w, w)
            if not leading:
                if linear:
                    yield add(mul(linear, w), -const, z)
                elif not const:
                    raise ArithmeticError("isotropic plane")
                continue
            disc = linear**2 - 4*leading*const
            if disc >= 0 and isqrt(disc)**2 == disc:
                for r in {isqrt(disc), -isqrt(disc)}:
                    yield add(mul(2*leading, w), -linear+r, z)


def scaled_matrix(t, b, beta):
    prod_b = prod(b)
    return [[(prod_b//b[i])*(prod_b//b[j])*(t[i]*t[j]-(i == j)*beta**2)
             for j in range(3)] for i in range(3)]


def content(t, b, delta):
    return gcd(*(b[i]*b[j]*(t[i]*t[j]-(i == j)*delta)
                 for i in range(3) for j in range(3)))


def decimal_filter(b, beta, n3, A):
    for p in (2, 5):
        a, middle, c = (order(x, p) for x in b)
        if order(A, p) > 2*(a+middle+n3):
            if (order(beta, p) != c or 2*(c-middle) != n3
                    or order(beta**2-b[2]**2, p) != 2*(middle+n3)):
                return False
    return True


def search(b, n):
    if min(*b, *n) <= 0:
        raise ValueError("all inputs must be positive")
    m = tuple(len(str(x)) for x in b)
    excess = tuple(x-y for x, y in zip(n, m))
    if sum(excess[1:]) < 1:
        raise ValueError("need n2+n3 > m2+m3")
    if (max(n) > 6*max(m)+4 or min(m[2], n[2]) > 6*sum(m[:2])+3
            or not -1 <= excess[0]+min(excess[1:]) <= 2):
        return set()
    beta = int("".join(map(str, b)))
    t = (b[0]*10**sum(n[1:]), b[1]*10**n[2], b[2])
    delta = dot(t, t)-beta**2
    A = content(t, b, delta)
    if not decimal_filter(b, beta, n[2], A):
        return set()
    matrix = scaled_matrix(t, b, beta)
    exponent = sum(m)+max(excess[1:])-6
    small = exponent >= 0 and A <= 10**(2*exponent)
    return recover(matrix, t, b, n, beta, excess, small)


def recover(matrix, t, b, n, beta, excess, small):
    boxes = [thin_box(t, beta, b, excess, sign) for sign in (-1, 1)]
    result = set()
    q = lcm(*b)
    for basis in lattices(matrix):
        for T, scale in boxes:
            for x in directions(matrix, basis, T, scale, small):
                if small and pair(matrix, x, x):
                    raise ArithmeticError("a short lattice vector is not a zero")
                if x[0] < 0:
                    x = mul(-1, x)
                if min(x) <= 0 or pair(matrix, x, x):
                    continue
                w = tuple(z//gcd(*x) for z in x)
                if any(gcd(z, d) != 1 for z, d in zip(w, b)):
                    continue
                low = max(ceil(F(10**(k-1), z)) for k, z in zip(n, w))
                high = min((10**k-1)//z for k, z in zip(n, w))
                while low <= high and gcd(low, q) != 1:
                    low += 1
                if low <= high:
                    result.add((w, low, high, q))
    return result


def self_test():
    # Check the decomposition, local coverage and the lower bound on
    # whole lattices. Include split and nonsplit even binary blocks.
    matrices = [
        [[1, 0, 0], [0, -1, 0], [0, 0, 32]],
        [[0, 1, 0], [1, 0, 0], [0, 0, 64]],
        [[2, 1, 0], [1, 2, 0], [0, 0, 16]],
        [[2, 3, 2], [3, 4, 1], [2, 1, 14]],
        [[1, 2, 0], [2, 4, 2], [0, 2, 4]],
        [[1, 0, 0], [0, -4, 0], [0, 0, 64]],
        [[2, 0, 0], [0, -1, 0], [0, 0, 32]],
        [[1, 0, 0], [0, 1, 0], [0, 0, 125]],
        [[0, 1, 1], [1, 0, 1], [1, 1, 29]],
        [[1, 0, 0], [0, -3, 0], [0, 0, 27]],
        [[1, 0, 0], [0, -9, 0], [0, 0, 243]],
    ]
    cases = 0
    for matrix in matrices:
        assert det(matrix)
        for prime in factorint(abs(det(matrix))):
            p = int(prime)
            parts = blocks(matrix, p)
            c = parts[-1][0]
            choices = local_choices(matrix, p)
            assert len(choices) <= 1 + order(det(matrix), p)
            for conditions in choices:
                basis = intersect(AXES, p, conditions)
                assert det(basis)
                for x in basis:
                    assert all(order(dot(form, x), p) >= k for form, k in conditions)
                    for y in basis:
                        assert order(pair(matrix, x, y), p) >= c-2*(p == 2)
            for x in product(range(-5, 6), repeat=3):
                val = pair(matrix, x, x)
                assert val == sum(pair(block, evaluate(forms, x), evaluate(forms, x))
                                  for _, block, forms in parts)
                if val % p**c == 0:
                    assert any(all(order(dot(form, x), p) >= k for form, k in cond)
                               for cond in choices)
                cases += 1
    print(f"Local conditions and quadratic identities passed on {cases} vectors.")

    # Synthetic planes. Only beta is changed. The known points are not
    # decimal lifts, since these beta values are not the denominator words.
    for b, x, beta, small in [((3, 1, 2), (1, 19, 35), 462, False),
                              ((3, 3, 3), (8, 44, 5), 563, False),
                              ((1, 1, 1), (12, 2951, 108), 41636, True),
                              ((1, 1, 1), (2, 102, 1299), 16133, True)]:
        n = tuple(len(str(z)) for z in x)
        s = tuple(k-1 for k in n)
        t = (b[0]*10**sum(n[1:]), b[1]*10**n[2], b[2])
        matrix = scaled_matrix(t, b, beta)
        assert not pair(matrix, x, x)
        assert det(matrix) == (dot(t, t)-beta**2)*(beta*prod(b))**4
        assert t[0] > 5*beta
        if small:
            assert content(t, b, dot(t, t)-beta**2) <= 10**(2*(max(s)-3))
        lines = recover(matrix, t, b, n, beta, s, small)
        assert any(w == x and lo == 1 for w, lo, hi, q in lines)
    print("Four synthetic positive controls passed, including both thin boxes.")
    for b, n in [((1, 1, 1), (1, 1, 2)), ((3, 1, 2), (1, 2, 2)),
                 ((11, 21, 43), (2, 3, 2)), ((13, 33, 11), (2, 2, 3))]:
        assert not search(b, n)
    print("Fixed-length DD and A1 samples passed.")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        self_test()
    elif len(sys.argv) == 7:
        args = tuple(map(int, sys.argv[1:]))
        hits = search(args[:3], args[3:])
        for w, lo, hi, q in sorted(hits):
            print(f"{w} times t with {lo} <= t <= {hi} and gcd(t, {q}) = 1")
        print(f"{len(hits)} directions")
    else:
        sys.exit("usage: line_search.py [b1 b2 b3 n1 n2 n3]")
