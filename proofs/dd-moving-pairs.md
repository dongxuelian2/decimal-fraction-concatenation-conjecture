# DD. An extra binomial at paired roots

<a id="result"></a>

## 1. The weight of a root of $X$ below $\alpha$

Assume the [disc theorem](dd-moving-discs.md#result) with
$h>0$ and $\nu_h(D)<-h$. At a weight $q<\alpha$ where
$X$ has a root, the [paired roots](dd-moving-indices.md#interval)
give the same initial form $C$ for $X$ and $Y$ after
monomial factors are removed. Use $C(0)=1$ and write
$z_0=v_2(Z)=s_3$. We prove
$$
 \boxed{\quad
      z_0=M(\theta_\alpha-\theta_q),\qquad
      C\mid (1+S_0^M)^2 .
       \quad}                                                 \tag{1}
$$
In particular the power on the right is at the **numerator**
degree $M=d+m$. This is additional to the divisibility
from $Y\mid1+TA$. The algebra below does not require an
estimate on $m/d$.

<a id="half"></a>

## 2. A multiplicity version of the remainder lemma

In [the local remainder lemma](dd-moving-indices.md#lemma)
keep $v(P_1)=v(C_1)=0$, $v(Q_1)>1$ and
$C_1^2\mid P_1^2+Q_1^2$. If at a residue point the initial
forms of $C_1,P_1$ have the **same** order $j>0$, then
the normalized initial form of $Q_1$ has order at least $j/2$.

Indeed suppose this last order is $a<j/2$.
Run the same monic division at the point. The zero
remainder is impossible since it would force the order
to be at least $j$. For a nonzero remainder of valuation
$t\le1$ the proof is unchanged. For $t>1$ the square of
$Q_1$, if it attains the minimum, contributes order
$2a<j$ whereas the middle term has order at least $j$.
Otherwise the middle term alone contributes as before.
Both contradict divisibility by the power $2j$.

<a id="square"></a>

## 3. Completing the square in the word

Keep $H=XYN$, $R=(1+TA+\delta I)/(XY)$ and put
$$
 W=DH,\quad B_*=1+\delta Zg,\quad
 U=\frac{YR}{TLD},\qquad V_*=\frac{Y}{TL}.
$$
The [two polynomial equations](dd-moving-discs.md#setup)
give
$$
     Yf=UW-V_*B_*,\qquad W^2-(Yf)^2=X^2(g^2+I^2).
$$
Thus
$$
   \big((1-U^2)W+UV_*B_*\big)^2-(V_*B_*)^2
                      =(1-U^2)X^2(g^2+I^2).                 \tag{2}
$$

At $q$ write $w=\nu_q(\delta I)=\nu_q(TA)<0$,
$v_0=\nu_q(G)<0$ and $\lambda=-\nu_q(L)>2$.
Here $\nu_q(Yf)-\nu_q(Xg)=\lambda$ by continuity
from the side where $TA$ leads. We have
$$
        \nu_q(U)\ge\lambda,\qquad
        \nu_q(V_*B_*)-\nu_q(Xg)>\lambda .                    \tag{3}
$$
For the first use $U=(1+TA+\delta I)/(LTA)$ and for
the second use $\nu_q(B_*)\ge\min(0,w+v_0+z_0)>w+v_0$
and $\nu_q(V_*B_*)-\nu_q(Xg)=\lambda+\nu_q(B_*)-w-v_0$.

<a id="separate"></a>

## 4. Separating the roots of $X$ and $Y$

Fix a root $\xi$ of $X$ at weight $q$. Use the
[translated valuations](dd-moving-discs.md#setup) with
$\tau>\theta_q$ and variable $s-\xi$. The polynomials
$D,g$ and the monomials $T,L$ have unchanged weights
and constant normalized reductions. The same holds for
$U_1=(1+\delta I)/X$ as its initial form at $q$ is a
monomial by the pairing. Let
$$
        c_X=v(X)-\nu_q(X),\qquad c_Y=v(Y)-\nu_q(Y).
$$
We have $c_X$ strictly increasing from zero to infinity,
whereas $XU_1=1+\delta DY$ gives
$$
   c_Y=c_X\ \text{if }c_X<-w,\qquad
   c_Y=-w\ \text{if }c_X>-w .
$$
Take a rational $\tau$ just above $c_X=-w$, in the sense
that $0<c_X+w<1$. The normalized reduction of $Y$ is
constant. Also $\nu_q(Yf)-\nu_q(Xg)=\lambda$ can decrease
by at most $c_X-c_Y<1$ since $v(f)$ cannot decrease.
Thus $v(W)=v(Xg)$ and their normalized reductions are
proportional by the sphere, since $v(G)\le v_0<0$.

At this new valuation $v(U)\ge\lambda$ by its expression
using the polynomial $R$. The second difference of weights
in (3) can also decrease by at most $c_X-c_Y<1$.
Consequently the first square in (2) has base with
initial form proportional to that of $X$, and the second
base is higher in weight by more than one.
Clear the denominators of the bases by $(TLD)^2$,
which has constant normalized reduction. The resulting
polynomials still have difference of squares divisible
by $X^2$ by (2). Apply Section 2 with $C_1$ a scalar
multiple of $X$, taking $\mathrm i$ times the second
base and normalizing both bases by the same scalar.
The extra factors in that second base all have constant
normalized reduction. Thus for every residue point of
this disc, the number of roots of $B_*$ there is at least
half the number of roots of $X$ there, with multiplicities.

### Counting in the original residue class

For a fixed original nonzero residue root of $C$, take
the open disc of points reducing to that root in the
variable $2^{-\theta_q}s$. Around each root $\xi$ of $X$
in it choose a closed disc as above. Finitely many suffice
and the maximal ones are disjoint, since two intersecting
nonarchimedean discs are nested. Summing the counts across
all residue points in each closed disc gives at least half
as many roots of $B_*$ as of $X$ in the original class.
Therefore $C$ divides the square of the initial form
of $B_*$ up to a monomial.

Since $C$ has positive degree and $g$ leads only at $M$
we must have $\nu_q(\delta Zg)=0$, giving initial form
$1+S_0^M$ for $B_*$. As $\nu_\alpha(\delta g)=0$ and
the change in weight is $M(\theta_q-\theta_\alpha)$,
this proves (1).
