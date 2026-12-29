# DD and A1. Which multiple points can obstruct the area proof?

<a id="result"></a>

## 1. A local alternative

Keep the hypotheses of the [double-cover test](word-branch-triangles.md#result).
Let $P_i$ be the point on the $i$-th coordinate side where
$X+Y+Z=0$, and $V_i$ the opposite coordinate vertex. Use
$x=X/Y,z=Z/Y$. We say that a point **retains multiplicity
three** if it has multiplicity three and the strict transform
after blowing it up has multiplicity at least three somewhere
above it. We use geometric points throughout.

At least one of the following is necessary.

1. On the plane torus or at one of the $P_i$, the branch curve
   has multiplicity at least four or retains multiplicity three.
2. Blow up a vertex $V_i$ and look at the strict transform
   on its exceptional line away from the two coordinate
   directions. At one of these points the same alternative
   as in item 1 holds, or $v_i=\operatorname{mult}_{V_i} f$
   is odd and the strict transform has multiplicity three.
3. At infinity, 2 or 5 a nonzero normalized order on $(x,z)$
   selects an edge of the Newton polygon, and the **actual
   ratio at that place** reduces to a root of multiplicity
   at least three of the edge polynomial.

For item 3, select terms of minimum order. If the primitive
direction of the edge is $(i,k)$, put $T=x^i z^k$ and
write its sum as a monomial times $P(T)$, $P(0)\ne0$.
The assertion is that some irreducible $R\in F[T]$ satisfies
$$
           R^3\mid P,\qquad \nu(T)=0,\qquad \nu(R(T))>0 .      \tag{1}
$$
Here $\nu$ is normalized at scale $S$, so the last inequality
requires exponential accuracy. At infinity $ir=ks$ with
$r+s=1$, in particular $r,s$ are rational. At $p=2,5$ it requires
$$
      i\big(s+\nu_p(b_1)-\nu_p(b_2)\big)
        = k\big(m+\nu_p(b_2)-\nu_p(b_3)\big).
$$
A multiple root on an edge unused at these places contributes
nothing to item 3. The test leaves open the alternatives as
stated. In particular it does not exclude a direction where
a triple point persists after blowing up.
Under the [extra hypotheses on the prime counts](word-branch-multiplicity.md#result)
there is also a bound on the torus multiplicities in terms
of those on the edges.
For equal decimal depths in the first two positions
the [direction test](word-branch-direction.md#result)
there requires the specific primitive direction $(1,1)$.

<a id="local"></a>

## 2. A two-derivative estimate after blowing up

We give the local calculation so that no classification of
surface singularities is needed. Use a regular area form
$\Omega$ in a smooth two-dimensional base chart. For a divisor
on a smooth model upstairs put $K=1+\operatorname{ord}\Omega$.
For a distinguished valuation use instead the maximum order
of coefficients in a fixed finite list of expressions of
$\Omega$ as a multiple of a wedge of logarithmic differentials,
as in the [square-value test](word-square-values.md#test).
We specify the expressions through the differentiations below.

Suppose the centre is a point on a reduced curve $g=0$ of
multiplicity two or three. In the latter case assume no point
of multiplicity three remains after one blowup. Then
$$
                           \nu(g)<2K .                        \tag{2}
$$
In local parameters $u,v$ of positive orders, a partial
derivative in $u$ costs at most $K-\nu(v)$. This follows
by replacing $du\wedge dv$ with a multiple of
$d\log g\wedge d\log v$. The analogous rule holds in $v$.
Thus order two follows by taking a unit second derivative.

For a triple point choose $u$ of smaller or equal order
$\alpha>0$. If the direction does not annul the cubic initial
form then $\nu(g)=3\alpha<2K$ since $K\ge2\alpha$.
Otherwise in the corresponding blowup chart let $w$ be
the direction coordinate translated to that root and put
$\gamma=\nu(w)>0$. We have
$$
       g=u^3 G(u,w),\qquad \Omega=\text{unit}\cdot u\,du\wedge dw,
       \qquad K\ge 2\alpha+\gamma .
$$
A partial in $w$ costs at most $K-2\alpha$, one in $u$
at most $K-\alpha-\gamma$. Apply this to $G$.

* If a first or second derivative purely in $w$ is a unit,
  then $\nu(g)\le 3\alpha+2(K-2\alpha)<2K$.
* If $G_u$ is a unit, then $\nu(g)\le K+2\alpha-\gamma<2K$.
  For a unit mixed partial the bound is $2K-\gamma$.
* In the remaining case $G_{uu}$ is a unit by the hypothesis
  on the strict transform. The bound is $2K+\alpha-2\gamma$,
  sufficient if $2\gamma>\alpha$. If $2\gamma\le\alpha$,
  the unique lowest term of $G$ is its nonzero cubic in $w$.
  Indeed the other possible terms are in $(w^4,uw^2,u^2)$.
  Thus $\nu(g)=3\alpha+3\gamma<2K$.

These calculations work at closed points over $F$ without
adjoining constants to the sequence field. Use local parameters
over $F$ with independent differentials, lifting any needed
residue coefficients from the local ring. On the blowup
one can use a separable local equation for the direction
in the exceptional line as $w$. Its derivative is a unit.
The asserted ideal containments follow by Taylor expansion
in the regular local ring. Only the singular points and the
directions of their tangent cones need these choices,
a finite list by reducedness. At a smooth zero in the torus
one uses a unit logarithmic partial directly, giving
$\nu(g)\le K$.

<a id="orders"></a>

## 3. Applying the estimate to the square-value test

Suppose all three alternatives in Section 1 fail. Use
$\eta=d\log x\wedge d\log z$ and its logarithmic order $k$
as in the [open estimates](word-square-values.md#open).
For a divisorial order, whenever $\nu(g)$ is even, (2)
gives $\nu(g)\le2(k'-1)$ with $k'=K$ by integrality.
On the open graph the following bounds suffice for the
tensor of power two.

* At three units take $\Omega=\eta$ and a chart equation
  $g$ of $f$. Its order is even. At a smooth zero use
  $k\ge\nu(g)$ and the same parity, and away from the
  zeros use regularity of $\eta$.
* At a single depth $t$ the image is $P_i$.
  An ordinary regular volume has $K=k+t$ since $\eta$
  has one coordinate pole. For multiplicity at least two
  apply (2) to $g$ to obtain
  $\nu(g)-2(k-1)\le 2t$. Thus a cost of two suffices
  **also at a triple contact**. For multiplicity at most
  one retain the original cost zero by parity.
* At a double depth $t$ the image on the blowup of $V_i$
  is away from the axes, since the two orders agree.
  In a chart write $g=u^{v_i}G$ with $\nu(u)=t$.
  Again $K=k+t$ for ordinary volume in this chart,
  since $\eta$ is a unit times $du/u\wedge dw$.
  We need $\nu(G)\le2(K-1)$. At a smooth zero use a unit
  first partial and the positive order of the other
  parameter if the centre is closed. The centre of a
  zero on the exceptional line is closed since $G$
  is the strict transform. At a double point two partials
  likewise cost at most $2(K-1)$. At a triple point
  $v_i$ must be even by failure of item 2, so $\nu(G)$
  is even. Use (2). This gives exactly the old cost
  $v_i+2$ per shared depth.

At any distinguished place we must bound the order of $f$
above its minimum term order by $2k$. If both variable
orders vanish, use (2) in the torus, or a unit logarithmic
partial at a smooth zero. Otherwise the minimum face is
proper. Failure of (1) means that a logarithmic derivative
through order two, including the original polynomial, has
the minimum order, by the
[face calculation](word-square-values.md#sharper).
This suffices even if other roots of the same face have
higher multiplicity.

<a id="finish"></a>

## 4. Completing the reduction

We now have the [area inequality](word-newton-area.md#normals)
with $h=2$, charging two at each $u_i\ge2$ and zero elsewhere.
The [contact proof](word-branch-contacts.md#result) uses
only the length-two segment and vanishing of first derivatives
for a charged point. These remain valid for multiplicity
three. In the width-one argument the contact at $P_3$ has
multiplicity exactly two. Indeed if $f=f_0(x)+zf_1(x)$
had multiplicity three there, $(x+1)^2$ would divide
both coefficients, contrary to reducedness.

For clarity the residual test in that argument also survives.
On removing $X+Y$, the excess over the minimum term order
at a distinguished place can only decrease, since initial
forms multiply. The order of the strict transform at a
double depth can only decrease as well. At a torus zero
the residual order is bounded by the full order in a unit
chart, so the estimate for the full order suffices.
At the first two single contacts $X+Y$ is a unit, and at
the third the residual multiplicity is one, costing one
by the unrefined single-depth estimate.

Thus all charged contacts are excluded. The
[small polygons](word-branch-triangles.md#shape) now give
the same contradiction without any further multiplicity
hypothesis. This proves the alternative.
