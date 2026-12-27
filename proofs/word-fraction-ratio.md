# DD and A1. Projecting to two original fractions

<a id="square"></a>

## 1. What the cancelled ratio retains

Let $r_i=a_i/b_i$. Fix any permutation $i,j,k$ of $1,2,3$
and use **only** the reduced pair
$$
            \frac{r_i}{r_j}=\frac{u}{v},\qquad (u,v)=1 .
$$
Discarding factors of 2 and 5 as indicated by the superscript,
put
$$
 C_0=\gcd(b_1,b_2,b_3),\quad
 J_{ij}=\left(\gcd(b_i,b_j)/C_0\right)^{(10)},\qquad
 J=J_{ij}J_{ik}J_{jk}.
$$
The following three divisibilities are unconditional:
$$
        \boxed{\quad J_{ik}\mid v,\quad J_{jk}\mid u,\quad
                          J_{ij}^2\mid u^2+v^2 .\quad}        \tag{1}
$$
They account for all three common factors, including the
one lost when dividing the two fractions.

To prove this, take a prime $p\ne2,5$ dividing one of the
three factors, say $J_{ij}$. Write $d=v_p(J_{ij})$.
The depths at $i,j$ are equal, by
[the word and the complement condition](common.md#c04).
Indeed if one were larger, the unique maximum would
force that full depth in $\beta$, while the $k$-th term
alone has the minimum depth. Thus $v_p(b_i)=v_p(b_j)=
v_p(b_k)+d$. The two corresponding numerators are units.
Since $v_p(\beta)=v_p(b_k)$, both $\mathcal R/r_j$ and
$r_k/r_j$ have valuation at least $d$. Hence
$$
               1+(u/v)^2=(\mathcal R/r_j)^2-(r_k/r_j)^2
$$
has valuation at least $2d$, and $v$ is a unit. At a
prime of $J_{ik}$ the deeper $i$-th denominator gives
$v_p(r_i/r_j)\le-v_p(J_{ik})$, and at one of $J_{jk}$
the reverse inequality holds with positive sign.
This proves (1).

<a id="criterion"></a>

## 2. A single fraction ratio detects algebraicity

Now assume [(V)](window-torus.md#scope) and use the
[sequence fields](window-torus.md#scale) at scale $S=m_1+m_2$.
In either DD or A1,
$$
 \frac{r_i}{r_j}\ \text{algebraic over }K
 \ \Longleftrightarrow\
 [a_1:a_2:a_3],\ [b_1:b_2:b_3]\ \text{algebraic over }K .   \tag{2}
$$
Here $K$ is the full decimal field. For A1 the same criterion
holds with any [field containing the gap power](a1-gap-field.md#result)
in place of $K$, using the two **weighted** triples on
the right.

Indeed if the ratio is algebraic, write $u/v=P/Q$ with
$P,Q$ nonzero Laurent polynomials after fixed division of the
chosen powers. This is possible by the
[finite-cover argument](window-torus.md#covers).
By (1), $J\mid uv(u^2+v^2)$.
The scalar taking $(u,v)$ to $(P,Q)$ has small denominator
outside 2 and 5 since $(u,v)=1$. Hence $P Q(P^2+Q^2)/J$
has small outside denominator too. Apply the
[shared integer criterion](word-shares.md#result) or
[its gap field version](a1-gap-field.md#result).
The converse for the full field is immediate. For the
smaller A1 field use $r_i/r_j=w_i/w_j$ and the
sphere assertion of the gap field criterion.

<a id="thin"></a>

## 3. Small prime support in the ratio

Write $\mathfrak r(u/v)=\sum_{p\ne2,5,\ p\mid uv}\log_{10}p$.
Still under (V), if $\mathfrak r(u/v)=o(S)$ then
$$
      \log_{10}\operatorname{rad} J=o(S),\qquad
      \log_{10}J_{ij}=o(S).                                  \tag{3}
$$
For the second assertion apply (V) on the projective line
with the three points $0,1,\infty$ to $-(u/v)^2$.
The log canonical class has degree one. If the sequence
is constant, (1) suffices. Otherwise it avoids the fixed
finite exceptional set along the ultrafilter. Since all
heights are $O(S)$, letting the error coefficient tend
to zero gives
$$
  2\log_{10}\max(u,v)\le
       \log_{10}\operatorname{rad}(u^2+v^2)+o(S) .
$$
The square in (1) implies
$\operatorname{rad}(u^2+v^2)\le(u^2+v^2)/J_{ij}$.
This proves (3), using the first two divisibilities for
the other prime supports.

Consequently in **all DD**, for every pair,
$$
          \boxed{\qquad S\ll 1+\mathfrak r(r_i/r_j) .\qquad}  \tag{4}
$$
Otherwise (3) contradicts
[the DD shared prime bound](dd-shared-squares.md#result).
In **A1** the same bound holds for **all three pairs**.
We prove it for $(1,2)$ and $(2,3)$ below, and obtain
a one-variable square condition for $(1,3)$.
The [two dyadic tests](a1-outer-weights.md#result)
and [the signs of the square root](a1-outer-poles.md#last)
then prove (4) for $(1,3)$ as well.
All these bounds are ineffective.

In A1, assume $\mathfrak r(r_i/r_j)=o(S)$.
By (3) and [the gap field theorem](a1-gap-field.md#thin),
the weighted triples are rational in one divided gap
character. The ratios
$$
                  r_i/r_j,\qquad b_i/b_j,\qquad a_i/a_j      \tag{5}
$$
are all monomials times small constants in the full divided
torus. Indeed an unequal denominator depth forces unequal
fraction valuations by reducedness. So $b_i/b_j$ has small
prime support, as does $a_i/a_j$ by multiplication.
For any of these ratios algebraicity and
[independence for small support](word-radical.md#torus)
give the monomial assertion as in
[the signed ratio proof](word-signed-ratio.md#support).
Their weights at zero are therefore exactly the differences
of their size exponents at infinity. The ratios of the
corresponding terms of either word are monomials in the
single gap character.

<a id="adjacent"></a>

## 4. The adjacent pairs in A1

Use $(B,b,c)=(b_1,b_2,b_3)$, $(x,y,z)=(a_1,a_2,a_3)$,
$M=10^{m_2},\ U=10^{m_3},\ L=10^{s_2+s_3},\ G=10^g$.
For this note write
$$
 r=\lim m_1/S,\quad s=\lim m_2/S,\quad m=\lim m_3/S,\quad
 n=\lim n_3/S,\quad d=\lim g/S=m-n,\quad
 k=\lim(s_2+s_3)/S .
$$
We have $r+s=1$, $d>0$, and $k=0$ requires $r=0$.
The size exponents of the three fractions are $d,k+d,-d$
by the norm and the word. Put
$$
             A=MU B/c,\qquad D=U b/c,\qquad w_i=r_i/\mathcal R .
$$
Thus $A,D$ have exponents $1,s$ and
$$
            1+A+D=L A w_1+(D/G)w_2+w_3.                    \tag{6}
$$

For $(1,2)$, if $r=0$ both $b/B$ and $y/x$ have strictly
positive weight and are monomials by (5). Then $b,y$ are
both even, impossible. Hence $r>0$ and $k>0$.
At infinity $A$ dominates, so $Lw_1$ tends to 1, and
$w_2$ tends to 1 by dominance in the sphere.
In fact both errors have strictly negative size exponent
unless zero, by (6) and $w_1^2+w_2^2+w_3^2=1$.
But $Lr_1/r_2$ is a monomial of weight zero, hence small.
Its difference from 1 must then vanish exactly.
This gives $Lw_1=w_2<1$, contrary to (6).

For $(2,3)$, $D$ and $t=r_2/r_3$ are monomials of weights
$s,k+2d$. Along a positive specialization toward zero
the denominators keep the same sign by
[the first-zero argument](word-specialization.md#zero).
If $k>0$ then $L\to0$ and $t/G\to0$. Both $Lw_1$
and $w_2/G=(t/G)w_3$ have absolute value below 1,
contradicting (6). If $k=0$, we have $r=0,\ s=1$
and the order of $A$ is at least that of $D$ by
[the two denominator orders](a1-gap-field.md#thin).
But (6) and Cauchy–Schwarz give
$$
         (1+A+D)^2\le L^2 A^2+(1+Dt/G)^2 .
$$
The positive term $2D$ on the left has order 1, strictly
below the orders of the two corrections on the right.
This proves the adjacent cases of (4).

<a id="outer"></a>

## 5. The outer pair in A1

For $(1,3)$ under the same small-support hypothesis,
let $\ell$ be the order of $D$ at zero. We get
$$
            \boxed{\quad \ell=\max(r,n)\le\min(s,2d) .\quad}  \tag{7}
$$
Moreover a square test uses just powers and a divisor of
a binomial. In the one-variable ring write
$$
 A=A_0 t^a,\quad R=r_1/r_3=R_0 t^h,\quad D=D_0 t^j P(t),
 \qquad P(0)=1,\quad P\mid 1+A .                              \tag{8}
$$
Here the weight of $t$ is positive, the weights of
$A,R,D$ at infinity are $1,2d,s$ and that of $t^j$ is
$\ell$. All three displayed coefficients are positive.
A necessary condition in the Laurent polynomial ring is
$$
        \boxed{\ (1+L A R)^2
                -(1+R^2)\big((1+A+D)^2-D^2/G^2\big)
                 \quad\text{is a square}.\ }                 \tag{9}
$$

Indeed by (5), $A,R$ are monomials. In a primitive Laurent
triple representing $[A:D:1]$, the first and third entries
have the same nonunit factors with identical multiplicities.
This is impossible by
[the pairwise coprimality for small shared support](a1-gap-field.md#thin).
Here one can first use the full torus, since multiplication
by positional monomials does not change nonunit factors.
Consequently $D$ is Laurent and its nonunit part divides
$1+A$ by the same reference. These statements descend to
the single variable by choosing a primitive character for
the gap and extending it to a lattice basis. This proves
(8) after normalizing $P$, including positivity by
specialization. Equation (9) follows by eliminating $w_1$
from (6) by $w_1=R w_3$ and taking the discriminant of
the intersection with $w_2^2+(1+R^2)w_3^2=1$. A Laurent
polynomial square in the rational function field is a
square in the Laurent ring by integral closedness.

We already have $n\le\ell\le2d$ from the
[gap field inequalities](a1-gap-field.md#thin), and
$\ell\le s$ by (8). The limiting valuation of $B/b$ at
either prime divided by $S$ is $r-\ell$, by $A/D=MB/b$.
If $\ell<r$, then $B$ has positive dyadic depth on this
scale, while $x/z$ is a monomial of weight $r+d-n>0$.
This contradicts reducedness at 2. If $\ell>r$, then
$b$ has positive depth at both primes. The prefix orders
differ and $y$ is a unit at both primes, so
[the last difference (8)](word-last-difference.md#orders)
gives $n=\ell$. This proves (7). In particular (4)
holds for the outer pair as well if
$m_1-m_2\ge\epsilon S$ for fixed $\epsilon>0$.
The [continuation](a1-outer-weights.md#second) uses (9)
and the original sphere point at different weights.
When $m_1=o(S)$ the [pole argument](a1-outer-poles.md#result)
and [equal degrees calculation](a1-outer-cyclotomic.md#odd)
reduce to [one incompatible coefficient](a1-outer-poles.md#last).
