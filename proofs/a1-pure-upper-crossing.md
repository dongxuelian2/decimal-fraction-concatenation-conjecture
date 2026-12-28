# A1. The upper crossing in the pure family

<a id="result"></a>

## 1. Consequences for the slopes

Use the [larger pure depths](a1-pure-displacements.md#result),
$\delta=g+v$ with $v\ge2$. In the polynomial reduction
suppose $R\ge2$. We prove
$$
 \boxed{\quad
    R-1+2Z_0<0,\quad R\text{ even},\quad
    1<\ell<2,\quad v_2(\ell)>0,\quad v_2(\kappa)\ge0 .
       \quad}                                                 \tag{1}
$$
Together with the [large-divisor bound](a1-pure-inert.md#result)
this gives an absolute $\epsilon>0$ such that, under
[(V)](window-torus.md#scope), outside a finite set at
**all** depths $\delta\ge g+2$,
$$
                 (1+\epsilon)e\le L\le(2-\epsilon)e .
$$
Indeed if the lower bound fails there is a sequence with
$e\to\infty$ and $\ell=1$, by the
[fixed-prefix bounds](a1-balanced-windows.md#pure).
Then $R=\mathrm{digits}(j)-1\ge1$ by
$j\equiv11,19\bmod20$. The case $R=1$ was
[excluded](a1-pure-displacements.md#descent), and
(1) excludes every $R\ge2$, including unbounded $R$.
The same reasoning gives unconditional finiteness for
fixed $j$ on each [prescribed arithmetic ray](a1-pure-rays.md#result)
in this regime. The slope conclusions are unconditional
on polynomial identities supplied by that result.

Use $q,D,A,l,T,M,Q,J,H,G,Z,B,P=10^v$ as in the
[displacement argument](a1-pure-displacements.md#positive).
In particular $\gcd(A,D)=1$, $T=10^A s^D$, $M=T^q$,
$Q=1+T^q=JH$, $q$ is odd and $l\equiv R\bmod2$.
Put
$$
    N=2q+l+2\kappa q,\qquad \beta=R-1+2Z_0 .
$$
We have $\beta<1$ by the
[odd cofactor estimate (7)](a1-pure-inert.md#angular)
since $R-1-2Y=2v-1$. It suffices to exclude
$0\le\beta<1$ by the [reflection test](a1-pure-displacements.md#descent).

Give $s$ weight $-A/D$, so $T$ has weight zero. In
the Gaussian norm
$$
       F=\mathcal D/2=P^2/2+(PB)^2/2-(W/2)Q^2-j_0QJ         \tag{2}
$$
the first and third terms have weight at least one.
The second is a monomial of degree $ND$ and weight
$\beta$, with coefficient of odd valuation. Recall that
$j_0$ is a dyadic unit.

<a id="zero"></a>

## 2. When $\beta=0$

Now $N$ is an odd integer. In fact $2Z_0=1-R$ is integral,
so $2\kappa a$ and $2\kappa d$ are integral from the
monomial for $Z$, giving $2\kappa q\in\mathbb Z$.
Since $(e+1)/q$ is odd, $2\kappa q\equiv R-1\bmod2$.
In the variable $T$ the polynomial (2) therefore has
integral dyadic coefficients and reduces to
$$
                       P_0=T^N+QJ .
$$
It has a simple nonzero root over $\overline{\mathbb F}_2$.
Indeed $P_0$ is coprime to $J$, and
$$
                P_0+T P_0'=J^2(H+T H')
$$
is nonzero. Thus $\deg\gcd(P_0,P_0')\le\deg H\le q$.
Without any simple roots this degree would be at least
$N/2>q$. The constant term is one.

Lift such a root to a unit $\theta$ over a finite
unramified extension of $\mathbb Q_2$ by Hensel's lemma.
A root of $10^A s^D=\theta$ has degree exactly $D$ over
that extension by its valuation. It is a simple root of
(2). Its field cannot contain $\mathrm i$ by the
[angular obstruction](a1-pure-inert.md#angular),
contradicting the norm.

<a id="recursion"></a>

## 3. The single intermediate term

Let $0<\beta<1$. We must have $D$ even.
Otherwise the odd-index term of $H$ in $QJ=HJ^2$
at its first odd index modulo two gives an odd degree
of minimum weight in (2), impossible by the
[odd-coefficient bound](a1-pure-reflection.md#odd).
Such an index exists since $H$ is nonconstant and
squarefree modulo two.

Write $D=2m$ and choose $-Au+Dv'=1$. Use the
[crossing ring](a1-pure-binomial.md#negative) with
$\pi=2^{v'} s^u$ and $t$ the residue of $2^A s^D$.
Put $C=t^u$. In $\mathbb F_2(t)[\pi]/(\pi^{2m})$ the
second term of (2) is $\pi^{2b}t^{N-u\beta}$ with
$b=m\beta$. Indeed $2b$ is $D$ times the coefficient
valuation minus $A$ times the even degree, so it is even.
After removing $\pi^{2b}$ the coefficient valuation is
still odd and the monomial of weight zero is a power of
$2^A s^D$ up to an odd unit. Hence $N-u\beta$ is an
**odd** integer. Divide the entire reduced equation by
$C$, preserving its norm form by replacing $(X,Y)$ by
$(Y,X/C)$. We obtain
$$
 X^2+C Y^2+\pi^m XY
        = P_0+\pi^{2b} W_0^2,\qquad
 P_0=QJ/C,\qquad W_0=t^{(N-u\beta-u)/2}.                       \tag{3}
$$
On the right the polynomials $Q,J,H$ use the argument $t$.

The simple roots of $H$ are simple roots of $P_0$ away
from zero. The [single-square recursion](a1-pure-binomial.md#recursion)
gives
$$
    \beta=1-2^{-h},\qquad 1\le h\le v_2(m).                   \tag{4}
$$
In particular $2^hN$ is an odd integer since $N-u\beta$
is odd and $u$ odd. Hence $v_2(\kappa)=-h-1$.

<a id="divide"></a>

## 4. Reaching the last possible division

We claim we can assume
$$
                              v_2(D)=h+1 .                   \tag{5}
$$
Suppose $v_2(D)>h+1$. Then $d=qD,\ f=lD/2,\ p=\kappa d$
are all even. Return to [the reflection (9)](a1-pure-displacements.md#reflection)
with degree loss now denoted by $h_1$ to distinguish it
from $h$ in (4). In these parities we have the stronger bound
$$
                \deg I\le 2(d-f-h_1)=(2q-l)D-2h_1            \tag{6}
$$
when $I\ne0$. Indeed this is exactly
[the difference calculation (6)–(7)](a1-pure-reflection.md#reflection)
for even $f,p$. Its estimate only uses the orders at
infinity, without the later condition $f\ge d$.
To spell this out, in the sphere divide by $y$. Then
$\rho/y\to1$, $x/y=O(s^{-p})$ and
$z/(mj y)=O(s^{-2f-p})$, where here $m$ inside the ratio
denotes $10^\delta$. In the word subtract the identity
at $-s$. The constant terms cancel. The difference of
$x/y$ is a multiple of order at least $p$ at infinity
of the difference of $\rho/y$, plus $O(s^{-2f-p})$.
The sphere in turn bounds the difference of $\rho/y$
by $O(s^{-p})$ times the difference of $x/y$ in absolute
value plus $O(s^{-2f-p})$. Thus both differences are
$O(s^{-2f-p})$. Taking the squared difference of the two
null vectors gives (6).

For each of the $2q-l$ simple roots $\theta$ of $H$
modulo two we find $D$ simple roots $s_0$ of (2) satisfying
[condition (10)](a1-pure-displacements.md#reflection).
In fact in the variable $w=s^2$, the reduction at weight
$-2A/D$ is $QJ$ in $T=10^A w^{D/2}$. The intermediate
term has positive weight. The group with $T$ reducing to
$\theta$ thus has $D/2$ members counted with multiplicity,
by scaling the variable and
[reducing the linear factors](a1-pure-inert.md#angular).
The group is stable over an unramified extension containing
the residues. Each member has ramification index at least
$D/2$ since $\gcd(A,D)=1$. As in the
[descent at the constant term](a1-pure-displacements.md#descent)
these are simple roots, and the order of $w$ in its own
field with integral normalization is $-A$, odd.
Also $Q\ne0$ there. Otherwise (2) would give $B^2=-1$,
whereas its valuation is $\beta+1-2v<0$.

By the reflection test $I$ vanishes at these $(2q-l)D$
roots and at zero. By (6) it is zero, and we can divide
the degrees and the loss by two as there. This keeps
$A,q,N,\beta$ unchanged. Repetition gives (5).

<a id="last"></a>

## 5. The final odd equation

Write $F_0=QJ$, of degree $l$, and let $F_e,F_o$ be its
even and odd parts over $\mathbb F_2$. Both are nonzero.
Use $\partial=t^{1-u}d/dt$ and form the Laurent polynomials
$$
 B_1^2=\partial P_0=F_e/C^2,\qquad
 A_1^2=P_0+C\partial P_0=F_o/C .
$$
For a Laurent polynomial $V$ let
$$
                   \mathcal P(V)=\sqrt{\partial(P_0 V)} .
$$
The expression under the root has only even powers and
$\mathcal P$ is additive. We claim (3)–(5) require
$$
           \mathcal P^{h+1}(A_1B_1)=\mathcal P(W_0B_1).       \tag{7}
$$
Indeed in [recursion (5)](a1-pure-binomial.md#recursion)
the two starting indices are $m$ and $m-b=m/2^h$,
with contributions $A_1B_1,W_0B_1$. Subtraction of $2b$
cannot reach a positive index since $2b\ge m$.
Each halving acts by $\mathcal P$ as
$\partial(P_0 V)=(\partial P_0)V+P_0\partial V$.
By (5) the latter index $m/2^h$ is already odd. The
equation there says the two images under $\mathcal P$
coincide, proving (7).

For a nonzero Laurent polynomial $V$ put
$\lambda(V)=\deg V+2u$, using its highest exponent.
The image of $t^a$ under $\mathcal P$ uses precisely
the exponents
$$
          (a+i-2u)/2,\qquad [t^i]F_0\ne0,\qquad a+i
                  \text{ even}.
$$
Thus $\lambda(\mathcal P(V))\le(\lambda(V)+l)/2$
with equality if $\deg V+l$ is even, since the highest
term is then unique. We allow degree $-\infty$ for zero.
As $\deg F_e+\deg F_o\le2l-1$,
$$
 \lambda(A_1B_1)\le l+(u-1)/2,\qquad
 \lambda(\mathcal P^{h+1}(A_1B_1))\le l+(u-1)/2^{h+2}.
$$
For the other side
$$
            \lambda(W_0B_1)=(N+\deg F_e+u/2^h)/2 .
$$
We are free to choose $u$ or $u+D$ in the crossing
ring with the corresponding adjustment to $v'$.
This changes $\deg(W_0B_1)$ by $D/2^{h+1}-2D$, odd
by (5). Choose the parity giving equality in the
highest-term bound for $\mathcal P(W_0B_1)$. We obtain
$$
   \lambda(\mathcal P(W_0B_1))
       = l/2+(N+\deg F_e)/4+u/2^{h+2}
       > l+(u-1)/2^{h+2}
$$
since $N>2l$ by $l<2q$ and $\kappa>0$. This contradicts
(7), completing the proof of (1).
