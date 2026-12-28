# DD and A1. A plane model for the last quartic

<a id="result"></a>

## 1. No quartic double cover

Assume [(V)](window-torus.md#scope) on an unbounded sequence
in DD or A1 with $|s_2|+|s_3|=o(S)$, $S=m_1+m_2$.
Let $F$ be the small field and $E$ the joint field of
the two projective words and the sphere. Then
$$
 \boxed{\quad
    [E:F(\mathcal B)]=2\quad\Longrightarrow\quad
    \text{the reduced plane branch divisor has degree at least six}.
 \quad}                                                       \tag{1}
$$
Indeed the denominator point $\mathcal B$ is generic
by the [small amplification theorem](word-small-amplifications.md#result).
The [quadratic exclusion](word-quadratic-cover.md#result)
and the [quartic reduction](word-quartic-equations.md#result)
leave us to exclude $N=1$ with equation
$$
         y^2=-u^2+2L^2u-1-2M t,\qquad
         M=L^2+1,\qquad
         x=X/Y,\quad t=Z/Y,\quad u=xt .                       \tag{2}
$$
In particular $E=F(u,y)$ is a rational plane field. In its
projective coordinates $[u:y:z]$ put
$$
       C=\frac{-u^2+2L^2uz-z^2-y^2}{2M},\qquad
       [X:Y:Z]=[uz^3:Cz^2:C^2] .                             \tag{3}
$$
In this proof $C$ without a subscript denotes this quadratic.
We use the affine chart $z=1$ unless specified. Our goal
is to bound the degree of the rational map from this
plane to the sphere by comparing the two heights on the
given sequence.

Recall [the tight rows](word-quartic-equations.md#short).
In the notation of the [square-value test](word-square-values.md#test),
$$
 \begin{gathered}
     E_1=A=U_1=U_2=U_3=0,\qquad r=s=1/2,\qquad J_2>0,\\
     J_2=J_1+E_2,\qquad J_2+J_3=1/2,\qquad m=E_3+J_1+J_2 .
 \end{gathered}                                               \tag{4}
$$
In particular $m>0$. Equality holds with $h=2$, the term
$031$ at both decimal primes and both terms $040,202$
at infinity.

<a id="places"></a>

## 2. The distinguished valuations

We use normalized orders at infinity and at 2 and 5, as in
the test. A valuation is **monomial** in two coordinates
if the order of every nonzero polynomial over $F$ in them
is the minimum order of its terms.

At all three places the maximum logarithmic gain $k$
of the volume $\eta=d\log x\wedge d\log t$ is zero,
even after allowing any fixed finite list of additional
expressions. Indeed the minimum face of (2) on the right
has no multiple torus zero. At infinity it is
$-u^2+2L^2u-1$ with distinct roots. At either decimal
prime it contains the term $-2Mt$, so the logarithmic
$t$ derivative at fixed $u$ suffices. Thus the order
of the polynomial is bounded by the minimum term order
plus $k$. Tightness in the comparison with $2k$ forces
$k=0$. This also shows that the valuation is monomial in
$x,t$ and hence in $u,t$. For any polynomial we can
isolate every term by logarithmic derivatives, adding
the finite list of expressions used for it as in
[the interpolation proof](word-square-values.md#test).
With zero gain there can be no cancellation increasing
its order.

At infinity $u$ has order zero and $t$ order $1/2$.
The residue of $u$ is transcendental over $F$ by
monomiality. The centre in (3) is the **generic point**
of the smooth conic $C=0$, since $y$ has order zero
and $C=t$.

### Both decimal places

Fix $p=2,5$ and put $e_i=\nu_p(b_i)$. Then $e_1=0$.
Write
$$
            a=\nu_p(x)=1/2-e_2,\qquad
            b=-\nu_p(t)=m+e_2-e_3 .
$$
The minimum term $031$ gives $0\le b\le2a$, and
$$
           \nu_p(u)=a-b,\qquad \nu_p(y)=-b/2 .               \tag{5}
$$
In fact the valuation is monomial in $u,y$ as well.
First replace $t$ by $y^2$ in the monomial pair $u,t$.
The two triangular polynomial changes in (2) and its
inverse preserve the minimum term weights, since each
substitution has terms of weight at least that of the
variable replaced. This proves monomiality in $u,y^2$.
For a polynomial in $u,y$ multiply by its conjugate
under $y\mapsto-y$. The product has minimum weight twice
the original minimum, by multiplication of nonzero
initial polynomials. It belongs to $F[u,y^2]$, so
neither factor can increase its order by cancellation.
The residue field is thus purely transcendental over
$F$, possibly $F$ itself. Indeed it is the rational
field of the monomials of weight zero, by taking the
quotient of the lowest parts of two polynomials. In
particular this residue field is orderable.

Write $w_i=p_i/H$ on the sphere. All are integral at this
valuation by orderability of the residue field and
$\sum w_i^2=1$. If $b=0$ then $e_3=m+e_2>e_2$. Reduction
of the last fraction gives strictly positive orders for
$w_1/w_3,w_2/w_3$, hence $\bar w_3=\pm1$. The word would
give positive order for $x+1+t(1-\bar w_3)$, impossible
by monomiality in $x,t$. Thus $b>0$ and $a>0$.

The word $t(w_3-1)=1+x-Lxw_1-w_2$ gives $\bar w_3=1$,
then $\bar w_1=\bar w_2=0$. Consequently
$$
             \overline{y^2(w_1^2+w_2^2)}
                     =\overline{-2 y^2/t}
                     =\frac{4M}{1+\overline{u/y}^{\,2}} .    \tag{6}
$$
This is nonzero and is **not a square** in the residue
field. If $b<2a$ the ratio $u/y$ has positive order and
$M=L^2+1$ is nonsquare in $F$ by rational evaluation
between consecutive integer squares. If $b=2a$ the ratio
has transcendental residue and generates the residue
field, since both weights in (5) are equal and nonzero.
The simple geometric poles on the right of (6) suffice.

It follows by orderability and (6) that both $w_1,w_2$
have order exactly $b/2$. If $e_2>0$, reduction would give
$\nu_p(w_1/w_2)\ge e_2$ since $e_1=0$. Therefore $e_2=0$.
Also $e_3\le b/2$ by $w_2/w_3$ and reduction if $e_3>0$.
On summing at the decimal primes, (4) becomes
$$
 \boxed{\quad
     J_1=J_2=j>0,\quad J_3=1/2-j,\quad
     m-E_3=2j,\quad E_3\le j,\quad
     \sum_{p=2,5}\tfrac{b}{2}\log_{10}p=j .
 \quad}                                                       \tag{7}
$$

<a id="orders"></a>

## 3. Which outside orders can contribute?

Write $h(P)$ for the limiting logarithmic projective height
of a point $P$, to base ten divided by $S$. We first have
$$
             h([u:y:1])=1/2+j,\qquad h(W)\le1/2+j+E_3 .      \tag{8}
$$
For the first formula, at infinity there is no contribution,
and at the decimal primes (5) gives $b/2$ since $b\le2a$.
Away from them use $t=Z/Y,u=XZ/Y^2$ and (2). At depths
shared away from 1 or 3 the pole of $u$ contributes
the shared depth and $y$ has no larger pole. At depths
shared away from 2 both $u,t$ are integral. All single
depths together give negligible error. This proves the
first formula by (7). For the second, clear the original
sphere tuple by $\operatorname{lcm}(b_1,b_2,b_3)$ as in
[integer recovery](common.md#c02). This has exponent
$J_*+E_3=1/2+j+E_3$ by (4), (7), and each fraction and
their norm has real exponent zero by the
[length comparison](word-small-amplifications.md#result).

Represent $W$ by four relatively prime homogeneous
polynomials of degree $d$ in $u,y,z$ over $F$.
Their base locus is finite. We will subtract the common
orders of their values in computing $h(W)$ from
$d\,h([u:y:1])$. Common orders are taken after normalizing
the three plane coordinates at the place to minimum order
zero. Coefficients and fixed changes over $F$ incur only
$o(S)$ total errors.

### The equality of divisors needed for the calculation

On a smooth model resolving the open graph, also resolve
(3), the plane map to $W$, its base ideal, and the
[four-line blowup](word-conic.md#outside). We justify
that to compute the outside common orders to within $o(S)$
one may count **only** the generic exceptional orders at
the three denominator vertices, with the indicated weights
$J_i$, in addition to divisors where the base ideal is a unit.

In the [open part of the square-value test](word-square-values.md#open)
use the tensor $\eta^{\otimes2}/(f/Z^4)$. Subtract its
prescribed zero $4\operatorname{div}_0(Z)$, and add
the allowed pole divisors, of coefficients $2+v_i$ at
the double depths and zero at the singles. Here
$(v_1,v_2,v_3)=(2,0,2)$ and the singles have cost zero
as in [the tight rows](word-quartic-equations.md#short).
The result is effective on the resolved open graph.
The sum of its outside local heights is $o(S)$ because
the inequality is an equality. More explicitly, retaining
this effective difference in the top differential
comparison subtracts its full outside contribution from
the upper bound. The enlarged boundary pays the same
truncated count as before. All other bounds were already
sharp. This works on any fixed further resolution, with
the same small-base errors.

At a divisor with all $X,Y,Z$ units the plane coordinates
$u,t$ are units and $y$ is finite. In this chart the
ordinary form
$$
       \frac{\eta}{y}
                =-\frac{du\wedge dy}{M u t}
$$
is regular and nowhere zero on the $u,y$ plane where
$ut\ne0$. The harmless chart factor in the tensor is
a unit. Any divisor on the resolution over a closed point
of this plane has positive Jacobian order. Indeed both
translated coordinates vanish there, so their ordinary
wedge has order at least one. This pays all possible
base orders there, up to a fixed multiple. At single
depths use $\sum U_i=0$.

At a double depth $l$ away from $i$, the initial form of
$f$ at the vertex is a single monomial. Thus the order
of its unit-chart equation is exactly $v_i l$. The
effective difference has coefficient
$$
                  2(k-1)-v_i l+(2+v_i)l=2k+2(l-1)
$$
where $k=1+\operatorname{ord}\eta$. A zero coefficient
requires $l=1,k=0$. The ratio of the vanishing entries
then has transcendental residue by the
[residue calculation](word-residue-cycle.md#edges).
This is precisely an extension of the generic exceptional
order with index one. These comparisons suffice for
local heights because on the fixed resolution the divisor
of the base ideal has finitely many components. Any
component with positive effective difference costs at
most a fixed multiple of that difference, and the
deleted loci have negligible outside cost as in the
[open graph comparison](word-fibre.md#models).

<a id="plane"></a>

## 4. The base points and their directions

In the plane of (3) use the conjugate pairs
$$
             P_\pm=[1:\pm\mathrm i:0],\qquad
             Q_\pm=[0:\pm\mathrm i:1].
$$
Let $p,q$ be the common multiplicities of the four
polynomials at either $P$ and either $Q$, respectively.
At a point the common multiplicity means the minimum
among the four. It is the same at conjugates. Let $p'$
be the further common multiplicity in the direction
$C=0$ after blowing up $P$ and dividing out the common
exceptional factor. Define $q'$ likewise at $Q$ in the
direction $u=0$. The ordinary blowup gives
$p'\le p,\ q'\le q$ by the leading forms. For the three
orders in Section 3 we have the table
$$
  \begin{array}{c|c|c|c}
    \text{weight}&\text{chart and centre}
       &\text{orders of local parameters}&\text{common order}\\ \hline
    J_1&u=1,\ P &(z,C): (1,2)&p+p'\\
    J_2&z=1,\ Q &(C,u): (1,2)&q+q'\\
    J_3&u=1,\ P &(z,C): (1,1)&p
  \end{array}                                                 \tag{9}
$$
For example over $V_1$ the affine $u$ has a simple pole
and $t$ is a unit with transcendental residue. Thus in
the chart $u=1$, $z$ has order one and $C/z^2=t$ has
transcendental residue. Over $V_3$ the same chart gives
$C/z=1/x$ with transcendental residue. Over $V_2$ use
$u/C^2=X/Z$ in the chart $z=1$. These ratios justify
the blowup entries in (9) without any further cancellation.
For each $J_i>0$ there is an order on the open graph
of the stated kind by Section 3, and conjugation gives
both choices of sign. The conditions on $W$ at such
an order are
$$
               H=p_i=0,\qquad p_jp_k\ne0                    \tag{10}
$$
in the projective reduction, by
[the double contact](word-sphere.md#contacts).

At infinity the base ideal contributes nothing since
the centre is generic on $C=0$. At a decimal prime
the normalized plane entries $[u/y:1:1/y]$ have orders
$(a-b/2,0,b/2)$. The valuation in those two local
coordinates is monomial by Section 2. On $u=0$ the four
polynomials do not all vanish identically. Their restrictions
have common zeros of order at least $q+q'$ at each $Q$,
so the common order at $[0:1:0]$ along this line is at
most $d-2(q+q')$. Taking a nonzero term from a restriction
of minimum such order shows that the local base cost is
at most $(b/2)(d-2(q+q'))$. In particular
$$
                          2(q+q')\le d .                     \tag{11}
$$
This also works if $a=b/2$. If $j=1/2$, in fact
$a=b/2$ at both primes by (7) and $a=1/2$.
The two centres are then generic on the line $z=0$,
so there is no base cost there.

Combining these bounds with (8) and (9) gives
$$
 \begin{aligned}
 h(W)&\ge d(1/2+j)-p/2-j(p'+q+q')-j(d-2(q+q'))\\
     &= (d-p)/2+j(q+q'-p') .                                \tag{12}
 \end{aligned}
$$
Here one uses the ordinary height identity for homogeneous
polynomials. Locally substituting a primitive plane triple
costs the common vanishing order of the four values.
Summing and using the product formula gives the stated
subtraction, including the archimedean order at scale $S$.

<a id="degree"></a>

## 5. Degree on a line and a conic

On $C=0$ the denominator is generically $V_1$, so
$Lp_1=H$. The restriction of $W$ is nonconstant. A
constant would be defined over $F$ since the smooth
conic is geometrically integral, contradicting the
[vertex obstruction](word-quadratic-cover.md#vertices).
The image is therefore the whole nonsingular plane
conic cut out on the sphere by $Lp_1=H$. The degree of
the restricted moving system is at least two. Its fixed
divisor includes multiplicities at least $p+p'$ at both
$P$ and $q$ at both $Q$. Consequently
$$
                       p+p'+q\le d-1 .                       \tag{13}
$$
Also $p+p'\ge2$. In fact near either $P$ in the chart
$u=1$, the word is the polynomial identity
$$
     uz^3(Lp_1-H)+Cz^2(p_2-H)+C^2(p_3-H)=0 .
$$
Since $z$ is coprime to $C$, $z^2$ divides $p_3-H$.
At the first row of (9), which occurs since $j>0$,
$p_3-H$ is nonzero after projective reduction by (10).
Thus its order there is $p+p'$, proving the bound.

### If $j=1/2$

Use the zero decimal cost in place of the estimate
in (12). By (11), $q'\le d/4$. By (13),
$$
        h(W)=d-(p+p'+q+q')/2\ge 3d/8+1/2 .
$$
But $h(W)\le3/2$ by (7), (8), whereas $d\ge3$ by
(13) and $p+p'\ge2$. This is impossible.

### If $0<j<1/2$

Both the first and the last rows of (9) occur.
On the first exceptional curve of $P$, the degree-$p$
leading forms therefore give the constant projective
point in (10) for $i=3$. In particular the leading forms
of $H,p_3$ vanish and that of $p_1$ does not. We claim
$$
                         p'\le p-1,\qquad d\ge2p+2 .          \tag{14}
$$
For the first inequality, in the chart with parameters
$z,C/z$ after the first blowup, the transform of $p_1$
after dividing by $z^p$ restricts on $z=0$ to a nonzero
polynomial in $C/z$ of degree at most $p$. At $C/z=0$
it vanishes to order at least $p'+1$, since the next
generic exceptional value has $p_1=0$ by (10) for
$i=1$. This proves the inequality.

On the original line $z=0$, $p_3=H$ and hence
$p_1^2+p_2^2=0$. Both vanish identically on this line
since its function field is ordered. Thus $H$ is not
identically zero there by relative primality. At each
$P$ its order on the line is at least $p+1$, by the
vanishing of its degree-$p$ leading form above. This
proves the second part of (14).

Finally (12) and (14) give
$$
          h(W)\ge 1+j+(1/2-j)p>1/2+2j ,
$$
contradicting (7), (8). This excludes (2) and proves (1).
