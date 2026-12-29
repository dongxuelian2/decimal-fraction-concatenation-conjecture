# A1. A displacement seen at 5 for unequal decimal orders

<a id="result"></a>

## 1. Consequences for the lower depth

Use the [arbitrary third denominator](a1-unbalanced-tail.md#parameter)
with $b_1=b_2=10^e$, $\delta=\delta_2<g$, $r=\delta_2-\delta_5>0$.
As there the statements on sequences use [(V)](window-torus.md#scope).
Work with the resulting one-parameter identities. We have
$l<2d$ and $l/2<f\le l$, including provisionally $f=l$
if $n_3=1$. Define the two displacements
$$
 R_2=m_3-\delta_2-\ell(e+1),\qquad R_5=R_2+r .
$$
Then
$$
 \boxed{\begin{aligned}
      &R_5\ge0,\qquad R_5\ \text{even},\\
      &R_5=0\quad\Longrightarrow\quad 4f+2h\le3l,\\
      &R_5>0\quad\Longrightarrow\quad
         f+p+h\le d,\quad 5\mid\gcd(d,e+1),\quad
         2f-l+h\le\min(l-d,(2d-l)/2).
 \end{aligned}}                                               \tag{1}
$$
Here $h$ is the degree loss in the primitive point.
In particular $f\le3l/4$ in either case, and $n_3=1$ is
impossible. These conditions are independent of the direction
of the balanced weight $\lambda_b$. We also have
$$
                  R_5\le \frac{16v_5(d)}{2\gamma-1}.           \tag{2}
$$
This bound is on $R_5$ in a fixed reduction. It does not by
itself bound $r$.

<a id="weights"></a>

## 2. The two zeros occur in a strict order

For this calculation use the **integer** divisor $j$ at the
original argument. Put
$$
   m_5=10^\delta/5^r,\qquad W_5=5^r 10^{m_3-\delta},
                    \qquad Q=1+M,\quad M=10^a s^d.
$$
At weight $\lambda$ on $M$, write
$$
 \begin{aligned}
 w_i&=R_i+\ell\lambda+(2-\ell)\min(0,\lambda),\qquad i=2,5,\\
 q&=Z_0+\kappa\lambda+\max(0,\lambda),\qquad
 c=Y+\gamma\lambda+\min(0,\lambda) .
 \end{aligned}                                                \tag{3}
$$
The quantities $q,c$ are the weights of $MZ/Q,GQ$ at either
prime. Write $\lambda_i$ for the zero of $w_i$. Then
$$
      \lambda_5<\lambda_2<\lambda_b,\qquad
                  q(\lambda_5)<0,\qquad c(\lambda_b)<0 .      \tag{4}
$$
Indeed $w_5=w_2+r$. The
[balanced comparison](a1-unbalanced-tail.md#norm) gives
$w_2(\lambda_b)>0$ and $c(\lambda_b)<0$.
The [dyadic inequality (6)](a1-pure-norm.md#comparison)
requires $w_2>0$ wherever $c<0$ and $q>0$.
Thus $q(\lambda_2)\le0$ and strict increase gives (4).
In particular $Z_0\le\kappa R_2/2$ if $R_2\ge0$.

Use primitive $x,y,z,H$ as in the
[degree calculation](a1-pure-reflection.md#primitive).
The calculation works with $m_5$ of degree $u=l-f$, including
$u=0$ when $n_3=1$. Indeed $r=o(e)$, so the logarithms of
the sizes of the original numerators to leading order in
$b=\log_{10}s$ are $(d+f)b,(d+f+p)b,(l+u-f)b$ in base ten.
The multiplier clearing the primitive point has small denominator
by Bézout. At $u>0$ the difference $H-z$ vanishes at zero by
the same sign comparison, since $n_3=2\delta\to\infty$
and $H-z$ at the original integers has dyadic order $2\delta$.
The multiplier has dyadic order $o(e)$ since the evaluated
numerators are odd. At $u=0$ no vanishing is required.
The factor $5^r$ changes no polynomial degree.
Thus use the [normalized word and sphere](a1-pure-five.md#setup)
$$
 \begin{gathered}
 X=jx,\quad D=jy,\quad P=z/m_5,\quad V=(H-z)/m_5,\quad
 C=W_5Q/j,\quad K=W_5 MZ/j,\quad T=W_5/(Gj),\\
 KX+TD=(1+C)V+CP,\qquad X^2+D^2=V(V+2P),\\
 \operatorname{ord}_0 V\ge u,\qquad
 \operatorname{supp}P\subseteq[-u,B],\qquad B=l-f-h,\\
 \deg V=l+f+p-h,\qquad \deg y=d+f+p-h,\qquad n=d+l+p .
 \end{gathered}                                                \tag{5}
$$
For the 5-adic Gauss valuation $\nu$ the weights of $C,K,T$
are $w_5,w_5+q,w_5-c$. These are precisely the inputs for the
[two-weight argument](a1-pure-five.md#first), with the first
weight now $\lambda_5$. Put $v=\nu V$, $b_*=\nu P$.

<a id="zero"></a>

## 3. Nonpositive $R_5$

If $R_5<0$ we have $\lambda_5>0$. If $R_5>0$ and $f+p+h>d$
we have $\lambda_5<0$. In either situation
[condition (5) of the two-weight argument](a1-pure-five.md#setup)
holds by (4), giving a contradiction. To recall the scope
of that calculation, $C$ has monomial initial form of degree
$l$ or $2d$ respectively, and that degree plus $B$ is less
than $n$. The argument up to the zero of $w_5+q$ uses (5)
and those inequalities. The [two conjugate polynomials](a1-pure-five.md#pair)
use rational coefficients and the degrees in (5), with no
condition on the unit part of $W_5$ or $m_5$.

For $R_5=0$ the first weight is zero. Here
$\nu K<0<\nu T$. If $b_*<v$, the sphere and word force
$\nu D>b_*$ and the initial form of $CP$ must agree with
that of $KX$. This is impossible since its lowest degree
is at most $l+B<n$. If $b_*>v$ then the
[first interval proof](a1-pure-five.md#first) applies from
this point on. More explicitly $w_5>0$ strictly between zero
and the zero of $w_5+q$. At a first equality $v=b_*$
strictly in this interval the reduced sphere gives
$D_*^2=V_*(V_*+2P_*)$, and the word requires
$\operatorname{ord}_0 V_*\ge n$.
Writing $i=\operatorname{ord}_0 P_*$ gives
$n+i\ge n-u>2B$. Then both $V_*+P_*\pm D_*$ have
order $i$ and one has degree at least $n$, impossible since
their product is $P_*^2$. Thus $b_*\ge v$ at the second weight
and [the second-weight contradiction](a1-pure-five.md#second)
still holds.

Hence at zero $b_*=v$, $\nu D\ge v$ and $\nu X>v$.
The order of $C_*$ is $l$, so cancellation below $n$
gives $\operatorname{ord}_0 V_*=l+i$.
Since $l+i\ge f>B$, the same factorization gives
$l+i\le\deg V_*\le2B-i$. Using $i\ge-u=f-l$ gives
$4f+2h\le3l$. This proves the first case in (1).

<a id="positive"></a>

## 4. Positive $R_5$

We have $f+p+h\le d$, so $\gamma<1$ and $\kappa<1/2$.
At $\lambda_5=-R_5/2$ we have $b_*=v$.
For $\lambda_b>0$ this is the
[earlier-weight comparison](a1-pure-overlap.md#early).
For $\lambda_b\le0$ it follows from the
[change of conjugate](a1-pure-displacement-equality.md#change).
For clarity, in that calculation replace $1+2\lambda$ by
$R_5+2\lambda$ and $-1/2$ by $-R_5/2$ throughout the
approach to $\lambda_b$. The inequalities used are exactly
$w_5<0$ before $\lambda_5$, $w_5>0$ after it,
$q(\lambda_5)<0<q(\lambda_b)$, $c(\lambda_b)<0$ and
$\deg V<n$. A last earlier equality would give both
$D\pm\mathrm i X$ least indices at most $B$ at every
larger weight, whereas one would have index at least $u+p$
just before $\lambda_b$. The numerical value $-1/2$ is
only used in the subsequent parity contradiction.

At $\lambda_5$ write $-\rho=\operatorname{ord}_0 P_*$.
The [two copies](a1-pure-copies.md#copies) apply, as in
[the parity calculation](a1-pure-displacement-equality.md#parity).
In particular
$$
    d-B\le\rho\le u,\qquad
      [S^{-\rho}]P_*\ne0,\quad [S^{d-\rho}]P_*\ne0 .
$$
The two indices imply $\lambda_5-a\in\mathbb Z$, so $R_5$
is even. They also give a strictly negative upper bound
$-\rho$ for the leading indices of $P$ above $\lambda_5$.

<a id="precision"></a>

## 5. Precision and common roots

Set $t=l-d$ and $\eta=(t+\rho)R_5/(2d)$.
Then $\gamma R_5/2\le\eta<R_5$.
If $\lambda_b\ge0$, $Y<0$. Otherwise put $T_0=-\lambda_b>0$.
Here $R_2>0$ and $Z_0\le\kappa R_2/2$ by Section 2.
The [real bound (9)](a1-pure-overlap.md#real) gives
$$
   Z_0>(1/2+\kappa)T_0+\log_{10}\sqrt2,\qquad
   T_0<\frac{\kappa R_2}{1+2\kappa}<R_2/4,\qquad
   Y<(1/2+\gamma)T_0 .
$$
In either case
$$
       \epsilon=\eta-\max(0,Y)>(2\gamma-1)R_5/8>0 .           \tag{6}
$$

At weight zero the [precision comparison](a1-pure-copies.md#precision)
now gives, with $b_*=\nu P$ there,
$$
 \begin{aligned}
     \nu X&\ge b_*-q(\lambda_5)+\eta,\qquad \nu D\ge b_*+\eta,\\
     \nu V&=b_*+R_5,\qquad \nu(V+CP)\ge b_*+R_5+\epsilon .
 \end{aligned}
$$
Indeed on going from $\lambda_5$ to zero the two polynomials
$X,D$ gain at least $tR_5/(2d)$ from the factor $j$, and $P$
loses at least $\rho R_5/(2d)$. The first line then follows
by (5) at $\lambda_5$. At zero $KX$ has weight at least
$b_*+R_5+\eta$ since $Z_0>q(\lambda_5)$, and $TD$ has
weight at least $b_*+R_5+\eta-Y$. The word proves the second line.

In the variable $s=10^{-a/d}S$ the normalized $Q$ is $1+S^d$.
Write $J,H_0$ for its constant-normalized factors from $j,Q/j$
over the valuation ring. For $P_0$ obtained by removing weight
$b_*$ from $P$, the sphere gives
$$
       H_0 P_0^2\ \text{has valuation at least }\epsilon
                               \text{ modulo } J^2 .          \tag{7}
$$
Indeed $j^2\mid V(V+2P)$, whose difference from $-2CP^2$
has weight at least $2b_*+R_5+\epsilon$.
As in that precision comparison, the class valuation means
there exists a Laurent representative with this bound.

In particular $\bar J^2\mid\bar H_0\bar P_0^2$, whereas
$\operatorname{supp}\bar P_0\subseteq[f-l,-\rho]$ gives
width at most $t-(2f-l+h)<t$. Hence
$$
      2(2f-l+h)\le\deg\gcd(\bar J^2,\bar H_0)\le2d-l .
$$
By the [local degree calculation](a1-pure-overlap.md#factor)
this requires $5\mid\gcd(d,e+1)$.
Finally differentiate in $S$ to get
$$
    d^2 S^{2d-2}=(J'H_0+JH_0')^2
              \equiv H_0((J')^2 H_0+2JJ'H_0')\pmod{J^2} .
$$
If $\epsilon>2v_5(d)$, (7) would give
$\bar J^2\mid\bar P_0^2$, contradicting the width bound.
Together with (6) this proves (2).

The [checks](../checks/a1/unbalanced_tail.py) verify the two
presentations of the word, the local depth comparisons, the
order of the two zeros and the inequalities in (1) and (6).
