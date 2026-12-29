"""Check the two quotient identities and the joint count in word-integral-count.md."""

from itertools import product
from pathlib import Path
import re

import sympy as sp


def forms(case, unit):
    # Evaluate on 180 times a coordinate vector to avoid rational rounding.
    sign, last, pair, plane, small, positive, decimal = case
    c, s1, si, sl, p, t, z, a, b, r, j, k, R, w = (
        180 * (idx == unit) for idx in range(14)
    )
    m1, mi, ml = c+s1+p+b+r, c+si+t+a+r, c+sl+z+a+b
    s, v, u = s1+si+sl, a+b+r, p+t+z
    M = m1+mi+ml
    assert M == 3*c+s+u+2*v
    q, rho = c+s+u+v, M-c-u
    N1, Ni, Nl = m1+R-k-j, mi+k-R-j, ml+R-j
    F = k-R if sign else R-k
    m3, s3 = (ml, sl) if last else (mi, si)
    short = m3 if last or sign else m3-F
    g = q-r+2*F-j-R
    e = ml-3*sl-si-s1-w if last else 0
    E = ml-sl+e if last else short-2*si-sl-w
    cutoff = 3*r+c+v+j-F-s3
    terms = (0, (p+t+g-z-r-v-E)//3, (p+t-cutoff)//2)
    bounds = dict(A=c+v+t+z, B=c+v+p+z, C=c+v+p+t, Q=M-c-s1-2*p,
                  L=c+a+p+rho, H=c+r+z+rho)
    bounds.update(X=bounds["L"]-s3+s1, Y=bounds["H"]-s3+s1,
                  F=bounds["Q"]-(s3 if decimal else 3*m3//10))
    if small:
        bounds.update(I=c+v)
    else:
        bounds.update(I=c+v-r+p+t, J=c+v-a+t+z, K=c+v-b+p+z)
        first = bounds["I"]+bounds["J"]+bounds["K"]
        second = bounds["L"]+bounds["H"]+(c+b+t+rho)
        assert 5*first + 2*second == 12*M-3*c-6*s
    bounds.update(Z=c+N1+Ni+Nl-w+((M-R+j-10*c-4*v)//18 if positive else 0),
                  S=c+v+N1+Ni-w+(p+t-2*r-e if pair else 0),
                  P=c+v+z+N1+Ni-w+terms[plane],
                  u=N1, w=Ni, g=g, f=w-3*short//20+s3//2+si+sl)
    if last:
        bounds.update(l=g-ml+sl)
    return {letter: (17*M//20-j if letter.isupper() else 0)-value
            for letter, value in bounds.items()}


def weights():
    proof = Path(__file__).resolve().parents[2] / "proofs/word-integral-count.md"
    table = proof.read_text(encoding="utf8").split("<!-- integral-certificate -->")[1]
    strings = table.split("~~~")[1].split()[1:]
    certs = []
    for entry in strings:
        assert re.fullmatch(r"(?:[1-9][0-9]*[A-Za-z])+", entry)
        coeff = [(int(d), code) for d, code in re.findall(r"(\d+)([A-Za-z])", entry)]
        assert any(code.isupper() for _, code in coeff)
        certs.append(coeff)

    used, cases = set(), 0
    for case in product(*(range(n) for n in (2, 2, 2, 3, 2, 2, 2))):
        columns = [forms(case, i) for i in range(14)]
        for idx, coeff in enumerate(certs):
            if all(code in columns[0] for _, code in coeff) and all(
                sum(d * col[code] for d, code in coeff) >= 0 for col in columns
            ):
                used.add(idx)
                break
        else:
            raise AssertionError(case)
        cases += 1
    assert used == set(range(len(certs)))
    return cases, len(used)


def quotient():
    A, D, E, x, y, z, l, b, r = sp.symbols("A D E x y z l b r")
    rho = (A*x*b*r + D*y*l*r + E*z*l*b)/(x*y*z)
    Q = (A*b*x+D*l*y)/z
    assert sp.cancel(Q*r-rho*x*y+E*l*b) == 0
    assert sp.cancel(Q*(rho*x*z-D*l*r)-b*(A*rho*x**2+D*E*l**2)) == 0


def sextic():
    x, y, z, a, b, c, T, U, alpha, R0 = sp.symbols("x y z a b c T U alpha R0")
    L = sp.Matrix([[1, 0, 0], [0, 1, 0], [-T, -U, R0]])
    assert L.det() == R0
    assert sp.Matrix([[T, U, 1]])*L == sp.Matrix([[0, 0, R0]])
    F = (alpha*x*y*z)**2-(T*x+U*y+z)**2*((a*y*z)**2+(b*x*z)**2+(c*x*y)**2)
    assert sp.Poly(F, x, y, z).coeff_monomial(x**2*z**4) == -b**2
    Z = R0*z-T*x-U*y
    divided = (alpha*x*y*Z)**2-z**2*((a*y*Z)**2+(b*x*Z)**2+(c*x*y)**2)
    assert sp.expand(F.subs({z: Z, alpha: alpha*R0})-R0**2*divided) == 0

    n, M, R, j, d, w = sp.symbols("n M R j d w")
    N = (n+1)*(n+2)/2
    D = N.subs(n, n-6)
    estimate = (n*N-(n-6)*D)*(M-3*c-d)/3-D*2*(2*M+R-j-3*c-d-w)
    assert sp.expand(estimate).coeff(n, 2) == M-R+j-6*c-2*d+w
    for degree in range(1, 6):
        mons = [x**i*y**j*z**(degree-i-j) for i in range(degree+1)
                for j in range(degree+1-i)]
        rows = [sp.Poly(m.subs({x: 2*x, y: 3*y, z: 5*z-7*x-9*y}), x, y, z) for m in mons]
        S = sp.Matrix([[row.coeff_monomial(m) for m in mons] for row in rows])
        assert S.det() == 30**(degree*len(mons)//3)


if __name__ == "__main__":
    quotient()
    sextic()
    cases, strings = weights()
    print(f"{cases} cases, {strings} weight strings, quotient and sextic identities passed.")
