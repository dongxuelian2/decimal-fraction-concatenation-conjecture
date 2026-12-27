# DD and A1. The projection to the sphere

<a id="result"></a>

## 1. Three generically finite projections

Assume [the truncated inequality (V)](window-torus.md#scope).
Use the decimal torus field $K$ of the
[two projections](word-dual.md#result) on an unbounded
sequence of lifts. Let
$$
 A=[a_1:a_2:a_3],\qquad B=[b_1:b_2:b_3],\qquad
 W=[p_1:p_2:p_3:H]=[a_1/b_1:a_2/b_2:a_3/b_3:\mathcal R].
$$
Then
$$
 \boxed{\quad K(A,B,W)\ \text{is finite over each of }
                       K(A),\ K(B),\ K(W).\quad}              \tag{1}
$$
The third assertion is new here. In particular if $W$ is
algebraic over the powers then both words are projectively
algebraic. If the joint locus has relative dimension two,
its sphere image is dense in the quadric. These statements
concern algebraic dependence along sequences. They still allow
all three points to vary together.

The three projections have different fibres in the ambient
equation. With $B$ fixed one obtains a conic. With $A$ fixed
one obtains a curve of genus four. With $W$ fixed one obtains
a **line with three marked points**. We will count the
possible coincidences of the marked points as $W$ moves.

### The line

Write $X=(P,V,1)$ and $Y=(T,U,1)$ as in
[the cubic section](word-dual-differential.md#curve),
$L_i=X_i/Y_i$. Then
$$
 \sum p_i^2=H^2,\qquad
 G_i=X_i p_i-Y_i H,\qquad
 \sum G_i b_i=0,\qquad A=[b_1p_1:b_2p_2:b_3p_3].            \tag{2}
$$
All $G_i$ are nonzero at the sequence point. Indeed if
$L_i\le1$ this follows by positivity, and otherwise
$G_i=0$ would express $L_i^2-1$ as a sum of two rational
squares at evaluation. This is impossible modulo 4 after
removing powers of 2 from a common denominator.
The three linear forms $G_i$ have no common zero on the
geometric quadric over $K$. Such a zero would require
$L_1^{-2}+L_2^{-2}=0$, impossible in the ordered field.

Suppose the projection to $W$ is not generically finite.
Then $B$ is generic on the line in (2) over $K(W)$.
Since the whole locus has transcendence degree at most
two by [the conic result](word-curve.md#result), $W$ has
transcendence degree zero or one. Use the
[open graph construction](word-fibre.md#models), removing
the simultaneous zeros of $a_i,b_i$ for each $i$. There
is no outside cost for this removal by reducedness. Make
the fixed division of decimal powers there so that $K$ is
relatively algebraically closed in the field of the graph.

If $W$ has degree of transcendence zero, the geometric
generic fibre over the torus is the line with at least
three points removed. Indeed each $b_i=0$ forces $a_i=0$
there, and these three points are distinct by $G_i\ne0$.
This has log general type, contrary to
[the fibre bound](word-fibre.md#models).

Henceforth $W$ has transcendence degree one. Let $C$ be
the smooth projective normalization of its image curve on
the sphere, and $e$ the degree of the pullback of a hyperplane.
The coordinates $p_i,H$ are now sections on $C$, with no
common zero. The curve is geometrically integral by the
choice of constants. We work on a proper resolution of the
generic open graph also resolving its map to $C$.
The surface is birational to
$$
         C\times\ell,\qquad
         \ell=\{\tau_1+\tau_2+\tau_3=0\}\subset\mathbb P^2,
         \qquad [\tau_1:\tau_2:\tau_3]=[G_1 b_1:G_2 b_2:G_3 b_3].
                                                                  \tag{3}
$$
Indeed this diagonal transformation is invertible over $K(C)$.
The three points $Q_i=\{\tau_i=0\}$ on $\ell$ are distinct.

<a id="contacts"></a>

## 2. Which marked points can occur?

On $C$ let $Z_i$ be the common zero divisor of $p_i$ and
$H$, with the minimum of their two orders at each point.
Write
$$
        D_i=\operatorname{div}_0(G_i)-Z_i\ge0,\qquad
        \sum_i Z_i\le\operatorname{div}_0(H).                  \tag{4}
$$
Indeed two $p_i$ cannot vanish at a zero of $H$. Denote
by $R$ the reduced set of points where two of the $G_i$
vanish. Such points are disjoint from the $Z_i$.

We record the following properties of the generic open
graph. All order assertions hold also for divisorial
valuations centred on it, including after base change
to the geometric generic fibre.

* The curve coordinate avoids $R$.
* Over the generic point of $C$ all three $\tau_i$ are
  nonzero on the open part.
* At $P_0\in C\setminus R$ with $a=\operatorname{ord}_{P_0}D_i>0$,
  let $z$ be a local parameter at $P_0$. For a valuation $v$
  centred above it on the open part,
  $$
            v(\tau_i/\tau_j)\ge a\,v(z)\qquad (j\ne i).      \tag{5}
  $$

To prove these facts, normalize each projective tuple
locally to minimum order zero. Put $t=\max_i v(b_i)$.
By the argument of [the cubic section](word-dual-differential.md#outside)
we have
$$
                    v(p_i)=t+v(a_i)-v(b_i).
$$
If only $b_i$ has positive order, $p_i,H$ are units while
$p_j,p_k$ have order at least $t$. If $b_j,b_k$ have
positive order, they must have the same order $t$.
Indeed unequal orders would leave only one $p_s$ a unit,
so $H$ would be a unit, whereas in (2) the only term of
order zero would be $G_i b_i$. For equal orders the sphere
and the line give
$$
      v(p_i)\ge t,\qquad v(H)\ge t,\qquad
      v(p_j)=v(p_k)=0 .                                    \tag{6}
$$
Here the bound on $H$ follows by solving the line for $G_i$.
These two possibilities prove the second assertion.
At a point of $R$ the remaining $b_i$ would have to vanish.
Neither possibility permits this, since with just that one
zero the other two $G$'s are units, and (6) allows only
one $G$ to vanish. A point on the graph can be tested by
a divisorial valuation centred there, so the first assertion
also follows.

At the point in (5), $G_j,G_k$ are units. Neither $b_j$ nor
$b_k$ can vanish alone, since that would force $p_i=0$
and $H\ne0$ in the residue field and make $G_i$ a unit.
If both vanish, (6) gives
$t\le v(z)\operatorname{ord}_{P_0}Z_i$. Otherwise $b_j,b_k$
are units. This proves (5), including any higher contact
between $p_i$ and $H/L_i$.

### At least one common zero with $H$

Some $Z_i$ is nonzero. Otherwise (6) never occurs.
All three reciprocal shares $\beta/(Y_i b_i)$ would then
be regular on the generic open graph. At a single denominator
zero of order $t$, (2) gives $v(\beta)\ge t$ since $H$ is
a unit and every $b_s p_s$ has order at least $t$.
Regularity follows by normality.
By [clearing vertical poles](word-fibre.md#affine) a common
nonzero Laurent multiple of the shares would have negligible
truncated outside denominator count. The
[reciprocal share criterion](word-shares.md#result) would
give transcendence degree zero for the two projective
words, a contradiction.

Over a real closure of $K$ there are no real zeros of $H$
on $C$, by the sphere. Hence $e$ and all $\deg Z_i$ are
even. In particular $e\ge2$. If some $D_i$ is zero, then
$G_i/H$ is constant by (4), and so is $p_i/H$.
If $e=2$, the curve is a plane conic. It contains the
two conjugate points on the quadric given by $p_i=H=0$
for some $i$, since $Z_i\ne0$. Its plane therefore has
equation $p_i=cH$ for some $c\in K$. To see the plane
assertion directly, a line bundle of degree two on a smooth
curve has at most three independent sections, by successively
imposing vanishing at points. The image is not a line since
it has degree two and the normalization is birational.
In each of these cases we use [Section 5](#circle).

<a id="count"></a>

## 3. Counting log pluricanonical sections

We first treat $R=\varnothing$ and $e>2$, with each $D_i$
nonzero. Work over algebraically closed constants.
For each point $P_0$ in the supports of the $D_i$ record
the unique index $i$ and the multiplicity $a$ there.
Let $D$ be the reduced sum of these points. If $g$ is
the genus of $C$, then
$$
                 2g-2+\sum_{P_0\in D}\left(1-\frac1{2a}\right)>0 .
                                                               \tag{7}
$$
In fact $\sum a\ge 2e$ by (4), each $a\le e$, and there
are at least three points. Five or more suffice immediately.
With four, some $a>1$. With three the sum is at least
$f(e)+f(e-1)+f(1)>2$ for $f(u)=1-1/(2u)$, $e\ge3$.
Indeed decreasing the total to $2e$ and transferring units
from a smaller to a larger entry within $[1,e]$ cannot
increase the sum, by monotonicity and concavity.

On the product in (3) take $l$-fold log canonical forms
with vertical boundary $D$ and horizontal boundary the
three $Q_i$. They are sections of
$$
        l(K_C+D)\ \boxtimes\ \mathcal O_\ell(l)
$$
in additive notation on the first factor. Since
$K_\ell+\sum Q_i$ has degree one, their dimension is
$(2g-2+\deg D)l^2+O(l)$ by Riemann–Roch.
At each $(P_0,Q_i)$ write $z$ for the base parameter and
$w=\tau_i/\tau_j$ for a parameter on the line. In the
coefficient of the local log frame
$(d\log z\wedge d\log w)^{\otimes l}$ require vanishing of
the monomials
$$
                    z^b w^c,\qquad b+ac<l.
$$
These are at most $l^2/(2a)+O(l)$ linear conditions.
By (7) a space of dimension $\gg l^2$ remains.

All these sections give log pluricanonical forms of the
generic open surface. To check this, take a common smooth
resolution with the product, resolving all boundaries.
Pullback of the product log forms has at worst logarithmic
poles everywhere. At a divisor over the open part mapping
to $P_0\in D$, (5) gives order at least $l$ for the
coefficient in the log frame, so the pulled-back form is
regular there. At another point of $C$ the base differential
is regular. Its wedge with a fibre log differential has no
residue along a divisor mapping to that point, since the
base parameter is constant there. This holds for tensor
powers by using the regular wedge as frame. A divisor
dominating $C$ in the open part never meets a generic
horizontal pole by Section 2. This proves the assertion.
The generic open surface thus has log general type,
contrary to [the fibre bound](word-fibre.md#models).

<a id="affine"></a>

## 4. A missing point on the curve

Suppose $R\ne\varnothing$ and every $D_i$ is nonzero.
The curve $C^\circ=C\setminus R$ is affine. Use
[the affine construction](word-fibre.md#affine) with
generators of its coordinate ring, pulled back along the
resolved map to $C$. Also include all $\tau_i/\tau_j$
multiplied by suitable nonzero functions of $C^\circ$.
This is possible since the ratios have no poles over the
generic point of $C$ in the open part. The finitely many
vertical poles are cleared with functions on the affine
curve. The field generated over $K$ is the whole surface
field by (3).

On the geometric generic fibre of this affine model the
map to $C^\circ$ is regular, and the three $Q_i$ are still
missing on the general fibre over $C^\circ$. If
$2g-2+\#R\ge0$, the log Kodaira dimension is at least one
by [curve subadditivity](window-torus.md#covers).
Indeed the general fibre is an open subset of the projective
line with at least three points missing, using (3) and
the regular scaled ratios. This contradicts the affine bound.

It remains that $g=0$ and $R$ consists of one point, necessarily
rational over $K$. Identify $C^\circ$ with the affine line
of coordinate $t$ over $K$. At the missing point choose the
index $i$ for which $G_i$ is nonzero. All of $D_i$ is then
on the affine line and has even degree at least two. Let
$P(t)$ have zero divisor $D_i$ there. In making the affine
model also include
$$
                \frac{B(t)}{P(t)}\frac{\tau_i}{\tau_j}
                \quad\text{for one } j\ne i,
                \qquad \gcd(B,P)=1 .
$$
By (5) this is possible. The required poles to clear are
over finitely many other points, so $B$ can be chosen
coprime to $P$. Consequently (5) with this $j$ holds on
the affine model too, since its displayed function and $t$
are regular there.

For clarity, identify the linear sections $\tau_i$ on
$\ell$ with log differentials under
$\mathcal O_\ell(1)\simeq K_\ell+\sum Q_i$. The section
$\tau_i$ has a simple zero at $Q_i$ **in the log frame**.
If $P$ has at least two distinct roots, take base
differentials with simple poles allowed at two of them and
at the missing point. This is a two-dimensional space.
Multiply by the horizontal log section $\tau_i$ using the
exterior product. Formula (5) and the regularity check of
Section 3 give two independent log canonical sections.
If $P$ has just one root, its multiplicity is at least two.
Square a base differential with simple poles at that root
and the missing point. Use the two independent horizontal
sections $\tau_i^2,\tau_i\tau_j$ in degree two.
Even the single vanishing factor $\tau_i$ gains order at
least two over the root, so both sections again work.
Each case contradicts the affine bound.

<a id="circle"></a>

## 5. A constant sphere coordinate

Suppose $p_i=cH$ with $c\in K$. The original ordering
gives $0<c<1$ and $X_i c-Y_i\ne0$. The image curve must
be the smooth conic
$$
                   p_j^2+p_k^2=(1-c^2)H^2 .
$$
On the generic open graph $b_i$ never vanishes. In fact
a single zero would require $p_j=p_k=0$, and a double
zero involving $b_i$ would require $H=0$ and $p_i$ a unit.
Likewise neither $b_j$ nor $b_k$ can vanish alone,
since $p_i$ cannot vanish when $H$ is a unit.
When both vanish they have the same order by (6). Thus
we may take the affine model of Section 4's construction
using the regular functions
$$
                  b_j/b_i,\quad b_k/b_i,\quad
                  b_j/b_k,\quad b_k/b_j .
$$
They generate the denominator field over which the whole
field is finite by [the conic argument](word-curve.md#result).
On resolving the normalization of the geometric generic
fibre, retain the maps to $C$ and $\ell$ by a proper
modification. The ratios are still regular, so $b_i$ can
be set to 1 and $b_j/b_k$ is a unit.

Each of $G_j,G_k$ has two simple zeros on the conic, none
over $H=0$. For example a multiple zero of $G_j$ requires
$1-c^2=L_j^{-2}$. This is impossible for $L_j\le1$.
For $L_j>1$, $(L_j c)^2=L_j^2-1$ is impossible on
specializing to the sequence of rationals, as in Section 1.
At a common zero of $G_j,G_k$ the line would force $G_i=0$,
so this curve point is missing from the affine model.
At an unshared zero of $G_j$, the ratio
$\tau_j/\tau_k=(b_j/b_k)G_j/G_k$ has at least the order
of the local base parameter, and conversely for $G_k$.
Above the generic point of $C$, $b_j,b_k$ cannot both
vanish since $G_i\ne0$ there, so all three marked points
of the line are still missing.

Take on $C$ a differential with simple poles at the two
zeros of $G_j$, and on $\ell$ the log section $\tau_j$.
Their exterior product extends as a log canonical form
by the same check as in Section 3. Interchanging $j,k$
gives an independent section, since $\tau_j/\tau_k$ varies
on the line. This last contradiction to the affine bound
proves (1).
