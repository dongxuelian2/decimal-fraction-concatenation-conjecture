"""Verify the 96 cases and the displayed weights in word-gap-divisors.md."""

from itertools import product
from pathlib import Path
import re


def column(case, unit):
    # 180 clears all denominators in the forms. Clear 389 separately.
    sign, last, pair, plane, positive, no_shared = case
    c, s1, si, sl, p, t, z, a, b, r, j, k, R, w = (
        180 * (idx == unit) for idx in range(14)
    )
    m1, mi, ml = c+s1+p+b+r, c+si+t+a+r, c+sl+z+a+b
    m3, s3, U3 = (ml, sl, z) if last else (mi, si, t)
    M, s, v = m1+mi+ml, s1+si+sl, a+b+r
    assert M == 3*c+s+p+t+z+2*v
    rho = M-c-p-t-z
    N1, Ni, Nl = m1+R-k-j, mi+k-R-j, ml+R-j
    F = k-R if sign else R-k
    short = m3 if last or sign else m3-F
    g = c+s+p+t+z+v-r+2*F-j-R
    gamma = g-ml+sl if last else g
    bounds = dict(A=c+v+t+z, B=c+v+p+z, Q=M-c-s1-2*p, T=M-c-s3-2*U3,
                  N=(M-c-s)//2, U=c+r+z+rho-si+s1)
    if no_shared:
        bounds.update(i=-v)
    else:
        bounds.update(G=c+v+z+gamma+Ni, E=c+v+z+gamma+N1-w)

    # Equations (4), (8) and (9) of word-integral-count.md.
    e = ml-3*sl-si-s1-w if last else 0
    E = ml-sl+e if last else short-2*si-sl-w
    cutoff = 3*r+c+v+j-F-s3
    terms = (0, (p+t+g-z-r-v-E)//3, (p+t-cutoff)//2)
    bounds.update(Z=c+N1+Ni+Nl-w+((M-R+j-10*c-4*v)//18 if positive else 0),
                  S=c+v+N1+Ni-w+(p+t-2*r-e if pair else 0),
                  P=c+v+z+N1+Ni-w+terms[plane],
                  u=N1, w=Ni, f=w-3*short//20+s3//2+si+sl)
    return {code: (318*M-389*j if code.isupper() else 0) - 389*value
            for code, value in bounds.items()}


def certificates():
    source = Path(__file__).resolve().parents[2] / "proofs/word-gap-divisors.md"
    table = source.read_text(encoding="utf8").split("<!-- gap-divisor-certificate -->")[1]
    for entry in table.split("~~~")[1].split()[1:]:
        assert re.fullmatch(r"(?:[1-9][0-9]*[A-Za-z])+", entry)
        weights = [(int(d), code) for d, code in re.findall(r"(\d+)([A-Za-z])", entry)]
        assert any(code.isupper() for _, code in weights)
        yield weights


def verify():
    certs = list(certificates())
    used = set()
    cases = 0
    for case in product(*(range(n) for n in (2, 2, 2, 3, 2, 2))):
        cols = [column(case, i) for i in range(14)]
        for idx, weights in enumerate(certs):
            if all(code in cols[0] for _, code in weights) and all(
                sum(d * col[code] for d, code in weights) >= 0 for col in cols
            ):
                used.add(idx)
                break
        else:
            raise AssertionError(case)
        cases += 1
    assert used == set(range(len(certs)))
    return cases, len(certs)


if __name__ == "__main__":
    count, strings = verify()
    print(f"{count} cases, {strings} weight strings, all 14 coefficients passed.")
