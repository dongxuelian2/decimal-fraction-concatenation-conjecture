# A1. A joint scan of the two lower depths

<a id="result"></a>

## 1. Finite exclusions

Take
$$
 b_1=b_2=10^e,\quad b_3=10^{e+\delta}j,\qquad
 e\ge1,\quad (j,10)=1,\quad g=m_3-n_3 .
$$
The [common plane](a1-pure-plane.md#result) and a finite
calculation exclude **all lifts** in the following union,
without a height conjecture or a cutoff on the numerators.
$$
 \boxed{\quad
   1\le e\le21,\qquad\text{or}\qquad
   1\le e\le43\ \text{and}\ (e\text{ odd or }\delta\le g+1).
       \quad}                                                \tag{1}
$$
The second range includes all depths for odd $e$, since the
[residue condition](a1.md#a1-k05) precludes $\delta\ge g+2$
there. This is independent of the
[conditional finiteness result](a1-pure-finite.md#result).

<a id="norm"></a>

## 2. One norm for all depths

Use the [common coordinates](a1-pure-plane.md#common), with
$P=M/G$, $D=jQ_0$, $U=(H-z)/M^2$. Set
$$
 \begin{aligned}
       \Delta_* &= (J+d^2)/10^{2L}\\
         &= (10EMZ)^2-(M Q_0)^2+P^2-2jQ_0\,10^{2r_0-L},\\
       X'&=Dx-PBU,\qquad Y'=Dy-PU .
 \end{aligned}
$$
These formulas give an integer $\Delta_*>0$ throughout.
Indeed $2r_0\ge L$, and positivity follows from
[the estimate for $J$](a1-pure-plane.md#box).
On the conic
$$
                (X')^2+(Y')^2=\Delta_* U^2 .                 \tag{2}
$$
To see this, write $hH=P(Bx+y)-10^{2r_0-L}U$ from the word,
and $j^2(x^2+y^2)=U(2H-M^2 U)$ from the sphere. Multiply
the latter by $h$, substitute for $hH$, multiply by $D$
and complete the squares. Since $H>z$ on a positive lift,
this proves that $\Delta_*$ is a rational sum of two squares.
Thus we may discard any integer with odd part $3\bmod4$ or
with odd valuation at a prime $3\bmod4$.

The implementation uses this test at every depth. The following
optional subdivisions are only for $r_0>g$ when the coefficient
box is large.

* For each $p^a\parallel j$ take $H\equiv\pm z\bmod p^{2a}$ by
  [the two local signs](a1-pure-plane.md#local).
* For selected $p^a\parallel\Delta_*$, $p\equiv1\bmod4$ and
  $p\nmid Q_0$, take $t^2\equiv-1\bmod p^a$. For each
  $0\le i\le a$, require $M^2(X'+tY')$ divisible by $p^i$
  and $M^2(X'-tY')$ by $p^{a-i}$. This covers (2) since the
  product is zero modulo $p^a$.

Each condition is a linear congruence on an integer basis.
For modulus a prime power choose a coefficient with smallest
gcd with the modulus. After dividing all coefficients and
the modulus by that gcd, eliminate the other coefficients
by integral row operations using the inverse of this pivot.
Multiply the pivot row by the remaining modulus. This gives
a basis of the intersection, including the vacuous case.

<a id="box"></a>

## 3. Exhausting each box

Begin with the basis given by the free variables $x,y,H$ in
[the word](a1-pure-plane.md#common). The script uses
[coordinates (4)](a1-pure-plane.md#box) with a common
denominator. Lattice reduction only proposes a basis change.
Its determinant must be $\pm1$. The code recomputes the images
by integer multiplication. For image rows $R_i$ and box
$[-N,N]^3$, the coefficient of $R_i$ has absolute value at most
$$
       \left\lfloor N\frac{\|R_j\times R_k\|_1}
                                {|\det(R_1,R_2,R_3)|}\right\rfloor
                    \qquad(\{i,j,k\}=\{1,2,3\}).
$$
This follows by taking the scalar product with $R_j\times R_k$.
Sort by increasing bound. At $r_0=g$ the first bound is
checked to be zero whenever the box is nontrivial.

Use all primitive first pairs $(u,v)$ up to sign in their
bounds, plus the direction of the third vector itself.
There is no need for a bound on the third coordinate after
this projection. Solve the homogeneous binary quadratic on
the plane spanned by $uR_1+vR_2$ and $R_3$, in the original
word variables. With a nonzero quadratic coefficient, the
discriminant is a binary quadratic in $u,v$. Before testing
its integer square root we may omit nonsquare residues at
small odd primes. For $p\nmid u$ use the slope $v/u$.
For $p\mid u$ use the vertical direction since $p\nmid v$.
The masks used by the script repeat with period $p$ for each
fixed $u$. A linear equation is treated separately. An
identically zero restriction is impossible by nonsingularity.

For each line test the [original digit intervals](a1-pure-plane.md#common)
on its primitive representative, using the corresponding
power of ten to undo the common scaling. Requiring a positive
integer multiplier coprime to $10j$ and checking the primitive
coprimalities suffices. In particular if $g<L<2g$ both depths
are tested, including for $k$ needed by only one of the two.

<a id="run"></a>

## 4. Counts and reproduction

The inputs use [bounds (8) and (9) and the depth table](a1-balanced-windows.md#pure).
The larger $k$ range at $\delta=g$ covers all those for
$\delta=L-g<g$. The last two count columns give the sizes
of the separate input lists even though one search covers both.
The first column of counts has been omitted where the
larger differences were outside the calculation.

| $e$ | $\delta>g+1$ | $\delta=g+1$ | $\delta=g$ | $\delta<g$ | Lifts |
|---|---:|---:|---:|---:|---:|
| 1–18 | 7,012 | 2,017 | 350,755 | 76,862 | 0 |
| 19 | 0 | 175 | 30,415 | 6,879 | 0 |
| 20 | 14,248 | 1,119 | 537,256 | 121,831 | 0 |
| 21 | 0 | 340 | 36,689 | 8,354 | 0 |
| 22 | — | 195 | 100,475 | 22,542 | 0 |
| 23 | 0 | 156 | 22,750 | 5,370 | 0 |
| 24–42 even | — | 13,758 | 11,367,807 | 2,645,964 | 0 |
| 25–43 odd | 0 | 13,207 | 3,316,950 | 775,712 | 0 |

Combining the first two columns for each $e\le18$ reproduces
[the earlier count](a1-balanced-windows.md#conic) row by row.
All inputs through $e=21$ give 1,193,952 depth choices in
980,026 common searches. In the whole table the corresponding
totals are 19,478,838 and 15,815,324.

Run [the script](../checks/a1/pure_plane.py) in SageMath with
fpylll. The interval endpoints are inclusive.

```bash
sage checks/a1/pure_plane.py 1 3 test
sage checks/a1/pure_plane.py 1 21 far
sage checks/a1/pure_plane.py 1 43 near
```

The output counts are in the order of the four depth columns.
Any lift stops the run with its parameters. The control run
recovers two synthetic directions, each with three basis orders.
Its direct square comparison finds 72,091 squares among
502,838 coprime pairs and verifies that the masks retain all of
them. The [optional table](../checks/a1/pure_plane_primes.txt)
gives selected prime divisors for the larger boxes. Each is
tested for primality with proof enabled and checked against
the exact norm on use. No assumption is made about the remaining
cofactor. Omitting the table can greatly increase running time.
