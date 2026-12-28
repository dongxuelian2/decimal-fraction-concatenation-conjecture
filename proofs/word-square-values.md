# DD and A1. A test for square values on the denominator plane

<a id="result"></a>

## 1. A necessary singularity

Assume [(V)](window-torus.md#scope). Use the
[weighted notation](word-amplifications.md#result) with
$K_0=F(L,N)$, $D=K_0(\mathcal B)$ and
$E=K_0(\mathcal B,\mathcal A,W)$. Suppose
$\operatorname{trdeg}_{K_0}D=2$. Denote by $V_i$ the coordinate
vertex with $A_i\ne0$ and by $P_i$ the point $A_i=\sum A_j=0$.

Consider a double cover
$$
     E=D\big(\sqrt{f(A)/A_3^n}\big),\qquad
     f\in F[A_1,A_2,A_3]\ \text{homogeneous, reduced},
     \qquad n=\deg f>0\ \text{even}.
$$
Then
$$
 \boxed{\quad
     \text{the branch curve is singular at }V_1
                      \text{ or at }V_3 .\quad}               \tag{1}
$$
In particular this applies to **every** double cover when
$|s_2|+|s_3|=o(S)$, since then $K_0=F$.
The [quadratic exclusion](word-quadratic-cover.md#result)
already gives $n\ge4$. We will handle all degrees at once
by a height inequality for the monomials of $f$. The inequality
itself only needs a square root in $E$, and allows $[E:D]>2$.

<a id="test"></a>

## 2. The inequality

Use [the prime counts](word-simple-primes.md#result), with
normalized base-ten logarithms at scale $S=m_1+m_2$.
Write $J_i$ for the contribution to $J_*$ from primes
shared by the two positions **other than** $i$, counting
multiplicities. Thus
$$
 \begin{gathered}
 r=\lim m_1/S,\qquad s=\lim m_2/S,\qquad m=\lim m_3/S,
 \qquad r+s=1,\qquad J_*=\sum J_i>0,\\
 (r,s,m)_i=E_i+A+U_i+J_*-J_i .
 \end{gathered}                                               \tag{2}
$$
Here $E_i$ counts the depth at 2 and 5, $A$ the outside common
minimum, and $U_i$ the single remaining depths at $i$.
Strict positivity of $J_*$ follows from the
[shared integer criterion](word-amplifications.md#result).

Suppose $f$ is reduced of degree $n\ge2$ over $F$ and
$f(A)/A_3^n$ is a square in $E$. Write
$$
           u_i=\operatorname{mult}_{P_i} f,\qquad
           v_i=\operatorname{mult}_{V_i} f .
$$
Use $h=n$ initially. A smaller choice of $h$ is allowed by
[Section 4](#sharper). For any two monomials of $f$ with
exponent triples $x,y$, put
$$
                 a=x_1,\qquad b=n-x_3-y_1,\qquad c=y_3 .
$$
We claim
$$
 \boxed{\begin{aligned}
 0\ \ge\ & (a-y_1)E_1+(b-y_2)E_2+(a+b+c-n)A\\
   &+(a-u_1)U_1+(b-u_2)U_2+(c-u_3)U_3\\
   &+(b+c-v_1-h)J_1+(a+c-v_2-h)J_2+(a+b-v_3-h)J_3 .
 \end{aligned}}                                               \tag{3}
$$
The roles of $x,y$ are different. They are used at infinity
and at the two decimal primes respectively.

### Logarithmic derivatives

Let $\theta$ be the logarithmic torus volume of the
amplification field and set
$$
       \eta=\theta\wedge d\log(A_1/A_3)\wedge d\log(A_2/A_3).
$$
For a divisorial order $\nu$ on a smooth model write
$k=1+\operatorname{ord}_\nu\eta$. This is nonnegative by
the logarithmic expression. In a chart with coordinates $z,w$
given by the other two entries divided by a unit entry, one
can change one logarithmic differential to $d\log g$.
For example if $D_z=z\partial_z$ and $D_zg\ne0$, the change
introduces the factor $g/D_z g$. Thus
$$
                       \nu(g)-\nu(D_z g)\le k .
$$
Here and below the functions differentiated are on the plane,
so independence makes the changes legitimate. The same bound
holds for $D_w$. For local normalized orders at infinity, 2
and 5, replace $k$ by the largest available order of the
coefficient in a logarithmic expression for $\eta$, including
the original one. Only finitely many expressions are needed.

Given a chart equation $q$ of $f$ and a term $T$ in it, we have
$$
                         \nu(q)\le \nu(T)+nk .               \tag{4}
$$
Indeed all the terms can be isolated by polynomials of total
degree at most $n$ in $D_z,D_w$. For a target exponent
$(i,j,n-i-j)$ take the product of the three falling factorials
of lengths $i,j,n-i-j$ in the corresponding exponent operators,
the third operator being $n-D_z-D_w$. This kills every other
term. The order of a sum is at least the minimum order, and
each differentiation costs at most $k$. Coefficients in $F$
have order zero when nonzero. This proves (4) including at
the three distinguished places.

<a id="open"></a>

## 3. Orders on the graph

Use the [open projective graph](word-incidence.md#open)
over the amplification torus and resolve properly over it.
Consider the rational tensor
$$
                      \Phi=\eta^{\otimes h}/(f/A_3^n) .
$$
In a unit chart put $q=f/A_j^n$ and set aside the zero
$n\operatorname{div}_0(A_3)$ of the numerator. We must bound
$h(k-1)-\nu(q)$ at divisors over the open.

* **Three units.** The form $\eta$ is regular, so $k\ge1$.
  At a smooth zero of $q$ a logarithmic partial is a unit.
  Thus $k\ge\nu(q)$. The order $\nu(q)$ is even by the square
  hypothesis, so $h(k-1)\ge\nu(q)$ for $h\ge2$.
  At a singular point of multiplicity $l$, translate both
  coordinates to the point over algebraic constants. They now
  have positive orders. In the ordinary wedge each partial
  derivative costs at most $k-1$. Indeed replacing $dz$ by
  $dg$ and writing $dg,dw$ logarithmically gains
  $\nu(g)+\nu(w)$ before dividing by $\partial_z g$.
  The original unit denominator does not affect the order.
  Some derivative of order $l$ is a unit, proving
  $\nu(q)\le l(k-1)$. The singular locus is finite by
  reducedness, and a finite extension of constants does not
  ramify at these orders. Thus $h\ge l$ suffices.
* **Single depth $t>0$ at $i$.** The image is $P_i$ by the
  [open order rule](word-sphere.md#contacts). Use coordinates
  $z=A_i/A_j,w=\sum A_\ell/A_j$ with orders $t,b'\ge t$,
  respectively. Now $\eta$ has plane factor $dz\wedge dw/z$
  times a unit, so $k\ge b'\ge t$. Either partial costs
  at most $k$ by the same replacement, since the other
  coordinate has order at least $t$. Hence
  $\nu(q)\le u_i k$. For $h\ge u_i$ the possible pole
  is bounded by $u_i t$.
* **Double depth $t>0$ away from $i$.** Both other coordinates
  have order $t$ in the $i$-th chart. A partial derivative
  costs at most $k+t$ since the plane factor of $\eta$ is
  $dz\wedge dw/(zw)$. Thus $\nu(q)\le v_i(k+t)$.
  For $h\ge v_i$ the possible pole is at most
  $h+v_i t\le(h+v_i)t$.

The same calculations hold above a special locus of the
amplification torus. Its logarithmic volume is regular there,
and the plane partial calculations keep it in the wedge.

### Summing the orders

The [top differential comparison](window-torus.md#volume)
with the [four-line blowup](word-conic.md#outside)
therefore gives the outside upper bound
$$
          \sum u_i U_i+\sum(h+v_i)J_i-n(m-E_3-A) .           \tag{5}
$$
Indeed the single and double exceptional multiplicities
are the two stated depths, and the total third coordinate
hyperplane has outside weight $m-E_3-A$. For a tensor power
the same comparison follows by using $h$ copies of the log
canonical divisor and multiplying (V) by $h$. The added
boundary with multiplicity $h$ pays the truncated count
multiplied by $h$. The given pole divisor is then charged
with exactly its displayed multiplicities. Removed loci
cost $o(S)$ as in the open graph construction.

At infinity (4) gives a lower bound for the order of the
coefficient of $\Phi$ in a logarithmic frame of
$$
         n\nu_\infty(A_3)-\nu_\infty(A^x)=x_1+s x_2 .
$$
The notation on actual entries here means only the
scale-invariant difference. At the two decimal primes the
corresponding sum with the monomial $y$ is at least
$$
              nE_3-y_1(s+m+E_1)-y_2(m+E_2)-y_3 E_3 .
$$
Comparing with (5) and collecting terms gives
$$
       ar+bs+cm\le y_1 E_1+y_2 E_2+c E_3+nA
                       +\sum u_i U_i+\sum(h+v_i)J_i .
$$
Substitution of (2) proves (3).

<a id="sharper"></a>

## 4. Smaller tensor powers and the cost at a vertex

One may use **any integer $h\ge2$** satisfying the following
conditions.

1. All multiplicities of $f$ in the plane torus and all
   $u_i$ are at most $h$.
2. On each proper face of the Newton polygon the sum of the
   terms of $f$ on that face has no zero of multiplicity
   greater than $h$ in the torus. Here multiplicity is
   geometric. A vertex monomial has none. For an edge
   one may use its lattice length as an upper bound.

In fact for any order in (4) the terms of minimum order
form a face, possibly the whole polygon. Divide by one of
these terms. The ratios of minimum terms are units at that
order. Their residues give a point of the torus of the
lattice of exponent differences on the face. This point
lifts to the full torus over an algebraic closure, by taking
roots in a lattice basis. At least one logarithmic derivative
of order at most $h$, including order zero, of the original
polynomial has exactly the minimum term order. Indeed the
residue after division is the corresponding derivative of
the face sum divided by the chosen monomial. Ordinary
and logarithmic jets through a fixed order agree up to
invertible changes on the torus. The two conditions give
the assertion, with the whole polynomial used if all terms
tie. This proves (4) with $h$ replacing $n$ on its right.

At a double depth the minimum term order is $v_i t$, so
this argument gives $\nu(q)\le v_i t+hk$ even when $v_i>h$.
This is sufficient for (5). At a single depth and at three
units use the proof in Section 3.

Two refinements will be useful.

* If $u_i<h$ is odd, the coefficient charged to $U_i$
  can be decreased by one. At $k=1$ use evenness of
  $\nu(q)$, and at $k\ge2$ use
  $u_i k-h(k-1)\le u_i-1$.
* Suppose $v_i\le h$ and no extension of the ordinary
  exceptional order at $V_i$ with centre on the open graph
  can have ramification index one. Then $h+v_i$ in (5)
  can be replaced by $v_i+\max(h/2,v_i)$.
  Indeed for $t\ge2$ use $h+v_i t$. For $t=1$ one has
  $k\ge1$. Otherwise the residue of $\eta$ is nonzero,
  forcing the torus parameters to remain independent
  and the ratio of the other entries to have transcendental
  residue over $K_0$, by the
  [residue calculation](word-residue-cycle.md#edges).
  Leading homogeneous terms then show that the restriction
  to $D$ is the ordinary exceptional order with index one.
  For $k\ge1$ use $\nu(q)\le v_i(k+1)$ as above.

If $v_i$ is odd the hypothesis of the second refinement is
automatic. For a double cover with even $v_i$ the hypothesis
holds unless the initial homogeneous form at $V_i$ is a
**negative square over $K_0$**. Indeed the residue field of
the cover along this order is obtained by adjoining the
square root of that form in a direction coordinate. The open
contact requires a square root of $-1$, which is absent
from the ordered rational function field of the direction.

<a id="finish"></a>

## 5. Applying the test in arbitrary degree

Return to the double cover of Section 1, so $n\ge4$.
We first note that $v_i<n$ for each $i$. Otherwise the
equation of the cover in the chart $A_k=1$, $k\ne i$, is
independent of $A_i$. The [free parameter argument](word-quadratic-cover.md#vertices)
works verbatim in any even degree. The remaining field is
ordered by the sequence. Specializing the sphere at
$A_i=+\infty$ forces $L_i w_i=1$, impossible by order for
$L_i<1$ and by the sum of two squares test for $L_i>1$.
For $L_i=1$ the positive linear term of the word square
violates Cauchy–Schwarz for large positive $A_i$.

Likewise $v_1$ cannot be odd. At the ordinary exceptional
order the ramified quadratic extension has residue field
$K_0(z)$ in the direction $z$, and specialization at the
first vertex is again impossible. In particular if (1)
fails we have $v_1=0$ and $v_3\le1$. If $v_3=1$ the
[tangent calculation](word-quadratic-cover.md#vertices)
requires the first-order part in the third chart to be
a multiple of $A_1+A_2$. It only uses a simple zero,
so it too is independent of the total degree. Thus $f$
contains the monomials
$$
       x=(n,0,0),\qquad y=(0,v_3,n-v_3).
$$

In (3) use $h=n$. Then $a=b=n,c=n-v_3$. The coefficients
at $E_1,E_2,A,U_1,U_2$ are nonnegative. At $J_1,J_3$
the coefficient is $n-v_3>0$. At $J_2$ it is
$n-v_3-v_2\ge0$. Equality there needs $v_2=n-1$, odd,
so the second refinement of Section 4 gives strict positivity.
By (2) we must have $u_3>n-v_3$. Thus $u_3=n$, $v_3=1$.

In that case $f$ is binary in $A_1+A_2,A_3$ by homogeneity
at $P_3$, and $v_3=1$ makes $A_1+A_2$ a simple factor.
Write $f=(A_1+A_2)f'$. We may apply (3) with the polynomial
$f'$ of degree $n-1$ and $h=n-1$, with the following check
on the square hypothesis. At three units the proof only
used evenness at smooth zeros. At any zero of $f'$ there
the factor $A_1+A_2$ is a unit, since $f'$ is binary and
its $A_3^{n-1}$ coefficient is nonzero. Thus the order
of $f'$ in the unit chart is even. The other two cases
of Section 3 do not require parity at all. This justifies
the same inequality, without either refinement. Now $f'$
avoids all three vertices, so taking its pure first and
third powers gives strictly positive coefficients at
all $J_i$ and no negative coefficient. This contradicts
(2) and proves (1).
