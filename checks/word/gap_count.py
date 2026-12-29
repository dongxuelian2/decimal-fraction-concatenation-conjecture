"""Verify the certificates in word-gap-count.md and identities in word-sextic-count.md."""

from itertools import combinations, product
from math import gcd
from pathlib import Path
import re

import sympy as sp


def weights():
    proof = Path(__file__).resolve().parents[2] / "proofs/word-gap-count.md"
    table = proof.read_text(encoding="utf8").split("<!-- gap-count-certificate -->")[1]
    rows = table.split("~~~")[1].splitlines()[2:]
    assert [row.split()[0] for row in rows] == [f"{i:03b}" for i in range(8)]

    var = sp.symbols("c s1 si sl p t z a b r j k R")
    c, s1, si, sl, p, t, z, a, b, r, j, k, R = var
    s, v, u = s1+si+sl, a+b+r, p+t+z
    m1, mi, ml = c+s1+p+b+r, c+si+t+a+r, c+sl+z+a+b
    M = m1+mi+ml
    assert sp.expand(M-3*c-s-u-2*v) == 0
    q, rho = c+s+u+v, M-c-u
    N1, Ni, Nl = m1+R-k-j, mi+k-R-j, ml+R-j
    W = c+v+z+N1+Ni
    bounds = dict(A=c+v+t+z, B=c+v+p+z, C=c+v+p+t, Q=M-c-s1-2*p,
                  L=c+v+p+rho, H=c+v+z+rho, Z=c+N1+Ni+Nl+(M+m1)/18)
    assert sp.expand(2*bounds["B"] + 2*bounds["C"] + bounds["Q"]
                     - 3*M+3*c+2*s+s1) == 0
    cells = 0
    for row in rows:
        bits, *entries = row.split()
        assert len(entries) == 3
        sign, last, pair = map(int, bits)
        F = k-R if sign else R-k
        g = q-r+2*F-j-R
        E = ml-sl if last else mi-(0 if sign else F)-2*si-sl-N1
        b0 = r+c+v+j-F-(sl if last else si)
        terms = (0, (p+t+g-z-r-v-E)/3, (p+t-b0)/2)
        bounds.update(S=c+v+N1+Ni+(p+t-2*r if pair else 0),
                      u=N1, w=Ni, g=g, h=2*R-k)
        for term, entry in zip(terms, entries):
            bounds["P"] = W+term
            assert re.fullmatch(r"(?:[1-9][0-9]*[A-Za-z])+", entry)
            coeff = [(int(d), code) for d, code in re.findall(r"(\d+)([A-Za-z])", entry)]
            total = sum(d for d, code in coeff if code.isupper())
            assert total > 0
            slack = total*(7*M/8-j)-sum(d*bounds[code] for d, code in coeff)
            test = sp.Poly(slack, *var, domain=sp.QQ)
            assert test.total_degree() <= 1 and min(test.coeffs()) >= 0, (bits, entry, slack)
            cells += 1
    return cells


def sextic():
    t, M, c, m, k = sp.symbols("t M c m k")
    N = (t+2)*(t+1)/2
    D = N.subs(t, t-6)
    assert sp.expand(N-D-6*t+9) == 0
    h = N-D
    assert sp.expand(h*(h-1)/2).coeff(t, 2) == 18
    estimate = (t*N-(t-6)*D)*(M-3*c)/3-D*2*(2*M-m+k-3*c)
    assert sp.expand(estimate).coeff(t, 2) == M+m-k-6*c

    x, y, z, a, b, d, T, U, alpha = sp.symbols("x y z a b d T U alpha")
    F = sp.Poly((alpha*x*y*z)**2 - (T*x+U*y+z)**2 *
                ((a*y*z)**2 + (b*x*z)**2 + (d*x*y)**2), x, y, z)
    assert F.coeff_monomial(y**2*z**4) == -a**2
    assert F.coeff_monomial(x**4*y**2) == -T**2*d**2
    assert F.coeff_monomial(x**4*z**2) == -T**2*b**2


def minors():
    # Orthogonal bases with a primitive left block of rows. Check the
    # signs as well as the common multiplier after nonsingular row changes.
    tests = 0
    for d, h in product(range(1, 5), repeat=2):
        B = sp.Matrix(d, h, lambda i, j: (i+1)**j+2*i-3*j)
        A = sp.eye(d).row_join(B)
        change = sp.Matrix(h, h, lambda i, j: 3*(i == j) + (i+1)*(j+1))
        E = change * (-B.T).row_join(sp.eye(h))
        assert E*A.T == sp.zeros(h, d)
        mult = change.det()
        common = 0
        for I in combinations(range(h+d), d):
            J = [j for j in range(h+d) if j not in I]
            val = E[:, J].det()
            sign = (-1)**(sum(I)-d*(d-1)//2)
            assert val == sign*mult*A[:, list(I)].det()
            common = gcd(common, val)
            tests += 1
        assert common == abs(mult)
    return tests


def planes():
    H, Z1, Zi, Zl = sp.symbols("H Z1 Zi Zl")
    assert sp.expand((H-Zl-Zi)**2+Z1**2 - 2*(H-Zi)*(H-Zl)
                     + H**2-Z1**2-Zi**2-Zl**2) == 0
    x, y, A, D, L, m, v, B, U, V, e, f = sp.symbols("x y A D L m v B U V e f")
    gap = v*(m-A*x-D*y)/L
    word = U*x+V*y+B
    # The right sides in (15) are evaluations at a zero coordinate
    # on the line word = 0, after clearing denominators.
    X = v**2*(V*m+D*B)**2-L**2*e**2*B**2
    Y = v**2*(U*m+A*B)**2-L**2*f**2*B**2
    assert sp.cancel((gap**2-(e*y)**2).subs({x: 0, y: -B/V})*(L*V)**2-X) == 0
    assert sp.cancel((gap**2-(f*x)**2).subs({y: 0, x: -B/U})*(L*U)**2-Y) == 0
    for eps, eta in product((-1, 1), repeat=2):
        theta = v*m/(L*B)
        coeff = {A: -L*(eta*f+theta*U)/v, D: -L*(eps*e+theta*V)/v}
        assert sp.cancel(X.subs(coeff)) == sp.cancel(Y.subs(coeff)) == 0
        assert sp.cancel(gap.subs(coeff)-eps*e*y-eta*f*x-theta*word) == 0
        assert sp.expand((eps*Z1+eta*Zi)**2 - Z1**2 - Zi**2 - 2*eps*eta*Z1*Zi) == 0


if __name__ == "__main__":
    sextic()
    planes()
    print(f"{weights()} weight certificates, {minors()} complementary minors, "
          "sextic and plane identities passed.")
