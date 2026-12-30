# DD and A1. A pencil through the actual contact

<a id="result"></a>

## 1. Excluding the quadratic cover

Consider an infinite DD or A1 sequence with $S=m_1+m_2\to\infty$
and $|s_2|+|s_3|=o(S)$. Assume [(V)](window-torus.md#scope).
Write $D=F(\mathcal B)$ for the denominator field and $E$ for
the joint field of the two projective words and the sphere.
Suppose $[E:D]=2$, and let $f$ be the reduced homogeneous
[branch equation](word-branch-triangles.md#result). Then
$$
 \boxed{\quad J_1J_3=0\quad\text{or}\quad E_1\ne E_2\quad
 \text{or}\quad \exists i\colon U_i>0,\quad
                        \operatorname{mult}_{P_i} f\ge2 .\quad} \tag{1}
$$
Here the [prime weights](word-square-values.md#test) are
normalized logarithms, and $P_i$ is the point $A_i=\sum A_j=0$.
In particular the quadratic cover is impossible under all
the hypotheses of the [direction theorem](word-branch-direction.md#result).
This does not treat covers of larger degree or isolated solutions.

Suppose none of the three alternatives in (1) holds.
Use $x=X/Y$, $z=Z/Y$ initially. Take the actual edge with
a root of maximum multiplicity $h$ from that theorem. Its
direction is $(1,1)$. Interchange $x,z$ if necessary so the
edge has **outward normal $(1,-1)$**. Use this order of the
coordinates throughout. Two normals require special care,
$$
                           (-1,0),\qquad (0,1).                 \tag{2}
$$
An actual root requires positive order of the edge polynomial
in the unit ratio, as in
[the local test](word-branch-jets.md#result).

The proof uses the curves
$$
                  z(x-\xi)=T_0,\qquad \xi\in\bar F,           \tag{3}
$$
where $T_0$ is the root of multiplicity $h$ in $T=xz$.
The intersection at $z=0$ leaves a bound on the degree in
$z$ after substitution. This note proves the local estimates.
[The comparison of widths](word-branch-axes.md#result)
completes the proof of (1).

<a id="coordinates"></a>

## 2. Normalization and two degree bounds

By the direction theorem $h\ge3$, $T_0\in F^\times$ and the
selected edge has lattice length between $h$ and $3h/2$.
Translate the polygon by a lattice vector so the edge has
endpoints $(0,0)$ and $(h\ell,h\ell)$, with $1\le\ell\le3/2$.
We work with the translated Laurent polynomial $f$ for computing
multiplicities and **excess orders** (order minus minimum term
order). Translation changes neither. The original homogeneous
equation is still used for the square-value tensor.

Divide exponents by $h$ in the polygon $P$ and put
$$
 \begin{gathered}
 \epsilon=1/h,\qquad
 0\le k-i\le d,\quad d=\max_P(k-i),\\
 \max_P k=1+X_*,\qquad \min_P i=-Y_*,\qquad
 H_*=1+X_*+Y_* .
 \end{gathered}                                                 \tag{4}
$$
Here $X_*,Y_*\ge0$. In the chart $t=z$, $T=xz$ write
$$
            f=\sum_{j=0}^{hd}t^j f_j(T).
$$
Let $hM$ be the ordinary multiplicity at $(t,T)=(0,T_0)$.
There is no factor $T-T_0$. More generally no fibre (3)
defined over $F$ can be a component. Such a curve is rational
over $F$ and the quadratic extension ramifies with unchanged
residue field there. Its projective sphere point specializes
to that rational function field. On the curve one can then
specialize to the original first coordinate vertex by letting
$t$ tend to zero in the original order, or to infinity in the
interchanged order. This contradicts the
[first vertex test](word-quadratic-cover.md#vertices).
Consequently some $f_j(T_0)$ is nonzero and $M\le d$.

Make the substitution in (3), clearing the negative powers of
$T$ by multiplying by $T^{hY_*}$. The resulting polynomial is
$$
  B(t,\xi)=\sum_{(i,k)\in P} b_{ik}\, t^{h(k-i)}
                              (T_0+t\xi)^{h(i+Y_*)} .          \tag{5}
$$
Only actual terms are included. Its lowest $t$ degree is
$hM$, by the nonzero initial homogeneous part at the contact.
The largest is at most $hH_*$. Define
$$
 N=H_*-M+\delta,\qquad
 \delta=\begin{cases}
 \epsilon &\text{if some geometric fibre (3) is a component},\\
 0 &\text{otherwise}.
 \end{cases}                                                   \tag{6}
$$
The coefficient gcd in $\bar F[\xi]$ of (5) as a polynomial
in $t$ is squarefree. In fact a factor $\xi-\xi_0$ gives
the corresponding fibre of $f$, which is reduced, and the
clearing factor $T_0+t\xi$ cannot give a constant fibre.
In particular $\delta\ne0$ requires at least two conjugate
fibre components.

<a id="other"></a>

## 3. Multiplicities away from the contact

Put $\delta_T=\epsilon$ if some geometric fibre $T=\text{constant}$
in the torus is a component, and zero otherwise. Write $\mu$ for
the maximum multiplicity on the plane torus. We use
$$
     p_0=\max(\tfrac12,d+\delta_T,2\epsilon),\qquad
     \mu/h\le\min(d+\delta_T,N).                              \tag{7}
$$
Indeed restrict to a fibre $T=\text{constant}$, removing it
first if it is a component. The remaining restriction is
nonzero of $t$ degree at most $hd$. Similarly restrict to
(3) and use (5) after removing the common power $t^{hM}$.
A removed component adds one to the multiplicity. If
$\delta_T>0$ the component and at least one conjugate both
contribute to the selected edge away from $T_0$. Hence
$\ell\ge1+2\epsilon$ in that case. In particular
$p_0<1$ since $d<1$ and $\ell d\le1$, as proved in
[the area comparison](word-branch-axes.md#shape).

For the strict multiplicities $m_*$ on the vertex blowups
used in [the local tensor calculation](word-branch-direction.md#local)
we have
$$
                    m_*/h\le\min(d,\max(N,d/2)).              \tag{8}
$$
Indeed the edge at maximum $i$ has length at most
$h(1+X_*-\ell)$, that at maximum $k$ has length at most $hd$,
and one at minimum $i+k$ has length at most $hd/2$. For the
second edge the ordinary multiplicity at a point with $x\ne0$
finite and $z=\infty$ is also at most $hN$. Use (5) at
$t=\infty$, with $\xi$ equal to that value of $x$. In these
coordinates $x=\xi+T_0/t$. Multiplication by $t^{-hH_*}$
gives the strict equation up to a unit, so the intersection
order is at most $h(H_*-M)$ after removing any component of
the pencil through the point. This proves (8), since $M\le d$
and $d\le1$ by $P^2\ge\ell d$.

Every edge not parallel to the selected edge has length
at most $hd$, by projection on $k-i$. Except for the two
normals in (2), its length is also at most $hN$. Here are
details for this second bound. On the normalized projective
curves of the geometric components consider the function
$\xi=x-T_0/z$, discarding the constant fibres. Its total
degree is at most $h(H_*-M)$ by (5), since a general fibre
has at most that many points counted with multiplicity.
For a primitive outward normal $(a,b)$ with $a+b>0$ this
function has the order of $x$ along every branch at the
corresponding toric divisor. For $a+b<0$ it has the order
of $1/z$. Unless the normal is one of (2), this is nonzero,
with the same sign for all these branches, and absolute
value at least the branch intersection order with that
divisor. Indeed the orders of $x,z$ are $(-a,-b)$ times
the intersection order. Their sum is nonzero, so there
is no cancellation. The intersections are away from the
corners and sum to the lattice length by the
[toric intersection formula](word-branch-auxiliary.md#intersection).
A parallel opposite edge has length at most
$h(H_*-d)\le hN$, by (4).

<a id="local"></a>

## 4. Excess orders at the distinguished places

Use the order of $\eta=d\log x\wedge d\log z$ in the sense of
[the square-value comparison](word-square-values.md#test).
At a distinguished place write $k_0$ for the largest order
of its coefficient in the finitely many logarithmic expressions
used here, including the initial expression. The excess order
of $f$, divided by $h$, will be denoted by $E$. At a place
with no face cancellation $E=0$. The local derivative argument
gives $E\le(m'/h) k_0$ for a root of multiplicity $m'$ on
the actual face, or for the torus multiplicity at a zero
vector of orders.

Consider now a contact with $T_0$, at the selected orientation
$$
             \nu(t)=\lambda>0,\quad \nu(T-T_0)=b_0>0 .
$$
The minimum term order of the translated polynomial is zero.
The coefficient of a logarithmic expression gives $k_0\ge b_0$.
With each of $p=p_0$ and the smaller powers specified below
we will use
$$
                    E\le p k_0+(1-p)M\lambda .                \tag{9}
$$

First (9) holds whenever $d\le p\le1$. If $b_0\ge\lambda$,
each ordinary partial of the chart polynomial costs at most
$k_0$ since $\eta$ is, up to sign, $dt/t\wedge dT/T$.
In detail the two costs are at most $k_0+\lambda-b_0$
and $k_0$. Differentiate to a unit at order $hM$, giving
$E\le M k_0$. For $b_0<\lambda$, each $t\partial_t$ at
fixed $T$ costs at most $k_0-b_0$, by retaining
$d\log(T-T_0)$ as the other differential. Isolating terms
by their $t$ degrees costs at most $hd$ steps. The constant
coefficient has order $hb_0$ and some coefficient term
$t^j f_j$ has order at most $hM\lambda$, by the definition
of ordinary multiplicity. Thus
$$
       E\le\min(b_0,M\lambda)+d(k_0-b_0).
$$
Use $\min(b_0,M\lambda)\le p b_0+(1-p)M\lambda$.

For a smaller power we claim that (9) also holds whenever
$$
           1\ge p\ge\max\left(N,\frac{N}{1-M+N}\right).       \tag{10}
$$
The area comparison below gives $M\le d<1$. Use (5) and
$\eta=\pm dt\wedge d\xi/T$. For $b_0<\lambda$,
$\nu(\xi)=b_0-\lambda<0$. Each $t\partial_t$ at fixed
$\xi$ costs at most $k_0-b_0$, by retaining $d\log\xi$.
Only $h(H_*-M)$ differentiations are needed to isolate a
$t$ degree in (5). The coefficient at degree $hM$ is
nonzero and has nonpositive order. The coefficient at
degree $h$ has degree exactly $h$ in $\xi$, from the
initial term of $f_0(T)(T^{hY_*})$ at $T_0$. Its contribution
including $t^h$ has order $hb_0$. This gives the preceding
minimum bound with $N$ replacing $d$.

If $b_0\ge\lambda$, we already have $E\le M k_0$. Also
$$
                         E\le M\lambda+N k_0 .                \tag{11}
$$
Indeed $\xi$ is integral at this order. Among the coefficients
of (5) one has order equal to the order of their gcd, by
Bézout in $F[\xi]$. This order is at most $k_0-\lambda$
when the gcd is nonconstant. At a zero of the gcd use
its logarithmic differential and $d\log t$, since its
derivative is a unit by squarefreeness. Use order zero
for a constant gcd. Now $t\partial_t$ at fixed $\xi$ costs
at most $k_0-\lambda$ and the selected $t$ degree is at
most $hH_*$. This gives
$$
 E\le H_*\lambda+N(k_0-\lambda)\le M\lambda+N k_0 .
$$
The convex combination of (11) with weight $1-p$ and
$E\le M k_0$ with weight $p$ proves (9) by (10).

<a id="mixed"></a>

## 5. The modified mixed area estimate

Let $Q$ be [the polygon of orders](word-newton-area.md#normals)
in the chosen order of $x,z$. Divide its normals with weights
by $J_1+J_3+2U_2$ and use the same divisor for $J=\sum J_i$
and all place weights in this paragraph. Set $C=P\cdot Q$
with both polygons scaled as specified. Let $\lambda_+$ be
the sum of weights on $(1,-1)$ from the three distinguished
places, and $\lambda_-$ the corresponding sum on $(-1,1)$
**only at actual roots of multiplicity greater than $hp_0$**.
Then
$$
        C\le p_0 J+(1-p_0)d(\lambda_++\lambda_-).              \tag{12}
$$
For the selected edge this follows from (9) and $M\le d$.
Any other root there has multiplicity at most $h/2$ by
$\ell\le3/2$. We detail the opposite edge because its
contact need not be rational.

Reverse $x,z$ in the $t,T$ calculation and translate the
opposite edge to $t$ degree zero. Write $h h'$ for the actual
multiplicity, so $p_0<h'\le1$. For the irreducible polynomial
$R(T)$ of the residue root put $b_0=\nu(R(T))>0$.
Use $d\log R(T)$ in place of $d\log(T-T_0)$ since $R'$ is
a unit. Some coefficient has multiplicity zero at the root,
or one if the fibre is a component, by reducedness. Write
$\delta'=0$ or $\epsilon$ respectively. Isolating this term
and the constant coefficient by the degree in $t$ gives
$$
 E\le\min(h'b_0,d\lambda+\delta'b_0)+d(k_0-b_0).
$$
Therefore $E-p_0k_0\le d\lambda(h'-p_0)/(h'-\delta')$
by maximizing the minimum of the two resulting linear bounds
in $b_0$. This is at most $(1-p_0)d\lambda$. Indeed for
$\delta'>0$ the root is not rational over $F$ and the
opposite edge also has length at most $3h/2$ by the
[width estimate](word-branch-direction.md#width).
Hence $h'<1$ and $p_0(1-h')\ge(1-p_0)\epsilon$ by integrality
and $p_0\ge1/2$.

When $\lambda_-=0$, let $\alpha$ be the largest actual
multiplicity divided by $h$ for the **vertical** edge
with normal $(-1,0)$, taking zero if none. Write $\rho$ for
the sum of the weights of distinguished places with normal
$(0,1)$. Define
$$
 p=\min\left(p_0,\ \max\left(2\epsilon,\tfrac12,\alpha,
                         N,\frac{N}{1-M+N}\right)\right).
                                                                  \tag{13}
$$
We claim
$$
          C\le pJ+(1-p)M\lambda_++(d-p)_+\rho .               \tag{14}
$$
When $p=p_0$, use (9) at the selected contact and the ordinary
bounds elsewhere. When $p<p_0$, (10) holds. The costs away from
the selected contact and the horizontal edge with normal
$(0,1)$ are bounded by $p k_0$, by Sections 2 and 3, including
the opposite edge. The maximum in (13) includes $1/2$ for
the other roots on the same edge.

At the horizontal edge put $y=1/t$ of order $\lambda>0$.
Here $x$ is a unit and $\xi=x-T_0 y$. Up to a unit the strict
equation is
$$
            y^{hH_*}B(1/y,\xi)=y^{h(1+X_*)}x^{hY_*}f .
$$
Its order is $hE$. The degree in $y$ is at most $h(H_*-M)$.
Let $R$ be the irreducible polynomial of the actual residue
of $\xi$, assuming there is cancellation, and put
$b_0=\nu(R(\xi))>0$. Since $\eta=\pm d\xi\wedge dy/(xy)$,
the cost of a $y$ partial is at most $k_0+\lambda-b_0$ and
that of a $\xi$ partial at most $k_0$. If $b_0\ge\lambda$,
the ordinary multiplicity bound $hN$ of Section 3 gives
$E\le p k_0$. For $b_0<\lambda$ isolate the constant coefficient
using $y\partial_y$ at fixed $\xi$. This coefficient has order
at most $h d b_0$ by the edge length. Thus
$$
         E\le d b_0+(H_*-M)(k_0-b_0)
             \le p k_0+(d-p)_+\lambda.
$$
The use of partials at an algebraic residue requires no
extension of the orders. A nonzero derivative at the residue
is a unit and $d\log R(\xi)$ suffices throughout.

To justify the comparison, take the tensor power $hp_0$
or $hp$ in [the actual-contact proof](word-branch-direction.md#local).
Rational powers in the estimates mean taking the appropriate
multiple of the whole divisor calculation, clearing denominators
in the tensor power and the power of the square-value factor
together. The three-unit and double-depth estimates hold by
(7), (8) and the multiplicity bounds above. The single-depth
costs still vanish by the side hypothesis. At a distinguished
place an excess beyond the power times $k_0$ subtracts just
that amount from the lower bound for the local tensor
coefficient. Thus it is added on the right of the mixed
area estimate. Dividing by the two normalization factors
gives the displayed convention.
