# A1. A strict lower bound for the first positive crossing

<a id="result"></a>

## 1. Displacements at odd degree

Continue with the [remaining pure depths](a1-pure-zero-weight.md#result)
$\delta\le g$. Assume the degree $d$ of $M=10^{e+1}$ in the
polynomial parameter is odd. This applies in particular
[after reflection](a1-pure-reflection.md#reflection) when
$e$ is even and $\gamma\ge1$.

Let $r$ be the first odd index with odd coefficient in the
normalized cofactor of $j$ in $Q=1+M$, as in
[the zero weight test](a1-pure-zero-weight.md#obstruction),
in the variable of degree $d$ for $M$. Then
$$
 \boxed{\begin{gathered}
            j\equiv3\bmod4,\qquad e\ \text{even},\\
      \lambda_*=\frac{1-R-2Z_0}{2+2\kappa+\ell}
                    >\frac d r\ge3,\qquad R+\ell\lambda_*\ge1,\\
       Z_0<-(1+\kappa)d/r,\qquad
       Y<-(1+\gamma)d/r+\log_{10}\sqrt2 .
 \end{gathered}}                                             \tag{1}
$$
Thus for example $k<\kappa(e-2)-3$ on these identities.
The same conventions on [assumption (V)](window-torus.md#scope),
rational coefficient specializations and prescribed polynomial
rays apply as in the zero weight test.
The subsequent [5-adic argument](a1-pure-five.md#result)
excludes these odd-degree identities altogether.

The [general odd coefficient bound](a1-pure-reflection.md#odd)
alone gives a half in place of the strict unit gap in (1).
We use even coefficient valuations for the unit gap and
then exclude equality by an equation in characteristic two.

<a id="data"></a>

## 2. Normalizing all four terms

We have $l$ even, $L,R$ odd, $d<l<2d$, $l/2<f\le l$
and $p>0$ by [the preceding test](a1-pure-zero-weight.md#result).
Write
$$
 \begin{gathered}
 q=\gcd(a,d),\quad A=a/q,\quad D=d/q,\quad
 T=10^A s^D,\quad M=T^q=10^a s^d,\qquad a=e+1-bd,\\
 Q=1+M=J(T)H(T),\quad j=j_0 J(T),\quad v_2(j_0)=0,\quad
 r=D\min\{i\text{ odd}:[T^i]H\text{ odd}\}.
 \end{gathered}
$$
Indeed $q,D$ are odd and $J,H$ are reciprocal integral
polynomials with constant term one, coprime and squarefree
modulo two by [the odd factorization](a1-pure-inert.md#factor).
Since $QJ=HJ^2$, its first odd index with odd coefficient
is also $r$ in $s$ after removing the coefficient powers
of 10 from $T$. We have
$$
             0<r\le\min((2d-l)/2,l-d)\le d/3 .               \tag{2}
$$
For the first upper bound use reciprocity of $H$ of even
degree in $T$. For the second use the odd degree $l-d$
of $J$ in $s$, strictly less than $d$.

Consider the Laurent polynomial
$$
       \Phi=\frac W{2G^2}\Delta
        =-j_0 QJ+\frac W2\left(M^2 Z^2-Q^2+G^{-2}\right).    \tag{3}
$$
It is a Gaussian norm by the [conic](a1-pure-torus.md#statement),
since $W$ has even degree and 10 and 2 are sums of two squares.
Make the change $s=2^a s'$ for the coefficient tests.
In $s'$ the coefficient of $T$ has valuation $A+Da=A(1+d)$,
even. That of $W/2$ has valuation $L-bl+al-1$, even as well.
Every term in (3) therefore has a base coefficient of even
valuation multiplied by an integer, keeping the integer
coefficients of $QJ,Q^2$ as multipliers. This is the
[presentation](window-even-valuation.md#result) we will use.
The change leaves exponents and weights on $M$ unchanged
when $\nu(s')=\nu(s)-a$.

For positive weight $\lambda$ on $M$ the four base minima
in (3), in order, are
$$
      0,\quad 2\epsilon_0-1,\quad w-1,\quad 2\beta-1,
      \qquad
      \begin{aligned}
       w&=R+\ell\lambda,\\
       \epsilon_0&=w/2+Z_0+(1+\kappa)\lambda,\\
       \beta&=w/2-Y-\gamma\lambda .
      \end{aligned}                                         \tag{4}
$$
In $QJ$ and $Q^2$ the constant terms are strictly below
the other base terms.

<a id="sign"></a>

## 3. Removing a possible intervening minimum

Put $P=GQ$ and $B=MGZ$. Whenever
$\nu P<\min(0,\nu B)$ at positive $\lambda$ we have
$$
                         w>1 .                               \tag{5}
$$
Otherwise, first take $w<1$. The term $-W/2$ is the unique
base minimum in (3) by (4). Divide by the monomial $W/2$,
a norm, leaving constant $-1$ and only strictly positive
other base weights with even coefficient valuations. This
contradicts the [constant sign test](window-even-valuation.md#sign).
Equality is impossible by a small decrease of $\lambda$.

We have $Z_0<0$ in both displacement cases in
[the zero weight result](a1-pure-zero-weight.md#result).
Also $Y<0$ by [the sign alternatives](a1-pure-inert.md#signs).
Thus the balanced weight
$\lambda_b=-(Y+Z_0)/(1+\gamma+\kappa)$ is positive.
There $\nu B=0$ and $\nu P<0$ by
[the real comparison](a1-pure-norm.md#comparison).
Equation (5) makes $-j_0$ the unique base minimum at this
weight. The same constant test gives $j_0\equiv3\bmod4$,
so $j\equiv3\bmod4$ and $e$ is even.

At $\lambda_z=-Z_0/(1+\kappa)$ we have $\nu P=\nu B$.
Moreover $0<\lambda_z<\lambda_b$, by strict inequality
at $\lambda_b$. On the intervening open interval (5) gives
$w>1$, hence $w(\lambda_z)\ge1$. At $\lambda_z$ we have
$2\epsilon_0=w$. At zero weight $2\epsilon_0=R+2Z_0<0$ by
the two displacement cases. Thus $2\epsilon_0=1$ at
$$
          0<\lambda_*\le\lambda_z<\lambda_b .
$$
Since $Z_0+(1+\kappa)\lambda_*\le0$, (4) gives
$w(\lambda_*)\ge1$. Also $\nu P<0$ there, so $2\beta>1$.

<a id="endpoint"></a>

## 4. The first odd index and the equality case

At $\lambda_*$ all base weights in (3) are nonnegative.
The term at odd degree $r$ has weight $r\lambda_*/d$ and
comes from $-j_0 QJ$ alone. Indeed $r<d<l$ and the term
from $W/G^2$ has negative degree. The
[unit gap](window-even-valuation.md#odd) gives
$r\lambda_*/d\ge1$.

Suppose $\lambda_*=d/r$. The weight $\nu(s)=1/r-a/d$
has odd denominator. Also $\lambda_b>\lambda_*\ge3$, so
the real bound
$$
       10^{Y+\gamma\lambda_b}(1+10^{\lambda_b})<\sqrt2
$$
gives $-2\nu P>1$ at $\lambda_b$ and hence at $\lambda_*$.
Consequently $2\beta-1=w-1-2\nu P>1$ at $\lambda_*$.

Put
$$
   N=l/2,\qquad m_*=d+p+N>2N,\qquad
   \tau=\begin{cases}1&w(\lambda_*)=1,\\0&w(\lambda_*)>1 .\end{cases}
$$
We may use $s'$ from Section 2. For initial forms we
substitute $s'=2^{\nu(s')}S$ over an algebraic closure and
reduce in the residue field. There is a polynomial $L_0$
with $\nu(L_0)=0$ such that
$$
 \begin{aligned}
  \overline{L_0}&=1+S^{m_*}+\tau S^N=:F,\\
  \nu(\Phi-L_0^2)&\ge1,\\
  \overline{(\Phi-L_0^2)/2}
      &=S^r+S^{m_*}+\tau(S^{2N}+S^N+S^{m_*+N})=:E.           \tag{6}
 \end{aligned}
$$

Here are the details through weight one.

* The constant $-j_0$ is 1 modulo 4. The coefficient at
  $2m_*$ from $WM^2Z^2/2$ has odd part 1 modulo 4.
  When $\tau=1$, the coefficient at $2N$ from $-W/2$ has
  odd part $-1$ modulo 4. In $L_0$ use the monomials of
  half these degrees with coefficients powers of 2 of half
  the respective valuations. The negative sign therefore
  contributes $\tau S^{2N}$ after subtraction and division by 2.
  The pairwise products give the other displayed terms of
  $E$ except $S^r$.
* In $Q^2$ the nonconstant terms cost at least
  $\lambda_*>1$. In $QJ$ a positive index $i$ in the
  $s'$ variable adds $i/r$ in base weight. At $i=r$ the
  multiplier is odd, giving $S^r$ in (6). At $0<i<r$ only
  even indices with odd multipliers can contribute through
  weight one. The only other possible term is $-W/2$ when
  $\tau=0$ and $w-1\le1$. In this case $w-1\ne1$ since
  its degree and coefficient valuation are even and the
  weight of $s'$ has odd denominator.
* Each remaining contribution of weight strictly between
  zero and one has even degree and even coefficient valuation.
  For each, add to $L_0$ a monomial with half that degree
  and a power of 2 of half the valuation. The difference
  on squaring gains at least one unit of weight. All new
  cross terms have weight strictly above one. This proves (6).

Now $\Phi/L_0^2$ is a Gaussian norm. By the
[dyadic trace test](window-dyadic-norm.md#trace) at this
odd denominator, $E/F^2$ is of the form $U^2+U$ for a
rational function of $S$ in characteristic two.
The trace test first gives this in the residue field at the
original weight, which embeds into our field of initial
forms by the indicated substitution. Thus $\Xi=FU$ satisfies
$$
                           \Xi^2+F\Xi=E .                    \tag{7}
$$
It is polynomial by monicity. Since $\deg E<2m_*$,
we may take $\deg\Xi<m_*$ by adding $F$ if needed.
More explicitly, a larger degree is impossible and the
leading coefficient at degree $m_*$ would have to be one.
Thus $\deg E=m_*+\deg\Xi$ and $\deg\Xi\le N$.
All terms of degree at least $m_*$ in (7) now come from
$S^{m_*}\Xi$, since $m_*>2N$. They force
$$
                          \Xi=1+\tau S^N .
$$
On substitution the terms left over are
$S^r+\tau(S^{2N}+S^N)$, nonzero since $0<r<N$.
This excludes equality for both values of $\tau$.

Finally $w(\lambda_*)\ge1$ gives
$Z_0\le-(1+\kappa)\lambda_*$, and the real bound at
$\lambda_b$ gives $Y<-(1+\gamma)\lambda_b+\log_{10}\sqrt2$.
This proves (1). The [finite checks](../checks/a1/pure_displacements.py)
include the parity and polynomial calculations in both cases.
