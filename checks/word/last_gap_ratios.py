"""Polynomial checks for proofs/word-last-gap-ratios.md.

Use Python and SymPy. These computations check the changes of variables,
including the reversal, not the height or positivity arguments.
"""

import sympy as sp


X, w, z, a, theta, L, N, U = sp.symbols("X w z a theta L N U")
P = (1 + X)**2 * w - theta * N
R = z + theta / (1 + X)  # norm divided by the first fraction
A3 = X * (1 + X) / a     # last denominator term divided by the second
word = L*X + N*w + A3*z - (X + 1 + A3)*R
linear = L*X + N*w - (1 + X)*z - theta*(1 + X/a)
sphere = 1 + w**2 + z**2 - R**2
conic = (1 + X)**2 * (1 + w**2) + theta**2 * (1 + 2*X/a) - 2*theta*(L*X + N*w)
quartic = theta**2*N**2 - (1 + X)**2 * ((1 + X)**2 + theta**2*(1 + 2*X/a) - 2*theta*L*X)


def zero(expression):
    assert sp.cancel(expression) == 0


def check_coordinates():
    zero(word - linear)
    zero(conic - (1 + X)**2 * sphere + 2*theta*linear)
    zero(P**2 - quartic - (1 + X)**2*conic)
    assert sp.Poly(quartic, X).LC() == -1
    remainder = (X*U - theta*N)**2 - quartic
    zero(remainder.subs(X, 0) - (1 + theta**2))

    reverse = {X: 1/X, w: 1/w, z: z/w, L: N, N: L, a: a/X**2, theta: theta/(X*w)}
    zero(A3.xreplace(reverse) - A3/X)
    zero(R.xreplace(reverse) - R/w)
    zero(linear.xreplace(reverse) - linear/(X*w))
    zero(sphere.xreplace(reverse) - sphere/w**2)
    zero(conic.xreplace(reverse) - conic/(X*w)**2)
    zero(linear.subs(theta, L*X) - (N*w - (1 + X)*z - L*X**2/a))
    zero((1 + X)*sphere.subs(theta, 1) - (
        (2*X + X**2)/(1 + X) + (1 + X)*w**2 - 2*z
    ))


def check_endpoint():
    B, b, x, c, l, h, v, m, t = sp.symbols("B b x c l h v m t")
    # m = 10^m2, t = 10^m3
    X0 = m*B/b
    J = B*b/(l*v)
    u = t*(m*B + b)*v/c
    zero(X0*u/v - m*l*J*u/b**2)
    zero((1 + X0)*(h/(l*c))/(x/B) - h*J*u/(t*b**2*x))


if __name__ == "__main__":
    check_coordinates()
    check_endpoint()
    print("Last gap ratios, quartic, reversed order and endpoint identities passed.")
