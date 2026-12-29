"""Exact auxiliary polynomials for proofs/a1-effective-signs.md.

Run with Python 3.10 or later. No external packages or precomputed roots.
The upper endpoints for g/k are in thousandths. The other entries are
the orders a, b and f in the proof.
"""
from fractions import Fraction as Q
from math import comb, floor, lcm

WINDOWS = (
    (2317, 1, 5, 4), (2794, 2, 4, 4), (3120, 2, 6, 2),
    (3319, 4, 7, 4), (3891, 4, 7, 4), (4295, 4, 8, 6),
    (4644, 5, 9, 6), (4980, 5, 10, 6), (5494, 5, 10, 6),
    (5998, 6, 12, 6), (6193, 7, 12, 8), (6386, 7, 12, 8),
    (6542, 7, 13, 8), (6641, 7, 14, 8), (7392, 7, 14, 8),
    (7741, 8, 15, 8), (7998, 8, 16, 8), (8302, 9, 17, 10),
    (8605, 8, 17, 10), (9290, 9, 18, 10), (9639, 10, 19, 10),
    (9963, 10, 20, 10), (10489, 10, 20, 12), (11188, 11, 22, 12),
    (11537, 12, 23, 12), (11624, 12, 24, 12), (11998, 12, 24, 12),
    (12387, 13, 24, 14), (12736, 13, 25, 14), (13085, 13, 26, 14),
    (13285, 14, 27, 14), (13870, 14, 27, 14), (14634, 15, 29, 16),
    (14946, 15, 30, 16), (15483, 15, 30, 16), (15998, 16, 32, 16),
    (16532, 17, 33, 18), (17381, 17, 34, 18), (17731, 18, 35, 18),
    (17998, 18, 36, 18), (18860, 19, 37, 20), (19629, 20, 39, 20),
    (19998, 20, 40, 20), (20478, 20, 40, 22), (21177, 21, 42, 22),
    (21527, 22, 43, 22), (21998, 22, 44, 22), (22726, 23, 45, 24),
    (23075, 23, 46, 24), (23251, 24, 47, 24), (23850, 24, 47, 24),
    (24624, 25, 49, 26), (25000, 25, 50, 26),
)
MARGIN = Q(1, 1000)


def require(condition):
    if not condition:
        raise ArithmeticError("invalid certificate")


def solve(rows, index):
    """Sparse elimination. Fix one coefficient to 1 and the free ones to 0."""
    pivots = {}
    for equation in rows + [{index: Q(1), -1: Q(-1)}]:
        row = equation.copy()
        while row:
            k = max(row)
            require(k >= 0)
            c = row[k]
            if k not in pivots:
                pivots[k] = {i: v/c for i, v in row.items()}
                break
            for i, x in pivots[k].items():
                v = row.get(i, 0) - c*x
                if v:
                    row[i] = v
                else:
                    row.pop(i, None)
    result = {-1: Q(1)}
    for k in sorted(pivots):
        result[k] = -sum(v*result.get(i, 0) for i, v in pivots[k].items())
    require(result[index] == 1)
    for equation in rows:
        require(sum(v*result.get(i, 0) for i, v in equation.items()) == 0)
    return result


def coefficients(n):
    # The coefficients of z^(-2i) in z/a(z) and a(z)/z, a(z)=sqrt(z^2-1).
    w = [Q(comb(2*i, i), 4**i) for i in range(n)]
    s = [x/(1-2*i) for i, x in enumerate(w)]
    t = [x + (w[i-1]/2 if i else 0) for i, x in enumerate(s)]
    return w, s, t


def certificate(lo, hi, a, b, f):
    require(2 <= lo < hi <= 25 and 1 <= a <= f and b >= 1)
    require(f <= lo-MARGIN or f >= hi+MARGIN)

    def weight(x):
        return (30103*min(x, f) + 69897*min(3*x, 2*x+a, x+b))/100000

    d0, d1, d2, d3 = [
        floor(min(weight(x)-i*x for x in (lo, hi))-MARGIN) for i in range(4)
    ]
    m = d0-1
    require(0 <= m <= 60 and d3 >= -20 and d1 >= 0 and d2 >= -1)
    for x in (lo, hi):
        require(max(3*x+d3, 2*x+d2, x+d1, m+1) <= weight(x)-MARGIN)

    # F, H, E are even. J and K are odd and may have degree m+1.
    names = [(name, j) for name in "FHEJK"
             for j in range(int(name in "JK"), m+1+int(name in "JK"), 2)
             if name != "F" or j >= f]
    n = len(names)
    cols = {key: i for i, key in enumerate(names)}
    w, s, t = coefficients(100)
    unit = [Q(1)] + [Q(0)]*99
    rows = []

    def vanish(start, stop, *products):
        # Coefficients of z^j from start through stop, inclusive.
        # Each product is a name, a shift, a power series and a sign.
        for j in range(start, stop+1):
            row = {}
            for name, shift, series, sign in products:
                for r in range(max(0, (shift-j+1)//2), len(series)):
                    power = j-shift+2*r
                    if power > m+1:
                        break
                    key = (name, power)
                    if key in cols and series[r]:
                        i = cols[key]
                        row[i] = row.get(i, 0) + sign*series[r]
            if row:
                rows.append({i: v for i, v in row.items() if v})

    vanish(0, a-1, ("K", 0, unit, 1), ("H", 1, unit, -1))
    vanish(0, b-1, ("J", 0, unit, 1), ("F", 1, unit, -1))
    vanish(d3+1, m+1, ("E", 1, s, 1), ("K", 0, unit, 1))
    vanish(d2+1, m+1, ("H", 1, s, 1), ("E", 1, unit, 1), ("J", 0, unit, 1))
    vanish(d1+1, m+1, ("F", 1, s, 1), ("H", 1, unit, 1), ("E", 1, t, 1))
    vanish(d2+1, a-1, ("E", 0, unit, 1))
    vanish(d1+1, b-1, ("H", 0, unit, 1))
    vanish(d1+1, b-1, ("E", 0, w, 1))

    lead = ("F", f) if f < lo else ("H", 0)
    result = solve(rows, cols[lead])
    den = lcm(*(value.denominator for value in result.values()))
    integers = [int(den*result.get(i, 0)) for i in range(n)]
    size = max(den, *map(abs, integers))
    require(size < 10**60)
    return n, len(rows), size


def main():
    require(5**100000 > 10**69897)
    lo = Q(2)
    counts = []
    for end, a, b, f in WINDOWS:
        hi = Q(end, 1000)
        counts.append(certificate(lo, hi, a, b, f))
        lo = hi
    require(lo == 25)
    print(len(counts), "closed intervals covering [2, 25]")
    print(sum(n for n, _, _ in counts), "columns and",
          sum(r for _, r, _ in counts), "homogeneous rows")
    print("Largest cleared coefficient or denominator has",
          len(str(max(s for _, _, s in counts))), "decimal digits")


if __name__ == "__main__":
    main()
