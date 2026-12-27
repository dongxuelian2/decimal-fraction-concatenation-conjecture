# A1. Recovering the factors at equal degrees

<a id="result"></a>

## 1. The middle polynomial modulo 2

We complete the [pole argument](a1-outer-poles.md#result)
in its remaining case $j=d<a,\ \eta=0$.
In particular $q_A=q_G$, $l(q_A)>0$, $E'=D_0/G_0$ is a
positive rational dyadic unit, and
$$
 \begin{gathered}
 Q=PK,\quad E=PE',\quad J=(1+A)/P,\quad K=J+D_0t^d,\\
 W^2=U^2-ZP^2(K^2-E'^2),\qquad Z=1+R^2,\qquad U=1+LAR .
                                                               \tag{1}
 \end{gathered}
$$
Both $J$ and $P$ have constant 1. The real ratio $u$ of
the leading coefficients of $D,A$ is at most 1 and is
a dyadic unit. Thus
$$
               \bar K=\bar J+\xi^d,\qquad \deg\bar K<d
$$
at $q_A$. We claim $\bar K=1$.

If $x(q_A)<0$, the word reduces to $\bar w_2=\bar K$
since $\bar w_3=0$ and $l>0$. Hence $\bar K+\bar K^2$
has zero even part in the [weight lattice](a1-outer-weights.md#weights),
forcing the claim by the highest term. If $x(q_A)\ge0$,
write $X=0$ for positive weight and $X=\xi^{2d}$ otherwise.
The reduced sphere and word give
$$
      \bar w_3=\frac{\bar P(\bar K+1)}{1+(1+X)\bar P},
      \qquad \bar w_1=X\bar w_3,\qquad
      \bar w_2=1+(1+X)\bar w_3 .
$$
If $\deg\bar K>0$ then at infinity precisely two coordinates
have that positive degree and the third has smaller degree.
The sum of the three pair products has leading exponent
twice that degree, impossible by the same even part rule.
Indeed a rational function with zero even part has odd
leading exponent in the lattice variable.

Consequently $1+\xi^d=\bar J\mid1+\xi^a$ and
$m=a/d$ is an integer greater than one. Over the reals
rescale so $A=s^a$. The leading coefficient of $J$ in
this variable is 1 by reciprocity. At any root $\theta$
of this rescaled $J$ we have
$$
        (\theta^d)^m=-1,\qquad \theta^d\equiv1
                        \pmod{\mathfrak m_2} ,
$$
where we use a valuation above 2 in a splitting field.
Indeed all roots have valuation zero, and the positive
valuation of each intermediate coefficient follows from
$\bar J=1+\xi^d$ and the
[coefficient calculation](a1-outer-poles.md#poles).
The order of $\theta^d$ is a power of 2 since an odd-order
root reducing to 1 equals 1 by the geometric sum.

<a id="even"></a>

## 2. The even quotient

Suppose $m$ is even. Then $\theta^d$ has order divisible
by 4, so $v_2(1+\theta^d)<1$. Indeed if
$v_2(1+\theta^d)\ge1$ then its square as a root of
unity, $(\theta^d)^2$, differs from 1 by a number of
valuation at least 2. Successive squaring preserves this,
contradicting the occurrence of $-1$.
Thus some intermediate coefficient of $J$ has weight
strictly below 1 at $q_A$. All those weights are positive
half-integers, so their minimum is $1/2$. The constant
and top terms of $K-E'$ have weights at least 1.
With $B=Q-E=P(K-E')$ this gives $vB=1/2$ at $q_A$.

Suppose first $x(q_A)\ge0$. For $p=vG>0$ we have $vP=0$,
$x\ge2p$ and $v(U-Q)=p$ with initial index $d$.
Choose $0<p<1/2$ with $vB+p=1$. This exists by continuity
since $vB>1/2$ at $p=1/2$ and $vB=1/2$ at zero.
Use the exact identity
$$
             W^2=(U-B)^2+2B(U-Q)-R^2(Q^2-E^2).
$$
Here $v(U-B)=0$ and the last term has weight at least
$4p+2vB>2$, since $Q+E=B+2E$.
The square rule after dividing by $(U-B)^2$ gives a
nonzero sum of monomials with indices strictly between
$d$ and $2d$. Indeed the initial indices of $K-E'$
are strictly between 0 and $d$ since $vB<1$.
This violates [the interval test](a1-outer-weights.md#weights).

Suppose $x(q_A)<0$. Work at $q_A$ throughout.
Here $x$ is a negative integer since $d q_A$ is integral.
We first check which fractional weights can occur.

Let $\Lambda$ consist of the integer indices $i$ with
$i q_A\in\frac12\mathbb Z$. The polynomials $P,J,K,Z$
are supported in $\Lambda$ by the coefficient calculation.
So is $W$, and $M=a+2d+k$ belongs to $\Lambda$.
In fact $W$ is polynomial by (1), $W(0)^2=E'^2\ne0$
and $\deg W=M$. For $k=0$ the degree uses
$L>1+u$ since $L\ge10$. All coefficients below index
$M$ of $W$ are supported in $\Lambda$, by successively
taking the square root of (1) at zero. If $M\notin\Lambda$
the terms in the coset $M+\Lambda$ of $W^2$ force
$W-W_Mt^M$ constant: the right side has just the term
of index $M$ there, and $2M$ is not in this coset.
This is impossible since then $k>0$ and
$ZP^2(K^2-E'^2)$ has positive degree strictly below $2M$
and in $\Lambda$. Thus $l\in\frac12\mathbb Z$.

It follows that $vU\ge x+1/2$, and $vW\ge x+1/2$ by (1).
Now in
$$
  W^2-(U+RB)^2=-B(B+2E)-2R^2 B^2-2R^2 BE-2URB
$$
the term $-2R^2BE$ alone has minimum weight $2x+3/2$.
The two signs $W\pm(U+RB)$ differ by a term of weight
at least $x+3/2$. Hence they must both have weight
$x+3/4$, impossible in $\tfrac12\mathbb Z$. This excludes
even $m$.

<a id="odd"></a>

## 3. The odd quotient gives a new variable

Now $m$ is odd, so the root condition in Section 1 gives
$\theta^d=-1$. All $d$ roots are distinct, so $J=1+s^d$.
Put $z=s^d$. This is a rational multiple of $t^d$ by
the top coefficient of $J$. We have
$$
 \begin{gathered}
 A=z^m,\quad P=(1+z^m)/(1+z),\quad D=u z P,\quad
 K=1+(1+u)z,\qquad m\ge3,\\
 G=g_0 z,\quad E'=e_0=u/g_0,\qquad R=\rho z^2 .
 \end{gathered}
$$
Here $g_0,e_0$ are positive rational dyadic units,
since $vG=vz=0$ at $q_A$.
The support argument of Section 2 with $d\mathbb Z$
in place of $\Lambda$ gives $d\mid k$ and $W\in\mathbb Q[z]$.
Indeed all terms other than $U^2$ in (1) now use this
lattice. Thus $H,T$ are rational functions of $z$ by
(2) of [the pole argument](a1-outer-poles.md#result),
solving for them from the word and $W$. The determinant
$Q^2-E^2$ is nonzero by degree.

The signs $F_\pm=H\pm T$ have product $1+\rho^2 z^4$.
Each root of $P$ is a pole of one sign. It is simple
since $K\mp e_0$ have only real roots whereas $P$ has
none, and
$$
 P\big((K-e_0) F_++(K+e_0)F_-\big)=2U .                    \tag{2}
$$
The remaining poles must be simple roots of $K\mp e_0$,
and there is at most one altogether. Indeed the extra
denominator $C$ in the preceding proof has degree at most
$d$ in $t$, so it accounts for at most one nonzero pole
in $z$. There is none at zero, where $F_\pm(0)=1$.
Consequently
$$
 F_+=Z_+ V(1+c z)^\delta,\qquad
 F_-=Z_- V^{-1}(1+c z)^{-\delta},\qquad
                   Z_+Z_-=1+\rho^2z^4                       \tag{3}
$$
with $Z_\pm$ rational polynomials of constant 1.
Here $V$ is a quotient of two factors of $P$ whose
product is $P$, both of constant 1, and
$$
 \begin{array}{c|c}
  \delta & c\\ \hline
   0 & 0\\
   1 & (1+u)/(1+e_0)\\
  -1 & (1+u)/(1-e_0)
 \end{array}
$$
using the last row only if $e_0\ne1$. In that row
$c>0$ as well: $F_+$ has positive leading coefficient,
and $V,Z_+$ have positive leading coefficients by their
roots and normalization.

### Two logarithmic coefficients

The first two coefficients of the formal logarithm of $V$
are $v,-v/2$ with $v$ an odd integer. Indeed each factor
of $P$ is a product of $1+\zeta z$ for $m$-th roots of
unity $\zeta\ne1$. In a rational factor squaring permutes
the $\zeta$ since $m$ is odd. Their sum is a rational
algebraic integer, and over the whole $P$ the sum is $-1$.
Taking the quotient gives the assertion.

Write $b=[z]Z_+$. The quadratic coefficient of $\log Z_+$
is zero. This is immediate for $Z_+=1$ or $1+\rho^2z^4$.
Otherwise both factors are quadratic by absence of real
roots, so
$$
                  Z_\pm=1\pm bz+\rho z^2,\qquad b^2=2\rho .
$$
On the other hand $T=g_0z+O(z^2)$ and
$H=1+g_0^2z^2/2+O(z^3)$ by the sphere.
Comparing the coefficient at index 2 in $QH=U+ET$
gives
$$
                   [z^2]T=g_0^2/(2e_0)
$$
since $Q=1+A+u zP$, $E=e_0 P$ and $m\ge3$.
This is also $[z^2]\log F_+$. Thus (3) gives
$$
            g_0=v+\delta c+b,\qquad
            g_0^2/e_0=-v-\delta c^2 .                        \tag{4}
$$

<a id="finish"></a>

## 4. The reciprocal coefficient at infinity

Write $\kappa=k/d$. The degree of $F_+$ in $z$ is
$2+\kappa$. If $\kappa=0$, the degrees of $Z_+$ and $V$
are even since the factors in question have no real roots.
Hence $\delta=0$. Then $b=0$ is impossible in (4), and
$b\ne0$ gives $\deg V=0$. Both signs would have the same
leading coefficient $\rho$ since $V$ is a quotient of
monic polynomials. This contradicts $\deg T=2$.

For $\kappa>0$, $F_-/F_+$ has degree $-2\kappa$.
After dividing each function by its leading monomial,
$F_+$ and $2U/(P(K-e_0))$ therefore have the same
coefficient at $1/z$ by (2).
Since $V$ is reciprocal, (3) gives
$$
          v+\delta/c+b/\rho=1-(1-e_0)/(1+u)                 \tag{5}
$$
with the $\delta/c$ term omitted for $\delta=0$.

If $b=0$, (4) implies
$g_0+g_0^2/e_0=\delta(c-c^2)>0$.
For $\delta=1$ we would have $0<c<1$ and $v<0$,
contradicting $g_0=v+c>0$. For $\delta=-1$,
(5) gives $v=1$ and $g_0=1-c<0$ since $c>1$ in this row.
Thus $b\ne0$, and we replace $b/\rho$ by $2/b$.

For $\delta=-1$, $2/b=1-v$ by (5).
The second equation of (4) makes $c$ dyadically even
since $g_0,e_0,v$ are units. Then $b$ is dyadically even
by the first equation, impossible since $1-v$ is even.

For $\delta=0,1$ put $q=-v$, a positive odd integer
by (4). If $\delta=1$ then $g_0^2/e_0=q-c^2$ and
$b=g_0+q-c$. Equation (5) says
$$
                         2/b=1+q-2/(1+u).
$$
For $q\ge3$ we have $c<2$ and $b>1$ while the right
side exceeds 2. For $q=1$ we have $c<1$, hence $g_0<1$
since $u=e_0g_0$. But $b<2$ and (5) requires
$b=(1+u)/u\ge2$.

Finally for $\delta=0$ we get $b=g_0+q$,
$e_0=g_0^2/q$ and $2/b=q+(u+e_0)/(1+u)>q$,
forcing $q=1$. Substituting $u=g_0^3$ gives
$$
                  2g_0^4+g_0^3+g_0^2+g_0-1=0 .
$$
This polynomial is strictly increasing on the positive
axis and has root $1/2$, contrary to $g_0$ being a
dyadic unit. This finishes the equal degrees case.
