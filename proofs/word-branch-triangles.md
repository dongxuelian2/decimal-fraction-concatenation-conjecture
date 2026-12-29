# DD and A1. A triple point or a triple face root

<a id="result"></a>

## 1. Statement

Assume [(V)](window-torus.md#scope). Take a sequence in DD or A1
with $S=m_1+m_2\to\infty$ and $|s_2|+|s_3|=o(S)$.
The denominator point $\mathcal B=[X:Y:Z]$ is generic over the
small field $F$ by the [surface theorem](word-small-amplifications.md#result).
Suppose that the joint field $E$ of the two projective words and
the sphere has degree two over $F(\mathcal B)$. Let $f$ be its
reduced homogeneous branch equation, with the scalar chosen so
that $f/Y^n$ is a square in $E$. By the
[quartic exclusion](word-quartic-plane.md#result) its degree
$n$ is even and at least six.

**At least one of the following must occur over an algebraic
closure.**

1. The curve $f=0$ has a point of multiplicity at least three
   with $XYZ\ne0$.
2. On an edge of its Newton polygon the sum of the edge terms
   has a torus zero of multiplicity at least three. Equivalently,
   after removing a monomial and using the primitive direction
   of the edge, its polynomial in one variable has a nonzero
   root of multiplicity at least three.

In particular a singularity of arbitrarily high multiplicity
at a coordinate vertex alone does not suffice. The test includes
edges oblique to all three coordinate sides.
The [local refinement](word-branch-jets.md#result) distinguishes
ordinary triple points from those persisting after a blowup
and restricts the edges that must be checked at the three places.
The [auxiliary curves through a multiple point](word-branch-multiplicity.md#result)
give a stronger conclusion under additional conditions on the
prime counts and side contacts. There must then be a nonzero
edge root of multiplicity at least three and at least as large
as every multiplicity on the torus.

Suppose neither event occurs. Write $P$ for the polygon in
the $(X,Z)$ exponents, $P^2$ for its double area, and put
$$
         x=X/Y,\quad z=Z/Y,\quad (L_1,L_2,L_3)=(L,N,1).
$$
Here $L>1$, and $L,N$ are powers of ten in $F$. In formulas
in $x,z$ we write $f$ for $f(x,1,z)$. We use $v_i$ at the
vertices and $u_i$ at the points $P_i$ given by
$A_i=X+Y+Z=0$ in the notation of the
[square-value test](word-square-values.md#test).
The test works with $h=2$ since each $u_i$ is at most two by
restriction to the corresponding side. The
[contact argument](word-branch-contacts.md#result) below
excludes $u_i=2$ for every $i$. That argument uses just
Section 2 here, the [area bound](word-newton-area.md#result)
and the two explicit coefficient calculations linked there.

<a id="specialize"></a>

## 2. Consequences of the sphere

The [vertex arguments](word-quartic-vertices.md#result) apply
in every even degree. In particular there is no coordinate
factor, each variable occurs, and
$$
 \begin{gathered}
 \Delta=D(x)-2(x+1)z,\qquad D(x)=H x^2-2x+I,\\
             H=L^2-1>0,\qquad I=N^2-1>-1
 \end{gathered}
$$
is a Gaussian norm in $E$. We record the details needed for
the polygon arguments.

* At $\Delta=0$ one has
  $$
                 -f\left(x,1,\frac{D(x)}{2(x+1)}\right)
                           \in F(x)^2 .                       \tag{1}
  $$
  Here the three arguments display the homogeneous convention.
  Indeed $D(-1)=L^2+N^2\ne0$. If the restriction is nonzero
  the extension is unramified there. The residue field must
  contain $\mathrm i$ since the norm has order one. As $F(x)$
  is ordered, adjoining the root of the restricted equation
  gives exactly $F(x)(\mathrm i)$. A zero restriction also
  satisfies (1).
* A vertex exposed by maximizing $\lambda i+\mu k$ with
  $\lambda>0$ and $\mu<\lambda$ has **both exponents even**.
  Otherwise choose integral weights in this open cone giving
  odd maximum, by rounding large multiples with prescribed
  parities and then dividing out the common divisor. Complete
  these primitive weights to a unimodular monomial change.
  The order with poles of weights $\lambda,\mu$ on $x,z$
  ramifies, so the residue field is rational in the other
  parameter. At this order $[X:Y:Z]$ specializes to $V_1$.
  The sphere would have $Lw_1=1$ over that rational field,
  impossible by the [first vertex test](word-quadratic-cover.md#vertices).
* A vertex exposed with $\lambda<0<\mu$ has even $i$.
  Take $z$ large positive and $x$ small of either sign
  in these weights. Then $\Delta<0$. If $i$ were odd,
  one choice of sign would make $f>0$ and extend this
  ordering to $E$, contradicting the norm. One may take
  monomials in a positive infinitesimal with an independent
  positive coefficient. At the top $z$ power the initial
  form is a negative square over $F$ if $v_3$ is even,
  since $\Delta$ has order one at the ordinary exceptional
  valuation and the cover is unramified. If $v_3$ is odd
  that form is divisible by $X+Y$. Indeed for fixed real
  $x$ and large positive or negative $z$, the required sign
  switches at $x=-1$ because $\Delta$ has leading term
  $-2(x+1)z$ and the top power is odd.
* If $J_1$ is the only positive shared weight the initial
  form at $V_1$ is a negative square. By the
  [residue argument](word-residue-cycle.md#cost) some pole
  of the logarithmic volume on the open graph must map to
  this vertex. Otherwise the truncated outside count of
  the polar divisor is negligible, since the two other
  shared weights vanish. This is precisely the negligible
  count excluded by the [cycle calculation](word-residue-cycle.md#cycle).
  Such a pole gives an ordinary exceptional order with
  $\mathrm i$ in the residue field. The initial form has
  even degree there by the second bullet. The same
  unramified argument as for $V_3$ applies.
* A rational free parameter over a subfield of the sequence
  field cannot give $V_1$ by specialization. The other
  parameters can be retained in the ordered subfield and the
  sphere specialized projectively, exactly as in the
  [free parameter argument](word-square-values.md#finish).
  We also use that $x,z$ are positive and $f(x,1,z)>0$
  in the ordering given by the sequence.

<a id="shape"></a>

## 3. No double contact

Assume now $u_i\le1$ for all $i$. Their costs vanish by
[parity](word-square-values.md#sharper), so $P^2\le4$.
We specify the two monomials in the square-value test by
their $(i,k)$ pairs, the real choice first.

Neither $X^n$ nor $Z^n$ occurs. For the first take $(n,0)$
and any $(0,t)$. For the second take any $(j,0)$ and
$(0,n)$. In both cases every shared coefficient is at
least $n-2$, with no negative coefficient elsewhere.

Consequently $Y^n$ occurs. Otherwise choose $(0,t),(j,0)$
and $(l,n-l)$ on the three sides, with $t,j,l$ in
$[1,n-1]$. Their double area
$$
                      lt+(n-l)j-jt
$$
is at least $n-1$ by taking endpoint values in these three
separately affine variables. This exceeds four.
Write $O=(0,0)$. There is a unique $M=(i,k)$ on $i+k=n$,
since two such points and $O$ give double area at least $n$.
Neither coordinate can exceed that of $M$ anywhere on $P$,
again by the determinant with $M$. By exposure just below
equal weights we have $M=(2p,2q)$ with $p,q\ge1$.

A segment is impossible. In that case $f$ depends only on
$U=x^{p'}z^{q'}$ in the primitive direction of $M$.
Complete $U$ to a monomial basis $U,V$ of determinant one.
As $V\to0$ with $U$ and the square root fixed, $x$ tends
to infinity and $z$ to zero, giving the forbidden free
parameter. Hence $P^2>0$.

<a id="small"></a>

## 4. Double area below four

The nonzero determinants with $M$ must have absolute value
two and the same sign. Vertices below the segment $OM$
have both coordinates even by exposure with positive first
and negative second weight, so none occur. Vertices above
have even first coordinate. Take one, say $B=(l,t)$.
Then
$$
                         pt-ql=1 .                            \tag{2}
$$
In particular $p$ is odd and $\gcd(p,q)=1$. Two such
vertices would differ by a multiple of $(p,q)$, necessarily
an even multiple by parity. This is impossible in the box
from $O$ to $M$. Thus the polygon is the triangle $O,M,B$.
Its only other possible support point is $(p,q)$, by (2).

Here is a useful restriction on its long side. Write
$(a,b,c)=(J_1,J_2,J_3)$, $(u,v,w)=(U_1,U_2,U_3)$.
The support inequality [at the normals](word-newton-area.md#normals)
and the square-value test with $M,M$ give respectively
$$
  (p-1)a+(q-1)c+(p+q)v\le b,\qquad
  (p+q-1)b+pu+qw\le a+c .
$$
For the first keep the three nonnegative maxima $2pa,2qc,nv$,
using $O$ for the others. Thus $p=1$ or $q=1$ since $J>0$.
By (2) and even $l$, the only possibilities are
$$
    p=1,\ B=(0,1),\ q\ge2,\qquad
    q=1,\ B=(p-1,1),\ p\ge2 .
$$

Set $U=x^p z^q$, $V=x^l z^t$. The top $z$ coefficient and
Section 2 give
$$
                       -f=d^2 U^2+b_0 U+c_0+\gamma V
                          \qquad(d\gamma\ne0).
$$
On the conic (1), write $U=A+C$ with $A$ polynomial in $x$
of degree $p+q$ and $C$ its proper part at $-1$, of pole
order $q$. At both poles of $U$ the quotient $V/U$ is
bounded. Thus a rational square root in (1) has the same
principal parts as $\pm dU$, independently at the two
poles. It has no other poles. Equal signs give $\pm dU$
plus a constant, impossible because $V$ is nonconstant of
strictly lower growth at infinity. With opposite signs
we may write the root $d(A-C)+b_1$. Comparing the leading
multiple of $A$ after squaring gives
$$
                   \gamma V=C(-4d^2 A+b_2)+b_3               \tag{3}
$$
for constants $b_2,b_3$.

At infinity $C$ begins with a nonzero term of order $1/x$.
Indeed the coefficient of $t^{q-1}$ in
$$
       (t-1)^p\big(Ht^2-2L^2t+L^2+N^2\big)^q
$$
is nonzero by alternating signs, using $t$ locally for $x+1$.
Thus (3) requires $l+t=p+q-1$ in the notation of (2),
excluding $p=1$. For $q=1$ multiply (3) by $x+1$.
Up to a polynomial of degree at most one, $A$ would be
proportional to $x^{p-1}D(x)/2$. But $A$ is the polynomial
part of $x^pD(x)/(2(x+1))$. The two leading coefficients
agree and the coefficients at $x^p$ differ by $H/2$.
This is impossible.

<a id="equal"></a>

## 5. Double area four

By [equality in the area bound](word-newton-area.md#area)
all $U_i$ vanish and $P$ is homothetic to the polygon
of orders. We have $J_2=0$ since $O$ is the only point
minimizing $i+k$. If $J_1,J_3$ are both positive there
are edges at both maximum coordinates of $M$. Together
with $O,M$ they give double area at least $2p+2q=n$,
using a unit length on each edge on opposite sides of $OM$.

If only $J_1$ is positive, (6) of the area calculation
forces $G=E_2=0$. The three normals in (2) of that calculation
give the triangle
$$
                   O,\quad(2,2k-2),\quad(2,2k),
                  \qquad k=(n-2)/2\ge2 .
$$
If only $J_3$ is positive, $G=E_1=0$ and the triangle is
the transpose. The [conic calculation](word-branch-conic.md#triangles)
excludes both. This finishes the proof subject to the
[double contacts](word-branch-contacts.md#result).
