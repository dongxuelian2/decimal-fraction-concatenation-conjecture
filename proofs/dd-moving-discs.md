# DD. Discs about the roots of the common divisor

<a id="result"></a>

## 1. All slopes in the second-denominator crossing order

In the [normalized DD problem](dd-moving-crossings.md#data)
assume $h>0$ and $\nu_h(D)<-h$. With the same assumptions
on general lifts as in the [crossing theorem](dd-moving-crossings.md#result),
we prove
$$
 \boxed{\qquad
   \deg D=J=\frac{d+m}{2},\qquad
   \lim\frac{\log_{10}\gcd(b_1,b_2)}{m_2}
                          =\frac{1+\kappa}{2} .\qquad}         \tag{1}
$$
This applies also at arbitrarily small positive slopes.
More precisely, every root of $D$ has dyadic valuation
strictly greater than $\theta_\alpha$. Consequently the
[two possible weights for roots of $Y$](dd-moving-indices.md#interval)
apply on the whole interval below $\alpha$.

The proof works on individual polynomial identities.
We use the [exact first indices](dd-moving-indices.md#result),
then translate the variable to a putative root below the
first crossing. The translated coefficients need not be rational.
In particular, equality of two weights alone does not
identify the two reduced coefficients.

<a id="setup"></a>

## 2. A valuation centred at a root

Recall $A=DX$, $I=DY$, $F=f/A$, $G=g/I$. Write
$$
       H=XYN,\qquad P=1+TA+\delta I,\qquad R=P/(XY).
$$
Both $H$ and $R$ are polynomials, by the
[pole argument](dd-moving-indices.md#evaluation) and
[the two divisibilities](dd-moving-crossings.md#data).
We have
$$
 \begin{aligned}
      (DH)^2&=(Xg)^2+(Yf)^2+(DXY)^2,\\
      RH&=1+TLf+\delta Zg .                                 \tag{2}
 \end{aligned}
$$
In particular $X^2\mid(DH)^2-(Yf)^2$.

Suppose $\xi$ is a root of $D$ of valuation
$\theta_q=(q-a)/d$ for $q<\alpha$. Neither $X$ nor $Y$
vanishes at $\xi$ by the divisibilities. The highest term
of $g$ leads alone at $q$. Set
$$
        \lambda=-\nu_q(L)>\ell+\alpha>2,\qquad
        \mu_0=\nu_q(F)-\nu_q(G)>1 .                           \tag{3}
$$
Indeed $\nu_q(G)<0$. If $\delta I$ leads alone in $P$,
then $\nu_q(f)=\ell$ and $\nu_q(A)<0$. If $TA$ leads
alone, $\mu_0=\lambda$. These assertions follow at
irrational weights from the [second crossing calculation](dd-moving-crossings.md#second),
and give the strict inequality at all weights by continuity
and $\ell\ge1$, $\nu_q(G)<0$.

Give $s-\xi$ weight $\tau\ge\theta_q$ over an algebraic
closure of $\mathbb Q_2$, writing $v$ for the new Gauss
valuation. At $\tau=\theta_q$ this is the original
valuation since translation in either direction preserves
the Gauss bound. For $\tau>\theta_q$ the weights of
$T,L,g$ are unchanged and each has only its constant
term leading in the translated variable. We use
$$
 \begin{gathered}
    p=v(TA),\qquad w=v(\delta I),\qquad
    \mu=v(Yf)-v(Xg),\\
    v(G)\le\nu_q(G)<0,\qquad v(L)=-\lambda .
 \end{gathered}
$$
The inequality follows since $v(I)$ cannot decrease.

For a polynomial $B$ write $i_B$ for the slope of $v(B)$
in $\tau$ on an open linear piece. This counts its roots
in the shrinking disc, with multiplicities. At a rational
endpoint the degree of the normalized reduction equals the
slope on the **left**, since the largest least index gives
that slope. We may always take reductions using a scalar of
the required valuation and a variable of weight zero. Orders
and degrees are independent of the choice of that scalar.

<a id="zero"></a>

## 3. The first zero of the difference of weights

By (2) at $\xi$, the values of $Yf$ and $Xg$ are nonzero
and have equal valuation. Thus $\mu$ is eventually zero.
Let $\tau_*$ be its first zero, a rational breakpoint.
On $\theta_q<\tau<\tau_*$ we have $\mu>0$, so
$$
        v(DH)=v(Xg),\qquad i_D+i_H=i_X,\qquad i_X\ge1 .       \tag{4}
$$
Here $i_D\ge1$ since the disc contains its centre $\xi$.
The equalities of indices are on the open linear pieces.
Since $X$ divides $1+\delta I$, this forces $w\le0$.
As $w$ is strictly increasing, $w<0$ before $\tau_*$.

On any open part with $0<\mu<\lambda$ we have
$$
              p>w,\qquad p=w+\lambda-\mu .                   \tag{5}
$$
Indeed $v(N)=v(G)$ by (4). In $PN=1+TL f+\delta Zg$
the three terms on the right, after subtracting $v(G)$
from their weights, have weights
$$
                    -v(G),\qquad p-\lambda+\mu,\qquad
                    w+v_2(Z).
$$
If $p\le w$, the middle weight is strictly below
$\min(p,w)$, impossible. Thus $p>w$ and $v(P)=w$,
giving (5). Now $i_P=i_D+i_Y$. From $P=XYR$ and (4),
$$
             i_D=i_X+i_R,\qquad i_H=i_R=0,\qquad i_D=i_X .
$$
The term $TLf$ strictly leads in the second line of (2),
so $i_f=0$ as well.

We claim
$$
                    w(\tau_*)=0,\qquad p(\tau_*)=\lambda .    \tag{6}
$$
Suppose $w(\tau_*)<0$. At $\tau_*$ we still have $p>w$
by (5), and the reduction of $P$ is proportional to
that of $DY$. By $P=XYR$, the reductions of $X$ and $D$
are proportional since the reduction of $R$ is constant.
The reductions of $H,f,g$ are nonzero constants by the
left slopes. Just before $\tau_*$, the slope of $\mu$ is
$i_Y-i_X<0$ since this is the first zero. Hence at $\tau_*$
the reduction of $Yf$ has strictly smaller degree than
that of $Xg$. In (2) the three squares of $DH,Xg,Yf$
now have equal weight, while $(DXY)^2$ has higher weight.
The reductions of the first two squares are proportional,
so their difference is either zero or has their full degree.
It cannot equal the nonzero square of smaller degree. This
proves (6) by continuity of (5).

<a id="finish"></a>

## 4. A last interval with no root of $Y$

Just to the left of $\tau_*$ we have $p>0$ and
$0<\mu<\lambda$. On the whole adjacent interval with
these inequalities, $i_Y=0$ by $Y\mid1+TA$. Thus
$$
        \mu'=-i_X,\qquad p'=2i_X,\qquad p+2\mu=\lambda ,
$$
using (6) and the slopes in Section 3. Going left,
this interval reaches either $\theta_q$ or $p=0$
with $\mu=\lambda/2$. In both cases it contains a rational
$\tau$ with $\mu>1$ by (3).

At this $\tau$, the normalized reductions of $Y,f,g$
are constant. By (2) and the strict weight differences,
the reductions of $DH$ and $Xg$ are proportional.
Since $i_X>0$, choose a root of the reduction of $X$.
At that root the reduction of $DH$ has exactly the same
order. This contradicts the
[remainder lemma](dd-moving-indices.md#lemma) for
$$
                C=X,\qquad P_1=DH,\qquad Q_1=\mathrm iYf ,
                \qquad \mathrm i^2=-1 .
$$
Here $C$ is separately normalized, $P_1,Q_1$ are divided
by a common scalar of weight $v(DH)$, and the weight of
$Q_1$ after this division is $\mu>1$.

Thus there is no root at any $q<\alpha$. At $\alpha$
the sole least index of $D$ is $J$, proving $\deg D=J$.
The limit in (1) follows by the same
[polynomial gcd estimate](dd-moving-roots.md#choices)
as at the one-third endpoint.
