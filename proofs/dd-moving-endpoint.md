# DD. Removing the one-third endpoint at dyadic height one

<a id="result"></a>

## 1. Statement

In the [normalized polynomial system](dd-moving-crossings.md#data)
assume $q_I>q_A$ and $h=1$. Then
$$
                 \boxed{\quad 0<\kappa\le7/29 .\quad}          \tag{1}
$$
This removes **all four** [length ratios](dd-moving-roots.md#result)
at $\kappa=1/3$, including both orders at the second crossing.
If the second crossing is paired,
[the list of slopes](dd-moving-list.md#result) now leaves just
$(s_3,\kappa)=(3,1/20),(3,1/44)$.
In the [unpaired case](dd-moving-unpaired.md#result) the
coefficient argument extends to every binomial for which
the specified divisor is coprime to its quotient.
The [half-degree term and power sums](dd-moving-half-degree.md#result)
also rule out every unpaired case with overlap.
The [final paired calculation](dd-moving-final-pair.md#result)
then excludes both remaining rows at this height.

The calculation is unconditional for identities. For arbitrary DD
sequences it retains the [reduction hypotheses](dd-moving-crossings.md#result).
In particular it applies to odd one-digit tails under (V) and
algebraicity of the common divisor over the minimal decimal torus
when the second denominator crosses first. Other slopes and the
opposite order are separate questions.

By the [gap below the endpoint](dd-moving-gap.md#result) it
suffices to exclude $\kappa=1/3$. We calculate one coefficient
of the word at the second crossing. It fixes the odd part of the
leading coefficient of $D$ modulo 4. A Gaussian norm forces the
opposite residue.

<a id="setup"></a>

## 2. Normalization at the second crossing

Suppose $\kappa=1/3$, so $d=3m$, $J=2m$, $\deg D=2m$,
$\deg Y=m$. We use the [endpoint root description](dd-moving-roots.md#roots)
and [all roots of the common divisor](dd-moving-discs.md#result).
Write $v=\nu_\sigma$, $x=2^{-\theta_\sigma}s$. Thus $x$ has
weight zero at $\sigma$ and weight $1/(2m)$ at $\alpha$.
In particular $m\theta_\sigma$ is integral. We work in a finite
extension containing the roots and the required powers of 2.
For polynomials in $x$ the notation $v>j$ means that **every**
coefficient has valuation strictly greater than $j$.
We also use the Gauss valuation on rational functions.

To distinguish the two $X$ degrees at the first crossing, let
$2m\epsilon$ be its number of roots there, $\epsilon=0,1$. Put
$$
 \begin{gathered}
   B=2\delta D,\quad X_0=2^\epsilon X,\quad
   U_0=2^{1-\epsilon}(1+\delta I)/X,\quad
   t=T/(2^{1+\epsilon}\delta),\\
   X_0 U_0=2+B Y,\qquad
   C=(1+TA)/Y=(1+t B X_0)/Y .                               \tag{2}
 \end{gathered}
$$
Here $t$ is a monomial of degree $3m$. By the
[endpoint calculation](dd-moving-roots.md#choices)
$B,X_0,U_0,Y$ are integral for $v$, and
$$
        \bar B=x^{2m},\qquad \bar Y=1+x^m,\qquad
        B_0=2\delta,\qquad Y_0=1 .
$$
Subscripts on $B,Y$ denote coefficients in $x$. The two
possibilities for the other reductions are
$$
\begin{array}{c|c|c|c|c}
   &v(t)&\bar X_0&\bar U_0&\overline{2C}\\ \hline
 \text{unpaired}&0&x^{2m\epsilon}&x^{2m(1-\epsilon)}(1+x^m)&0\\
 \text{paired}&-1&x^{2m\epsilon}(1+x^m)&x^{2m(1-\epsilon)}
                                  &x^{5m+2m\epsilon}
\end{array}                                                     \tag{3}
$$
Each of $X_0,U_0$ has degree equal to the degree of its
reduction. In particular $2C$ is integral in both rows.

Write
$$
                   a=B_{2m},\qquad u=Y_m .
$$
Both are rational dyadic units since $m\theta_\sigma$ is integral.
We will show
$$
                       a+u^2+\delta\equiv0\pmod4 .             \tag{4}
$$

<a id="signs"></a>

## 3. The bounded sign of the sphere

For $\theta<\theta_\sigma$ the weight of $G$ is
$-1+m(\theta-\theta_\sigma)$. Indeed $g,I$ both lead at
their highest degrees. Throughout this interval $F$ has
positive weight. While $\delta I$ leads in $P=1+TA+\delta I$
the [crossing calculation](dd-moving-crossings.md#second)
gives $\nu(f)=\ell$. When $TA$ leads it gives
$\nu(F)=\nu(G)-\nu(L)$, which is constant as both terms have
slope $m$. These assertions extend by continuity at a tie.
At $\sigma$ itself one has $v(F)\ge\ell+h+1\ge4$ by
continuity from above, since $\delta I$ leads just above
$\sigma$ and $\ell\ge2$ by the [cubic bound](dd-moving-cubic.md#result).
In particular $\deg F\le0$ by taking $\theta$ to minus infinity.

Choose a sign so that $N/G\to1$ at infinity, replacing
$(g,G,Z)$ by $(-g,-G,-Z)$ if needed. This preserves the word
and $v_2(Z)\ge1$. Put
$$
        R=Y(N-G),\qquad R'=Y(N+G),\qquad
        R'-R=2g/D,\qquad RR'=Y^2(1+F^2).
$$
The rational function $R$ has degree zero, since
$N+G$ has degree $m$, $1+F^2$ has degree zero and
$\deg Y=m$. Here the leading term of $1+F^2$ cannot cancel
over the reals. For $\theta<\theta_\sigma$ the difference
$2G$ has negative weight and $(N-G)(N+G)$ has weight zero.
Thus $N+G$ has the smaller weight $1+\nu(G)$ throughout,
by the choice at infinity and continuity. It follows that
$R$ has weight zero on this interval. At $\sigma$ both $R,R'$
are units, with
$$
               \bar R=1,\qquad \bar R'=1+x^{2m}.              \tag{5}
$$
Indeed the sum in the residue field is $x^{2m}$ by the top
term of $g$, and the product is $1+x^{2m}$. The reduction of
$R$ has degree zero by its slope on the left. In particular
$c=R(\infty)$ is a rational dyadic unit, using the weight
zero for all sufficiently negative $\theta$.

We need the following precision at $\sigma$, using the expansion
in $x^{-1}$ at infinity.
$$
     R=c+\sum_{i\ge1} r_i x^{-i},\qquad
       v_2(r_i)>1,\qquad v_2(r_i)>2\ \text{for }i\ge2m .       \tag{6}
$$
All finite poles are among the roots of $D X$ since
$H=XYN$ is polynomial and $R=H/X-g/D$. Thus they are integral
in $x$. For such rational functions the Gauss bounds on the
whole function hold coefficientwise at infinity, by division
by a monic denominator with integral coefficients. Conversely
a uniform lower bound on those coefficients bounds the Gauss
valuation from below, by multiplying back. All valuations are
in a common discrete value group.

<a id="inner"></a>

## 4. The poles of $R$ at and inside the first crossing

We first give two elementary facts for a variable of weight zero.

* Suppose $C_1$ is monic and integral, $P_1,Q_1$ integral,
  $v(Q_1)>1$ and $C_1^2\mid P_1^2\pm Q_1^2$. Then the
  remainder $W$ of $P_1$ on division by $C_1$ has weight
  greater than one. Indeed write $P_1=C_1 V+W$.
  Reduction gives $v(W)>0$. If $0<b=v(W)\le1$, divide
  $W^2+2C_1 V W\pm Q_1^2$ by a scalar of weight $2b$ and
  reduce. It must be divisible by $\bar C_1^2$. But some
  residue point has order $j$ in $\bar C_1$ and order $i<j$
  in the normalized reduction of $W$,
  by the degree bound. The square has order $2i$ and the
  possible middle term has order at least $i+j$. This is
  impossible.
* In a fraction $P_1/(C_1 V_1)$ with $C_1$ as above, if
  $V_1$ is integral and $\bar V_1$ coprime to $\bar C_1$,
  taking the part with poles in $C_1$ preserves this
  remainder bound. Its numerator of degree less than
  $\deg C_1$ is obtained modulo $C_1$ by multiplying by
  $V_1^{-1}$. This multiplication preserves integrality,
  since the matrix of multiplication by $V_1$ in the monic
  quotient is invertible after reduction.

Use the variable $2^{-\theta_\alpha}s$. At $\alpha$ we have
$\overline{\delta D}=S^{2m}$ in this variable $S$.
The roots of $X$ at $\alpha$ are disjoint in reduction from
those of $D$. All other roots of $X$ are outside this disc.
By the [polynomial sphere identity](dd-moving-discs.md#setup)
$$
   (\delta D)^2\mid(\delta Xg)^2+(\delta Y f)^2,\qquad
       X^2\mid(\delta DH)^2-(\delta Y f)^2 .
$$
All the displayed bases are integral for this weight and
$\nu_\alpha(\delta Y f)=h+\ell>1$. Apply the two facts
to the monic versions of $\delta D$ and of the factor of
$X$ with roots at $\alpha$, separately. In
$$
                       R=\frac{\delta DH-\delta Xg}{\delta D X}
$$
the other denominator factors after normalization have
coprime reductions at the respective roots. The part of $R$
with these poles has weight greater than one at $\alpha$.
Its coefficient of $x^{-i}$ therefore has valuation
**greater than $1+i/(2m)$** since $x$ has weight $1/(2m)$
there.

<a id="outer"></a>

## 5. Extra poles at the paired crossing

This section is needed only in the second row of (3).
Take a root $\xi$ of $X_0$ which is a unit in $x$.
Give $x-\xi$ increasing weight $\tau>0$ and denote this
valuation by $v_*$. Write $b=v_*(X_0)$. It increases
continuously and strictly from zero to infinity. The weights
of $U_0,B$ stay zero, and $2g/D$ also stays a unit, since
their reductions at $\sigma$ are monomials.
From $X_0U_0=2+BY$ we have
$$
       v_*(Y)=b\ \ (b<1),\qquad v_*(Y)=1\ \ (b>1).
$$
While $0<b<3/2$ we have $v_*(F)\ge v(F)-b>0$.
For small positive $\tau$, $v_*(R)=0$ by (5), since the
constant reduction there is 1 even after cancellation of
common factors. More explicitly, any cancelled factors of
the numerator and denominator have equal orders at the given
residue point, giving equal slopes on the right at $\tau=0$.
Since $R'-R$ is a unit and the product has positive weight,
the same sign remains a unit by continuity. Hence
$$
                   v_*(R')=2\qquad (1<b<3/2).                \tag{7}
$$

About each such $\xi$ choose a closed disc with a rational
weight $\tau$ in this last range. Retain the maximal discs,
which are disjoint. In each disc use a variable of weight zero
by setting $x=\xi+2^\tau S$. The part of $R'$ with poles in
that disc has weight at least 2 by (7). Indeed, after dividing
$R'$ by 4 its denominator can be written as a monic integral
factor for the poles in the disc times an integral polynomial
with constant nonzero reduction for the outside poles, up to
a scalar. The numerator is then integral. Apply the second
fact in Section 4 with the integrality bound.

This part has weight **strictly greater than 2** back at
$\sigma$. In $S$ its numerator degree is smaller than the
monic denominator degree, and the weight of $S$ back at
$\sigma$ is $-\tau<0$. The part is the same for $R$ since
$2g/D$ has no pole in the disc. Summing and using Section 4
proves (6). In particular $v(R-c)>1$.

<a id="lift"></a>

## 6. Controlling the lower coefficients

The word in these variables is
$$
   4(1+TL f)=(B+2C)(R+R')-ZB(R'-R) .                         \tag{8}
$$
We claim
$$
 \begin{gathered}
     v(B-a x^{2m})\ge1,\qquad
     v(Y-1-u x^m)\ge1,\qquad v_2(B_m)>1 .                     \tag{9}
 \end{gathered}
$$
First let $p=\min(1,v(B-a x^{2m}))>0$. For the following
calculation discard all terms of weight **at least** $p$.
In (2) the product $X_0U_0$ then agrees with $x^{2m}Y$.
The factor with monomial reduction in (3) agrees with its
monomial modulo this bound. If it has degree $2m$, use the
unit constant coefficient of the other factor to compare
all coefficients below $2m$. In degree zero the assertion is
immediate. The monomial coefficients are rational units
by the integrality of $m\theta_\sigma$.

In the unpaired case $Y\mid1+t B X_0$. In the paired case
$Y\mid U_0+2tB$, by multiplying the same divisibility by
$U_0$ and using (2). Modulo this bound the respective
multiples of $Y$ therefore agree with
$$
    1+x^{(5+2\epsilon)m},\qquad
    x^{2m(1-\epsilon)}(1+x^{(3+2\epsilon)m}).
$$
The monomial coefficient of $t$ or $2t$, respectively, is
a rational unit. In either binomial the factor $1+x^m$
is coprime after reduction to the remaining quotient, since
the multiplier of $m$ in the exponent is odd. It follows
that $v(Y-1-u x^m)\ge p$. For detail, make $Y$ monic and
divide the given multiple of $Y$ by $1+x^m$ with remainder.
That remainder has weight at least $p$. The quotient is
invertible modulo $Y$ with integral inverse by coprimality
after reduction. Thus $1+x^m$ also has remainder of weight
at least $p$ on division by the monic version of $Y$.
The leading coefficient $u$ is an odd rational unit.

If $p<1$, take (8) modulo terms of weight **strictly
greater** than $p$. By (6) and $R'=Y^2(1+F^2)/R$,
$$
             c(R+R')\equiv c^2+Y^2\equiv x^{2m} .
$$
The term with $Z$ disappears. The coefficients of $2C$ below degree $2m$
have weight at least one, since $2C$ agrees with $2/Y$
in those degrees by (2). Since $TL f$ starts in degree $4m$, comparing
in (8) below degree $4m$ gives $v(B-a x^{2m})>p$,
a contradiction. This proves the first two bounds of (9).

Next (6) allows us to replace $cR,cR'$ by $c^2,Y^2$
modulo terms of weight strictly greater than one.
Multiply (8) by $c$ and compare the coefficient of degree
$3m$ at that precision. In $B Y^2$ the result is
$2au+B_m u^2$, by the bounds just proved. The term
with $Z$ disappears by (5). In $2C(c^2+Y^2)$ use
$$
               (2+2t B X_0)(c^2/Y+Y).
$$
At degree $3m$ the monomial $2t$ can only meet the constant
term of the remaining factors, including $B_0=2\delta$.
The remaining contribution is $-2u^3$ to this precision.
Thus $2au+B_m u^2-2u^3$ has valuation greater than one,
which forces $v_2(B_m)>1$. This proves (9).

<a id="coefficient"></a>

## 7. The coefficient of degree $2m$

We now keep all terms of weight **at most two**. With
$E=R-c$ we have
$$
 \begin{aligned}
     c(R+R')&\equiv c^2+Y^2+(c-Y^2/c)E,\\
     Zc(R'-R)&\equiv Z(Y^2-c^2).
 \end{aligned}                                                 \tag{10}
$$
Here $v(E)>1$, $v(F)\ge4$. The term multiplying $E$ in
the right side of (8) after scaling by $c$ is
$(B+2C)(c-Y^2/c)$. By (9), $c-Y^2/c$ agrees with a unit
times $x^{2m}$ modulo weights at least one. Also $B+2C$
has all coefficients below $2m$ of weight at least one.
Thus at degree $2m$ the error from $E$ disappears. Terms
of its multiplier below $4m$ have weight at least one,
and those of degree $\ge4m$ use only coefficients $r_i$
with $i\ge2m$, of weight greater than two by (6).

The remaining coefficient in (8) is
$$
      [x^{2m}]
      \left(B\big((1+Z)c^2+(1-Z)Y^2\big)
                          +2C(c^2+Y^2)\right).               \tag{11}
$$
For $0<i<2m$ the coefficient of $Y^2$ has valuation at
least two except at $i=m$, where it has valuation one.
This follows by squaring $1+u x^m$ plus a polynomial of
weight at least one. By (9) all intermediate terms in
$B Y^2$ therefore disappear at the required precision.
The two endpoints in the first summand of (11) give
$$
      a\big((1+Z)c^2+1-Z\big)+(1-Z)2\delta u^2
                         \equiv 2a+2\delta ,
$$
since $c^2,u^2\equiv1\bmod8$. The other summand gives
$2u^2$. Indeed at degree $2m$ we use $2(c^2/Y+Y)$ and
$[x^{2m}]\,Y^{-1}\equiv u^2$ modulo terms of weight at
least two. To see the latter, if $V=Y-1-u x^m$ then
$$
       1/Y\equiv (1+u x^m)^{-1}-V(1+u x^m)^{-2}
$$
to that precision as power series, and $V$ has support
strictly between 0 and $m$.

The coefficient on the left of (8) is zero. The rational
number $2a+2\delta+2u^2$ has valuation strictly greater
than two, proving (4).

<a id="finish"></a>

## 8. The conflicting residues

Since $h=1$, the [cubic bound at zero](dd-moving-cubic.md#sum)
gives $v_2(2+\delta)\ge3$. In particular $\delta/2\equiv-1\bmod4$.
Equation (4) instead forces $a\equiv1\bmod4$.

Every irreducible factor of $D$ over $\mathbb Q$ splits over
$\mathbb Q(\mathrm i)$. Indeed modulo that factor the ratio
$Xg/(Y f)$ squares to $-1$, by the sphere and coprimality
of $D$ with $Y f$. Here $Y\mid1+TA$ and $f$ is coprime to
$A=DX$. Taking one conjugate factor for each occurrence,
with constant terms normalized to 1, gives $D$ as a Gaussian
norm. Its leading coefficient in $s$ is a sum of two rational
squares. After removing its power of 2 the odd part is 1
modulo 4, by considering unequal and equal valuations of
the two terms before squaring.

But $a=2\delta\,[s^{2m}]D\cdot2^{2m\theta_\sigma}$.
The last factor is an integral power of 2, so the odd unit
$a$ must be congruent to $\delta/2\equiv-1\bmod4$.
This contradicts (4) and proves (1).

The [finite checks](../checks/dd/endpoint_signs.py) verify the
word identity, the binomial factors and the coefficient
comparisons, including nonzero lower terms and both rows
of (3).
