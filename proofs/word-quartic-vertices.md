# DD and A1. Quartics through the third vertex

<a id="result"></a>

## 1. The vertex conditions

Assume [(V)](window-torus.md#scope). Use the
[square-value test](word-square-values.md#test) with
$[E:D]=2$ and reduced branch equation $f(X,Y,Z)$ of degree
four over $F$. Here $(X,Y,Z)=(A_1,A_2,A_3)$ and $(L_1,L_2,L_3)=(L,N,1)$.
We prove
$$
                         \boxed{v_1=2.}                       \tag{1}
$$
We use $v_i,u_i$ for the multiplicities at $V_i,P_i$ and
$J_i$ for the weight shared away from $i$, as in that test.
The argument works with moving amplifications as long as
the equation of the cover is over the small field and
$n_1=o(S)$ if $m_1=o(S)$. Both conditions hold for small
amplifications by [the length comparison](word-small-amplifications.md#result).

Write
$$
 \Delta=L^2X^2+N^2Y^2+Z^2-(X+Y+Z)^2
        =D_0(X,Y)-2(X+Y)Z .
$$
Its dehomogenization in any chart is a Gaussian norm in $E$.
This follows from the [Gaussian identity](common.md#c05)
applied to homogeneous sphere coordinates, dividing by $H+p_3$,
nonzero at the sequence point. In particular it is nonnegative
in every ordering, and at a discrete valuation where its
order is odd the residue field contains $\mathrm i$. Indeed
otherwise one divides both summands by the smaller power
of a uniformizer before squaring and obtains a unit sum.

There are no coordinate line factors of $f$. At the generic
point of such a line the ramified cover would give a sphere
point over its rational function field. Specialize on the
line at a vertex $V_j$ with $L_j\ne1$. This is impossible
by the [vertex argument](word-quadratic-cover.md#vertices).
If both remaining multipliers are one, $\Delta$ is negative
for positive remaining entries. The same specialization forbids any line factor over $K_0$
through a vertex with multiplier different from one.
Through $V_3$ the only possible line over $K_0$ is $X+Y=0$.
On every other such line $\Delta$ would be linear of degree
one in $Z$ in a suitable chart, which is impossible by sign.

We record several more consequences.

* $v_i<4$ by the [free parameter argument](word-square-values.md#finish).
  For $L_i\ne1$, $v_i$ is even by specialization at the
  exceptional order. In particular $v_1=0$ or $2$.
* If $v_3$ is even, the initial form there is a negative
  square over $K_0$. Indeed $\Delta$ has order one, and
  the cover is unramified at the exceptional order, so its
  residue field contains $\mathrm i$. This also applies at
  $V_2$ if $N=1$. If $v_3=3$, the initial form is
  $-(X+Y)Q(X,Y)$ with $Q$ a nonzero positive semidefinite
  quadratic in the ordering of the sequence. In fact, after
  dividing $\Delta$ by $f$ and multiplying by the square of
  a local parameter of the base, its residue norm has the
  sign of $-(X+Y)$ divided by that initial form. This must
  be nonnegative in every real direction in which both
  are nonzero. The sign change at $X+Y=0$ forces that
  factor, and gives the stated sign of the quotient.
* When $v_i=2$, every other point has multiplicity at most
  two if there is no line factor over $K_0$ through $V_i$.
  Indeed a triple point would be unique and hence rational
  over $K_0$. Two triple points would force the joining
  line as a factor, and then as a second factor by applying
  the same degree count to the residual cubic. A triple
  point other than $V_i$ forces its joining line with
  $V_i$ as well.

In using [inequality (3)](word-square-values.md#test), write
$ijk$ for the monomial $X^iY^jZ^k$. In the tables the
entries on the right are the coefficients of the indicated
nonnegative variables on the **right** of that inequality,
before any strict improvements for exceptional orders.

<a id="ratio"></a>

## 2. A ratio with small prime support

Here is the part of the fibration argument we need. Suppose
that $\lambda=A_j/A_k$, with $i$ the remaining index, has
outside zero and pole primes of total log weight $o(S)$.
Equivalently for our applications it suffices that
$$
                      U_j=U_k=J_j=J_k=0 .
$$
Indeed then even the outside multiplicities are negligible.
Take the base torus of the two amplifications and $\lambda$,
which is independent over $K_0$. The [enlarged torus argument](word-radical.md#torus)
allows its use with this support condition. Apply the
[open graph construction](word-fibre.md#models) over this
base. The inverse image of its boundary has negligible
truncated outside cost. By [curve subadditivity](window-torus.md#covers)
the smooth geometric generic curve with its missing points
has logarithmic Kodaira dimension at most zero. One may use
the finite normalization of the base in the relative constants
first, as in that argument.

Put $t=A_i/A_k$. In the chart $A_k=1$ the square root equation
is $y^2=f(t,\lambda,1)$ in the indicated order of coordinates.
Discard factors depending only on $\lambda$. The remaining
polynomial in $t$ is squarefree, by reducedness and
characteristic zero, and its degree is $4-v_i>0$.
Thus the generic curve is geometrically integral. Both points
over $t=0$ are missing. They are distinct since there is no
coordinate factor, and a single denominator zero on the open
graph would require $\lambda=-1$ by
[the contact rule](word-incidence.md#open). Hence this curve
is rational with exactly those two points missing. The
degree-two map to the $t$-line has just two geometric branch
points by Riemann–Hurwitz. In particular
$$
        \boxed{\ \lambda\text{ of small outside support}
                     \ \Longrightarrow\ v_i\ge2 .\ }         \tag{2}
$$
No splitting of the missing pair was used.

<a id="first"></a>

## 3. If the first vertex is avoided

Suppose $v_1=0$. By [the general singularity test](word-square-values.md#result)
we have $v_3=2$ or $3$. We use $x=400$ throughout. At times
we remove a factor $X+Y$ from the test polynomial, using
$x=300$ for that cubic. Here is why the same bounds work for
the cubic. At a smooth zero in the plane torus the order is
even unless the other factor also vanishes. At an intersection
the two coordinates specialize to a fixed point after extending
constants, so $k\ge2$ in the [open calculation](word-square-values.md#open).
The smooth estimate $\nu(q)\le k$ is then sufficient even
without parity. For single and double depths use the actual
multiplicities of the cubic, without the odd single-depth
refinement. The ramification or residue field condition
at a vertex is still tested using the **original cover**.

### Multiplicity two at the third vertex

First suppose $X+Y$ is a factor. The residual cubic has
multiplicity one at $V_3$ with tangent $X+Y$, by the
negative-square condition on $f$. It contains $012$.
Use $y=012$, $h=3$ for the cubic. Then $(a,b,c)=(3,3,2)$.
Its multiplicity at $P_3$ is at most two, by intersecting
with $X+Y=0$ which is no longer a component. The coefficients
at $J_1,J_2,J_3$ are $2,2-v_2,2$, and all other coefficients
are nonnegative. Here $v_2\le2$ by the term $012$.
If $v_2=2$, all variable exponents of the cubic are at most
two except for $X$. Every edge therefore has lattice length
at most two. A triple point would make the cubic a union of
three concurrent lines, impossible since $V_2$ has multiplicity
exactly two. Thus we can use $h=2$, giving strict positivity
at every $J_i$. This contradicts (2) of the square-value test.

Now $X+Y$ is absent as a factor. We have $u_3\le2$ and
$u_2\le2$ by intersection with $X+Y=0$ and $Y=0$ respectively.
If $022$ occurs, take $y=022$. Then $(a,b,c)=(4,4,2)$
and the same argument with $h=4$ has $J$-coefficients
$2,2-v_2,2$. Again $v_2\le2$. In case of equality every
edge has length at most two, and multiplicity four anywhere
is impossible since there is a double point. Thus $h=3$
suffices and we have a contradiction.

Otherwise the initial negative square at $V_3$ is a multiple
of $X^2$. Take $y=202$ so $(a,b,c)=(4,2,2)$. With $h=4$
we obtain
$$
 \begin{array}{c|ccc|ccc|ccc}
    & E_1&E_2&A&U_1&U_2&U_3&J_1&J_2&J_3\\ \hline
    &2&2&4&4-u_1&2-u_2&2-u_3&0&2-v_2&0
 \end{array}                                                  \tag{3}
$$
Here $v_2\le1$ since some monomial omits $X$ and the
only term in $Z^2$ is $202$. Also $u_1<4$ since $V_3$
is a double point. Hence $E_1=E_2=A=U_1=J_2=0$,
$r=J_3$ and $s=U_2+J_1+J_3>0$.

We would be done with $h=3$. The only possible obstruction
is a fourth-order root on the edge $Z=0$, since every
other edge has length at most two by the $Z$-degree.
Moreover a fourth-order face zero must actually be used
at a distinguished place in the proof of (4) of
[the square-value test](word-square-values.md#test).
Indeed the double-depth estimates here already have
$v_i\le2$, and elsewhere on the open graph multiplicity
three suffices. At either decimal prime the orders of
$X,Y$ differ by $s>0$, so this edge cannot minimize there.
At infinity it requires $r=0$ and a positive root of
$f(X,Y,0)$ of order four. Consequently $u_3=0$,
and (3) gives $U_3=0$.

Finally $y=202$ must have minimum order at **each** decimal
prime. If it did not, choosing the minimum term there in the
same calculation would increase the lower bound strictly,
contrary to equality in (3). Comparing with $040$ at those
places gives $s+E_3\le m$. But $m-E_3=J_1$ and
$s=U_2+J_1$, so $U_2=0$. We now have $U_2=U_3=J_2=J_3=0$.
Apply (2) with $i=1$ to contradict $v_1=0$.

<a id="triple"></a>

### Multiplicity three at the third vertex

We have $f=F_4(X,Y)-(X+Y)Q(X,Y)Z$. If $X+Y$ is not a
factor, $u_3\le1$ by the joining line. If $031$ occurs
take $y=031$, $h=4$. Then $(a,b,c)=(4,4,1)$ and the
three coefficients at $J_i$ are $1,1-v_2,1$. Here $v_2\le1$,
and equality at the second vertex is excluded by the
[odd-order refinement](word-square-values.md#sharper).
All other coefficients are nonnegative.

If $031$ is absent, $Q=dX^2$ with $d>0$ by semidefiniteness.
The term $040$ must occur since $X$ is not a factor, so
$v_2=0$. Take $y=040$, $h=4$. The odd single-depth
refinement gives cost zero at $P_3$ since $u_3\le1$.
The coefficients at $J_i$ are $0,0,1$ and the others are
nonnegative. We can instead use $y=211$, $h=3$ unless
the top binary form $F_4$ is a fourth power up to scale.
Indeed every other edge has length at most one, and
multiplicity four is impossible. With $y=211$ we have
$(a,b,c)=(4,2,1)$, $u_2\le1$ by $Y=0$, and the three
coefficients at $J_i$ are $0,2,0$. Combining the two inequalities
forces $J_2=J_3=0$ and $U_2=0$ (use $y=040$),
$U_3=0$ (use $y=211$ with the odd single-depth refinement).
This contradicts (2) with $i=1$.
If $F_4$ is a fourth power up to scale, its scalar is
positive by $f(A)>0$ and $d>0$. Thus both $f(V_1)$ and
$f(V_2)$ are positive. Neither can be a negative square,
so both zero coefficients in the $y=040$ calculation
improve strictly by Section 4 of the square-value test.

Finally suppose $X+Y$ is a factor and use the residual cubic
$F_3(X,Y)-Q(X,Y)Z$. Its multiplicity at $P_3$ is at most
one since it has multiplicity two at $V_3$ and does not
contain their joining line. If $021$ occurs use $y=021$,
$h=3$. We get $(a,b,c)=(3,3,1)$ with $J$-coefficients
$1,1-v_2,1$. Again $v_2\le1$ and an odd order at $V_2$
gives a strict improvement. Otherwise $Q=dX^2$, $d>0$,
and $030$ occurs so $v_2=0$. Use $y=201$, $h=3$, giving
$(a,b,c)=(3,1,1)$ with $J$-coefficients $-1,1,-1$.

The last of these coefficients improves by at least $3/2$.
In fact the initial form of the cubic at $V_3$ is the
monomial $-dX^2$. Thus at a double depth $t$ the cubic
has order exactly $2t$. If $k\ge1$ that is already the
maximum possible pole cost in the tensor calculation.
Otherwise $t\ge2$ since the original cover is ramified
there. Hence the cost is at most $(2+3/2)t$ instead of $5t$.
The same argument gives cost at most $3t$ for $h=2$.

Suppose first $F_3$ is a cube up to scalar. Then
$F_3(0,1)<0$. Indeed at $(0,1,(N^2-1)/2)$ the full $f$
is $F_3(0,1)\ne0$. If positive it would stay positive
along $X=0,Y=1$ on increasing $Z$, whereas $\Delta$
becomes negative. This contradicts the sign test on the
cover, by perturbing into an open set. More explicitly
one may give $X$ a positive infinitesimal value, keeping
$Y=1$ and varying $Z$ near a slightly larger value by an
independent infinitesimal. The ordered plane field then
extends to its square root.
Now $F_3(X,Y)>0$ at the actual positive entries. Since
it is a cube up to scale, $F_3(1,0)>0$. Thus $J_1$
also saves $3/2$ by the residue field test. With the
bounds $u_2',u_3'\le1$ for the cubic (use $Y=0$ and
$X+Y=0$), all coefficients are nonnegative and the
three shared ones are positive.

Otherwise use $h=2$. All edges have length at most one
except possibly the edge $Z=0$, where the cubic is not
a cube up to scale. The double point of the cubic precludes
a triple point. With $y=201$ the coefficients are
$$
 \begin{array}{c|ccc|ccc|ccc}
    & E_1&E_2&A& U_1& U_2& U_3& J_1& J_2& J_3\\ \hline
    &1&1&2&3-u_1'&1-u_2'&1-u_3'&0&2&\ge1
 \end{array}
$$
where the last entry uses the improved cost at $V_3$.
Thus $E_1=E_2=A=U_1=J_2=J_3=0$, $r=0$ and $s=1$.
Comparing $201$ with $030$ at the two decimal primes
gives $2+E_3\le m$, as in the equality discussion after (3).
But $m-E_3=J_1+U_3$, $J_1\le1$ and $U_3\le1$.
The last bound follows because every single third depth
divides $10^{m_2}b_1+b_2$ by
[complement divisibility](common.md#c04), and this prefix
is less than $10^S$. Hence
$$
           U_3=J_1=1,\qquad U_2=0 .
$$
Also $u_3'=1$, so $F_3=(X+Y)F_2$.

### A second ratio

Now
$$
                \tau=\frac{Y(X+Y)}{XZ}
$$
has negligible outside prime support. Indeed $X$ has
negligible outside weight and the entire weight of $Y$
outside 2 and 5 is shared with $Z$. The remaining part of
$Z$ is accounted for by $X+Y$, whose outside weight
is at most one. The discrepancies have total logarithmic
size $o(S)$ by the equalities just obtained. Use $\tau$
in the base torus as in Section 2. Over $K_0(\tau)$ take
$\lambda=X/Y$ as coordinate and put $Z/Y=(\lambda+1)/(\tau\lambda)$.
The double cover becomes
$$
                    y^2=F_2(\lambda,1)-d\lambda/\tau .
$$
This quadratic has nonzero leading and constant coefficients
and distinct roots by transcendence of $\tau$. Hence the
geometric generic curve is integral. The two points over
$\lambda=0$ are missing, since the other two entries relative
to $Z$ vanish with orders two and one. As in Section 2
there are no other missing points. Here we may also remove
$C_1=0$ since $n_1=o(S)$. The poles of $\lambda$ have both
other denominator entries of order one.

<a id="circle"></a>

### Three functions on the conic

Work over $K_0(\tau)$. At either point above $\lambda=0$,
$p_3=H$ by the word, and $p_1\ne0$. Indeed otherwise
$p_2=0$, $H$ is a unit, and $H-p_3$ has order at least
two by the sphere. Yet the word
$$
      (H-p_3)(\lambda+1)
             =\tau\lambda\big(L\lambda p_1+N p_2-(\lambda+1)H\big)
$$
gives order one. Thus $p_2/p_1=\pm\mathrm i$ there.
The two points are conjugate over the ordered base, and by
rescaling $y$ and choosing its sign we have
$$
    y^2=-1+P\lambda-D'\lambda^2,\qquad
    P=P_0-d'/\tau,\qquad
    p_2/p_1=y\quad\text{over }\lambda=0 ,
$$
where $P_0,d',D'\in K_0$, $d'D'\ne0$. In fact
$-F_2(0,1)$ is a square over $K_0(\tau)$ by the end field
just found, hence over $K_0$.

At either pole of $\lambda$ the open double contact gives
$H,p_1$ of order at least one with $p_2,p_3$ units.
Here $p_1$ has order exactly one since $C_1\ne0$.
At the points over $\lambda=-1$, $Z/Y$ has a simple zero,
since the right hand side of the conic equation there has
a nonzero term in $1/\tau$. The open single contact gives
$p_1,p_2$ of order at least one with $p_3$ a unit, so
again $p_1$ has order exactly one. Elsewhere on the open
curve $p_1$ is a unit by $C_1\ne0$. Therefore
$$
          p_2/p_1=q\lambda+y,\qquad
          H/p_1=A/(\lambda+1),\qquad A=a\lambda+b+cy .
$$
Indeed both $p_2/p_1$ and $(\lambda+1)H/p_1$ have at most
simple poles over infinity and no others. The three independent
functions $1,\lambda,y$ span that space on the genus-zero curve.

Set
$$
   B=\alpha\lambda-b+\gamma y,\qquad
   \alpha=L+Nq-a,\qquad\gamma=N-c .
$$
The word gives $(H-p_3)/p_1=\tau\lambda B/(\lambda+1)$.
Substitution into the sphere and cancellation of $\lambda$ gives
$$
  \tau B(2A-\tau\lambda B)
       =(\lambda+1)^2\big((q^2-D')\lambda+P+2qy\big).         \tag{4}
$$
The fibre above $\lambda=-1$ is a single closed point,
since $-1-P-D'$ has a simple pole at $\tau=0$.
Consequently either $B$ or $2A-\tau\lambda B$ vanishes
there. In the first case $c=N$, $B=\alpha(\lambda+1)$
and comparison of the $y$ terms gives
$\tau N\alpha=q(\lambda+1)$, forcing $B=0$, impossible.

In the second case $2c+\tau\gamma=0$, so
$$
 c=-\tau N/(2-\tau),\quad\gamma=2N/(2-\tau),\qquad
 2A-\tau\lambda B=(\lambda+1)(-\tau\alpha\lambda+2b+2cy).
$$
After cancellation in (4), compare the $\lambda y,y$ terms
and the $\lambda^2,1$ terms respectively, reducing $y^2$:
$$
 \begin{aligned}
   q&=-\tau^2\gamma\alpha=\tau(\gamma-c)b,\\
   q^2+\tau^2\alpha^2&=D'(1+\tau^2\gamma^2),\\
   P&=-2\tau(b^2+c\gamma).
 \end{aligned}
$$
The first two equations give $\tau^2\alpha^2=D'$ and
$b=-2\tau\alpha/(2+\tau)$. Now $b^2$ has a double pole
at $\tau=-2$ while $P,c,\gamma$ are regular there.
This contradicts the last equation and proves (1).
