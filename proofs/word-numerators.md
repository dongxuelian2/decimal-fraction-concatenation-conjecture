# DD and A1. A torus for the numerator word

<a id="result"></a>

## 1. The prime support of the numerator ratios

Assume [the truncated inequality (V)](window-torus.md#scope).
Use
$$
 S=m_1+m_2,\qquad J_a=\gcd(a_1,a_2,a_3),\qquad
 D_a=\prod_{\substack{p\ne2,5\\p\mid a_1 a_2 a_3/J_a^3}}p .
$$
Thus $D_a$ counts each prime at most once and ignores the
common numerator factor. We prove
$$
 \boxed{\begin{array}{ll}
  \mathrm{DD}: & S\ll\log(2D_a),\\[2pt]
  \mathrm{A1}: & S\ll\log(2D_a)+
       \min\{\log J_a,\ v_2(a_1),v_2(a_2),v_5(a_1),v_5(a_2)\}.
 \end{array}}                                                   \tag{1}
$$
Also, with $D_b$ the corresponding
[product for the denominator ratios](word-radical.md#result),
$$
                    S\ll\log(2D_aD_b)                         \tag{2}
$$
in both branches. Thus fixing the set of primes of all six
blocks after the two separate common cancellations gives
finiteness, with neither common factor restricted.

There is a structural assertion behind the A1 part. On any
unbounded sequence where $\log D_a=o(S)$, all six normalized
lengths are rational, both projective points are given in one
divided decimal character, and the primitive numerator ratios
are monomials. In the notation of
[the two projections](word-dual.md#height) put
$$
     G=m-n,\quad h=s+k,\quad
     N_1=r+G,\qquad N_2=h+G,\qquad N_3=n .
$$
Then
$$
 \begin{gathered}
  r,k,G>0,\qquad m\le2,\qquad
  h\le n,\qquad
  2n\le 2\min(r,h)+G-h,\qquad
  \lim\log_{10}(J_a)/S=n,                                     \tag{3}\\
  \lim v_p(a_i)/S\ \ge\ N_i-n\ \ge\ N_2/2
                    \quad(p=2,5,\ i=1,2).
 \end{gathered}
$$
The normalized lengths are limits along the chosen ultrafilter.
These conclusions leave open the possible one-variable
identities in A1. In particular (1) makes no claim of
finiteness for arbitrary prime support.

<a id="torus"></a>

## 2. Putting the numerator ratios on a torus

Write $B,b,c$ for the three denominators and $x,y,z$ for
the numerators. Suppose $S\to\infty$ and $\log D_a=o(S)$.
In the small-field construction of the
[enlarged torus](word-radical.md#torus) take generators
$$
              T,\ U,\ P,\ V,\ x/z,\ y/z ,
$$
where $T=10^{m_2+m_3}, U=10^{m_3}, P=10^{n_2+n_3}, V=10^{n_3}$.
As in that construction, a multiplicative basis modulo small
elements is algebraically independent over the small field $F$.
Its elements and inverses can have large powers in their
denominators, but their **truncated** outside count is $o(S)$.
In addition to the valuation rule there, the limiting real
size exponent of any Laurent polynomial with distinct characters
is the maximum of their exponents. Indeed the proof of the
order rule works with the volume-form replacement at infinity,
retaining the original volume at both finite places. Isolate
the monomials by the same logarithmic derivatives. The
statement extends to the monomial coordinates on a finite
étale cover described there, since their fixed powers are
characters times small coefficients.

Put
$$
           u=Px/z,\qquad v=Vy/z,\qquad L=P/T,\qquad N=V/U .
$$
With $w_i=(a_i/b_i)/\mathcal R$ we have
$$
       \sum w_i^2=1,\qquad
       \frac{u/L}{w_1}+\frac{v/N}{w_2}+\frac1{w_3}=1+u+v .   \tag{4}
$$
The $w_i$ are algebraic over this enlarged torus.
Indeed otherwise the generic fibre of the graph of the
sphere point is the [smooth genus-four curve](word-dual-differential.md#curve).
Take its closure projectively over the torus and resolve.
Its logarithmic Kodaira dimension is at most zero by (V)
and the truncated count, as in the enlarged torus argument.
The [curve subadditivity theorem](window-torus.md#covers)
gives a contradiction, since the base has log Kodaira
dimension zero and the geometric generic fibre has dimension
one and genus four. Thus on a finite étale cover all $w_i$
are rational functions in monomial coordinates over $F$.

### Positivity on the whole positive torus

For every positive specialization of these coordinates,
$$
  (1+u+v)^{2/3}\ \ge\ 1+(u/L)^{2/3}+(v/N)^{2/3}.             \tag{5}
$$
We justify the sign needed for Hölder. Choose the signs of the
monomial generators so they are positive at the sequence point.
Start at this ordered generic point and vary the variables by
positive powers or inverse powers of a real parameter with
integer exponents. On the specialized rational curve the
functions $w_i$ cannot have real poles by the sphere identity.
No $w_i$ is identically zero. At a first zero, approaching
from the side where all are positive, one of the terms on
the left of (4) would be unbounded and none negative.
This is impossible. One can also vary each coordinate in
turn, with the new values chosen algebraically independent
over the current field. This reaches generic points of every
open box in the positive orthant over a real closure, in a
further ordered extension if needed. Therefore (5) follows
everywhere by continuity.

<a id="line"></a>

## 3. Forcing a single character

The real size exponents of $u,v,L,N$ are
$$
               1+\rho-d,\quad s+k-d,\quad k,\quad d.
$$
If $s+k-d>0$ and $d\ge0$, send the torus coordinates toward
zero in a direction close to the negative of their size vector
at infinity. More explicitly, approximate that vector by a
rational one, keeping positive exponents positive, and use
a positive parameter tending to zero after clearing denominators.
For $L,N$ a zero exponent means a constant in $F$ since they
are decimal powers. Both $u,v$ tend to zero while $L,N$ stay
bounded. This contradicts (5), since the increase of its left
side over 1 is $O(u+v)$ and the right side increases by at
least a positive constant times $(u+v)^{2/3}$.

If $s+k-d=0$ and $d>0$, use the same approximation preserving
the equality for $v$. This is a rational linear condition.
Now $v$ stays positive and $v/N$ tends to infinity, also
impossible. If $s+k=d=0$, we have $r=1$ and $k=0$.

Here and later $r>0,\ k=0,\ d\le0$ is impossible.
The denominator word is dominated by $TB$ at infinity and
$N$ is bounded. In the field on the finite cover take a
nearby integral direction preserving these comparisons and
separating the distinct monomials of the rational functions
in use. This is valid by the real size rule of Section 2.
Taking leading terms in the sphere and in
$$
       1=\frac{TB\,L w_1+Ub\,N w_2+c\,w_3}{TB+Ub+c}
$$
gives $L w_1=1$ at the limit, with the limiting sphere point
defined over $F$. Thus $L^2-1$ is a sum of two squares over
$F$. Specializing the coefficients back to the rational
sequence is impossible since $L$ is a positive power of 10
of positive integral exponent and $L^2-1\equiv3\bmod4$.
The denominator ratios used here are recovered from
$x/z,y/z$ and the $w_i$ by (4).

This proves the DD assertion and leaves $d=-G<0$ in A1.
If $k>0$, the exponent vectors of $L$ and $N$ must point
in opposite directions. Indeed a direction making both
strictly less than 1 contradicts (5) by strict subadditivity
of the power $2/3$. If $k=0$, $L$ is constant and $r=0$.

Now fix $L>1$ and $N<1$ at a point of the torus, which
is possible at the ordered generic point. In all directions
keeping $N$ fixed, $L$ is also fixed. Inequality (5) forces
$u$ bounded away from zero and $v$ bounded above when $u$
is bounded. In detail, $v/N\le1+u+v$ implies
$v\le N(1+u)/(1-N)$. If $u$ tends to zero, any nonzero
limit of $v$ contradicts (5), and a zero limit contradicts
the same small-sum comparison as above. Applied to monomials
along any integral direction in the kernel of $[N]$, the
first bound forces $u$ constant. The second then forces $v$
constant in that direction. Thus $u,v,L,N$ all lie on the
character line of $N$.

The relative exponents $(1+2G)/G,(s+k+G)/G,k/G$ are
rational, hence so are $G,s,k,r$. All four functions are
constant multiples of powers of one divided decimal character
$t$ of positive weight. For example if $u^q/N^p$ is small,
take a divided power of $N$ by fixing the remainder of its
decimal exponent modulo $q$. After this substitution the
quotient of $u$ by a monomial has small $q$-th power and is
itself small.

Consequently $x/z,y/z$ are monomials in the original divided
decimal powers, possibly still using $U$. By
[the reverse projection](word-dual.md#result) the denominator
point is algebraic over the original decimal torus. In fact
the $w_i$ depend only on $t$, after further division. They
are rational on the divided decimal torus. In any other
coordinate, with the others fixed generically, (4) gives a
rational map from a projective line to a fixed smooth curve
of genus four. It extends by properness and is constant by
Riemann–Hurwitz. In particular
$$
          TB/c=\frac{u w_3}{L w_1},\qquad
          Ub/c=\frac{v w_3}{N w_2}                            \tag{6}
$$
are rational in $t$ alone.

<a id="orders"></a>

## 4. Comparing the two words at zero

Use the [Laurent normalization](word-specialization.md#orders)
of $B,b,c$, with orders $a,b',e$ respectively, the smallest
zero, and degrees $r-\delta,s-\delta,m-\delta$.
Here $\delta$ is the limiting size of the common denominator
gcd. Use the same notation for $x,y,z$ with common size
$j_0=\lim\log_{10}J_a/S$. The normalized numerator triple
consists of monomials, so its orders and degrees coincide
and are $N_i-j_0$. Thus $j_0=\min_i N_i$.

The orders of $TB/c,Ub/c$ at zero are $s+m+a-e,m+b'-e$,
both nonnegative. Their leading coefficients are positive
by [the sign argument](word-specialization.md#zero).
We have $h=s+k>0$, since otherwise $r=1,k=0$.
If $\nu_2(c)>0$, with $\nu_p=\lim v_p/S$, then $z$ is odd,
so $N_3=j_0=0$ by normalization and the bound on the common
scalar. This gives $m=G$. But in
$$
       \frac{\mathcal R}{z/c}=\frac{1+u+v}{1+TB/c+Ub/c}        \tag{7}
$$
the numerator correction has order $N_2=h+G>m$,
whereas the denominator correction has order at most
$m+b'-e$. To compare these orders, note that the dyadic
sphere gives $\nu_2(\beta)\ge\max_s\nu_2(b_s)$ and
$\nu_2(\beta)=\nu_2(c)$ by the two nonnegative orders and
positivity. Thus $e\ge b',a$. The ratio in (7) would be
less than 1 at the positive small end, contrary to the sphere.

Consequently $\nu_2(c)=0$ and the same dyadic argument gives
$a=b'=e=0$. In particular $m$ is rational by the order of
$Ub/c$ in (6), and all powers now use the single character.

The right side of (7) tends to 1 at zero. The other two
fractions divided by $z/c$ must tend to zero. Their orders
are $N_1-n,N_2-n$, so $j_0=n$. The numerator correction has
order $N_2$ since $N_1+N_2\ge N_2$ and all signs are positive,
and the denominator correction has order $m$. Hence $m\ge N_2$,
or $n\ge h$. Squaring (7) and subtracting 1 yields
$$
                     2\min(N_1-n,N_2-n)\ge N_2 ,
$$
since the two squares cannot cancel. This is exactly the
upper bound on $2n$ in (3), and the normalized numerator
orders give its depth bounds.

In particular $x,y$ are both divisible by 2 and by 5 along
the ultrafilter. Thus $B,b$ are units at both primes.
By $e=a=b'=0$ the 5-depth of $c$ is also $o(S)$.
Now [C04](common.md#c04) in the form
$c\mid\operatorname{lcm}(B,b,10^{m_3}(10^{m_2}B+b))$
gives $m\le2$ on discarding those decimal parts.
If $k=0$ then $r=0$, and (3)'s bounds force $n\ge1$ and
$G\ge 1+2n$, contradicting $m\le2$. The same comparison
excludes $r=0$ for any $k\ge0$. This proves (3).

In (1) the claimed uniform estimates now follow by taking a
sequence where the right side is $o(S)$. For the A1 assertion
$j_0=n\ge h>0$ and all four individual depths are positive
on this scale. For (2) in A1, if the denominator prime support
is small as well, [the denominator torus](word-radical.md#result)
gives $n\le s$, contradicting $n\ge s+k$ and $k>0$.
