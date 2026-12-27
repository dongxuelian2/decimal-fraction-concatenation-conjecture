# DD and A1. Matching a numerator ratio to its denominator ratio

<a id="result"></a>

## 1. Every pair of positions

Assume [(V)](window-torus.md#scope). For an unbounded
sequence with decimal field $K$, let $E$ be generated over
$K$ by the two projective words and their point on the
unit sphere, as in [the three projections](word-sphere.md#result).
For every $i\ne j$ we have
$$
       \boxed{\quad
         E\ \text{is finite over } K(a_i/a_j,b_i/b_j).
       \quad}                                                 \tag{1}
$$
In particular if the two projective words have joint
transcendence degree two, **every matched pair** of ratios
is algebraically independent. No restriction is put on
the prime factors of any block. The [odd one-digit result](dd-axis-independence.md#result)
treated two of these pairs in a special DD setting.

In degree at most one this follows from the
[single fraction ratio criterion](word-fraction-ratio.md#criterion)
by taking the quotient of the two ratios.
Suppose then that $E$ has transcendence degree two and
one matched pair is dependent. After divided powers
we can assume $K$ relatively algebraically closed in $E$
by [the graph construction](word-fibre.md#models).
Write $X_i,Y_i$ for the positional powers in the
numerator and denominator, $L_i=X_i/Y_i$, and use
$$
  [p_1:p_2:p_3:H]=[r_1:r_2:r_3:\mathcal R] .
$$
The remaining index is $k$. Put
$$
 \lambda=\frac{Y_i b_i}{Y_j b_j},\qquad
 t=\frac{p_i}{p_j},\qquad v=\frac{Y_k b_k}{Y_j b_j},\qquad
 u=\frac{H+p_k}{p_j}.
$$
The field $K(\lambda,t)$ is the function field of a smooth
projective curve $C$. All of $\lambda,t,\lambda t$ are
nonconstant by the three projections. Moreover $E=K(C)(u)$,
since $(H-p_k)/p_j=(1+t^2)/u$, and the word determines $v$.
Thus $u$ is free over $C$.

The open graph is the one in [the sphere proof](word-sphere.md#contacts)
with the simultaneous zeros of corresponding entries
removed. Its geometric generic surface over the powers
cannot have log general type by [the fibre bound](word-fibre.md#models).
We work on that surface and its proper resolutions,
including a resolution of the map to $C$.

### Two pairs of points on a line

For calculations allow $y^2=1+t^2$, and put
$$
 \begin{gathered}
 z=u/y,\qquad c=\frac{L_i\lambda t+L_j}{(1+\lambda)y},
       \qquad I=c^2,\qquad
 R=z^2-2cz+1,\qquad S=(L_k-1)z^2-(L_k+1).
 \end{gathered}
$$
The simultaneous change $(c,z)\mapsto(-c,-z)$ leaves
$R,S$ unchanged. The word gives the useful identity
$$
                         v=(1+\lambda)R/S.                  \tag{2}
$$
Indeed $H/p_j=y(z+1/z)/2$ and
$p_k/p_j=y(z-1/z)/2$. At evaluation we take the positive
square root, so $c>0$.

On the generic $u$-line all zeros and poles of $v$
are missing. Indeed a denominator zero on the open graph
forces the sphere to an axis or to one of the points at
infinity with one coordinate zero by
[the contact calculation](word-sphere.md#contacts).
None is possible generically over $C$. In the single-zero
case with $b_k=0$ one also uses $\lambda=-1$, by vanishing
of the denominator word. Equivalently one can read the
exclusions directly from the orders in Section 2 below.
There are at least three missing geometric points.
The two roots of $S$ are distinct for $L_k\ne1$ and a
common root with $R$ would give $I=L_k^2/(L_k^2-1)$.
This is impossible by sign for $L_k<1$. For $L_k>1$
it makes $L_k^2-1$ a sum of two squares at rational
evaluation by the formula for $I$, impossible modulo 4
after removing common powers of 2. For $L_k=1$ the pole
is double at infinity and $R$ has distinct roots since
(2) gives $I>1$ by positivity. In particular the relative
log canonical degree on the generic line is positive.

<a id="orders"></a>

## 2. Orders on the open surface

Use a divisorial valuation $\nu$ with centre on the open
surface. Normalize each projective triple separately to
minimum order zero. Recall from
[the sphere proof](word-sphere.md#contacts) that a unique
positive denominator order $b$ makes the corresponding
$p$ and $H$ units and the other two $p$'s have order
at least $b$. Two positive denominator orders are equal,
say $b$, with the corresponding $p$'s units while the
remaining $p$ and $H$ have order at least $b$.
In the single case the denominator word has order at
least $b$ as well.

Call a zero or pole of $\lambda$ of order $e>0$
**compatible** if $t$ has the opposite order with
magnitude at least $e$. All incompatible points are
missing from the open surface. In fact
$t=(a_i/a_j)(b_j/b_i)$ and a vanishing $b_i$ forces
$a_i$ to be a unit, and similarly with $i,j$ interchanged.
Write $M$ for the reduced divisor of incompatible points.
At a compatible point $c$ vanishes to order at least $e$.

If $\deg M\ge2$ we are already done. Here are the details
for this use of an affine model. The curve $C\setminus M$
is affine. Pull back generators of its ring and include
$v$ and $1/v$ each multiplied by an appropriate nonzero
regular function of the curve to clear vertical poles.
There are only finitely many to clear since both functions
are units over its generic point. These functions generate
a field over which $E$ is finite by (2). Apply
[the affine construction](word-fibre.md#affine).
On that model the curve is still mapped to regularly
and the general fibre still misses the zeros and poles
of $v$. By [curve subadditivity](window-torus.md#covers)
the log Kodaira dimension is at least one, impossible
by the affine bound. Thus we can assume $\deg M\le1$,
so at least one endpoint is compatible and $I$ is nonconstant.

Hereafter let $m$ be the order of a local parameter $s$
of $C$ at a vertical valuation over a point $P$.
When taking orders in the double cover keep the normalization
of the original valuation, so that half-orders are allowed.

* At a compatible endpoint the possibilities on the open
  part are $z$ approaching $1$ or $-1$ to order at least
  $em$, or approaching $\mathrm i$ or $-\mathrm i$ to
  order at least $em$. The first case is a single
  denominator zero, the second is a double zero involving
  $b_k$. Indeed divide $H+p_k$ by a square root of
  $p_i^2+p_j^2$. The displayed orders of the sphere
  coordinates give the assertion by taking the square root
  near a unit. In both cases $S$ is a unit. By (2) the
  orders of $R$ are respectively 0 and $em$.
* Away from the endpoints, $\nu(v)\le\nu(1+\lambda)$.
  If $b_k$ alone vanishes use the order of the denominator
  word, and otherwise $\nu(v)\le0$. In particular when
  $I(P)=1$, the double root $z=c(P)$ of the specialized
  $R$ cannot occur on the open part, since $S=-2$ there.
* A pole of $v$ away from the endpoints requires $b_i,b_j$
  both to vanish. If its order is $b$, then
  $\nu(1+t^2)\ge 2b$ since
  $1+t^2=(H^2-p_k^2)/p_j^2$.

<a id="forms"></a>

## 3. Counting forms from the base curve

We give the rules for the count on a smooth projective
completion with normal crossings boundary. For a top form
of tensor degree $n$ use its order plus $n$ along a divisor,
divided by $n$. Denote this quantity by $w$. We need
$w\ge0$ at the boundary and $w\ge1$ in the open surface.
This convention makes $w$ additive with the appropriate
weights under tensor products. Under a finite extension
the order plus $n$ is multiplied by the ramification index,
by the canonical divisor formula in characteristic zero.
Thus one can compute $w$ on a splitting cover with orders
divided by that index. All expressions below use even
tensor degrees, so the sign of $y$ causes no ambiguity.

For a local parameter $s$ on the base and any function $f$,
$$
        w(ds\wedge df)\ge m+\nu(f),\qquad
        w(ds\wedge d\log f)\ge m .                            \tag{3}
$$
This follows by factoring out the parameter powers or
wedging two logarithmic differentials. Base differentials
added to the second factor do not matter.

A **pole allowance** $\sigma_P$ means that we may use
base $n$-differentials having order at least $-n\sigma_P$
at $P$, in place of $(ds)^{\otimes n}$ in a displayed form.
This costs $m\sigma_P$ in $w$. We use rational allowances
and sufficiently divisible $n$. If
$$
                  2g(C)-2+\sum_P\sigma_P>0,                  \tag{4}
$$
the resulting surface has log general type. In fact the
horizontal poles of each chosen form below are at worst
logarithmic and are missing on the general fibre.
Riemann–Roch gives sections varying with the base when
(4) holds. More precisely, writing $D$ for the log canonical
divisor and $f$ for the fibration, $nD$ dominates the
pullback of a positive-degree divisor by the divisor of
the form with its vertical allowances. Since the restriction
of $D$ to the generic curve has positive degree, $D$ is big.
For example, subtract a fixed ample divisor from a large
multiple of $D$ and take a section on the generic fibre.
Its vertical poles are cleared by adding an adequate multiple
of that pullback. This proves the claim.

### The form with poles on $R$

Consider
$$
                     \omega_R=ds\wedge dz/R .
$$
It has the following allowances on the open surface:
$$
      \tfrac12\operatorname{div}_\infty I+M ,
                   \qquad D_0=\tfrac12\deg I .                \tag{5}
$$
Here $\deg I$ is the degree of the function on $C$.
Thus the sum is $D_0+\deg M$. To check it outside $I=1$,
factor $R=(z-r_+)(z-r_-)$ and use
$$
 \omega_R=\frac{ds}{r_+-r_-}
           \wedge d\log\frac{z-r_+}{z-r_-}.
$$
The difference squared is $4(I-1)$. This gives (5)
also on the boundary away from $I=1$.
At $I=1$, $w\ge m$ on the open surface, by (3) and
avoidance of the double root. At a boundary valuation
there we have at least $w\ge m(1-\operatorname{ord}_P(I-1)/2)$.
In particular the loss relative to (5) is bounded by
a fixed multiple of $m$ at these finitely many points.

We use (5) by taking a **small positive rational fraction**
of $\omega_R$ in a tensor product with a second form.
If the latter has the required bounds everywhere and,
after its allowances, $w\ge\epsilon m$ on the boundary
above $I=1$ for some $\epsilon>0$, all the bounds hold
for a sufficiently small fraction. The allowances combine
linearly. When an incompatible point itself has $I=1$,
we may reduce its allowance in (5) to
$1-\operatorname{ord}_P(I-1)/2$ and then need no strict
bound there. These rules use only (3) and the preceding
inequalities, so also apply after any further resolution.

<a id="distinct"></a>

## 4. Two distinct poles, $L_k\ne1$

Use the second form
$$
                         \omega_S=ds\wedge dz/S .
$$
It has allowance 1 at every zero and pole of $\lambda$.
Indeed $w\ge m$ by the two distinct constant roots and
(3). In the interior at a compatible endpoint we gain
at least $em$ more by Section 2. Away from these endpoints
we have the additional allowance $1/2$ at every point
where $1+t^2$ has odd order. For $m\ge2$ already $m-1\ge m/2$.
For $m=1$ we have $|\nu(z)|\ge1/2$, which gives the
necessary extra half by using $z$ near zero and $1/z$
near infinity. This proves the allowance. In particular
away from the endpoints we retain at least $m/2$ on the
boundary over $I=1$.

By (4) we only need to treat a genus-zero curve with
exactly two endpoints and no such odd point elsewhere.
The two endpoints are rational over $K$ since they are
the unique zero and pole. The compatible one is unramified
for the square root of $1+t^2$, hence both are by parity.
The curve is a projective line and the square root belongs
to $K(C)$: the divisor is even and the leading value at
the compatible endpoint is a square, using $1/t$ to
normalize if necessary. In particular $c$ itself is rational.

If both endpoints are compatible, $D_0\ge2\deg\lambda$
by the zeros of $c$. For $\deg\lambda>1$ this suffices
by mixing with (5). For $\deg\lambda=1$ we have
$D_0\ge3$. Indeed $\lambda$ is then a coordinate and
$c$ has a pole at $-1$. At this rational point the functions
$t/y,1/y$ are finite by their circle equation and cannot
satisfy $L_i(t/y)=L_j/y$, since $L_i^2+L_j^2$ is not a
square in $K$. At evaluation this follows on dividing by
the smaller decimal power: $1+10^{2b}$ is strictly between
consecutive squares for every integer $b\ge0$.
Now $(1+\lambda)c$ vanishes at zero and is regular at
infinity. It is nonzero and must have a pole, necessarily
a nonreal conjugate pair since $t/y,1/y$ have no real
poles on the circle. This proves $D_0\ge3$.

If just one endpoint is compatible, orient it as $\lambda=0$
by exchanging $i,j$. This keeps $I$ unchanged. Write
$e=\deg\lambda$. Now $D_0\ge e$ from the zero of $c$,
and (5) gives an additional 1 at the missing endpoint
unless it needs the correction over $I=1$.

If $I=1$ there then $t$ has a pole and $L_i=1$.
Indeed a finite value would require
$(L_i^2-1)t^2=1$ at this rational point, impossible at
evaluation. The order of $I-1$ there is at most $e$:
the first corrections in $1-I$ come from $2/\lambda$
and $1/t^2$. If the orders tie, $e$ is even, and
$\lambda$ is a positive constant times an even power of
a coordinate, by the ordering of the sequence field.
Thus cancellation is impossible.
The sum of the corrected allowances in (5) is therefore
at least $D_0+1-e/2$. This suffices by mixing if $e>2$
or if $e\le2$ and $D_0>e$. When no correction is needed
the same argument works as soon as $D_0>1$.

It remains to examine two possibilities.

* If $e=1$ and $D_0=1$, the pole at $-1$ shown above
  and the zero at 0 give $c=C_1\lambda/(1+\lambda)$.
  With $x=L_i\lambda/L_j$ this says
  $(xt+1)^2=B x^2(1+t^2)$ for a nonzero constant $B$.
  Unless $B=1$, the quadratic discriminant
  $4B x^2(1+(1-B)x^2)$ is not a square even over the
  geometric rational function field. Thus
  $$
                        t=(x^2-1)/(2x).                      \tag{6}
  $$
* Suppose $e=D_0=2$ and $I=1$ at the missing endpoint.
  The only case still needed has a double zero of $I-1$
  there. Write $\lambda=\alpha s^2$ with a coordinate $s$.
  The double zero of $c$ at $s=0$, the value $\pm1$ at
  infinity and the vanishing linear correction there give
  $c=\pm\lambda/(\lambda+b)$ for a nonzero $b$.
  Since $t/y,1/y$ lie on a unit circle, the function
  $\lambda^2+L_j^2-(1+\lambda)^2 c^2$ is a square by the
  two-square identity and $L_i=1$. Its numerator over
  $(\lambda+b)^2$ has constant $b^2 L_j^2$ and cubic
  coefficient $2(b-1)$. A cubic with nonzero constant
  cannot become a square under $\lambda=\alpha s^2$,
  since some nonzero root has odd multiplicity. Hence
  $b=1$, giving (6) again. This would even give
  $K(C)=K(\lambda)$, contradicting $e=2$.

The [explicit graph argument](word-pair-rotation.md#result)
excludes (6). This proves (1) for $L_k\ne1$.
For $L_k=1$ we use a
[quadratic differential](word-pair-tangent.md#result)
in place of the second form.
