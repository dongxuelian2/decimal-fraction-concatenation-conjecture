"""Checks for word-newton-area.md and its four double-cover applications.

Run with Python 3 and SymPy. The finite tests check identities, the signs
of rearrangement gains, and some boundary cases of the polygon argument.
"""
from functools import cmp_to_key
from itertools import product

import sympy as sp


def det(u, v):
    return u[0]*v[1]-u[1]*v[0]


def order(u, v):
    def half(w):
        return int(w[1] < 0 or (w[1] == 0 and w[0] < 0))

    if half(u) != half(v):
        return half(u)-half(v)
    return -det(u, v)


def area(edges):
    x = y = value = 0
    for a, b in edges:
        value += x*b-y*a
        x, y = x+a, y+b
    assert (x == 0 and y == 0) or sp.expand(x) == sp.expand(y) == 0
    return value


def normals(a, b, c, u, v, w, e, f, g):
    j = a+b+c
    r, s, m = e+g+u+b+c, f+g+v+a+c, g+w+a+b
    edges = [(a, 0), (v, v), (0, c), (-s-e+f, m+f),
             (-u, 0), (-b, -b), (0, -w), (r, -s)]
    formula = (j*j+a*(f+g)+b*(e+f+2*g)+c*(e+g)
               + v*(e+f+2*g+3*j-b)+v*v
               + u*(j+b+f+g+v)+w*(j+b+e+g+v)+2*u*w)
    return edges, formula


def identity(expr):
    assert sp.cancel(expr) == 0, sp.factor(expr)


def support():
    a, b, c, u, v, w, e, f, g = sp.symbols("a b c u v w e f g")
    edges, formula = normals(a, b, c, u, v, w, e, f, g)
    identity(area(edges)-formula)
    n, i, k, l, t, v1, v2, v3 = sp.symbols("n i k l t v1 v2 v3")
    j = n-k-l
    old = ((i-l)*e + (j-n+l+t)*f + (i+j+t-n)*g + i*u+j*v+t*w
           + (j+t-v1)*a + (i+t-v2)*b + (i+j-v3)*c)
    new = (a*(n-v1)+v*n+c*(n-v3)-b*v2
           + edges[3][0]*l+edges[3][1]*t+edges[-1][0]*i+edges[-1][1]*k)
    identity(old-new)


def split():
    count = 0
    for row in product(range(2), repeat=9):
        a, b, c, u, v, w, e, f, g = row
        j = a+b+c
        if not j:
            continue
        edges, base = normals(*row)
        for x, z in product(range(-4, 5), repeat=2):
            y, t = edges[3][0]-x, edges[3][1]-z
            combined = edges[:3]+[(x, z), (y, t)]+edges[4:]
            sorted_edges = sorted((h for h in combined if h != (0, 0)),
                                  key=cmp_to_key(order))
            q = area(sorted_edges)
            l1, l3 = max(-z, -t, 0), max(x, y, 0)
            assert q >= base+max(u*l1+w*l3, abs(x*t-y*z))
            widths = (j+g+f+v+w+l1, j+g+e+u+v+l3)
            assert widths == tuple(sum(max(p[i], 0) for p in combined) for i in (1, 0))
            for h, width in zip((u, w), widths):
                if h <= width:
                    assert q >= j*j+h*h
                    if q == j*j+h*h and h:
                        assert h == width and h >= j and b == v == 0
            count += 1
    return count


def local_orders():
    # Local estimates of word-branch-jets, in the chart v = u w.
    for a, g, extra in product(range(1, 33), range(1, 33), range(16)):
        k = 2*a+g+extra
        du, dw = k-a-g, k-2*a
        assert 3*a+2*dw < 2*k
        assert 3*a+du < 2*k
        assert 3*a+du+dw < 2*k
        if 2*g > a:
            assert 3*a+2*du < 2*k
        else:
            assert 3*g < min(4*g, a+2*g, 2*a)
            assert 3*a+3*g < 2*k


def triangle_tests():
    total = 0
    for n in range(6, 34, 2):
        for l, t, j in product(range(1, n), repeat=3):
            assert l*t+(n-l)*j-j*t >= n-1
            total += 1
        for p in range(1, n//2):
            q = n//2-p
            for l, t in product(range(0, 2*p+1, 2), range(2*q+1)):
                if p*t-q*l == 1 and min(p, q) == 1:
                    assert (p == 1 and (l, t) == (0, 1)
                            or q == 1 and (l, t) == (p-1, 1))
    return total


def norm_identities():
    r, s, w, b, t = sp.symbols("r s w b t")
    # Norm of t^2 - t b x + w^2 x^2, with x^2 = r x - s.
    m, n = t**2-s*w**2, r*w**2-t*b
    T = t**2+s*w**2-r*t*b/2
    identity(m*m+r*m*n+s*n*n-T*T-t*t*(r*r-4*s)*(w*w-b*b/4))

    z, c, q, d, a0 = sp.symbols("z c q d a0")
    R, S = q*(1+z), d-q*z
    b1 = 2*c*(1+1/q)-q*a0
    a1 = b1/2+c*(1+d/q)
    A = a0+a1*z+c*z*z
    B = -q*a0/2+b1*z+2*c*z*z
    W = ((a1+2*c/q)*z+c*z*z)**2-A**2
    constant = sp.expand(B**2+S*W)
    linear = sp.expand(R*W-2*A*B)
    U = a0*q**2-2*c*(d+q)
    identity(constant.coeff(z, 1)-a0*(1+q+d)*U/q)
    identity(constant.coeff(z, 2)+2*c*(1+q+d)*(U-2*c)/q**2)
    for i in (3, 4, 5):
        identity(constant.coeff(z, i))
        identity(linear.coeff(z, i))


def short_triangles():
    z, x, H, I, q, d = sp.symbols("z x H I q d")
    t = 1+z
    A, M = z*z-2*t*t, q*(2*z+1)
    b, S = -2*M, d-q*z
    a = -M*M+4*S*(2*z+1)
    identity(2*A*M-q*(z**4-A*A)+z*z*b)
    identity(t*t*M*M+S*(z**4-A*A)+t*t*a)
    identity(b*b+4*a-16*S*(2*z+1))

    B = (I+2*H+4)-(4*H+2)*x
    C = -B/2-H*(x+1)**2
    A = sp.expand(-C*C+H*x*x*(H*x*x-2*x+I))
    assert sp.degree(A, x) == 2
    identity(A.coeff(x, 2)+(2*H+1)**2)
    identity(B**2+4*A+4*H*((4*H+2*I+6)*x+3*H+I+4))


def parallelograms():
    z, c, q, x, s, l, H = sp.symbols("z c q x s l H")
    w = z**2*(3*c/2+c*z)
    identity((c-w)**2-w*w-c*c*(1+z)**2*(1-2*z))
    w = z*(c*(2+1/q)+c*z)
    A = w-2*c*(1+z)**2
    M = q*c-2*c*z
    identity((1+z)**2*(M*M-q*q*c*c)+q*z*(A*A-w*w))
    b = sp.expand(q*(w*w-A*A)-2*A*M)
    identity(b.coeff(z, 1)+2*c*c*(2*q+3))
    assert sp.degree(b, z) == 2

    W = l*(x+s+2)/(2*H*(1+s)**2)
    identity(2*H*W*(x-s)+l-l*(x+1)**2/(1+s)**2)


if __name__ == "__main__":
    support()
    local_orders()
    n = split()
    m = triangle_tests()
    norm_identities()
    short_triangles()
    parallelograms()
    print(f"{n} split polygons, {m} side triples and all coefficient identities passed.")
