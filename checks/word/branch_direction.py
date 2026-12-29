"""Integer checks for the actual edge direction in the double-cover test."""

from math import gcd
from random import Random


def width(normals, i, k):
    return sum(max(i*y-k*x, 0) for x, y in normals)


def directions():
    rng = Random(1331)
    cases = 0
    for a in range(1, 10):
        for b in range(11):
            for c in range(1, 10):
                for mode in range(3):
                    u, v, w, G, e = [rng.randrange(7) if mode else 0 for _ in range(5)]
                    T, J = a+c, a+b+c
                    r, s, l = b+c+e+G+u, T+e+G+v, b+a+e+G+w
                    vectors = [(a, 0), (v, v), (0, c), (-s, l), (-u, 0),
                               (-b, -b), (0, -w), (r, -s)]
                    assert sum(x for x, _ in vectors) == sum(y for _, y in vectors) == 0
                    assert width(vectors, 1, 0) == J+e+G+v+w
                    assert width(vectors, 0, 1) == J+e+G+v+u
                    n = width(vectors, 1, -1)
                    assert n >= max(T+2*v, 2*b+u+w) and 3*n >= 2*J
                    for i in range(1, 9):
                        for k in range(-8, 9):
                            if not k or gcd(i, k) != 1 or (i, k) == (1, -1):
                                continue
                            cases += 1
                            assert width(vectors, i, k) > J
    print(f"{cases} primitive directions outside the axes and the allowed diagonal.")


def columns():
    cases = nonempty = 0
    for a in range(1, 11):
        for b in range(11):
            for c in range(1, 11):
                T = a+c
                for h in range(3, 33):
                    for p in range(1, h+5):
                        lo = p if b else -(c*p//T)
                        hi = ((a+b)*h-T*p)//(a+b)
                        cases += 1
                        assert hi-lo < h-p
                        nonempty += hi >= lo
    print(f"{cases} columns, {nonempty} nonempty, all too short for the required order.")


if __name__ == "__main__":
    directions()
    columns()
