# DD and A1. The last rational graph for a matched pair

<a id="result"></a>

## 1. A graph with two independent parameters

Here we exclude the same exceptional relation left by the
[two-pole argument](word-pair-surface.md#distinct)
and the [double-pole argument](word-pair-tangent.md#linear)
under [(V)](window-torus.md#scope). Use their notation.
Suppose $\lambda,z$ are independent over the decimal field
$K$, and
$$
       x=\frac{L_i}{L_j}\lambda=\frac{X_i b_i}{X_j b_j},
 \qquad t=\frac{x^2-1}{2x},\qquad
       xt=\frac{X_i a_i}{X_j a_j} .                           \tag{1}
$$
In particular $x>1$. The positive square root of $1+t^2$
is $(x^2+1)/(2x)$. Thus $z$ is rational and
$c=L_i\lambda/(1+\lambda)$. Write
$$
 \begin{gathered}
     A=L_i,\quad D=L_k,\quad B=1+z^2-2Az,\\
     f=1+z^2+\lambda B,\qquad S_z=(D-1)z^2-(D+1),\qquad
     v=f/S_z .
 \end{gathered}                                                \tag{2}
$$
When $D=1$ we must have $c>1$, so $A>1$.

Two elementary consequences of (1) will be useful.

* For $i<j$ put $X=X_i/X_j$. Then $x$ is an integer.
  Indeed $a_j X^2 b_i^2=(2X a_i+a_j)b_j^2$, and
  $\gcd(a_j,b_j)=1$.
* For $i>j$ put $X=X_j/X_i=10^h$. We have $b_j\mid b_i$
  by the same coprimality, and, writing $q=b_i/b_j$,
  $$
       x=q/X,\qquad a_j(q^2-X^2)=2X a_i .                   \tag{3}
  $$
  In particular $1<x<\sqrt3$ since $a_i<X$.
  If $h$ has positive limiting ratio to $m_1+m_2$ and
  $a_j$ has negligible logarithmic height on that scale,
  then at $p=2,5$
  $$
                        v_p(q)=h/2+o(m_1+m_2).               \tag{4}
  $$
  Indeed (3) first gives $v_p(q)>0$. Thus $p\nmid a_i$
  by reducedness, and $v_p(q^2-X^2)=h+o(m_1+m_2)<2h$,
  proving (4).

<a id="forms"></a>

## 2. Two volume forms

Let $\theta$ be the logarithmic volume of the decimal
torus over the small field $F$. On the **whole** graph
over that torus use
$$
 \Omega_f=\theta\wedge\frac{d\lambda\wedge dz}{f}
                  \quad (A\ne1),\qquad
 \Omega_S=\theta\wedge d\log\lambda\wedge\frac{dz}{S_z}
                  \quad (D\ne1).
$$
We claim that $\Omega_f,A\Omega_f$ when defined, and
$\Omega_S,D\Omega_S$ when defined, are logarithmic on
a smooth completion and regular on the resolved open
graph of [the matched pair proof](word-pair-surface.md#orders).
Here $A\ne1$ and $D\ne1$ refer to the functions, so a
nonconstant character can specialize to 1.

### Logarithmic poles

For $\Omega_f$ use
$$
              \Omega_f=\theta\wedge d\log f\wedge dz/B .
$$
If $A$ is constant over $F$ then $B$ has simple roots,
since $A>0$ and $A\ne1$. Otherwise take a character in
the direction of $A$ in a torus basis, so that one
factor of $\theta$ can be taken to be $d\log A$ up to
a constant. On the product of projective lines for
$A,z$, the forms
$$
            d\log A\wedge dz/B,\qquad A\,d\log A\wedge dz/B
$$
are logarithmic. The graph $A=(1+z^2)/(2z)$ is smooth
and meets $A=0,\infty$ transversely since the zeros and
poles are simple. The displayed expressions have at most
simple poles there and on this graph, with no others,
as seen also by putting $z=1/w$ and $A=1/a$.
Pullback, wedging with the remaining logarithmic
differentials and taking a resolution preserves this
property. The identical argument for $\Omega_S$ uses
the graph $D=(1+z^2)/(z^2-1)$. In the constant case
$S_z$ has two simple roots for $D\ne1$.

### Regularity inside

Map to the torus times the two projective lines
$\lambda,z$, resolving the map. Use $f$ homogeneous
of bidegree $(1,2)$ and $S_z$ homogeneous of degree 2
in $z$ when discussing their zero sets. On this product
the possible polar divisors for $\Omega_f$ are
$\lambda=\infty$ and $f=0$. For $\Omega_S$ they are
$\lambda=0,\infty$ and $S_z=0$.
All $L$'s are units on the torus. Thus the
[open order rules](word-pair-surface.md#orders)
apply there, even over a proper subvariety of the torus.

* The point $\lambda=\infty$ is impossible since $t$
  has a pole there by (1), whereas compatibility requires
  a zero. At $\lambda=0$ we have $z=\pm1$ or $\pm\mathrm i$,
  so $S_z\ne0$. In particular the image above 0 has
  codimension at least two in the product.
* On $f=0$ with $\lambda$ finite, either $S_z=0$ too,
  or $v=0$. In the latter case either $\lambda=0$ or
  $\lambda=-1$ by the open orders. Each imposes a second
  condition. In fact $f=0$ is a smooth graph over the
  torus and the $z$-line since $1+z^2$ and $B$ have no
  common zero, and neither prescribed $\lambda$ gives
  its entire fibre.
* On $S_z=0$ with $f\ne0$, a pole of $v$ forces
  $t=\pm\mathrm i$, hence $x=\pm\mathrm i$, imposing
  a second condition. The divisor $S_z=0$ is smooth
  over the product coordinates in the sense that its
  total space is smooth, including at $D=1,z=\infty$
  for varying $D$.

Consequently for each form a potential pole inside maps
into codimension at least two on just one smooth polar
component of that form. Its residue vanishes because the
top differential on the component pulls back through a
smaller-dimensional image. This proves regularity,
including for the multiples by torus units.

### Consequences

By the [dimension bound](word-fibre.md#models) we cannot
have two independent such sections. Thus each of $A,D$
lies in $F$, since otherwise its two forms are independent.
Also $A=1$ or $D=1$ since when both are different from
1 the ratio $\lambda S_z/f$ is nonconstant in $\lambda$.

Write $S_0=m_1+m_2$, and use the orders
$$
 \nu_p(w)=\lim v_p(w)/S_0\quad (p=2,5),\qquad
 \nu_\infty(w)=-\lim\log_{10}|w|/S_0 .
$$
A nonzero element of $F$ has order zero at all three
places. For either available form the
[volume inequality](window-torus.md#volume) forbids a
strictly positive order at one place of its coefficient
in a wedge of logarithmic differentials, provided
nonnegative orders can be used at the others.
This application to the open graph uses the same
proper-centre argument as the dimension bound.
Indeed the removed simultaneous zeros have no outside
contacts by reducedness. In the proof of the volume
inequality only bad reduction and poles over the small
base cost $o(S_0)$.

For $\Omega_f$ one can always get nonnegative order.
Using $d\log f$ and $d\log z$ gives coefficient $z/B$.
For $\nu(z)\ne0$ this even has positive order. For
$\nu(z)=0$ and $\nu(B)>0$ replace $d\log z$ with
$d\log B$, giving coefficient $1/(2(z-A))$ of order
zero since $B=(z-A)^2+1-A^2$.
Thus at **every** place $\nu(z)=0$. Furthermore
$$
                         \nu(\lambda)\le0 .                  \tag{5}
$$
If it were positive, use $d\log\lambda,d\log z$
when $\nu(f)=0$, getting coefficient $\lambda z/f$.
If $\nu(f)>0$, use $d\log\lambda,d\log f$, getting
$\lambda/(2(1+\lambda)z-2A\lambda)$. Both would
give positive order.

For $\Omega_S$ use $z/S_z$ or, when $\nu(S_z)>0$ and
$\nu(z)=0$, the coefficient $1/(2(D-1)z)$ obtained
using $d\log S_z$. These give nonnegative orders,
again strictly positive for $\nu(z)\ne0$.
Also $\nu(z-1)>0$ is impossible by using $d\log(z-1)$
since $S_z(1)=-2$. Finally $d\log\lambda$ in the wedge
can be replaced by $d\log(x-1)$, introducing the factor
$(x-1)/x$. Thus
$$
       \nu(z)=0,\qquad \nu(z-1)\le0,\qquad
       \nu(x-1)\le0                                           \tag{6}
$$
at every place when $A=1$.

<a id="digits"></a>

## 3. Applying the digit lengths

Use [the length limits](word-curve.md#cost)
$r,s,m,n,d,\rho$, writing $\kappa$ for the limit of
$(s_2+s_3)/S_0$ to distinguish it from the index $k$.
The real exponents $-\nu_\infty$ of $r_1,r_2,r_3$ are
$$
                     \rho-\kappa,\quad \kappa-d,\quad d ,
               \qquad \rho=\max(\kappa-d,d).
$$
For the first, the leading terms of the words are within
a fixed factor of the words. In particular $L_1,L_2$
have real exponents $\kappa,d$. Recall $r+s=1$, and if
$r=0$ or $s=0$ then $m>0$ by the
[middle length bound](common.md#c12).
Whenever $i<j$ and the exponent of $t$ is nonpositive,
(1) makes the integer $x=t+\sqrt{1+t^2}$ small in
height. This contradicts independence over $K$.

### $D=1$, so $A>1$

If $k=2$ then $d=0$ and necessarily $i=1,j=3$.
As $A=L_1\in F$, $\kappa=0$, and the integer argument
applies. Otherwise $k=3$.

For $i=1,j=2$ we have $\kappa=0$. If $d\le0$
then $t$ has exponent zero and we are done. If $d>0$
use $\lambda=xL_j/A$ with $x$ integral. At both decimal
primes $\nu_p(\lambda)\ge d>0$, contradicting (5).

For $i=2,j=1$ we have $d=0$ and $x>1$ gives
$\lambda>L_1/A$. Since $\lambda$ has exponent $-r$,
this forces $r=\kappa=0$. Thus $s=1$ and $m>0$.
Now $a_1$ has negligible logarithmic height and
$n_2/S_0\to1$. By (4), $\nu_p(b_2)\ge1/2$ at both
decimal primes. For at least one of them $\nu_p(b_3)\le m$
by the size of $b_3$ and the product formula. Hence there
$$
         \nu_p(v/\lambda)=\nu_p(b_3/(10^{m_3} b_2))<0 .
$$
But $-2v/\lambda=(1+z^2)/\lambda+B$ has nonnegative
order by (5) and $\nu_p(z)=0$, a contradiction.

### $A=1$, so $D\ne1$

If $i=2$, then $k=1$ since $L_3=1$, giving $j=3$.
Here $d=\kappa=0$, so the integer argument applies.
If $i=3$ and $j=1$ then $\lambda<1$ and $L_j>1$,
contradicting $x>1$. We are left with $i=3,j=2,k=1$.
Here $\kappa=0$, and $x>1$ forces $L_2<1$ since
$\lambda<1$. Thus $d\le0$. If $d<0$ then
$t=r_3/r_2$ has negative exponent $2d$. By (1) and
$1<x<\sqrt3$ this gives $\nu_\infty(x-1)>0$,
contrary to (6).

Finally $d=0$ gives $s=0$ since $x$ has exponent
$-s-d$ and is between 1 and $\sqrt3$. So $m=n>0$
and $a_2$ has negligible logarithmic height. By (4)
we have $\nu_p(x)=-n/2$ and $\nu_p(\lambda)=-n/2$.
On the other hand $v=10^{m_2}b_1/b_2$ has nonnegative
order. From (2),
$$
                (z-1)^2=(v S_z-1-z^2)/\lambda .
$$
Since $\nu_p(z)=0$, the right side has strictly
positive order, again contradicting (6).
This excludes the last graph and completes the
[matched pair theorem](word-pair-surface.md#result).
