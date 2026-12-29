# DD. A gap below the one-third endpoint

<a id="result"></a>

## 1. Statement

In the [two-crossing case](dd-moving-crossings.md#result),
with $h>0$ and $\nu_h(D)<-h$, we have
$$
             \boxed{\quad 0<\kappa\le 7/29
                       \quad\text{or}\quad \kappa=1/3 .\quad}   \tag{1}
$$
The [four length ratios](dd-moving-roots.md#result) at the
endpoint are [all excluded for $h=1$](dd-moving-endpoint.md#result).
At that height the [power sum argument](dd-moving-half-degree.md#result)
leaves just two slopes, $1/20$ and $1/44$, excluded by
[the final comparison](dd-moving-final-pair.md#result).
The assumptions on sequences include
[(V)](window-torus.md#scope) and the algebraicity hypotheses
of the two-crossing result. Once the polynomial identities
are given, the argument below is elementary.

Use [the same notation](dd-moving-crossings.md#data). By
[the exact first indices](dd-moving-indices.md#result) write
$$
      M=d+m=2J=4n,\qquad J\theta_\alpha=t
                         \text{ an odd integer}.
$$
Here $n$ is an integer index, unrelated to the digit lengths.
Assume to the contrary that
$$
                 7n/9<m<n,\qquad d=4n-m .                    \tag{2}
$$
Let $e_0$ be the largest least index of $X$ at $\alpha$.
The constant term is also least and $X\mid 1+\delta I$, so
$$
           0\le e_0\le J,\qquad e_0\theta_\alpha\in\mathbb Z . \tag{3}
$$
We use repeatedly that if two least indices differ by $c$,
then $c\theta_q$ is an integer, since the coefficients have
integral valuations.

<a id="two"></a>

## 2. The divisor at the second crossing

Recall $p_q=\nu_q(TA)$, $w_q=\nu_q(\delta I)$ and
$r_q=p_q-w_q$. The [root count between the crossings](dd-moving-indices.md#interval)
gives the following description.

* $D$ has only index $J$ leading on $[\sigma,\alpha]$.
  At $\sigma$ the polynomial $Y$ has roots, and either
  $p_\sigma=0$ or $r_\sigma=0$.
* Let $b$ count the roots of $Y$ strictly between
  $\sigma$ and $\alpha$. If $b>0$ these all occur at
  $q_0$ with $p_{q_0}=0$ and $r_\sigma=0$. Indeed $r_q$
  is strictly increasing and $r_\sigma\ge0$.
  There are no roots of $X$ in the open interval,
  since these require $r_q=0$.

At $\sigma$ write the initial form of $Y$ as $S_0^b C$
with $C(0)=1$, $\deg C>0$. The initial form of $I$ is
$S_0^{J+b}C$. Thus the [Laurent equation](dd-moving-crossings.md#second)
gives
$$
           W=S_0^{-(J-b)}C=K^2+K .
$$
The largest pole order is even, say $J-b=2N_0$.
Remove the constant from $K$, which is over $\mathbb F_2$.
Its exponents lie between $-N_0$ and $-m$, since the
smallest pole order in $W$ is at least $m$. Put
$P_0=S_0^{N_0}K$. We get
$$
 \begin{gathered}
      C=P_0(P_0+S_0^{N_0}),\qquad P_0(0)=1,\\
      m\le N_0=n-b/2\le n,\qquad 0\le b\le2(n-m),\\
      k_0:=\deg P_0\le N_0-m<2N_0/9 .
 \end{gathered}                                               \tag{4}
$$

In both cases
$$
 C\mid1+S_0^{L_*},\qquad
 L_*=\begin{cases}
      d+J+e_0 & p_\sigma=0,\\
      d+e_0-b & r_\sigma=0 .
      \end{cases}                                             \tag{5}
$$
For the first case $b=0$ and the initial form of $TA$
is $S_0^{d+J+e_0}$, so use $Y\mid1+TA$.
For the second write $XU_1=1+\delta I$. Then
$Y\mid U_1+TD$ since $Y$ divides $X(U_1+TD)$ and
$\gcd(X,Y)=1$. At $\sigma$ the initial form of $X$ is
$S_0^{e_0}C$ by the equal root counts, and that of $U_1$
is $S_0^{J+b-e_0}$. Its weight equals that of $TD$ since
$r_\sigma=0$. The initial form of the sum now gives (5).

We have $0<L_*<8N_0-k_0$. For $p_\sigma=0$, use
$N_0=n$, $L_*\le 8n-m$ and $k_0<m$. For $r_\sigma=0$,
use $L_*\le6n-m-b$, so
$$
        8N_0-k_0-L_*\ge n+2m-5b/2>0
$$
by (2) and (4). Hence [the binomial divisor lemma](dd-binomial-gap.md#result)
applied to $S_0^{N_0}+P_0$ gives just two possibilities.

1. $P_0=1$, $C=1+S_0^{N_0}$ and $N_0\mid L_*$.
2. $P_0=1+S_0^{k_0}$, $N_0=5k_0$, $L_*=21k_0$,
   $\deg C=6k_0$. This is impossible for $p_\sigma=0$
   since then $L_*>5n$.

<a id="degree"></a>

## 3. Completing the degree of the common divisor

We claim $\deg D=J$. If $D$ had a root below $\sigma$,
consider the one of largest weight below $\sigma$.
On the intervening open interval all changes of $Y$
and $X$ are paired, since $p_q<0$. Thus at irrational
weights there the difference of least indices satisfies
$$
       i_Y-i_X=\begin{cases}
         n-e_0 & p_\sigma=0,\\
         b-e_0 & r_\sigma=0 .
       \end{cases}
$$
For the first line $n\mid 6n-m+e_0$ by (5), so
$e_0=m$ or $e_0=n+m$. In either line $i_Y-i_X<m$
by (2) and (4). Since $M-i_I\ge m$, the function
$$
          \nu_q(X)-\nu_q(Y)+\nu_q(G)
$$
is strictly increasing on this interval. It was already
nonpositive at $\sigma$ by the
[between-crossing estimate](dd-moving-indices.md#interval).
By continuity this contradicts the
[evaluation inequality](dd-moving-indices.md#evaluation)
at the proposed root of $D$. This proves the claim, since
the top index of a polynomial leads at sufficiently
negative weights. Hence
$$
                  \deg Y=d-J=2n-m .                           \tag{6}
$$

<a id="p"></a>

## 4. When $p_\sigma=0$

Here $Y$ has $n$ roots at $\sigma$. By (6) the remaining
$c=n-m>0$ roots all have a common weight $q_R<\sigma$
with $r_{q_R}=0$. Recall that $e_0=m$ or $n+m$.
On $(\sigma,\alpha)$ the slope of $\nu_q(G)$ with respect
to $\theta_q$ is $M-J=J$. Hence
$$
       \theta_\alpha-\theta_\sigma=1/J,\qquad
       w_\sigma=-1,\qquad r_\sigma=1 .
$$
Between $q_R$ and $\sigma$ the slope of $r_q$ is
$d+e_0-n$, giving
$$
          \theta_{q_R}=\theta_\alpha-\frac1J
                                    -\frac1{d+e_0-n} .
$$
But $c\theta_{q_R}$ is integral by the root count, while
$c\theta_\alpha$ is an odd half-integer in the case
$e_0=m$ and an integer in the case $e_0=n+m$.
Indeed $c=n-e_0$ or $2n-e_0$ respectively, so use (3)
and $n\theta_\alpha=t/2$. Neither is possible since
$$
           0<\frac cJ+\frac c{d+e_0-n}
              \le (n-m)\left(\frac1{2n}+\frac1{3n}\right)<1/2 .
$$

<a id="r"></a>

## 5. When $r_\sigma=0$

There are no further roots of $Y$ below $\sigma$ by
strict increase of $p_q,r_q$. By (6) and (4) this gives
$$
                 m=2N_0-\deg C .
$$
If $P_0=1$, then $m=N_0$, $b=2(n-m)>0$ and
$L_*=3m+b+e_0$. Thus $e_0=jm-b$ for a positive integer
$j$ with $j\le2+2b/m<4$, since $b/m<4/7$.

In the exceptional case $N_0=5k_0$ and $m=4k_0$.
Thus $d=16k_0+2b$ and $21k_0=16k_0+b+e_0$,
so $e_0=N_0-b$. Here $b=0$ would force
$e_0\theta_\alpha=t/2$, contrary to (3).
Consequently both cases give
$$
              b>0,\qquad e_0=jN_0-b,\qquad 1\le j\le3 .       \tag{7}
$$

Write $\theta_0=\theta_{q_0}$ and
$\Delta=\theta_0-\theta_\sigma>0$.
The changes of $\nu_q(G)$ and $w_q$ between the crossings
give
$$
 J(\theta_\alpha-\theta_\sigma)-b\Delta=1,\qquad
 -w_\sigma=J(\theta_\alpha-\theta_\sigma)+b\Delta=1+2b\Delta.
$$
Indeed the index of $I$ is $J+b$ below $q_0$ and $J$
above it in this interval. Also $p_\sigma=w_\sigma$
and $p_{q_0}=0$, so
$$
       (d+J+e_0)\Delta=1+2b\Delta,\qquad
       \Delta=\frac1{(6+j)N_0-m},\qquad
       \theta_\alpha-\theta_0=\frac{1-2N_0\Delta}{J} .
$$
By (7) we have $(j+2)b=jJ-2e_0$. Therefore
$(j+2)b\theta_\alpha$ is integral, and $b\theta_0$ is
integral by the root count. Yet
$$
      0<(j+2)b(\theta_\alpha-\theta_0)
          =\frac{(j+2)b}J(1-2N_0\Delta)
          <5\cdot\frac29\cdot\frac79<1 ,
$$
using $b/J<2/9$ and $1\le j\le3$. This contradiction
finishes (1).

The [finite checks](../checks/dd/moving_crossings.py)
test the binomial divisibility, the exceptional factor and
the arithmetic at the last two possible root weights.
