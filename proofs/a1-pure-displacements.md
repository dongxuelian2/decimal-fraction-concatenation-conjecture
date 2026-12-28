# A1. Reflection at larger pure depths

<a id="result"></a>

## 1. Statement

Let $b_1=b_2=10^e$, $b_3=10^{e+\delta}j$, $(j,10)=1$,
$e\ge1$, $L=e+\mathrm{digits}(j)$ and $\delta=g+v$ with $v\ge2$.
Use the [one-variable reduction](a1-pure-torus.md#rank) and write
$$
 \ell=\lim L/e,\quad \kappa=\lim k/e,\quad
 R=L-\ell(e+1),\qquad Z_0=k-\kappa(e+1).
$$
On its polynomial identities we have
$$
 \boxed{\begin{gathered}
      Z_0\le0,\qquad R\ne1,\\
      R\ge1,\quad R-1+2Z_0<0
        \quad\Longrightarrow\quad
        R\text{ even},\quad v_2(\ell)>0,\quad v_2(\kappa)\ge0 .
 \end{gathered}} \tag{1}
$$
In particular $j$ of two digits gives only finitely many
lifts under [(V)](window-torus.md#scope), even when $g,v,k$
all vary. Indeed then $\ell=1$ and $R=1$. On each fixed
arithmetic ray with such a divisor the assertion is
unconditional, by the [homogeneous reduction](a1-pure-rays.md#result).
More generally the restrictions on identities are unconditional
on prescribed polynomial rays in the range of that reduction.
For arbitrary sequences the reduction uses (V) and the
restrictions hold on a set in the chosen ultrafilter.

We distinguish $v$ from dyadic valuations, written $v_2$ or
denoted by weights. The argument compares the two polynomial
points at opposite signs of the parameter. A dyadic order at
a root shows that their reductions are on the same line of
a degenerate conic.

<a id="positive"></a>

## 2. Nonnegative displacement of the second word

We have $L=2\delta$, $e$ even and $j\equiv11,19\bmod20$
by [the equal-depth conditions](a1.md#a1-k05) and
$j\mid1+10^{e+1}$. For odd $e$ every prime factor of the latter
integer would be $1\bmod4$. The
[limiting conditions](a1-pure-norm.md#result) give
$1\le\ell<2$, $\lim g/e=\ell/2$ and $v=o(e)$.
Also $0<\kappa\le2\ell$ by the
[second-coordinate gap (8)](a1-balanced-windows.md#pure),
since $\log_{10}(b_3 10^{g-k})=L+\delta+g-k+O(1)$.

Use the [odd factorization](a1-pure-inert.md#factor), writing
$$
 \begin{gathered}
 M=10^a s^d=T^q,\quad q=\gcd(a,d),\quad
 T=10^A s^D,\quad A=a/q,\quad D=d/q,\quad l=\ell q,\\
 Q=1+M=J(T)H(T),\quad j=j_0 J(T),\quad
 W=10^R T^l=10^{2v}G^2,\quad B=MGZ .
 \end{gathered}
$$
At the given argument $s=10^b$ the values of $M,W,G,Z$ are
$10^{e+1},10^L,10^g,10^k$, respectively. The coefficient $j_0$
is a dyadic unit. Both $J,H$ are reciprocal integer polynomials
with constant terms one and degrees $l-q,2q-l$. They are
squarefree modulo 2. Here $q\mid e+1$ is odd and
$l\equiv R\bmod2$. We use the Gaussian norm
$$
        \Delta=1+B^2-G^2Q^2-2\cdot10^{-2v} j_0 QJ .
$$

If $Z_0>0$, the [displacement signs](a1-pure-inert.md#signs)
already give $R=1$. Hence it suffices to test $R=1$ and
$Z_0\ge0$. At weight zero on $T$, the norm
$$
    \Delta/G^2=1/G^2+(MZ)^2-Q^2-(j_0/5)T^{-l}QJ
$$
has first term of weight $2v-1\ge1$. Thus the
[first displacement test](a1-pure-next.md#boundary)
still excludes $Z_0=0$ and $Z_0\ge1/2$. In the remaining
interval the [single-square calculation](a1-pure-binomial.md#cofactor)
also applies without change up through $H=1+T^{h_0}$,
$h_0=2q-l$. Indeed $l$ is odd, $D$ even, and all the terms
of weight below one in the displayed norm are the same as in
that calculation. In particular $n=q/h_0$ is an odd integer,
possibly one, and $Z_0=(1-2^{-h})/2$ for some integer $h\ge1$.

The [order test](a1-pure-binomial.md#order) gives
$$
   1+X^{2n-1}+X^{2n}\mid X^{|N_0|}-1,\qquad
   N_0=2^{h+1}(n\kappa-n+1)\ \text{odd}
                \quad\text{over }\mathbb F_2 .
$$
The [opposite-side test](a1-pure-binomial.md#finish)
excludes $h\ge2$, since the weight of $1/(GQ)^2$ there
is now $2v-1+(2+\ell)x>1$ and the rest of that argument
uses only $W=10T^l$ and $2\kappa q\notin\mathbb Z$.
For $h=1$ and $n\ge3$ the same proof uses the bound
$\kappa\le2\ell$ verified above. At $n=1$ the order is
three, so $4\kappa$ is an odd positive multiple of three
at most eight. Thus the only possibility is
$$
                   \ell=1,\qquad \kappa=3/4,\qquad Z_0=1/4 .
                   \tag{3}
$$

<a id="short"></a>

### The two-digit divisor

For all $\ell=R=1$, including negative $Z_0$, the degree of
$J$ is zero and $j=j_0$ has two digits. Among
$11,19,31,39,51,59,71,79,91,99$, the multiples of three are
impossible. The orders of 10 modulo $31,71,79$ are odd
(as is seen by raising to $15,35,13$, respectively).
The [modulo nine test](common.md#c05) excludes $19,91$
since $1+2j\equiv3\bmod9$. For $11$ the constant coefficient
of the polynomial norm $10^{2v}\Delta$ is
$10^{2v}-22\equiv6\bmod9$, also impossible. This leaves $59$.

We record a finite-field test for a rational polynomial norm.
Suppose for $p\equiv3\bmod4$ a $p$-integral polynomial in $s$
has nonzero reduction and is a Gaussian norm over $\mathbb Q(s)$.
Its reduction cannot have an odd-degree irreducible factor
of odd multiplicity. Indeed take a
[Gaussian polynomial factor](a1-pure-reflection.md#odd)
and reduce it modulo $p$. It has minimum coefficient valuation
zero by multiplicativity and inertness. Over $\mathbb F_{p^2}$
an odd-degree irreducible over $\mathbb F_p$ stays irreducible
and is fixed by conjugation, so its order doubles.

In particular for a polynomial in $x=c s^a$ with $a>0$
and $c$ a $p$-unit it suffices to find a simple nonzero root
$\theta$ in an odd-degree finite extension with $\theta/c$ a square.
In that extension $-1$ is a nonsquare, so this quotient has
a $2^{v_2(a)}$-th root there. Taking the remaining odd root
requires at most an extension of odd degree, since an odd-degree
polynomial has a factor of odd degree. Multiplicity after the
substitution is a power of $p$, still odd.

In (3), $M=10z^4$ and $Z=10z^3$ with $z$ a rational monomial
having coefficient a power of 10. Indeed $4\mid d$ and the
integrality of the exponent of 10 in $Z$ gives $a\equiv1\bmod4$.
Now
$$
  10^{2v}\Delta
    =10^{2v}+10^6 z^{18}-100 z^4(1+10 z^4)^2-118(1+10 z^4).
$$
Modulo 11 this polynomial has simple roots $2,-2$, with
derivatives $9,2$, respectively. For any nonzero coefficient
of $z$ one of the two ratios is a square. The test just proved
excludes (3), proving $Z_0\le0$ and $R=1\Rightarrow Z_0<0$.

<a id="crossing"></a>

## 3. Negative displacement and the constant term

Take $R\ge1$ and $R-1+2Z_0<0$. Put
$$
      N=(2+\ell+2\kappa)q,\qquad
      \alpha=(1-R-2Z_0)/N>0.
$$
Give $T$ weight $\alpha$. The polynomial norm
$$
       F=\frac{10^{2v}}2\Delta
        =\frac{10^{2v}}2+\frac{10^{2v}}2 B^2
                          -\frac W2 Q^2-j_0QJ
$$
has weight zero. In fact the $B^2$ term has degree $ND$ in $s$
and weight $R-1+2Z_0+N\alpha=0$. The first term has weight
at least one. Modulo weight one, the last two terms give
the following polynomial in $T$ over $\mathbb F_2$:
$$
         P(T)=QJ+[R=1]\,T^lQ^2 .
$$
For $R\ge2$ this uses $R-1+l\alpha>1$. Let $r$ be its
first odd index with nonzero coefficient. For $\ell>1$
this is the first such index of $H$, since $QJ=HJ^2$,
$\deg H=2q-l<l$ and $H$ is nonconstant and squarefree.
For $\ell=1$ it equals $q$ when $R>1$ and $3q$ when $R=1$.

Write the weight on $s$ as $a'/d'$ in lowest terms.
The coefficient of the $B^2$ term has odd valuation, so $d'$
is even and $b'=ND/d'$ is odd. Choose $a'u'+d'v'=1$ and put
$$
 \pi=2^{v'}s^{u'},\qquad t=\text{reduction of }2^{-a'}s^{d'},
 \qquad E=d'\alpha=d'A+Da',\quad j'=(D-u'E)/d' .
$$
Both $E,j'$ are integers. As in the
[crossing ring](a1-pure-binomial.md#negative), modulo $\pi^{d'}$
we have
$$
 X^2+t^{u'}Y^2+\pi^{d'/2}XY=t^{b'}+P(\pi^E t^{j'}) .
 \tag{4}
$$
The coefficients of $X,Y$ in $\pi$ may be taken Laurent
polynomials in $t$. For every $\theta$ with $\theta^{b'}=1$
over $\overline{\mathbb F}_2$, solve
$$
       \tau(z)^{b'}=P(z\tau(z)^{j'}),\qquad \tau(0)=\theta
$$
coefficient by coefficient using oddness of $b'$. Differentiating
(4) in $t$ and putting $\pi=0$, $t=\theta$ shows
$Y(\theta,0)\ne0$. Substituting $t=\tau(\pi^E)$ and dividing
by $\pi^{d'}Y^2$ gives
$$
 \pi^{-d'}\tau(\pi^E)^{u'}=\zeta^2+\zeta
            \pmod{\overline{\mathbb F}_2[[\pi]]}.
 \tag{5}
$$
For each odd $c>0$ the sum of coefficients at exponents
$-2^i c$ on the left, after taking their respective
$2^i$-th roots, must vanish by telescoping.

In particular $v_2(E)<v_2(d')$. Otherwise every positive
distance $d'-iE$ would be divisible by $2^{v_2(d')}$, so
$d'$ would have no partner with the same odd part.
Since $E=d'A+Da'$ with $a'$ odd, this gives
$$
        v_2(D)=v_2(E)<v_2(d'),\qquad
        v_2(N)=v_2(d')-v_2(D)>0 .
$$
This gives the parity of $N$ needed below. Also
$$
                         r\alpha\ge1/2 . \tag{6}
$$
Indeed at $\theta=1$ the first odd index in $\tau^{u'}$ is
$r$, by the [first odd term argument](a1-pure-binomial.md#negative).
If $rE<d'/2$, then $d'-rE$ is larger than $d'/2$ and has
the least possible dyadic valuation $v_2(E)$ in the support.
It can be neither doubled nor halved in the support, contrary
to (5).

<a id="reflection"></a>

## 4. A common line at the degenerate fibres

Here is a reflection argument that will also be useful
[at the next weight](a1-pure-upper-crossing.md#result).
Use the [primitive polynomial representatives](a1-pure-reflection.md#primitive)
$x,y,z,H_1$ for $a_1,a_2,a_3$ and the integer norm.
Use $P=10^v$, $m=10^\delta$, $h_0=Q/j$, $A_0=Qj$.
Thus $W=m^2=P^2G^2$. By
[the pure identities](a1-pure-rays.md#equation),
$$
 \begin{gathered}
 H_1^2=Wj^2(x^2+y^2)+z^2,\qquad
 U=(H_1-z)/W=P(Bx+y)-h_0H_1 ,\\
 A_0(x^2+y^2)-2P(Bx+y)U+(h_0W+2)U^2=0 .
 \end{gathered}
$$
Put $f=\deg_s G=\deg_s m$, $p=\deg_s Z$, $n=d+f+p$
and let $h\ge0$ be the degree loss from the common
multiplier in that primitive representative. Then
$$
 \begin{aligned}
 \deg x&=d+f-h,&\deg y&=n-h,\\
 \deg z&=2f-h,&\deg H_1&=4f+p-h .
 \end{aligned}                                                \tag{7}
$$
Indeed $\deg j=2f-d$, and $mj y$ has degree
$f+(2f-d)+(d+f+p-h)=4f+p-h$, strictly greater than the
degrees of $mj x$ and $z$. Thus the sphere gives the last
entry and $\deg U=2f+p-h$. In particular $H_1(0)=z(0)\ne0$ and $x(0)y(0)\ne0$.
The field is specialized to rational coefficients throughout.
The following polynomial identity will keep track of the two
lines at a zero of the discriminant:
$$
 \begin{aligned}
    R_1&=A_0x-PBU,&R_2&=A_0 y-PU,\\
    R_1^2+R_2^2&=\mathcal D U^2,&
    \mathcal D&=P^2(1+B^2)-WQ^2-2Qj=P^2\Delta .
 \end{aligned}                                                \tag{8}
$$

Suppose $D$ and $n$ are even. Then $Q,j,B,W$ are even
polynomials. Use a prime to denote evaluation at $-s$,
and form
$$
 I=\frac{H_1H_1'-zz'}{Wj^2}-xx'-yy' .
$$
This is a polynomial by [the pole check](a1-pure-reflection.md#reflection).
In detail, at a root of $j$ the value of $z$ is nonzero
and the same sign in $H_1=\pm z$ occurs at opposite roots,
since each rational irreducible factor of $Q$ is even by
[the odd factorization](a1-pure-inert.md#factor).
Thus $j^2$ divides the numerator there. The factor $W$
at zero is supplied by $H_1-z=WU$. In fact $I(0)=0$
since $H_1(0)=z(0)\ne0$ and
$U(H_1+z)=j^2(x^2+y^2)$. We have
$$
    \deg I\le 2(n-h)\quad\text{if }I\ne0,\qquad
    R_1R_1'+R_2R_2'=-A_0^2 I+\mathcal D UU'.                \tag{9}
$$
The first bound uses (7), since
$2\deg H_1-\deg(Wj^2)=2(4f+p-h)-(6f-2d)=2(n-h)$.
The second identity follows by expansion and the formula for $U$.

At a simple root $s_0\ne0$ of $\mathcal D$ over $\mathbb Q_2$,
suppose the following hold:
$$
              A_0(s_0)\ne0,\qquad
              s_0^2\ \text{has odd normalized integral order
                      in }\mathbb Q_2(s_0^2).                 \tag{10}
$$
Here the normalized integral order gives a uniformizer
order one. Then $I(s_0)=0$. Indeed with $K=\mathbb Q_2(s_0^2)$
we have $s_0^2$ nonsquare even in $K(\mathrm i)$.
If $\mathrm i\notin K$, a square in $K(\mathrm i)$ belonging
to $K$ is a square or the negative of a square in $K$,
both excluded by the odd order. Thus there is an automorphism
over $K(\mathrm i)$ sending $s_0$ to $-s_0$. One of
$R_1\pm\mathrm i R_2$ vanishes at $s_0$ by (8).
The **same sign** vanishes at $-s_0$, so the left side of
(9) vanishes and (10) proves the assertion.

If $I=0$, the two triples are projectively equal over
$\mathbb Q(s)$. Indeed
$(H_1,mj x,mj y,z)$ and $(H_1',mj x',mj y',z')$
are orthogonal null vectors. Normalizing by their first
coordinates gives two unit vectors with scalar product one
in an ordered field. By primitivity the triples are then
proportional by a constant, and evaluation at zero makes
that constant one. In particular $x,y,z,H_1$ are all even.
We may divide all exponents by two whenever the equations
and degree data in (7)–(8) are still used with integral
exponents. The loss $h$ and the degrees in (7) scale in
the same way, and the nonzero constant terms persist.

<a id="descent"></a>

## 5. Descent at the crossing with the constant

Return to the hypotheses of Section 3. At the weight on $s$
used there, the only minimum terms in $\mathcal D$ are its
constant and leading terms. Indeed the $W$ term has strictly
higher weight, $T$ has weight $\alpha>0$, and $j_0$ is
a dyadic unit. The constant has valuation one and the
leading coefficient has even valuation. The leading degree is
$2n=ND$. Since $v_2(N)>0$, if $D$ is even then $n$ is even.

We check (10) for all $2n$ roots when $D$ is even.
Use $w=s^2$. As a polynomial in $w$ the degree is $n$,
and the weight of $w$ is a fraction $a_1/d_1$ in lowest
terms with $a_1$ and $n/d_1$ odd, by the coefficient
valuations. Each root $w_0$ has exactly this weight.
Here and in applying (10) it is useful to give the root
count explicitly. Write $w=2^{a_1/d_1}z_1$ over an algebraic
closure and scale the polynomial to weight zero. Its
reduction is $1+z_1^n$. Group the roots by the residue
of $2^{-a_1}w^{d_1}$, that is, of $z_1^{d_1}$. There
are $n/d_1$ groups of size $d_1$ counted with multiplicity,
since $n/d_1$ is odd. This follows also by reducing the
product of the normalized linear factors, all roots being
units after scaling.

Over an unramified extension containing the indicated
residues, each group is stable. Every member has ramification
index at least $d_1$ by its valuation, so each group is
one orbit of simple roots and the index is exactly $d_1$.
It is then exactly $d_1$ over $\mathbb Q_2$ as well, by
multiplicativity of ramification indices. This proves the
odd order in (10). Moreover $Q$ and $j$ do not vanish
there since $T$ has positive order. Thus $I$ vanishes at
all $2n$ distinct roots of $\mathcal D$, and also at zero.
By (9) it vanishes identically.

In particular $p=\deg y-\deg x$ is even. Since $d,n$
are even so is $f$. We may therefore divide all exponents
by two, replacing the argument $10^b$ by $10^{2b}$.
The integer $q$ is unchanged since it is odd. The slopes
and displacements also keep their original values. The same argument repeats while
$D$ is even. It ends with $D$ odd. Now $lD=2f$ is even,
so $l$ is even and $R$ is even by the parity in Section 2.
Since $N=2q+l+2\kappa q$ has positive dyadic valuation,
$v_2(\kappa)\ge0$. Also $v_2(\ell)>0$ since $q$ is odd.
For $R=1$ we already have $Z_0<0$, so this case is
excluded too. This proves (1).
