# A1. The crossing when the first odd index is one third of $q$

<a id="result"></a>

## 1. The exclusion and its scope

Use the [first crossing](a1-pure-first-crossing.md#result) for
the pure equal prefixes with $v=\delta-g\ge2$.
Recall that $q$ is odd and $r$ is the first odd index of $H$
with odd coefficient. We will show
$$
       \boxed{q/r\ne3,\qquad X\ge5/2.}                       \tag{1}
$$
The last implication uses [the divisor property](a1-pure-first-crossing.md#index).
This applies even to moving $v$. As before, the argument
on polynomial identities is unconditional. Obtaining them for
arbitrary sequences uses [(V)](window-torus.md#scope).

We give the reduction here. Two separate calculations complete it.

* At an intermediate weight the
  [second comparison](a1-third-intermediate.md#result)
  rules out one infinite list of rational degree ratios.
* The [calculation modulo three](a1-third-linear.md#result)
  rules out the two remaining ratios, using the word as well
  as the norm.

Suppose $q=3r$. Work after descent to $D$ odd and use
$$
 \begin{gathered}
 t=rD,\quad U=T^r,\quad M=U^3,\quad Q=1+U^3,\quad
 j=j_0(1+U),\quad H=1-U+U^2,\\
 W=m^2=10^R U^4,\quad P=10^v,\quad G=m/P,\quad B=MGZ,\\
 d=3t,\quad f=2t,\quad p=\deg Z>0,\quad b=3t+p,\quad
                      n=5t+p=\deg B .
 \end{gathered}
$$
Here $t$ is odd, and $R$ is negative even by
[the nonnegative displacement exclusion](a1-pure-four.md#three).
Write $\eta=r\alpha_*$ for the weight of $U$ at the first crossing.
Set
$$
 \begin{aligned}
 A&=1-R\ge3,\qquad w=4\eta-A,\qquad
 \omega=2n\eta/t+2Z_0-A,\\
 F&=\mathcal D/2=P^2/2+(PB)^2/2-(W/2)Q^2-j_0Q(1+U).
 \end{aligned}
$$
Then $F$ is a Gaussian norm,
$\min(w,\omega)=0$, $0\le\omega\le1$, and $\eta\ge A/4$.
If $\omega>0$, [the intermediate cross term](a1-pure-first-crossing.md#interval)
forces $b$ even.

We will use
$$
          p\le5t\quad\text{or}\quad p=6t .                  \tag{2}
$$
Indeed when $p>5t$ the
[coefficient gap](a1-pure-four.md#gap) gives $t\mid p$ and
excludes $p\ge7t$. The same calculation works at every
negative even $R$ and every $v\ge2$. In its last matrix,
replace $100F_{\rm gap}j/j_0$ by
$10^{-R}F_{\rm gap}j/j_0$, where $F_{\rm gap}=QW+j-Pm$.
The resulting polynomial is
$$
 (1+U)\big(U^4+U^7+10^{-R}j_0(1+U)-10^{v-R/2}U^2\big),
$$
with exactly the same reduction. No use is made here of
the real estimate for $p=6t$ in that proof.
In particular $\omega>0$ implies $p\le5t$ since $9t$ is odd.

<a id="local"></a>

## 2. A cancellation rule for one perturbation

In $\overline{\mathbb F}_2((\pi))$ call two series equivalent if
their difference is $\zeta^2+\zeta$ up to an integral series.
A series equivalent to zero must pass the
[negative-power test](a1-pure-displacements.md#crossing).
For every odd part, the sum of the coefficients at distances
$2^i$ times that odd part below zero, after taking the respective
$2^i$-th roots, is zero. In particular each nonzero coefficient
at a negative power needs a partner with the same odd part.

Suppose $g$ is odd and positive, $C,L$ are positive integers
and $a,h$ are integers. For every $\theta^g=1$ take the solution
$$
       \tau^g=1+\pi^C\tau^h,\qquad \tau(0)=\theta .
$$
It is a series in $\pi^C$ by successive lifting.
If $\pi^{-L}\tau^a$ is equivalent to zero for every $\theta$,
write $j'=\min(v_2(L),v_2(a))$ with $v_2(0)=+\infty$. Then
$$
       \boxed{ C=L/2^{j'+1},\qquad
                          g\mid a/2^{j'}+2h .}               \tag{3}
$$
Indeed a square is equivalent to its square root in this test.
Remove the common power $2^{j'}$ and denote the new exponents
by $L',a'$. The support has distances $L'-iC$.
We must have $v_2(C)<v_2(L')$, since otherwise $L'$ is alone
in its chain. Thus $a'$ is odd. If $C<L'/2$, the coefficient
at $L'-C$ is nonzero since
$\tau=\theta(1+\pi^C\theta^h+\cdots)$. This distance has the
smallest possible dyadic valuation in the support and exceeds
$L'/2$, so it has no partner. Hence $C\ge L'/2$.
The leading coefficient can now only be paired if $C=L'/2$,
in which case $\theta^{a'}=\theta^{2(a'+h)}$ for every
$\theta$. This proves (3).

### The ring at the first crossing

Write the weight of $s$ as $a'/d'$ in lowest terms. Since
the coefficient of either nonconstant term at weight zero
has odd valuation and its degree is even, $d'$ is even.
Choose $a'u+d'v'=1$. In the
[crossing ring](a1-pure-displacements.md#crossing) put
$$
 \pi=2^{v'}s^u,\qquad z=\text{reduction of }2^{-a'}s^{d'},
 \quad C_W=d'w,\quad C_B=d'\omega,\quad E=d'\eta .
$$
The integers $u,E$ are odd, the latter because
$E=d'v_2(\mathrm{lc}(U))+ta'$ and $t$ is odd.
The monomials for $W/2,(PB)^2/2$ have images
$$
       \pi^{C_W}z^{h_W},\quad \pi^{C_B}z^{h_B},
       \qquad h_W=(4t-uC_W)/d',\quad h_B=(2n-uC_B)/d' .
$$
These exponent formulas refer to the formal monomials even
when a term disappears modulo $\pi^{d'}$. Both $C_W,C_B$
are even and $h_W,h_B$ are odd, by the coefficient valuations
and $a'u+d'v'=1$. The norm equation modulo $\pi^{d'}$ is
$$
 \mathcal X^2+z^u\mathcal Y^2+\pi^{d'/2}\mathcal X\mathcal Y
    =1+\pi^{C_W}z^{h_W}+\pi^{C_B}z^{h_B}
                         +\pi^E z^{(t-uE)/d'} .              \tag{4}
$$
Here $3\eta>1$ and the mixed term in $Q^2$ also disappears.
The coefficients on the left are Laurent polynomials in $z$.

At $\pi=0$ the right side is $1+z^g$ or
$1+z^{h_W}+z^{h_B}$, with simple nonzero roots. In the
second case $z$ times the derivative is one at each root.
Lift any such root to a series $z=\tau(\pi)$ annihilating
the right side. By differentiation before substitution
$\mathcal Y$ is a unit there. Division by $\pi^{d'}\mathcal Y^2$
gives
$$
                         \pi^{-d'}\tau^u\sim0                 \tag{5}
$$
in the equivalence of this section. Only terms of $\tau$
below order $d'$ enter this test. In particular at a tie
there can be no solution, since all positive orders in
$\tau$ are at least $E>d'/2$.

<a id="large"></a>

## 3. The last possible displacement

If $\eta\ge1$, the term at $E$ drops out of (4).
By (3) with $L=d'$, $a=u$, the positive one of $C_W,C_B$
must equal $d'/2$.

If $w>0$ then $g=2n/d'$ divides
$u+2h_W=8t/d'$, impossible since $n>5t$.
If $\omega>0$ then $g=4t/d'$ is odd, so $v_2(d')=2$.
But $C_B$ is divisible by four since $n$ is even and
$uC_B=2n-d'h_B$. This contradicts $C_B=d'/2$.

Hence $\eta<1$, so $A=3$ and
$$
                       R=-2,\qquad 3/4\le\eta<1 .             \tag{6}
$$

<a id="fourth"></a>

## 4. Removing a fourth power

Suppose $\omega<1$. In (5) divide the right side of (4)
after substitution by the formal monomial for 2, namely
$\pi^{d'}\tau^{-u}$. The terms from $W/2$ and $U$
become the fourth power and the first power of the same
monomial, the one for $U/2$. Indeed $W=10^{-2}U^4$
and odd units reduce to one. Their sum is equivalent to
zero. The term from $(PB)^2/2$ becomes a square.
Consequently (5) implies
$$
       \pi^{-L}\tau^a\sim0,\qquad
       L=(d'-C_B)/2>0,\qquad a=(u+h_B)/2 .                  \tag{7}
$$
This only uses negative powers, so the omitted terms of
weight at least one in (4) do not affect it.
Now $L\le d'/2<E$. Hence in lifting the root to test (7)
we can ignore the term at $E$ altogether. The other terms
have exactly the shape of (3).

### If $w>0$

Then $C_B=0$, $g=h_B=2n/d'$. Put $k'=j'+4$ with $j'$
from (3). That test gives
$$
 C_W=d'/2^{j'+2},\qquad g\mid (u+g)/2^{j'+1}+2h_W .
$$
Since $4E=C_W+3d'$ and $E$ is odd, $v_2(d')=k'$.
Substitute $h_W=(4t-uC_W)/d'$ in the divisibility to get
$$
              \frac{1+2^{k'}t/(2n)}{2^{k'-3}}\in\mathbb Z .
$$
Thus $2^{k'}t/(2n)$ is an integer less than $2^{k'}/10$
and at least $2^{k'-3}-1$. This is impossible for $k'\ge6$.
At $k'=4,5$ the possible integers are respectively 1 and 3.
We are left with $n/t=8$ or $16/3$.

### If $0<\omega<1$

Now $g=h_W=4t/d'$. Put $k'=j'+2\ge2$, $H_0=1+2^{k'}$.
The test gives
$$
        C_B=d'/H_0,\qquad g\mid (u+H_0 h_B)/2^{k'-1}.
$$
The integer on the right is odd since $a/2^{j'}$ in
(3) is odd. Substitution of $h_B$ therefore gives
$$
       \omega=1/H_0,\qquad
       z_0=\frac{H_0 n}{2^{k'} t}\ \text{odd integral}.       \tag{8}
$$
Here $z_0\ge7$ since $n/t>5$. Also $H_0\mid t$. In fact
$t Z_0$ is integral by $Z_0=k-(p/t)(e+1)/3$, and
$t\omega=2tZ_0+3b/2$ is integral since $b$ is even.
The [second comparison](a1-third-intermediate.md#result)
excludes every case (8).

<a id="one"></a>

## 5. The endpoint $\omega=1$

At this endpoint $Z_0=2-3n/(4t)$, hence $4\mid n$.
We show that $t\mid n$ as well. Choose an irrational
weight for $U$ sufficiently close to $3/4$ from below.
Write
$$
 c_0=2j_0/(WH),\qquad V_0=(MZ/Q)^2,\qquad
 \mathcal D/(PGQ)^2=-(1+c_0)\left(1-\frac{V_0}{1+c_0}\right)
                                  +\frac{1}{(GQ)^2}.
$$
The weights of $c_0,V_0,1/(GQ)^2$ are respectively
positive, greater than $1/2$, and greater than one.
The expansion of $c_0$ in $U$ has no nonnegative exponent
through weight one, since $1-R=3$. Every exponent of
$V_0/(1+c_0)$ in $s$ lies in $2b+t\mathbb Z$.
If $t\nmid n$ this excludes zero, since $t$ is odd and
$b=n-2t$. Split this last series into positive and negative
powers, both of weight greater than $1/2$. Their product is
negligible through weight one. As in the
[opposite-side calculation](a1-pure-binomial.md#finish),
the [one-sided norm test](window-dyadic-norm.md#split)
would give the impossible constant factor $-1$.
Thus $t\mid n$. Now $5<n/t\le10$ by (2) and the only
multiple of four is 8.

This leaves exactly the two tests $n/t=8,16/3$.
The [linear argument](a1-third-linear.md#result) excludes
both, proving (1).
