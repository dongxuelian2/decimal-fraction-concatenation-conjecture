# A1. Finiteness through the fourth larger pure depth

<a id="result"></a>

## 1. Statement

Suppose $b_1=b_2=10^e$, $e\ge1$, $b_3=10^{e+\delta}j$,
$(j,10)=1$. Under [(V)](window-torus.md#scope) there are
only finitely many A1 lifts with
$$
                       g+1\le\delta\le g+4 .                 \tag{1}
$$
The case $\delta=g+1$ is the
[one-step result](a1-pure-split.md#finish). We will exclude
the polynomial identities for $v=\delta-g=2,3,4$.
This also gives unconditional finiteness for these depths
on each [fixed arithmetic ray with prescribed divisor](a1-pure-rays.md#result).
Here the strict ray hypothesis holds in the larger-depth
regime since $2\delta=L$ and $v$ is fixed.
There is no effective cutoff.

Use the [first crossing](a1-pure-first-crossing.md#result),
after descent to odd $D$. In particular
$$
 \begin{gathered}
 d=qD,\quad f=lD/2,\quad p=\kappa d,\quad
 N=2(d+f+p)/D,\quad
 M=T^q,\quad Q=1+M=J(T)H(T),\quad j=j_0 J(T),\\
 W=m^2=10^R T^l,\quad P=10^v,\quad G=m/P,\quad
 B=MGZ,\qquad \mathcal D=P^2(1+B^2)-WQ^2-2j_0QJ .
 \end{gathered}
$$
Here $R$ is even. Let $r$ be the first odd index of $H$
modulo two and $a_*=q/r$. We have
$$
 \begin{gathered}
 a_*\in\{3,5,7,\ldots\},\qquad X=q\alpha_*\ge a_*/2,\qquad
 1+1/a_*\le\ell\le2-2/a_*,\\
 R+\ell X\ge1,\quad
 0\le\omega=R-1+2Z_0+(2+\ell+2\kappa)X\le1 .
 \end{gathered}                                               \tag{2}
$$
If $\omega>0$ we also have $d+p$ even by
[the cross term](a1-pure-first-crossing.md#interval), since
$R<0$ in that case.

<a id="three"></a>

## 2. The divisor of relative index three

We show that
$$
                          a_*=3\quad\Longrightarrow\quad R<0 . \tag{3}
$$
Here $q=3r$, $l=4r$, $J=1+T^r$ by
[the first odd index](a1-pure-first-crossing.md#index).
If $R\ge0$, the first crossing is strictly at $\alpha_B$
and $r\alpha_B\ge1/2$. In $\mathcal D/2$ the term $-WQ^2/2$
has weight $R-1+4r\alpha_B\ge1$. The constant $P^2/2$
also has weight greater than one. Through weights below one,
$QJ$ contributes only $1+T^r$.

Use the [crossing ring](a1-pure-displacements.md#crossing)
for $\mathcal D/2$, which is a norm because 2 is a norm.
Let the weight of $s$ be $a'/d'$ in lowest terms.
The coefficient valuation of the leading monomial is odd,
so $d'$ is even and $b'=ND/d'$ is odd.
Choose $a'u'+d'v'=1$ and put
$$
 \pi=2^{v'}s^{u'},\quad t=\text{reduction of }2^{-a'}s^{d'},
 \qquad E=d'\alpha_B,\qquad j'=(D-u'E)/d' .
$$
Then $E,j'$ are integers, and in characteristic two
modulo $\pi^{d'}$ the norm equation is
$$
     A^2+t^{u'}C^2+\pi^{d'/2}AC=1+t^{b'}+\pi^{rE}t^{rj'} .  \tag{4}
$$
The last term is omitted if $rE\ge d'$. The coefficients
of $A,C$ in $\pi$ are Laurent polynomials in $t$.

For any $\theta$ with $\theta^{b'}=1$ set
$t=\theta(1+\pi^{rE}\theta^{rj'})$. The right side of
(4) vanishes since $2rE\ge d'$ and $b'$ is odd.
Also $C(\theta,0)\ne0$ by differentiating in $t$ before
substitution. Dividing by $\pi^{d'}C^2$ shows that
$$
     \pi^{-d'}\theta^{u'}(1+\pi^{rE}\theta^{rj'})
$$
has the same negative-power part as $\zeta^2+\zeta$ for a
Laurent series $\zeta$. Here $u'$ is odd.
The term at distance $d'$ below zero must have a partner
at distance $d'/2$. Indeed the leading term of $\zeta$ is
at distance $d'/2$, and $rE\ge d'/2$. Thus $rE=d'/2$
and comparing coefficients gives
$$
                       \theta^{u'}=\theta^{2(u'+rj')}.
$$
This holds for all $\theta$, forcing
$b'\mid u'+2rj'=2rD/d'$. But $b'=ND/d'>2rD/d'$.
This proves (3), for every $v\ge2$.

<a id="real"></a>

## 3. A bound at the positive real point

Take the positive parameter with $B=1$.
Writing $M=10^\lambda$ there gives
$$
       \lambda=X+\frac{2v-1-\omega}{2+\ell+2\kappa}.
$$
Indeed $B^2=10^{R-2v+2Z_0}M^{2+\ell+2\kappa}$.
Since $J$ is positive on the positive axis,
$\mathcal D\ge0$ implies $G(1+M)<\sqrt2$.
With $C_0=0.151>\log_{10}\sqrt2$ this yields
$$
       v+C_0>\frac R2+(1+\ell/2)\lambda
          \ \ge\ \frac{R+\ell X}{2}+X+
                    (1+\ell/2)\frac{2v-2}{2+5\ell}.          \tag{5}
$$
We used $\kappa\le2\ell$ and $\omega\le1$.
The fraction $(1+\ell/2)/(2+5\ell)$ is greater than $1/6$.

* If $a_*\ge7$, (5) gives $v+C_0>4+(v-1)/3$,
  impossible for $v\le4$.
* If $a_*=5$, then $6/5\le\ell\le8/5$.
  For $R\le-4$ we have $X\ge5/\ell\ge25/8$, again impossible.
  For $R\ge-2$, the right side of (5) is at least
  $$
      -1+(1+\ell/2)\left(\frac52+\frac{2v-2}{2+5\ell}\right).
  $$
  It increases with $\ell$ on the indicated interval for
  $2\le v\le4$, since the derivative is
  $5/4-4(2v-2)/(2+5\ell)^2$. At $\ell=6/5$ it equals
  $3+(2v-2)/5$, larger than $v+C_0$.
* For $a_*=3$, (3) gives $R\le-2$ and $\ell=4/3$.
  If $R\le-4$ then $X\ge15/4$ is impossible.
  For $R=-2$, $X\ge9/4$ and (5) rules out $v\le3$.
  At $v=4$ the strict first inequality gives $\lambda<3.091$.
  Since $\lambda\ge9/4+6/(10/3+2\kappa)$, this forces
  $\kappa>5/3$.

We are left with
$$
  v=4,\qquad R=-2,\qquad
  d=3t,\quad f=2t,\quad p>5t,\qquad t=rD\ \text{odd}.         \tag{6}
$$
Here $t$ denotes an integer degree, distinct from the residue
variable in Section 2.

<a id="gap"></a>

## 4. A coefficient gap from the second numerator

For the [primitive representatives](a1-pure-displacements.md#reflection)
$x,y,z,H_1$ let $h$ be the common degree loss. Set
$$
  V=H_1-mjy,\qquad U=(z-V)/m,\qquad
  F=QW+j-Pm .
$$
Here $U$ is a polynomial since $H_1-z$ is divisible by $W$.
In this section $U$ has this new meaning.
The gap $V$ has degree $4f-p-h$. Indeed
$$
 V(H_1+mjy)=m^2 j^2 x^2+z^2
$$
has degree $8f-2h$ and the second factor on the left
has degree $4f+p-h$ by $H_1/(mjy)\to1$.
In particular $\deg U\le f-h$ in (6) and
$V(0)=z(0)\ne0$.

The word and sphere now give
$$
  F y=W MZ x+U-(Q/j)m V,\qquad
  2V(jy-U)=m(j^2x^2+U^2).
$$
Eliminating $y$ gives
$$
 \begin{gathered}
     jx\,E+ F U^2+2(mQ-P)VU+2Q V^2=0,\\
                  E=F jx-2m MZ V .
 \end{gathered}                                               \tag{7}
$$
Since $p>2f$, the last three terms in the first line have
degree at most $d+4f-2h$. But $\deg(jx)=3f-h$, so
$$
                \deg E\le d+f-h=5t-h,\qquad
                \operatorname{ord}_0(Fjx-E)=5t+p .            \tag{8}
$$
The order is exact since $V(0)\ne0$.

Write $u=T^r$, a nonzero scalar times $s^t$. Then
$M=u^3$, $j=j_0(1+u)$, $W=10^{-2}u^4$, $m=10^{-1}u^2$
and $Fj$ is a polynomial in $u$.
It follows that $t\mid p$. Indeed $x(0)\ne0$ and
$E/x$ agrees with $Fj$ to order $5t+p>10t$ at zero.
For a $t$-th root of unity $\zeta$, the polynomial
$E(\zeta s)x(s)-E(s)x(\zeta s)$ has degree at most $10t$
and vanishes to higher order. Thus $E/x$ is invariant,
and so is $Fj-E/x$. Its initial order $5t+p$ must
be a multiple of $t$.

If $p=6t$, then $d+p=9t$ is odd, so $\omega=0$ by
Section 1. We would have
$\lambda\ge9/4+7/(10/3+4)>3.091$. Hence $p\ge7t$.
By (8) the coefficients of $Fjx$ at degrees
$6t,7t,\ldots,11t$ are zero.

Set
$$
       A(u)=\frac{100}{j_0}Fj
        =(1+u)\big(u^4+u^7+100j_0(1+u)-10^5u^2\big) .
$$
Write $A_i=[u^i]A$, taking absent coefficients to be zero.
Only degrees divisible by $t$ in $x$ enter the six
vanishing conditions. Express those terms as
$\sum_{j'=0}^5 x_{j'}u^{j'}$. Thus
$$
         (A_{i-j'})_{\ 6\le i\le11,\ 0\le j'\le5}
                       (x_0,\ldots,x_5)^{\mathsf T}=0 .
$$
The matrix is integral at 2 since $j_0$ is a unit.
Reducing $A$ to $(1+u)(u^4+u^7)$ gives
$$
 \begin{pmatrix}
 0&1&1&0&0&0\\
 1&0&1&1&0&0\\
 1&1&0&1&1&0\\
 0&1&1&0&1&1\\
 0&0&1&1&0&1\\
 0&0&0&1&1&0
 \end{pmatrix} .
$$
Its determinant is one modulo 2. Thus the original matrix
is invertible over $\mathbb Q$, contrary to $x_0=x(0)\ne0$.
This excludes (6) and proves (1).
