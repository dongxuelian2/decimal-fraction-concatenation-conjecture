# DD and A1. The ratio at an actual edge contact

<a id="result"></a>

## 1. The only possible direction

Use the hypotheses and notation of the
[edge multiplicity theorem](word-branch-multiplicity.md#result),
with $a=J_1>0$, $c=J_3>0$, $E_1=E_2$, and multiplicity at most
one at each $P_i$ with $U_i>0$. In particular this concerns
joint degree two in the small amplification range under (V).
As there write $x=X/Y$, $z=Z/Y$, $T=a+c$, $b=J_2$, $J=T+b$
and $(u,v,w)=(U_1,U_2,U_3)$.

We show that at some place $\lambda\in\{\infty,2,5\}$ there is
a nonzero order on $(x,z)$, and some $d_0\in F^\times$ satisfies
$$
          \boxed{\quad \nu_\lambda(xz)=0,\qquad
                       \nu_\lambda(xz-d_0)>0 .\quad}           \tag{1}
$$
Here $xz=XZ/Y^2$ and the valuations are normalized at scale
$S=m_1+m_2$. Thus the required approximation is exponential
in $S$. The selected edge has primitive direction $(1,1)$
up to sign. Its polynomial in $xz$ has a root $d_0$ of
multiplicity $h$ satisfying
$$
   h\ge\max(3,\mu),\qquad
       h\le\ell\le 3h/2,\qquad \ell\ \text{even},              \tag{2}
$$
where $\mu$ is the maximum torus multiplicity of the branch
curve and $\ell$ is the lattice length of this edge.
In particular the root is unique of that multiplicity.
The alternatives at the three places require, respectively,
$$
 \begin{aligned}
       r=s=1/2 &\qquad (\lambda=\infty),\\
       s+\nu_p(b_1)-\nu_p(b_2)
          = m+\nu_p(b_2)-\nu_p(b_3)\ne0
               &\qquad (\lambda=p=2,5).
 \end{aligned}
$$
Here $(r,s,m)$ are the normalized denominator lengths.
We also have
$$
                        2v\le b,\qquad b+u+w\le T .           \tag{3}
$$

The [pencil through this root](word-branch-pencil.md#result)
uses (1)–(3) to rule out the quadratic cover under these hypotheses.

<a id="local"></a>

## 2. The necessary tensor power

Blow up the three coordinate vertices in the denominator plane.
Denote by $m_*$ the maximum multiplicity of the **strict**
branch curve at a point of the three exceptional lines away
from the coordinate directions. Denote by $m_{\rm loc}$
the maximum root multiplicity of an edge polynomial at an
actual distinguished place as in
[the local alternative](word-branch-jets.md#result).
This counts only a root at the actual residue of the primitive
ratio at that place. Put zero for an empty maximum. We use
$$
                 h=\max(2,\mu,m_*,m_{\rm loc}).
$$
We claim that the mixed area estimate still gives
$$
                         P\cdot Q\le hJ .                     \tag{4}
$$
Here $P$ is the polygon of $f(x,1,z)$, and $Q$ uses the
[separate decimal orders](word-newton-area.md#normals).
We spell out why unused edge roots do not require a larger $h$.

Use the [square-value tensor](word-square-values.md#open).
On the torus the original argument applies with $\mu\le h$.
At single-depth primes, a point with $U_i>0$ has cost zero by
the odd saving for multiplicity one. For $U_i=0$ one may allow
any fixed multiple of the depth. This suffices without a
multiplicity bound there, since the pole divisor on a fixed
resolution has only finitely many components over that point,
each of positive depth. At a distinguished place with a
nonzero vector of orders only the initial face matters.
The [logarithmic derivatives](word-square-values.md#sharper)
of orders up to $m_{\rm loc}$ suffice at the actual residue.
If the vector is zero, the full torus bound applies instead.

At a double depth $\tau$ with centre the vertex $V_i$ take
coordinates $y,t$ on the blowup with $y$ transverse of order
$\tau$ and $t$ the unit ratio. The logarithmic form has plane
factor $dy/y\wedge dt$ up to a unit. Write $k=1+\operatorname{ord}\eta$
as in the square-value comparison and let $v_i$ be the vertex
multiplicity. The branch polynomial in this chart is $y^{v_i}g$
with $g$ a local equation of the strict transform.
If $g$ vanishes at the centre, the unit ratio specializes to
a root $t_0$ over the constants. Put $b'=\operatorname{ord}(t-t_0)$,
so $k\ge b'\ge1$. A derivative in $y$ costs at most
$k+\tau-b'$ and a derivative in $t$ costs at most $k$.
Indeed replace the differentiated variable by a logarithmic
differential of the function and keep the other coordinate
logarithmic, using $t-t_0$ when differentiating in $y$.
Thus
$$
                  \operatorname{ord}g\le m_*(k+\tau-1).
$$
For a unit $g$ the same bound is automatic. This controls
the cost by $(v_i+h)\tau$ after subtracting $h(k-1)$,
as required for (4).

In particular, if $m_*<h$ and equality holds in (4), then
at $V_1,V_3$ we still have the
[negative squares](word-branch-multiplicity-equality.md#squares).
Indeed at $k\ge1$ we save at least $\tau$ by the last bound.
For $k=0$ the strict factor is a unit and $\tau\ge2$ also
saves at least $\tau$. The remaining order $k=0,\tau=1$
requires the ordinary exceptional valuation with an unramified
open extension. Both vertices have positive shared weight.

<a id="width"></a>

## 3. Widths perpendicular to an edge

For a primitive vector $n$ put
$$
     W(n)=H_Q(n)+H_Q(-n)
             =\sum_{\xi\ {\rm for}\ Q}\max(0,\det(n,\xi)).
$$
This is the width of $Q$ in direction $n$, by adding the
positive displacements along its boundary. If $P$ contains
a segment of lattice length $\ell$ perpendicular to $n$,
monotonicity of mixed area and (4) give
$$
                         \ell W(n)\le hJ .                    \tag{5}
$$
For a lower bound on $W$ we may combine the two decimal
vectors by subadditivity. The normals of the combined polygon
$Q_0$ are
$$
   (a,0),(v,v),(0,c),(-s,l),(-u,0),(-b,-b),(0,-w),(r,-s),
$$
where $e=E_1=E_2$, $G$ is the common outside weight and
$$
       r=b+c+e+G+u,\quad s=T+e+G+v,\quad l=a+b+e+G+w .
$$

For a normal with both coordinates positive, just $(0,c)$
and $(-s,l)$ already give at least $c+l+s>J$.
For $n=(i,-k)$ with $i>k>0$, the first four normals give
at least
$$
   ak+v(i+k)+ci+il-ks
       =iJ-kc+(i-k)(e+G)+i(v+w)>J .
$$
The swapped case follows by interchanging the two variables
and $a,c$ and $u,w$. Either overall sign gives the same width.
For the coordinate axes we have
$$
 W(1,0)\ge J+e+G+v+w,\qquad W(0,1)\ge J+e+G+v+u .
$$
Finally
$$
     W(1,-1)\ge\max(T+2v,2b+u+w)\ge 2J/3 .                   \tag{6}
$$
Use the positive and negative coordinate sums of the normals.

Thus any edge of length at least $h$ must be parallel to
an axis or to $(1,1)$. In the latter direction its length is
even. Indeed its two endpoints are exposed by small perturbations
of $(1,-1)$ or $(-1,1)$, so their first coordinates are both
even by the [two vertex tests](word-branch-triangles.md#specialize).
If $h=2$, the [triple point theorem](word-branch-triangles.md#result)
requires an edge of length at least three. It would be parallel
to $(1,1)$ with length at most three by (6), impossible.
Hence $h\ge3$.

<a id="axis"></a>

## 4. The axis cases

A vertical edge of length at least $h$ would have length
exactly $h$ and equality throughout
$$
    hJ\ge P\cdot Q\ge P\cdot Q_0\ge h W_{Q_0}(1,0)\ge hJ .
$$
Thus $e=G=v=w=0$. The support maxima at every nonzero
normal of $Q_0$ must be attained on this segment.
Since $a>0$, its first coordinate must be maximal on $P$.
Thus $u=0$ as well. Here $P$ has positive area, since a
reduced Laurent polynomial supported on a segment has
neither a multiple torus point nor a multiple edge root.

This edge cannot be the one counted in $m_{\rm loc}$.
The vector at infinity has both components nonzero, and
at either decimal place the first component is strictly
negative because $E_1=E_2=0$ and $s>0$. A vertical edge
at maximum first coordinate would require a positive first
component and zero second component.

It cannot give $m_*\ge h$ either. Translate the lower
endpoint to $(0,0)$ so the segment ends at $(0,h)$.
All other terms $(-p,k)$, $p>0$, satisfy
$$
          k\le h-\frac{T}{a+b}p,\qquad
                             k\ge-\frac{b+c}{T}p .            \tag{7}
$$
These follow from the decimal and infinite normals.
If $b>0$ we have also $k\ge p$ by the normal $(-b,-b)$.
If $b=0$ then $T/a-c/T>1$. Thus in either case the spread of
$k$ in any nonempty column with $p>0$ is **less than $h-p$**.
Near a nonzero point of the exceptional line at $V_1$ use
$1/x,z$ as coordinates. The translated polynomial is a
strict equation up to a unit. At a point of multiplicity
at least $h$ the coefficient of $(1/x)^p$ would have to
vanish to order at least $h-p$ in the unit variable $z$.
This is impossible by the spread bound, and some such
column exists. The horizontal case at $V_3$ follows by
the same comparison with $a,c$ interchanged. In that case
the decimal vector still has nonzero first component and
cannot select a horizontal edge.

At $V_2$ the exceptional polynomial lies on an edge parallel
to $(1,-1)$ or is a monomial. Its length is below $h$ by
Section 3. This proves $m_*<h$ in all cases.

<a id="finish"></a>

## 5. The distinguished place

If $\mu=h$, (4) and Section 2 give all the inputs of the
[torus multiplicity proof](word-branch-multiplicity.md#point).
Indeed the point of multiplicity $\mu$ is unique and rational
by $P^2\le\mu^2$. The auxiliary comparisons use only the mixed
bound. In the equality case the negative squares needed for
the genus argument follow from $m_*<h$ by Section 2 here.
Thus the same contradiction applies, so $\mu<h$.

The remaining possibility is $h=m_{\rm loc}$. By the axis
exclusion and (5), this edge has direction $(1,1)$.
Its root of multiplicity $h$ is unique of that multiplicity
and defined over $F$ by $\ell\le3h/2<2h$. This proves
(1) and (2), in fact with strict inequality $h>\mu$.
Equation (3) follows from (5) and (6).

The [checks](../checks/word/branch_direction.py) use the
combined normals directly and test the strict inequalities
in the width and column arguments.
