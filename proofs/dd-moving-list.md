# DD. Possible pairs of root weights at all slopes

<a id="result"></a>

## 1. Statement

Use the [DD crossing assumptions](dd-moving-crossings.md#result)
with $h>0$, $\nu_h(D)<-h$, including the hypotheses for
the reduction of arbitrary sequences. Write $J=(d+m)/2=2n$,
$z_0=v_2(Z)=s_3$ and $\kappa=m/d$. All roots below $\alpha$
of the two quotients $X,Y$ have one of two weights
by the [disc argument](dd-moving-discs.md#result) and
[pairing](dd-moving-indices.md#interval). Denote these
weights by $q_P,q_R$ in decreasing order, defined by
$$
             p_{q_P}=0,\qquad r_{q_R}=0,\qquad
             p_q=\nu_q(TA),\quad r_q=p_q-\nu_q(\delta I).
$$
Both are below $\alpha$, with $q_R<q_P$, by monotonicity
and negativity of $\nu_q(\delta I)$ there.
At $q_P$ only $Y$ can have roots. At $q_R$ both quotients
have identical counts. The second crossing $\sigma$ must
be one of these two weights.

* If $\sigma=q_R$, then
  $$
        \boxed{\quad (z_0,\kappa)\in
                \{(2,1/3),(3,1/20),(3,1/44)\} .\quad}          \tag{1}
  $$
* If $\sigma=q_P$, then there are no paired roots at
  $q_R$. We have $\deg X=0$ or $J$ and the
  [binomial condition below](#unpaired) applies.

No assertion of existence is made. The two cases at
$\kappa=1/3$ each account for two of the
[four endpoint ratios](dd-moving-roots.md#result).
Both cases must satisfy the
[inner root bounds](dd-moving-cubic.md#result), including
$\ell\ge2h$ and odd $h$.
At $h=1$ the [endpoint coefficient](dd-moving-endpoint.md#result)
removes $\kappa=1/3$ from both cases.
At the same height the [unpaired comparison](dd-moving-unpaired.md#result)
requires the two factors in (4) below (the specified divisor
and its quotient) to have a nonconstant gcd.
The [first crossing and power sums](dd-moving-half-degree.md#result)
then exclude that case, leaving just the last two entries of (1).
Both of those are [excluded at $h=1$](dd-moving-final-pair.md#result).

<a id="data"></a>

## 2. Counts and degrees

The formulas in [the second-crossing computation](dd-moving-gap.md#two)
up to and including its (5) apply with the following changes.
Use $\deg D=J$, $\deg Y=J-m$ from the disc argument.
Put $b$ equal to the number of roots of $Y$ strictly
between $\sigma$ and $\alpha$, and let $e_0$ be the number
of roots of $X$ at $\alpha$. We have
$$
 \begin{gathered}
      0\le e_0\le J,\quad e_0\theta_\alpha\in\mathbb Z,\qquad
      J\theta_\alpha=t\ \text{odd},\\
      2N_0=J-b,\quad m\le N_0\le n,\qquad
      C=P_0(P_0+S_0^{N_0}),\quad
      P_0(0)=1,\quad k_0=\deg P_0\le N_0-m,\\
      C\mid1+S_0^{L_*},\quad
      L_*=\begin{cases}d+J+e_0&\sigma=q_P,\\
                         d+e_0-b&\sigma=q_R .
          \end{cases}
 \end{gathered}                                                \tag{2}
$$
Here $S_0^b C$ is the initial form of $Y$ at $\sigma$.
The restriction $9k_0<2N_0$ from the earlier gap argument
is **not** used. In particular all of (2) follows from the
Laurent equation and the root counts without a lower bound
on $\kappa$.

Whenever $\sigma$ is the last weight with roots of $Y$
as we go down from $\alpha$, comparing degrees gives
$$
                 m=N_0-k_0,\qquad
      m\theta_\sigma,\ N_0\theta_\sigma\in\mathbb Z .           \tag{3}
$$
Indeed the least pole order of $W$ in the
[Laurent equation](dd-moving-crossings.md#second) is now
$m$, and $W$ has weight-zero coefficients after scaling.
The powers of $S_0$ in $W$ all have exponent times
$\theta_\sigma$ integral, since $W$ is the reduction
of $I/(2g)$ with $g$ leading at a single index. The same
holds for the nonconstant terms in $K$ with $W=K^2+K$,
by considering the pole orders from smallest to largest.
The largest pole order of $K$ is $N_0$.

<a id="unpaired"></a>

## 3. When $\sigma=q_P$

We have $b=0$, $N_0=n$, $\theta_\alpha-\theta_\sigma=1/J$
and $r_\sigma=1$. Suppose there are
$c=n-m-k_0>0$ further roots of $Y$, at $q_R$.
The slope of $r_q$ with respect to $\theta_q$ between those
two weights is $d+e_0-n-k_0=J+c+e_0$. Hence
[the paired-root test](dd-moving-pairs.md#result) gives
$$
             z_0=2+\frac{2J}{J+c+e_0} .
$$
This integer must equal 3, forcing $e_0=J-c$.
Thus $c\theta_\alpha$ is an integer, as is $c\theta_{q_R}$
by the root count. Yet their difference is
$3c/(2J)$, strictly between 0 and 1 because $c<n$.
This proves $c=0$.

Consequently (3) holds and $J\theta_\sigma=t-1$ is integral.
Since $d=2J-m$, we have $d\theta_\sigma\in\mathbb Z$.
The equation $p_\sigma=0$ gives
$(d+J+e_0)\theta_\sigma\in\mathbb Z$ by the leading monomial
of $TA$. Thus $e_0/J=e_0(\theta_\alpha-\theta_\sigma)$
is an integer. We get
$$
 \boxed{\quad \deg X=e_0=0\text{ or }J,\qquad
     P_0(P_0+S_0^n)\mid 1+S_0^{a_* n+k_0},\qquad
     a_*=5+e_0/n,\qquad k_0=n-m .\quad}                        \tag{4}
$$

<a id="paired"></a>

## 4. When $\sigma=q_R$ and $b=0$

Now (3) holds and the [paired-root test](dd-moving-pairs.md#result)
requires
$$
           z_0=2J(\theta_\alpha-\theta_\sigma),\qquad
                            C\mid 1+S_0^{4J}.                 \tag{5}
$$
For $b=0$ we have $N_0=n$ and
$\theta_\alpha-\theta_\sigma=1/J$, so $z_0=2$.
Since $r_\sigma=0$ we get $(d+e_0)\theta_\sigma$
integral, giving $e_0=0$ or $J$ as in Section 3.
Thus $L_*=a_* n+k_0$ with $a_*=3$ or $5$.

Suppose $k_0>0$. Write $n=g_0 u$, $k_0=g_0 v$ with
$\gcd(u,v)=1$. By (2) and (5),
$$
                  u+v\le \gcd(8,a_*u+v).
$$
Indeed the gcd of two binomials with constant term 1 in
characteristic two has degree the gcd of the exponents,
by the Euclidean algorithm. With $1\le v<u$, checking
$u+v\le8$ leaves only $(a_*,u,v)=(3,5,1),(5,3,1)$.
Thus $n\ge3k_0$ and $S_0^n+P_0$ divides $1+S_0^{8k_0}$.
All its distinct roots are among those of $1+S_0^{k_0}$.

This is impossible. For $B_0=S_0^n+P_0$, the polynomial
$S_0 B_0'-n B_0=S_0 P_0'-nP_0$ has degree at most $k_0$
if nonzero. But it contains every root of $B_0$ with at
least its multiplicity minus one, of total at least
$n-k_0>k_0$. If it is zero then $n$ is even by the
constant term and $P_0$ is a square. Taking square roots
preserves the divisibility with all degrees halved.
Descent finishes the contradiction. This proves
$k_0=0$ and $\kappa=1/3$.

<a id="three"></a>

## 5. When $\sigma=q_R$ and $b>0$

Write $\Delta=\theta_{q_P}-\theta_\sigma$. As in
[the two slope equations](dd-moving-gap.md#r), independently
of any binomial estimate,
$$
     J(\theta_\alpha-\theta_\sigma)=1+b\Delta,\qquad
     (d+J+e_0-2b)\Delta=1 .
$$
Here $b=J-2N_0\le J-2m$ so
$d+J+e_0-2b\ge J+3m>b$. By (5) the integer
$z_0=2+2b\Delta$ is therefore 3. This gives
$$
     d+J+e_0=4b,\qquad e_0=J-8N_0+m,\qquad
                            L_*=3b-J .
$$
By (3), $(8N_0-m)\theta_\sigma$ is integral. The same
holds at $\alpha$ since $8N_0-m=J-e_0$. Their difference
$3(8N_0-m)/(2J)$ is positive and at most $3/2$, hence 1.
Thus
$$
         J=12N_0-3m/2,\qquad e_0=J/3,\qquad L_*=18N_0-3m .
$$
As $J\theta_\sigma=t-3/2$, (3) now implies
$m\theta_\sigma$ is odd.

Write $N_0=g_0 u$, $k_0=g_0 v$ with $\gcd(u,v)=1$,
allowing $v=0$. By (3), $g_0\theta_\sigma$ is an integer,
so $u-v$ is odd. From (2) and (5),
$$
 \begin{aligned}
 g_0(u+v)&=\deg C\le\gcd(4J,L_*)\\
         &=\gcd(12N_0,15N_0+3k_0)
           =3g_0\gcd(4u,5u+v)=3g_0 .
 \end{aligned}
$$
Here $5u+v$ is odd and coprime to $u$.
Thus $(u,v)=(1,0)$ or $(2,1)$. The following table records
both alternatives, with indices in units of $g_0$.
$$
 \begin{array}{c|c|c|c|c|c|c|c}
     (u,v)&m/g_0&d/g_0&J/g_0&b/g_0&e_0/g_0&L_*/g_0&\kappa\\ \hline
      (1,0)&1&20&21/2&17/2&7/2&15&1/20\\
      (2,1)&1&44&45/2&37/2&15/2&33&1/44
 \end{array}
$$
In the first case $P_0=1$. In the second the degree
bound is an equality so $C=1+S_0^{3g_0}$.
Reducing $P_0^2+S_0^{2g_0}P_0=C$ modulo $S_0^{2g_0}$
gives $P_0=1+S_0^{g_0}$. Both cases require $4\mid g_0$
since $J$ is even. This proves (1).

The [finite checks](../checks/dd/moving_crossings.py)
include the completed square, the possible gcd degrees and
the two rows of this table.
