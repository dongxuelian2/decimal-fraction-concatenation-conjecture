# DD and A1. An obstruction to a square root on the denominator plane

<a id="result"></a>

## 1. The obstruction

Assume [(V)](window-torus.md#scope). Use the
[weighted coordinates](word-amplifications.md#result) and
the field $K_0=F(L_1,L_2)$. Suppose that
$A_1/A_3,A_2/A_3$ are algebraically independent over $K_0$.
Set
$$
    D=K_0(\mathcal B),\qquad E=K_0(\mathcal B,\mathcal A,W).
$$
Then $E$ is finite over $D$, but
$$
 \boxed{\quad E\ne D\big(\sqrt{f(A_1,A_2,A_3)/A_3^2}\big)
       \quad\text{for every homogeneous quadratic }f\text{ over }F .
       \quad}                                                 \tag{1}
$$
In fact $[E:D]$ is even. Thus if it is two, the branch
divisor on the denominator plane cannot be a conic over
the small field, even a pair of lines. When the
[excesses are sublinear](word-small-amplifications.md#result)
the hypothesis on independence is automatic, $K_0=F$,
and a double cover must have branch degree at least four.

To see evenness, order $D$ by taking $A_1/A_3,A_2/A_3$
positive and sufficiently small relative to the ordered
field $K_0$. There can be no sphere point satisfying
the word in a real closure for this ordering, since
$$
          \sum L_i^2 A_i^2 < (A_1+A_2+A_3)^2 .
$$
Here $L_3=1$ and the linear terms at $[0:0:1]$ suffice.
An odd-degree extension would embed in that real closure
by a primitive element and its odd-degree polynomial.
Finiteness is the [projection theorem](word-amplifications.md#result).
For the branch assertion, a quadratic extension is given
by a square root of a rational function. Factoring on the
affine plane and removing squares leaves the product of
the factors of odd order times a constant. Homogenizing
to even degree adds the line at infinity precisely when
its order is odd. A constant extension alone cannot give
a sphere point, since its field of constants is ordered
by the sequence and the same small positive ratios can
be used over it.

Suppose (1) fails. We may take $f$ geometrically reduced.
A double line over the algebraic closure would give just
a constant extension. Denote the three coordinate vertices
by $V_i$ with $A_i\ne0$ and write $P_i$ for the point
$A_i=\beta=0$, where $\beta=\sum A_i$.

<a id="vertices"></a>

## 2. The vertices from the sphere

**No vertex is a double point of $f$.** Otherwise $f$
depends only on the two other coordinates $A_j,A_k$.
Over the ordered sequence subfield obtained by adjoining
$A_j/A_k$ and the square root of $f/A_k^2$ to $K_0$,
$A_i/A_k$ is a free rational parameter. The sphere point
is rational in this parameter. At positive infinity it
specializes to a point over that subfield, by taking
leading projective coordinates. Its $H$ is nonzero by
the ordering and $L_i w_i=1$ by the word. This is
impossible for $L_i<1$ and impossible
[modulo 4](word-sphere.md#result) on rational evaluation
for $L_i>1$. If $L_i=1$, the positive linear term in
$(\sum A_i)^2-\sum L_i^2 A_i^2$ as $A_i/A_k$ grows
already contradicts Cauchy–Schwarz.

**The term $A_1^2$ occurs.** If $f(V_1)=0$, set
$A_1=1,\ A_2=t,\ A_3=t z$. The zero is simple, so the
extension is ramified at $t=0$ with residue field
$K_0(z)$. The sphere specializes over this orderable
field, giving $L_1w_1=1$. Specializing $z$ at an
integer avoiding the finitely many poles contradicts
the modulo 4 argument above.

**Either $A_3^2$ or $A_2 A_3$ occurs in $f$.**
If $f(V_3)=0$, set $A_3=1,\ A_1=t,\ A_2=t z$.
Write $f=t\,l(z)+O(t^2)$ with $l$ nonzero of degree
at most one. Over the $t$-adic valuation the extension
is ramified of degree two with residue field $K_0(z)$
and uniformizer $\sqrt f$. As the residue field is
orderable, $H$ is a unit in a primitive projective lift.
The word and sphere give residues $w_3=1,\ w_1=w_2=0$.
Using
$$
       w_3-1=t(1+z-L_1 w_1-L_2 z w_2)
$$
in the sphere gives in the residue field
$$
    \overline{(w_1/\sqrt f)}^{\,2}
       +\overline{(w_2/\sqrt f)}^{\,2}
                         =-\frac{2(1+z)}{l(z)} .
$$
This must be nonnegative in every ordering extending the
original one on $K_0$. If $l(-1)\ne0$, the two sides of
$z=-1$ give opposite signs. Thus $l$ is a multiple of
$1+z$, proving the assertion.

<a id="form"></a>

## 3. A differential with the square root in the denominator

Let $\theta$ be the logarithmic torus volume of $K_0$ over
$F$ and use
$$
    \eta=\theta\wedge d\log(A_1/A_3)\wedge d\log(A_2/A_3),
    \qquad \omega_g=\frac{g(A)}{\sqrt{f(A)}}\,\eta             \tag{2}
$$
for a nonzero linear form $g$ over $F$. The quotient means
the homogeneous ratio using the chosen root in (1).

We give the order calculation explicitly. In a plane chart
with coordinates $x,y$ and a quadratic polynomial $q$
over $F$, one may replace a factor in
$\theta\wedge d\log x\wedge d\log y$ by a logarithmic
differential of $q$ or one of its logarithmic derivatives.
For any nonzero term $T$ of $q$ this can gain at least
$$
                        (v(q)-v(T))/2                         \tag{3}
$$
in the coefficient order, including the unchanged wedge
among the choices. Indeed $q$ and its logarithmic partials
through order two span each term by interpolation on
$(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)$. For instance the
mixed partial isolates $xy$, and $D_x^2-D_x$ isolates $x^2$
up to the factor 2, with $D_x=x\partial_x$. A drop to a
second derivative is attained at least halfway in one of
the two successive steps. This proves (3) for divisorial
orders trivial on $F$ and also for the normalized orders
at infinity, 2 and 5. The coordinates in each application
are independent over $K_0$.

Use the [four-line model](word-conic.md#outside) over
the torus and the joint projective graph with simultaneous
zeros of $A_i,C_i$ removed. Resolve the maps properly
over this open. Denote by $T_*$ the sum of the three
exceptional divisors over the $V_i$, by $U_*$ the
exceptional divisor over a $P_i$ singular on $f$, and
by $H_g$ the total hyperplane of $g$. All are pulled
back to the resolution. Set $U_*=0$ if there is no
such point. A reduced conic has at most one singularity.
We claim
$$
                  \operatorname{div}(\omega_g)
                            \ \ge\ H_g-T_*-U_* .              \tag{4}
$$

At each divisorial valuation over the open, normalize the
$A_i$ by a unit entry. Set aside $g$ in this chart and
count the order of the remaining form **plus one**.
A wedge of logarithmic differentials always has order
plus one at least zero.

* With all $A_i$ units and $f$ a unit the form is regular.
  At a smooth zero of $f$ use a partial of unit order,
  gaining the full order of $f$ before division by
  $\sqrt f$. At a node one may work over algebraically
  closed constants and take the two linear factors as
  local parameters. Expressing their ordinary differentials
  as logarithmic ones gains the sum of their orders.
  In either zero case the order plus one is positive,
  giving regularity.
* At a single zero of depth $a>0$ take coordinates
  $x=A_i/A_k,\ y=\beta/A_k$ with $v(x)=a,\ v(y)=b\ge a$.
  In this chart $\eta$ has coefficient $y$ times a unit
  in the logarithmic wedge. For $q=f/A_k^2$ use (3).
  If $P_i$ is not singular, a constant or linear term
  has order at most $b$. The order plus one after
  dividing by $\sqrt q$ is at least $b/2>0$.
  At a double point it is still at least zero since
  every term has order at most $2b$. The allowed pole
  is covered by the exceptional multiplicity $a$.
* At a double denominator zero the two depths are equal
  to $a>0$. Use these two entries as coordinates after
  normalization by the third. There is a term of order
  at most $a$ by Section 2. Thus the order plus one is
  at least $-a/2$ by (3). By integrality the pole order
  is at most $1+\lfloor a/2\rfloor\le a$.

These are all cases by the
[open order rule](word-sphere.md#contacts), and prove (4).

<a id="estimate"></a>

## 4. What (4) costs

Use the [lengths and logarithmic sizes](word-simple-primes.md#result)
$r,s,m,A,U_i,J_*,E_i$ there. Let $U$ stand for $U_i$
if $P_i$ is singular and zero if none is.
Use $g=A_3$. By the [top differential comparison](word-conic.md#outside)
and (4) the outside upper bound in units of $S$ is
$$
                  J_*+U-(m-E_3-A).                           \tag{5}
$$
Indeed $T_*,U_*$ have exactly the shared and indicated
single multiplicities away from 2 and 5. The zero of
$A_3$ counts the third depth less the common minimum.
The deleted loci cost nothing outside these primes up
to the usual small base errors.

At infinity take the chart $A_1=1$. The orders of the
other two entries are $r,1$. The term from $A_1^2$
has order zero by Section 2. By (3) the coefficient
of $\omega_g$ in a suitable logarithmic wedge therefore
has order at least 1. At a decimal prime, using the actual
entries, (3) gives at least
$$
                 \nu_p(A_3)-\tfrac12\nu_p(T)
$$
for each term $T$ of $f(A)$, since the normalizing scale
cancels. We can take $T$ proportional to $A_3^2$ or
$A_2 A_3$ by Section 2. Comparing with (5) gives
$$
        2+2m-2A-2J_*-2U
                  \le
       \begin{cases}
          2E_3&\text{if }A_3^2\text{ occurs},\\
          m+E_2+E_3&\text{otherwise}.
       \end{cases}                                           \tag{6}
$$
In both cases we can bound the right side by
$m+E_2+E_3$ since
$E_3\le m$. Thus by (2) of
[the digit count](word-simple-primes.md#result),
$$
                        1+E_1+A+\sum U_i\le 2U .             \tag{7}
$$
This already requires a singular $P_i$ and $U_i\ge1$.
For $i=1,2$ this uses up the entire first two denominator
lengths, since $r+s=1$. No shared depth of positive
limiting size is possible, as every pair includes one
of these indices 1 or 2. This contradicts the
[shared integer criterion](word-amplifications.md#result)
with $P_0=1$ and independence.

<a id="last"></a>

## 5. A double point on the third axis

It remains that $P_3$ is singular. The quadratic is
binary in $A_1+A_2,A_3$:
$$
       f=a(A_1+A_2)^2+b(A_1+A_2)A_3+c A_3^2 .
$$
Here $a\ne0$ by Section 2. Since $(A_1+A_2)/A_3$
has exponent 1, the coefficients are small and $f$
is a square at evaluation, we have $a>0$ in the
ordering of the sequence.

Use now $g=A_1+A_2$. We show that $\omega_g$ is
**regular** on the resolved open graph. At $P_3$
we have $v(g)\ge v(A_3)$ in a chart with one of the
other entries a unit, by $v(\beta)\ge v(A_3)$.
This pays for the allowed pole there. At $V_3$ the
order of $g$ is at least the common positive depth,
so (4) suffices again.

Over $V_1$ or $V_2$, $f$ is a unit in a normalized
chart. If the ratio of the two vanishing entries has
residue algebraic over $K_0$, the possible
residue of $\eta$ vanishes because it contains $\theta$
wedged with the logarithmic differential of that ratio.
If the torus itself specializes to a proper subvariety,
$\theta$ already restricts to zero. Otherwise a pole
would require the ratio to have transcendental residue
$z$ over $K_0$. In that case the valuation on the base
field $D$ is the ordinary one of the exceptional divisor,
up to scaling. Indeed in coordinates $t,t z$ for the
vanishing entries, leading coefficients in $K_0(z)$
cannot vanish in reduction. Its extensions to (1) have
residue field $K_0(z)$ or $K_0(z)(\sqrt a)$, by the
unit equation for the square root in residue
characteristic zero. Both are orderable since $a>0$.
But [the open double zero](word-sphere.md#contacts)
requires $H=p_i=0$ at $V_i$ and two other sphere
coordinates with nonzero squares summing to zero.
This is impossible, proving regularity.

At infinity use (3) with $A_1^2$ to obtain nonnegative
order for the coefficient, since the exponent of
$A_1+A_2$ equals that of $A_1$. At each decimal prime
use $A_3^2$ if $c\ne0$. If $c=0$ use the better of
$A_1 A_3,A_2 A_3$, both present since $b\ne0$. Writing
$u=\min(\nu_p(A_1),\nu_p(A_2))\ge m$, the resulting
bounds at a decimal prime are
$$
      \begin{cases}
         u-\nu_p(A_3)&(c\ne0),\\
         (u-\nu_p(A_3))/2 &(c=0).
      \end{cases}
$$
The [volume inequality](window-torus.md#volume) with
no outside cost gives $E_3\ge m$. So $E_3=m$ and
$U_3=0$, contrary to (7). This proves (1).
