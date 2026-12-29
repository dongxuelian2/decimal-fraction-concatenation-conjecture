"""Check the two DD coincidence arguments, using F_2 polynomials as bitsets."""

from random import Random

from moving_crossings import divide_f2, square_f2
from moving_descent import degree, derivative, times


def indices():
    # Given B and the exponents recover N directly from the word.
    # Use the sphere to recover g. Impose parity before using (6).
    cases = divisors = survivors = 0
    for c in range(1, 14):
        u = 1 << c
        for B in range(u+1, 2*u, 2):
            for n in range(c, 2*c+1):
                cases += 1
                N, rem = divide_f2(1 ^ (1 << (2*c+n)), 1 ^ (B << c))
                if rem:
                    continue
                divisors += 1
                g = u ^ times(B, N ^ 1)
                assert degree(g) == c+n and not (g & (2*u-1))
                num = times(B, u ^ g) ^ (g << c)
                if derivative(num) << 1 != num:
                    continue
                assert n == c and c % 2 and B == 1 ^ u and g == 1 << (2*c)
                survivors += 1
    assert survivors == 7
    print(f"{cases} word divisions, {divisors} exact, {survivors} with the needed parity.")


def parity():
    count = 0
    for c in range(1, 26, 2):
        u = 1 << c
        for part in range(1, 1 << ((c+1)//2), 2):
            B0 = square_f2(part)
            B = B0 ^ u
            Q = 1 ^ square_f2(B)
            for n in range(c, 2*c+1):
                # Clear the denominator in (5). Check the two expressions
                # in (6) and eliminate the putative even polynomial.
                den = 1 ^ (B << c)
                left = (den << c) ^ times(times(B, B0), B ^ (1 << (c+n)))
                right = u ^ (1 << (3*c)) ^ times(B0, square_f2(B0))
                right ^= (square_f2(B0) << (c+n)) ^ (B0 << (2*c+n))
                assert right == left
                odd = derivative(right) << 1
                cross = times(odd, 1 ^ (1 << (2*c))) ^ times(right ^ odd, B0 << c)
                target = (times(Q, Q ^ (B0 << (c+n))) if n % 2
                          else square_f2(Q) ^ (square_f2(B0) << n))
                assert cross == target << c
                assert bool(cross) == (n != c or B0 != 1)
                count += 1
    print(f"{count} comparisons after separating the parities.")


def linearization():
    # Independently differentiate the word as a polynomial in t mod t^2.
    # Use both choices for epsilon, working over the integers until reduction.
    import sympy as s

    t, u, B, C, A, W, J = s.symbols("t u B C A W J")
    D, theta, X, g = 1+u+t*B, 1+t*C, 1+t*A, u**2+t*W
    U = D+theta+t*J
    P = 1+u+u**2
    predicted = (P*W + (1+u+u**3)*C + (1+u+u**2+u**3)*B
                 + (u+u**2)*A + (u**2+u**3)*J)
    for sign in (-1, 1):
        word = (1+u*D*X)*(theta+sign*g)-D*(1+u*u*X*U)
        for expr in (word.subs(t, 0), s.diff(word, t).subs(t, 0)-predicted):
            assert s.Poly(expr, u, B, C, A, W, J, modulus=2).is_zero
    quotient, remainder = s.div(predicted - (B+u*C+A+u*J), P, u)
    assert s.Poly(remainder, u, B, C, A, W, J, modulus=2).is_zero
    lower = predicted.subs({B: A, C: 0, J: 0, W: (1+u)*A})
    assert s.Poly(lower, u, A, modulus=2).is_zero
    print("Both signed words give (4), the remainder (5) and the lower term.")


def obstruction():
    rng = Random(13)
    count = 0
    for d in range(2, 200, 2):
        u = 1 << d
        mod = 1 ^ u ^ (u << d)
        for k in range(100):
            B = rng.getrandbits(d+1)
            C = rng.getrandbits(d//2)
            A = rng.getrandbits(d//2+1)
            J = 1 << (d//2)
            known = (times(1 ^ u ^ (u << (2*d)), C)
                     ^ times(mod ^ (u << (2*d)), B) ^ times(u ^ (u << d), A)
                     ^ times((u << d) ^ (u << (2*d)), J))
            _, remainder = divide_f2(known, mod)
            assert remainder == B ^ (C << d) ^ A ^ (J << d)
            assert degree(remainder) == 3*d//2
            count += 1
    print(f"{count} impossible remainders at weight one half.")


if __name__ == "__main__":
    indices()
    parity()
    linearization()
    obstruction()
