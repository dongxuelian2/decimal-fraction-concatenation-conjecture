# DD and A1. One integer detects the dimension

<a id="result"></a>

## 1. The criterion

Assume [the truncated inequality (V)](window-torus.md#scope).
Use [the sequence notation](word-curve.md#result), in
particular $S=m_1+m_2$ and the decimal torus field $K$.
Write $n^{(10)}$ for the factor of a positive integer $n$
coprime to 10. Define
$$
 C_0=\gcd(B,b,c),\qquad
 J=\left(\frac{\gcd(B,b)\gcd(B,c)\gcd(b,c)}{C_0^3}\right)^{(10)}.
$$
For **every** unbounded sequence in either branch the following
are equivalent.

1. Both $[B:b:c]$ and $[x:y:z]$ are algebraic over $K$.
2. $J$ is algebraic over $K$.
3. For some nonzero Laurent polynomial $P_0$ in the decimal
   powers over the small field,
   $$
        \sum_{\substack{p\ne2,5\\v_p(J)>v_p(P_0)}}\log_{10}p=o(S).
        \tag{1}
   $$

The third condition allows a fixed division of the powers.
In particular $\log\operatorname{rad}J=o(S)$ suffices by
taking $P_0=1$. The primes appearing at only one index after
common cancellation are entirely unrestricted. The same is
true of the common factor $C_0$.

The proof uses the **reciprocals of the three shares of the
denominator word**. Put
$$
  A=TB,\qquad D=Ub,\qquad C=c,\qquad \beta=A+D+C,\qquad
  (X,Y,Z)=(\beta/A,\beta/D,\beta/C).
$$
Then
$$
              XYZ=XY+YZ+ZX. \tag{2}
$$
Outside $2,5$ their least common denominator is exactly $J$.
Indeed cancel the common depth at each prime. A single
positive depth forces the word to have at least that depth,
and two positive depths must be equal and leave the word a
unit, by [the four-line calculation](word-conic.md#outside).
This proves the assertion. Also $[A:D:C]=[YZ:XZ:XY]$
at the sequence point.

### The easy implications

Assume 1 and represent the denominator point by a primitive
Laurent triple $(B_1,B_2,B_3)$ after division of powers.
Let $F_0$ be the product of the three pairwise Laurent gcds.
We have
$$
       \sum_{p\ne2,5}|v_p(J)-v_p(F_0)|\log_{10}p=o(S).
$$
Indeed the common scalar of the triple cancels from the
formula for $J$. For each pair remove its Laurent gcd and
use [Laurent divisibility](window-torus.md#division) for the
remaining two factors. The common numerical minimum for the
whole primitive triple costs $o(S)$ as in
[the normalization argument](word-specialization.md#orders).
All Laurent denominators outside $2,5$ cost $o(S)$ as well.
If $\chi$ is a monomial of lowest weight in $F_0$,
$v_p(F_0/\chi)=o(S)$ at $2,5$. Thus $J\chi/F_0$ has small
height by the product formula. This proves 2.

For 2 implies 3 take an equation for $J$ over the original
Laurent ring with nonzero constant term $P_0$. It expresses
$P_0/J$ as a polynomial in the integer $J$ with Laurent
coefficients. Hence even the full outside denominator of
$P_0/J$ has logarithmic size $o(S)$.

<a id="fibre"></a>

## 2. The affine model

Now assume (1). Adjoin any prescribed divided powers and
rename the torus field $K$. Use the affine coordinates
$$
              P_0 X,\quad P_0 Y,\quad P_0 Z
$$
over the torus, together with its coordinates and inverses.
Their outside denominators have **truncated** logarithmic
weight $o(S)$ by (1). Take the normalization of this affine
locus in $E=K(B/c,b/c,x/z,y/z)$. It is finite by
[projective algebraicity](word-curve.md#result).
It has log Kodaira dimension at most zero by
[the dimension bound](window-torus.md#dimension).
The proof there needs only the truncated count of primes
meeting the boundary. Passing to the normalization and
resolving projectively adds no such primes outside the
small base errors by properness.

The [affine-source subadditivity argument](dd-moving-surface.md#fibre)
therefore gives log Kodaira dimension at most zero on
each geometric generic component over the torus. In relative
dimension one the [curve version](window-torus.md#covers)
also suffices. On this fibre $P_0$ is a nonzero constant,
so the model is finite over the corresponding closed
subvariety of the fixed affine surface (2).

Here are two geometric properties of that surface. Consider
the graph in the product of the affine space of $X,Y,Z$
and the projective plane of $[A:D:C]$ defined by
$$
              AX=DY=CZ=A+D+C .
$$
It is the blowup of the three intersections of the line
$A+D+C=0$ with the three coordinate lines, with the strict
transforms of the coordinate lines removed. In fact two
projective entries cannot vanish, and near a single zero,
say $A=0$, the chart is exactly $X=(A+D+C)/A$.
It is smooth and proper over (2), and an isomorphism away
from the origin. For instance $X=0$, $Y=0$, $Z\ne0$
forces $[A:D:C]=[1:-1:0]$, and locally with $A=1$ one
recovers $C=X/Z$, $D=X-1-C$. The origin has the whole
proper transform of the line above it. On the completion
just described,
$$
                    \eta=d\log(A/C)\wedge d\log(D/C)
$$
has exactly simple poles at the boundary and no zeros.
Each blown-up point is on just one pole component, so the
Jacobian zero cancels that pole on the exceptional curve.

The second property is that **no nonconstant polynomial
curve** in (2) meets the region $X,Y,Z>0$. In fact suppose
none of its coordinates is identically zero and represent
$[1/X:1/Y:1/Z]$ by a primitive polynomial triple $[A:D:C]$
in the parameter. The three graph identities are polynomial
identities, so no two entries have a common root and each
divides $A+D+C$. Hence
$$
                  ADC\mid A+D+C .
                  \tag{3}
$$
The sum is nonzero. Its degree bound implies at most one
entry varies. If one varies the other two must be opposite,
which forces the corresponding one of $X,Y,Z$ to be 1
and the other two to be negatives of each other.
In particular such a curve misses the positive region.

<a id="surface"></a>

## 3. The surface case

Suppose the denominator point has transcendence degree two.
Then the geometric generic component is finite and dominant
over (2). Use the relative algebraic closure of $K$ in $E$
as constant field on the chosen component, with the ordering
induced by the sequence. We first work geometrically.

Take the normalization of the smooth completed graph above
in the covering field. Resolve it with reduced normal crossings
boundary $H$ over the three removed lines. The open part is
a proper smooth resolution of the original affine cover,
so its log Kodaira dimension is at most zero. The pullback of
$\eta$ gives
$$
            \operatorname{div}(\eta)+H\ge0,\qquad
            \kappa(K_{\rm surface}+H)=0 .
$$
We apply the [contraction and adjunction argument](dd-moving-surface.md#branch).
For clarity, the hypotheses on the completion used there
hold as follows.

* Every boundary curve dominating a boundary component of
  the target has coefficient zero in the displayed effective
  divisor, by the ramification formula. Every connected
  component of $H$ contains such a curve by finiteness of
  the normalization and connectedness of resolution fibres.
* Any curve of ramification over the smooth affine locus
  appears with positive coefficient. Thus its strict
  transform is contracted in the log surface minimal model
  program of the cited argument. By adjunction its
  normalization has genus zero and at most one point above
  $H$. If it maps to a curve in the affine surface it must
  meet $H$, since a complete curve has constant affine
  coordinates.

Consequently every branch curve away from the origin is
parametrized by polynomials in $X,Y,Z$. All such curves
avoid the positive region by Section 2. The argument allows
curves contracting to the origin on the target.

Over a real closure the positive region of (2) is
parametrized by the quadrant $u=A/C,\ v=D/C>0$.
After deleting finitely many points the cover is étale
there and the projective numerator map defined over it.
As in the [positive quadrant argument](dd-moving-surface.md#real)
the number of real lifts is constant on this connected
region, by the signature of the trace pairing. There is
a real lift by the generic ordering and real closed field
transfer. At every such lift the sphere and word require
$$
             L^2u^2+N^2v^2\ge(u+v)^2+2(u+v),
             \qquad L=P/T,\quad N=V/U.
             \tag{4}
$$
This fails on an open set with $u,v$ positive and
sufficiently small. This excludes the surface case.

<a id="curve"></a>

## 4. The curve case

Suppose the denominator point has transcendence degree one.
The normalization of the affine geometric generic curve has
a smooth completion of genus zero with one or two missing
points. Indeed it is affine and its log canonical degree
is at most zero. One point would give a nonconstant polynomial
curve in (2) through a positive point, already excluded.
Here and below, an identity forcing two coordinates to be
negatives of each other contradicts positivity directly in
the ordered function field.

With two missing points take a coordinate $w$ putting them
at zero and infinity over a splitting field. The three
functions $X,Y,Z$ are Laurent polynomials. Use a primitive
Laurent triple $[A:D:C]$ as in Section 2. The same proof
gives (3) in the Laurent ring. For each entry let $I_A,I_D,I_C$
be the interval from the smallest to the largest index in
$w$. Widths add in products, whence
$$
         |I_A|+|I_D|+|I_C|
           \le\big|\operatorname{hull}(I_A\cup I_D\cup I_C)\big|.
         \tag{5}
$$

If the two points are conjugate, the involution sends
$w$ to a constant times $1/w$. It takes the primitive
triple to a unit times itself since the projective point
is defined over the relative constant field. Hence the
three intervals have the **same centre**. By (5) at most
one has positive length. If none does, the projective
point is constant. Otherwise, dividing by a common monomial
makes two entries constant. By (3) the varying entry must
divide their sum, which again forces the constants to be
opposite. Both conclusions are impossible.

If the two points are individually rational, resolve the
graph with the two original projective points, retaining
the affine model of Section 2. It satisfies the truncated
boundary hypothesis of [the free parameter argument](word-parameter.md#result).
This already excludes DD. In A1 use the
[two bounds at fixed torus points](word-parameter.md#a1).
At the first, $D/A,C/A$ are bounded as $w$ varies over
positive values. Thus $I_D,I_C\subset I_A$ by looking
at zero and infinity in $w$. At the second, $A/D,C/D$
are bounded and $I_A,I_C\subset I_D$. Both torus points
can be taken generic so the endpoints of the intervals
are unchanged. Thus $I_A=I_D$ contains $I_C$, and (5)
forces the three intervals to be a common singleton. This
contradicts variation of the projective point.

Only transcendence degree zero remains. By (1) of
[the algebraicity theorem](word-curve.md#result) this
proves assertion 1 and completes the equivalence.
