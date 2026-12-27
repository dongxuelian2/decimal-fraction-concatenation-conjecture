# DD and A1. Allowing arbitrary extra multiplicative parameters

<a id="result"></a>

## 1. Two models with a logarithmic volume

Assume [(V)](window-torus.md#scope). Use the
[sequence fields](window-torus.md#scale) at scale
$S=m_1+m_2$, the small field $F$ and the decimal field
$K$ containing the powers $T,U,P,V$ of the two words.
Write $E=K([B:b:c],[x:y:z])$. The following argument
will be used for [lines in the denominator plane](word-lines.md#result).

In addition to the decimal powers take **any finite list**
of nonzero rational sequences $u$ of logarithmic height
$O(S)$ with
$$
         \mathfrak r(u)=
            \sum_{p\ne 2,5,\ v_p(u)\ne0}\log_{10}p=o(S).
$$
Both the primes and the multiplicities can vary.
Call the resulting field $K_*$. A multiplicative basis
modulo $F^\times$ gives a split torus over $F$ by
[the enlarged torus argument](word-radical.md#torus).
By the same argument the relative constants in $EK_*$ over
$K_*$ can be included by a finite étale cover with monomial
coordinates. Use this new field as $K_*$ and take the
component given by the sequence. The new coordinates still
have the displayed support property, since fixed positive
powers of them are monomials times small elements.

Use the graph over this torus with both projective points
and the sphere as in [the sphere proof](word-sphere.md#contacts),
removing simultaneous zeros of corresponding entries.
Use proper resolutions. We allow further removals of
negligible truncated outside count. Consider either of the
following situations.

* The two projective triples are algebraic over $K_*$.
* The geometric generic open curve is a projective line
  with two points removed and these points are individually
  rational over the relative constants.

Then the following assertions hold.

1. In **DD** the second situation is impossible. In the first
   one the two projective triples are already algebraic over
   the **original decimal field** $K$.
2. In **A1** put $A=TB,\ D=Ub,\ C=c$ and, as usual,
   $L=P/T,\ N=V/U$. Take torus coordinates separating the
   decimal directions from the extra ones. In the second
   situation also use a coordinate $w$ with the missing
   points at zero and infinity. At fixed generic decimal
   parameters, no ratio between $A,D,C$ can be a monomial
   of nonzero degree in one of the extra coordinates or
   in $w$, with the others held fixed.

The coordinates in the second assertion will be chosen
below. A monomial of nonzero degree in $w$ keeps that
property after a rescaling of $w$ over $K_*$.
In both situations the denominator entries retain a common
sign along positive rescalings of the chosen coordinates.

<a id="volume"></a>

## 2. Orders and integrality of terms

Write $\theta$ for the volume in the torus coordinates,
a wedge of logarithmic differentials. In the second case
$EK_*=K_*(w)$. Take respectively
$$
                \Omega=\theta,\qquad
                \Omega=\theta\wedge d\log w .
$$
The volume is regular over the open graph. In the second
case horizontal poles are missing and a vertical residue
vanishes on restriction of $\theta$. The volume has at
most simple poles on any smooth completion by the
logarithmic expression.

Here are details on the use of (V) with these coordinates.
The enlarged torus may have large outside denominators,
so a bound counting them with multiplicities would not
suffice.

### Divisorial estimates

Take a smooth proper completion resolving the graph,
torus maps and the boundary. Denote its reduced boundary
by $D_0$ and put
$$
                         Z=\operatorname{div}\Omega+D_0 .
$$
This divisor is effective. Its outside local heights sum
to $o(S)$ with **full** multiplicities. The same holds
on every fixed further resolution. To verify this use
[the volume comparison](window-curve.md#height) with
the first tensor power. On spreading over the small base
append the logarithmic differentials of a transcendence
basis there. The absolute form is still a logarithmic
wedge, and possible errors in relative divisor comparisons
over the discarded base are bounded by pullbacks of fixed
base divisors of height $o(S)$. The outside truncated count
of $D_0$ is $o(S)$ by the support hypothesis, properness
and the removals. All local terms of the effective log
divisor are bounded below up to the same base and model
errors. Thus (V) gives the stated bound. If additional
divisors are put in the boundary, their contribution with
multiplicities pays their additional truncated count and
we still retain the original $Z$.

At each of $\infty,2,5$ a replacement of a factor of
$\Omega$ by $d\log f$ gives a ratio to $\Omega$ of local
absolute value at most $\exp(o(S))$. Indeed put the zeros
and poles of $f$ and of the functions in the original
wedge into the enlarged boundary. Both wedges are now
logarithmic sections. At a place in this set of three
the local height in the original frame bounds the positive
logarithm of their ratio, as in the cited comparison.
This proves the claim, including when the replacement
gives zero.

Consequently each Laurent sum in the torus variables
and, when present, $w$, with coefficients in $F$, has
the local size of its largest term up to $\exp(o(S))$.
For a nonzero sum use the replacements to bound each
logarithmic derivative of the sum by this factor times
the absolute value of the sum. Iterate and isolate any
one term by interpolation in the integer exponents.
The reverse estimate is the triangle inequality.
The same argument in $w$ alone applies with arbitrary
coefficients in $K_*$.

### Above every prime of the torus

For each irreducible Laurent nonunit $Q$ of the torus
there is a divisor in the open model above $Q=0$ at
which $\Omega$ has order zero. First, the outside primes
meeting $Q=0$ **in the torus** have total logarithmic
weight other than $o(S)$. Otherwise the same dimension
argument would apply to the torus with $Q=0$ removed.
In addition to $\theta$ one could replace a factor with
$d\log Q$ to get an independent log section. The ratio
is a logarithmic derivative of $Q$, nonconstant for some
coordinate since $Q$ has distinct terms. This contradicts
[the dimension bound](window-torus.md#dimension).

At a divisor over the torus, including one removed from
the graph, the volume is regular if the divisor is vertical,
by the residue argument. If there were no asserted divisor,
all components above $Q=0$ over the torus would therefore be
in $Z$. This contradicts the full outside estimate. More
explicitly, resolve also the map to a product of projective
lines completing the torus. At primes where the sequence
reduces into the torus the pullback of the zero divisor of
$Q$ is bounded there by a fixed multiple of $Z$ in the
absence of such a component. This comparison of divisors
spreads away from small base errors.

The divisor found in this way dominates $Q=0$ and has
$\operatorname{ord}Q=1$, since two independent base
parameters vanishing at the centre, or order at least
two for a single one, force a zero of the volume.
In the case with $w$, if $j=\operatorname{ord}w$, then
$w/Q^j$ has transcendental residue over the field of $Q=0$.
Otherwise replacing $w$ by $w/Q^j$ in the wedge shows that
the volume vanishes there as well. This is exactly the
[vertical calculation](window-units.md#split).

### Two consequences

First choose primitive Laurent representatives of both
projective triples. Corresponding entries can be taken
coprime. In the case with no $w$ a common Laurent factor
would contradict the preceding paragraph. With $w$, a
common factor involving $w$ would give a simultaneous
zero on the generic open curve. At each of the finitely
many offending torus factors $Q$, use the replacement
$w\mapsto w/Q^j$ just described, all at once by a product.
After taking primitive representatives again, minimum
orders there are computed on the coefficients by
transcendence of the residue. This eliminates common
factors as in [the free parameter proof](word-parameter.md#sign).
Choose all coordinates positive at evaluation by signs.

Second, suppose a rational function $f$ on the graph is
an integer at evaluation. We may require it to be regular
by resolving its map to the projective line and removing
its poles, at negligible truncated outside cost. If we
are using the second situation here, we require that the
two ends are still the only missing points. This is
automatic by [curve subadditivity](window-torus.md#covers)
when the original two remain missing. Thus
$$
        f\in F[\mathbb T]\quad\text{in the first case},
      \qquad f\in K_*[w,w^{-1}]\quad\text{in the second}.
$$
For the first inclusion use the existence above each
torus prime to rule out a denominator. For the second,
use regularity on the open generic curve.

Every monomial term in the first expression, or every
term $f_j w^j$ in the second, has outside denominator
of logarithmic size $o(S)$, counting multiplicities.
Here is the pole comparison. Over the torus it is clear
in the first case. In the second it holds horizontally
by distinct powers at the two ends. At a vertical divisor
over the torus where $\Omega$ has order zero, the operator
$\partial=w\,d/dw$ preserves orders in the sense
$\operatorname{ord}(\partial g)\ge\operatorname{ord}g$:
the expression $\Omega\,\partial g/g$ is up to sign
$\theta\wedge d\log g$, regular by the vertical residue
argument. Interpolate in $\partial$.
At any boundary divisor where the volume has a simple
pole, **every** coordinate logarithmic derivative
preserves orders by the same argument using that the
replacement wedge has at worst a simple pole.
All other divisors still to be considered belong to $Z$.
Thus on a common resolution the polar divisor of a
term is bounded by that of $f$ plus a fixed multiple
of $Z$, proving the assertion. Sums of terms have the
same denominator bound.

<a id="apply"></a>

## 3. Applying the two word inequalities

Choose the torus basis extending a basis of the saturation
of the subgroup of the original decimal powers. This
separates the decimal and extra coordinates. Along any
integral rescaling by a positive parameter the denominator
entries retain a common sign by
[the first-zero argument](word-specialization.md#zero)
and the coprimality just proved. The same holds along
successive such rescalings at generic points. Therefore
with $u=A/C,\ v=D/C$ we may use
$$
 \begin{gathered}
     (Lu)^2+(Nv)^2\ge (u+v)^2+2(u+v),\\
     |1+(Px+Vy)/z|\ge 1+u+v .                                \tag{1}
 \end{gathered}
$$
As usual rational directions can preserve all needed
equalities and strict inequalities of the real weights or
of the orders at one decimal prime. This uses the local
order rule above. All equalities of weights to be retained
are rational linear conditions on a finite vector. We use
the notation $r,s,m,n,d,k$ of
[the length comparison](word-curve.md#cost).

### DD

In a direction to zero given by a decimal prime, $L,N$
remain bounded. If $m>0$ and $\nu_p(c)=\lim v_p(c)/S=0$,
both $u,v$ tend to zero. Otherwise with $m>0$ the numerator
$z$ is a unit at this prime and the correction $(Px+Vy)/z$
tends to zero since $n\ge m$. The second inequality of (1)
then also makes both $u,v$ tend to zero. Either conclusion
violates the first inequality because of its linear term.
Thus $m=0$. Now $s>0$ by [C04](common.md#c04), $u$ tends
to zero and $v$ has nonnegative order. If $n>0$, $N$ tends
to zero, impossible again in the first inequality. Hence
$m=n=0$.

It follows that $r>0$ by [the middle estimate](word-specialization.md#middle).
Also $k>0$, since otherwise at real infinity $TB$ dominates
with $L,N$ constant over $F$. A nearby integral direction
can retain this dominance and separate all monomials used
in the sphere point. Taking leading terms then gives a
point over $F$ with $Lw_1=1$, in the unit sphere notation
$w_i=r_i/\mathcal R$. This contradicts the
[modulo 4 argument](word-sphere.md#result) for $L^2-1$.

The entries $c,z$ are now small and the actual integers
$B,b$ are in the field of the graph. In the second situation
write them as Laurent polynomials in $w$. In the first
situation regard them as Laurent polynomials in any one
extra torus variable, also denoted here by $w$.
If one varies, invert $w$ if necessary so the larger
of their two highest indices is positive.

We apply the [highest coefficient argument](word-parameter.md#dd)
with the following detail about the other torus variables.
At a prime $p=2,5$ send all the other variables toward
their orders $\nu_p$, using a parameter tending to zero,
and make $w$ grow with arbitrarily large exponent.
Thus $L\to0$, and $N>1$ is fixed in $F$. Since the higher
index is positive, one of $MB,b$ with $M=10^{m_2}$
dominates $c/U$. If $MB$ dominates $b$ strictly then
(1) is impossible. If $b$ dominates $MB$ strictly the
leading sphere point can be taken over $F$ by a small
perturbation separating monomials while retaining the
strict inequalities. That point has $Nw_2=1$, again
impossible modulo 4. Consequently the two highest
indices are the same $j>0$ and the corresponding terms
$B_j w^j,b_j w^j$ satisfy
$$
                  \nu_p(b_j w^j)=s+\nu_p(B_j w^j)
                         \quad(p=2,5).
$$
Indeed any strict comparison of coefficient orders would
give one of the two strict dominances by Section 2.
The integrality of $B$ gives $\nu_p(B_j w^j)\ge0$ by the
local order rule, and the real exponent of $b_j w^j$ is
at most $s$. By the outside denominator bound in Section 2
the product formula now gives $b_j w^j/M\in F$,
contradicting the nonzero index.

Thus neither denominator can depend on $w$. In the second
situation the actual $B,b$ now belong to the torus field
as well. If there is an extra torus
variable, the preceding argument in it needs the Laurent
property for $B,b$ over the torus. This follows from the
existence above every torus prime since $B,b$ are regular.
The individual torus terms are regular over the torus and
the same simple-pole comparison at its boundary applies.
Thus $B,b$ are independent of all extra variables in both
situations. They are algebraic over $K$, and so is the
numerator point by [the conic theorem](word-curve.md#result).
This proves the DD assertions.

### A1

When $k>0$ one must have $G=-d>0$. Indeed if $G=0$
then $N\in F$ is at most 1, and sending $L$ to zero
contradicts (1). The exponent vectors of $L,N$ must
point in opposite directions since otherwise both can
be made small together. Thus we have two choices of
generic torus parameters, one with $L>1,\ N\le1$,
the other with $L<1,\ N>1$. At the first, (1) bounds
$D/A,C/A$ above as a single extra variable or $w$ varies
over positive values. At the second it bounds $A/D,C/D$
above. The bounds are independent of that variable
because $L,N$ stay fixed under this variation.
They exclude any nonconstant monomial ratio in that
variable, as in [the two specializations](word-parameter.md#a1).

When $k=0$ we must have $r=0$ by the leading sphere
argument above with $N$ bounded at real infinity.
Thus $B$ is small. The actual integers $b,c$ are now
available. In the case with $w$ they are Laurent
polynomials in $w$ bounded at both ends by the first
choice of parameters, hence independent of $w$. In the
torus field they are Laurent polynomials by Section 2,
so the same argument applies to any extra variable.
This proves all the assertions.
