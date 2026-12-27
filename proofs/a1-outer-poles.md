# A1. The poles of the two signs when the first denominator is small

<a id="result"></a>

## 1. Data at the small end

Continue the [outer ratio argument](a1-outer-weights.md#result)
under [(V)](window-torus.md#scope), now with $r=0$.
We use the same degree units and the same equations
(2), (3) there. We prove that a sequence with
$\mathfrak r(r_1/r_3)=o(m_1+m_2)$ requires
$$
                            n=s=a\le d                         \tag{1}
$$
using also the [equal degrees argument](a1-outer-cyclotomic.md#result).
In the original notation this means $m_1=o(m_2)$,
$n_3=m_2+o(m_2)$ and $g\ge m_2-o(m_2)$.
The [coefficient comparison](#last) below rules out (1)
and completes the proof of the prime support bound.

Here $a=s$, $k\ge0$, and
$$
 \begin{gathered}
 A=A_0t^a,\quad D=D_0t^jP,\quad P(0)=1,\quad P\mid 1+A,\quad
 \deg P=a-j,\quad j=n,\qquad h=2d,\\
 Q=1+A+D,\quad U=1+LAR,\quad E=D/G,\quad Z=1+R^2,\qquad
 QH=U+ET,\quad H^2-T^2=Z,\\
 W=QT-EH,\qquad W^2=U^2-ZQ^2+ZE^2 .                          \tag{2}
 \end{gathered}
$$
The positive ratio $u$ of the leading coefficients of
$D,A$ is at most 1, by $D/A=b_2/(10^{m_2}b_1)<1$.
Indeed a strictly larger leading ratio would exceed 1 by
at least a quantity of small logarithmic height, whereas
the lower terms have strictly smaller size exponent.

The orders of $b_2/b_1,b_3/b_1$ are $j,j+d$. In particular
the last numerator $z$ is a dyadic unit, so $x/z$, a
monomial of weight $d-j$ in these units, has nonnegative
order. This proves $j\le d$. If $j>0$ then $y$ too is
a dyadic unit. Consequently $10^{n_3}y/z$ has order $j$
and $T=G(10^{n_3}y/z)/D$ has order $d$ at zero.
When $j=0$, $T,H$ are regular there since $E$ has a pole:
a pole of either $T,H$ would force equal pole orders.
In this case $P=1+A$ and the common pole bound $PC$
from [the preceding note](a1-outer-weights.md#result)
has $C=1$. Thus $H$ has no positive poles and is positive
at zero by the sphere and its positive sign at infinity.

Suppose $j<a$. In both cases we have
$$
              H(0)=1,\quad T=G+\text{higher terms},\qquad
                         \operatorname{ord}_0(H-1)=2d .       \tag{3}
$$
For $j>0$ the word gives $H(0)=1$, and the sphere gives
the order of $H-1$. Now $QH-U$ has first term $D_0t^j$
since $j<\min(a,2d)$. This gives $T/G=1$ at zero.
For $j=0$ the pole of $E$ forces $T(0)=0$, so $H(0)=1$,
and $QH-U$ has constant term $D_0$. Again (3) follows.

Use
$$
     J=(1+A)/P,\qquad K=J+D_0t^j,\qquad E'=D_0t^j/G.
$$
Then $Q=PK$, $E=PE'$. At every root of $P$, $T$ has
a pole of at least its multiplicity. This follows from
$T=G(10^{n_3}y/z)/D$ and
[corresponding coprimality](word-specialization.md#zero)
in the full divided torus. As before this valuation
statement descends to the single variable. All these
polynomial data are specialized to rational coefficients
preserving degrees, coprimalities and inequalities.

<a id="reduction"></a>

## 2. Leading terms of the same degree

Keep the [weight notation](a1-outer-weights.md#weights)
$\alpha,\beta,x,l,p$ for $A,D,R,L,G$, respectively.
Write
$$
 \eta=p(q_A),\qquad \beta(q_A)=v_2(u),\qquad
 x=2p-e,\quad e=-v_2(R_0/G_0^2)\in\mathbb Z .
$$
We show first that
$$
          \beta(q_A)=0,\qquad (j>0\ \Longrightarrow\
                   \eta\ge0),                                \tag{4}
$$
where the equality $\beta(q_A)=0$ holds also for $j=0$.

If $\beta(q_A)\ne0$ then $vQ=\min(0,\alpha,\beta)$
even though $a=s$. For $j=0$ this uses $D=u(1+A)$.
The [argument at $q_G$](a1-outer-weights.md#weights)
therefore applies through (5) there. In particular at the
zero $q_c$ of $l+\alpha+x$ we have $\alpha,\beta,x\ge0$
and $p<0$. If $\beta(q_A)<0$, this already excludes $j=0$.
For $j>0$ we then have $\alpha>\beta$ throughout $q>q_c$,
so [the second weight](a1-outer-weights.md#second)
gives a contradiction since $j<h$.

Suppose $\beta(q_A)>0$. If $q_c>q_A$ then $vH$ has an
increase of slope $a$ at $q_A$ since $vQ=\min(0,\alpha)$.
Concavity of $v(PCH)$ and $\deg PC\le a$ imply that
all the slope drop of $v(PC)$ occurs at $q_A$.
Hence at $q_G>q_c$ the initial term of $PC$ is constant.
By (3), $vT\le p=0$ there. But $x>0$ and $\alpha,\beta>0$
there, so the word gives $\bar w_3=1$ and the sphere gives
$\bar w_2=0$, a contradiction. Thus $q_c=q_A$.
Here $k>0$ since $l(q_c)\le0$ and $l(q_G)>0$.
The [reciprocal calculation](a1-outer-weights.md#palindrome)
applies unchanged: $x(q_c)>0$, $h+k=a$ and $a/b$ is odd,
where $b$ is the denominator of $q_A$.
For $j>0$ this again gives the contradiction at
[the second weight](a1-outer-weights.md#second).

For $j=0$, $P=1+A$ and $C=1$. The two signs
$F_\pm=H\pm T$ have product $Z$. At $q_A$ both have
reduction 1 since $\bar H+\bar T=1$ by the sphere and
$H,T$ have nonnegative weights. More explicitly, (5)
of the preceding note gives $vH=0$ and $vT\ge0$ follows.
All roots of $Z$ have valuation strictly below $q_A$,
and all roots of $P$ have valuation $q_A$. Each root
of $P$ is a simple pole of exactly one sign and a simple
zero of the other. Thus writing
$$
                 F_\pm=Z_\pm P_\mp/P_\pm,\qquad
          Z_+Z_-=Z,\qquad P_+P_-=P
$$
with constant terms 1, we get $\bar P_+=\bar P_-$ since
$\bar Z_\pm=1$. The reductions of $P_\pm$ lie in the
true lattice $\mathbb F_2[\xi^b]$. This makes $1+\xi^a$
a square in that ring, impossible.

Finally if $j>0$, $\beta(q_A)=0$ and $\eta<0$, we still
have $vQ=0$ for $q\ge q_A$ since $Q$ has constant 1.
Immediately below $q_G$ we have $l>0$, $x\ge0$ as before.
At the larger of $q_A,q_c$ we have $\alpha,\beta,x\ge0$
and $p<0$, since $vE>0$ and $vU=vQ=0$ there.
Above that weight $\alpha>\beta$, so the same second
weight test applies. This proves (4).

<a id="poles"></a>

## 3. Pole orders at the weight of $1+A$

Here are two facts on rational factors of $1+A$.

* With constant term 1 they are reciprocal after the change
  $s=A_0^{1/a}t$, since the roots have modulus 1. Their
  coefficients in $s$ are real algebraic integers in a
  cyclotomic field. Each nonzero coefficient has rational
  $a$-th power. Since all conjugates are real (complex
  conjugation commutes with every automorphism of a
  cyclotomic field), its square is rational, hence an
  integer. In particular its dyadic valuation is a
  half-integer. Equivalently every term of the rational
  factor in $t$ has weight in $\tfrac12\mathbb Z_{\ge0}$
  at $q_A$. This applies to a difference of two such
  factors as well, using the same rescaling of each index.
* Reduction at this weight retains both extreme terms.
  For two factors of the same degree their quotient is
  invariant under $s\mapsto1/s$. If their difference is
  nonzero, its terms at complementary indices have equal
  weights. Consequently the initial form of their quotient
  minus 1 is invariant under $\xi\mapsto1/\xi$ and vanishes
  at zero and infinity.

Suppose now that
$$
                         \eta>0,\qquad x(q_A)>0 .             \tag{5}
$$
At $q_A$ we have $l>0$, $\bar U=1$ and $vE=-\eta$.
The word gives $v(w_2)>0$, so the sphere gives $\bar w_3=1$.
Hence $\bar H=1$, and $T$ has weight $\eta$ with initial form
$$
         f=\xi^d+\frac{\xi^{d+c}}{\bar P},\qquad c=a-j>0 .    \tag{6}
$$
Indeed $T=(QH-U)/E$ and the reduction of $Q-1$ is
$\xi^a+\xi^j\bar P$. In particular $f$ has a nonconstant
denominator even after cancellation.

Every pole of either sign $F_\pm=H\pm T$ away from zero
and infinity lies on $P$ or $K\mp E'$, by
$$
        P\big((K-E')F_++(K+E')F_-\big)=2U .
$$
Neither $K-E'$ nor $K+E'$ has any root of valuation at
least $q_A$. Indeed $E'$ has weight $-\eta$ at $q_A$,
nonpositive slope and strictly dominates $K$ for
$q\ge q_A$. Also $Z$ has all roots strictly below $q_A$.
At a root of $P$ the pole is simple and occurs in just
one sign by the last display, the product $Z$ and the
pole property of Section 1. Factor the signs over the
rationals as
$$
           F_+=Y_+ V,\quad F_-=Y_-/V,\qquad
           V=P_-/P_+,\qquad P_+P_-=P
$$
with constant terms 1. All finite zeros and poles of
$Y_\pm$ have valuations below $q_A$. Thus $\bar Y_\pm=1$
and the initial form of any nonzero difference of these
two rational functions is polynomial at this weight.
Here and throughout, root valuations may be taken in a
splitting field. Equivalently these assertions follow by
factoring the polynomials and using additivity of their
Gauss weights.

Since both signs reduce to 1 we have $\bar V=1$, hence
$\deg P_+=\deg P_-$ and $\lambda=v(V-1)$ is a positive
half-integer by the two facts above. Let $B$ be the
initial form of $V-1$. It is nonzero, proper and reciprocal.
Use
$$
       2T=(Y_+-Y_-)V+Y_-(V-1)(V+1)/V.                        \tag{7}
$$
If $\lambda=1/2$ the second term has weight 1 with
initial form $B^2$. This cannot cancel against a polynomial
and $v(2T)>1$. Hence $\lambda\ge1$. Now the second term
has weight at least 2, so (6), (7) exclude $0<\eta<1$.
For $\eta=1$ they give
$$
             f=\text{a polynomial}+B^2+B                     \tag{8}
$$
when $\lambda=1$, while $\lambda>1$ is impossible by (6).
In particular $f(\xi)+f(1/\xi)$ is Laurent. By (6) and
reciprocity of $\bar P$, this requires
$$
           \bar P\mid 1+\xi^{2d+c},\qquad
           \bar P\mid 1+\xi^{a},\qquad c\le 2d-j .           \tag{9}
$$
The last bound uses $2d+c-a=2d-j>0$.

We finish the analysis under (5) when $x(q_A)\ge1$.

If $\eta>1$ and $x(q_A)=1$, apply the
[first square rule](a1-outer-weights.md#weights) to
$(W/E)^2=1+R^2+(U^2-ZQ^2)/E^2$.
Only $\xi^{2h}$ occurs after subtracting 1 and dividing
by 4, impossible. If $\eta>1$ and $x(q_A)>1$, approximate
$\sqrt{1+R^2}$ by a polynomial $B_0$ with
$v(B_0^2-Z)>2\eta$. Indeed the terms of the binomial
series have weights tending to infinity by
$v_2\binom{1/2}{i}\ge1-2i$ for $i\ge1$, using
$v_2(i!)\le i-1$. Thus $B_0$ is a unit with reduction 1.
The product
$$
                   (W/E-B_0)(W/E+B_0)
$$
has weight $2\eta$ and initial form $f^2$ by (6).
One sign has weight 1 with initial form 1, by their
difference, and the other has weight $2\eta-1$.
But $W$ is Laurent by (2), since its square is.
Thus each initial denominator away from zero divides
$\bar P$, whereas $f^2$ requires $\bar P^2$.

Suppose $\eta=1$ and $x(q_A)\ge1$. The same square rule
now gives a rational solution to
$$
              Y^2+Y=f+[x(q_A)=1]\xi^h                       \tag{10}
$$
since squaring does not change the class modulo functions
of the form $B^2+B$. If $x(q_A)=1$ add $\xi^d$ to $Y$
to remove both pure monomials on the right.
The result has right side $\xi^{d+c}/\bar P$.
The denominator of the reduced solution has square
$\bar P$ up to a scalar, by pole orders. Its numerator
has degree at most $(d+c)/2$ by the order at infinity.
We may choose value zero at zero by adding 1 if needed,
so that numerator must vanish to order $d+c$, impossible.

For $x(q_A)>1$ the same numerator bound holds for (10).
The solution vanishing at zero starts at index $d$,
so $c\ge d$. If $c<2d$ we have
$Y\equiv\xi^d\bmod \xi^{2d}$ by (6) and (10).
Thus its numerator $Y\sqrt{\bar P}$ has a nonzero
coefficient at index $d+c/2<2d$, exceeding its degree
bound. By (9) this leaves only $j=0,c=2d$.
Here $\bar P=1+\xi^{2d}$ and $f=\xi^d/(1+\xi^{2d})$
vanishes at zero and infinity. In (8) the polynomial must
therefore vanish. But the two solutions to $B^2+B=f$ are
$\xi^d/(1+\xi^d)$ and $1/(1+\xi^d)$, neither vanishing
at both ends. This completes the exclusion under (5)
for $x(q_A)\ge1$.

<a id="crossings"></a>

## 4. Two successive square tests

We can leave aside $j=d,\eta=0$ for the
[equal degrees proof](a1-outer-cyclotomic.md#result).
If $\eta\ge1$ and $x(q_A)<1$, take $q>q_A$ with $x=1$.
Then $p>1$, $\beta=j(q-q_A)\le p-\eta$ and
$\alpha>\beta$. We have $vU=vQ=0$ or $vQ>0$,
and $vE=\beta-p\le-1$. In the equality case $vE=-1$
with $\eta\ge1$ we have $j=d>0$ and $\bar Q=\bar U=1$.
Thus $(U^2-ZQ^2)/E^2$ has weight strictly above 2,
and the square rule on $(W/E)^2$ gives just $\xi^{2h}$,
impossible. Section 3 has handled $\eta\ge1$ otherwise.

Let $\eta<1$. Use $p$ itself as the increasing weight
parameter. For $p>\eta$,
$$
 \alpha=\frac{a}{d}(p-\eta),\qquad
 \beta=\frac{j}{d}(p-\eta),\qquad \alpha>\beta .
$$
For $p\ge1$ we have $\beta<p$, by (4) and the case
left aside. Choose
$$
                    p=\max(1,(1+e)/2).
$$
Here $x\ge1$, $l>0$. In
$$
 (W/E)^2=1+R^2+(U^2-ZQ^2)/E^2
$$
the square rule gets a contribution $\xi^{2h}$ if $x=1$,
and $\xi^{2d}$ if $p=1$. There are no others. Indeed
$U-1$ has weight greater than 1 and $\beta-p<0$.
In $Q^2-1$, the term $D^2$ gives weight $2p$
after division by $E^2$, the linear term $2D$ gives
$1+2p-\beta>2$, and the other terms are higher.
A single monomial is impossible. Thus
$$
                           x=2p-1.                            \tag{11}
$$

For $\eta=0$ and $0<j<d$, return to $q_A$.
We have $x=-1$, $l>0$, $\bar w_3=0$ and
$\bar w_2=\bar Q/\bar E=\xi^{d-j}\bar K$
by the word, with $\bar K(0)=1$.
The [second rule](a1-outer-weights.md#weights) applied at
this rational weight says that $\bar w_2+\bar w_2^2$
has zero even part in the true lattice. This is impossible
by its highest term.

For $0\le\eta<1/2$ and $j=0$, $Q=(1+u)P$ has strictly positive
weight at $q_A$. Thus $\bar w_2=0$ there as well as
$\bar w_3=0$, and $\bar w_1=1$. Both $F_\pm/R$ reduce
to 1. All roots of $Z$ have valuation strictly above
$q_A$ since $x(q_A)<0$. The pole factorization at
the end of Section 2 again applies, with $C=1$.
Now each $Z_\pm$ has just its top term initial, while
$P_\mp/P_\pm$ has weight zero. Thus $vZ_\pm=x(q_A)$ forces
$\deg Z_\pm=h$, by the common root valuation of $Z$.
Comparing the initial forms gives $\bar P_+=\bar P_-$,
so the two degrees are equal. The real leading coefficients
of $P_+,P_-$ are then equal by reciprocity. Those of
$Z_+,Z_-$ are equal for the same reason after scaling
$R$ to $t^h$. Thus $T=(F_+-F_-)/2$ has degree less
than $h$, contradicting $\deg T=h+k$.

Section 3 excludes $1/2<\eta<1$ by (11) and (5).
Take first $j>0$, so $0<\eta\le1/2$. Choose $1/2<p<1$ so that
$$
                   \min(3p-1-\beta,\ p+\alpha-\beta)=1 .
                                                                    \tag{12}
$$
Both terms increase strictly, the first is below 1 at
$p=1/2$, and both exceed 1 at $p=1$.
Here $l>0$, $x>0$ and $2p-\beta\ge2-p>1$.
This time subtract $(1+R)^2$:
$$
 \begin{aligned}
 (W/E)^2-(1+R)^2
    ={}&-2R-G^2-(A/E)^2-(RQ/E)^2\\
       &+\big(U^2-1-2(A+D)-2AD\big)/E^2 .                  \tag{13}
 \end{aligned}
$$
The sum $2R+G^2$ has weight at least $2p+1>2$ by (11).
The last line has weight greater than 2, using
$2p-\beta>1$, $v(U-1)=l+\alpha+x$ and $x+p-\beta\ge1$.
We can replace $Q$ by 1 in the fourth term at weight 2
when $j>0$ since $\beta>0$.

Divide by $(1+R)^2$ in (13), i.e. use the square rule on
$W/(E(1+R))$. A strict minimum in (12) gives a single
monomial with positive exponent, impossible. In a tie,
$\alpha=x$. If $a\ne h$ the two contributions have indices
$2(a+d-j)$ and $2(3d-j)$ and their ratio or its inverse
must be a power of two. But
$$
        (a-h)(q-q_A)=2\eta-1 ,
$$
so $a<h$. As $a>j$, the only possible ratio is 2,
giving $2a=d+j$. Substituting
$q-q_A=1/(3a-2j)$ from the tie into
$p+\alpha-\beta=1$ gives
$\eta=(2a-d-j)/(3a-2j)=0$, impossible.

Thus $a=h,\ \eta=1/2$. Take instead $p=2/3$.
Here $\alpha=x=1/3$ and $0<\beta\le1/6$.
Use (13) again. In expanding $A^2+R^2 Q^2$,
$A^2+R^2$ has weight at least $1+2x$ since $A/R$
is a rational dyadic unit. The only contribution of
weight $2+2vE=2x+2\beta$ before division by $E^2$
is $R^2D^2$. Indeed $1+\beta>2x+2\beta$,
$v(U-1)=l+2x$ with $l>0$ and
$v((2R+G^2)E^2)\ge1+2\beta$.
This gives just the monomial of index $2(h+d)$,
a contradiction.

For $j=0,\eta=1/2$ use (13) at $p+\alpha=1$ with
$1/2<p<1$. Here $\beta=0$ and $vQ=v_2(1+u)\ge1$.
Only $(A/E)^2$ contributes at weight 2 since $x>0$
and $p+v(U-1)>1$. Again a single monomial is impossible.

<a id="constant"></a>

## 5. Constant order in the middle block

This leaves $j=0,\eta<0$ with (11).
We have $P=1+A$, $Q=(1+u)P$, $D=uP$, $C=1$.
At $q_G>q_A$ we have $x=-1$, $l>0$, $vQ>0$,
$vE=0$, $\bar w_2=\bar w_3=0$ by the word.
Thus both signs $F_\pm$ have weight $-1$.
The factorization of Section 2 applies, and $Z_\pm$
both have degree $h$ by comparing their weights at $q_G$,
strictly between the break of $P$ and that of $Z$.
Hence
$$
           \deg P_--\deg P_+=k,\qquad k>0.
$$
Indeed $k=0$ would again give equal leading coefficients
of $F_+,F_-$ and $\deg T<h$.

Normalize the real variable by $s=A_0^{1/a}t$ and put
$$
             A=s^a,\quad R=\rho s^h,\quad G=\gamma s^d,
             \quad L=\lambda s^k .
$$
Weights of individual terms at $q_A$ are the dyadic
valuations of their rescaled coefficients, computed by
raising to a common positive integral power. In particular
$v_2(\rho)=2\eta-1$. After this change $P_\pm$ are monic
reciprocal polynomials and $Z_\pm$ have leading coefficient
$\rho$, since their roots have modulus $\rho^{-1/h}$.
Leading terms in the word give
$$
                 \lambda=(1+u)/2,\qquad
                 l(q_A)=w-1,\quad w=v_2(1+u)\ge1 .
$$

At $q_A$, write $B_\pm=\bar P_\pm$. The two signs have
weight $x(q_A)$ with distinct initial forms
$\xi^h B_\mp/B_\pm$. Hence $vH=x(q_A)-1$,
$w_2$ is a unit and $w_1$ has weight 1 with initial form
$$
                   \frac{1+\xi^a}{B_+^2+B_-^2} .
$$
The word now implies $-\eta\ge w$ since
$v(LAw_1)=vQ=w$ and $v(w_3)=1-x(q_A)>-\eta$.
At equality the initial forms would give
$(1+\xi^{-d})(B_+^2+B_-^2)=\xi^{a+k}$,
impossible at $\xi=1$. Thus $-\eta>w$ and
$$
           B_++B_-=\xi^b,\qquad b=(a+k)/2 .
$$
Taking reciprocals gives $(1+\xi^k)B_+=1+\xi^b$.
Consequently $b/k$ is a positive integer $m$ and
$B_+=\sum_{i=0}^{m-1}\xi^{ik}$. Since
$B_+(B_++\xi^b)=1+\xi^a$, we have $m\le2$:
for $m>2$ the index $2k$ on the left survives.

We can recover the two factors exactly. If $m=1$ then
$a=k$ and $P_-/P_+=1+s^k$. If $m=2$ then $a=3k$
and
$$
                 P_+=1+s^k,\qquad P_-=1-s^k+s^{2k}.
$$
Indeed $A_0^{k/a}$ is rational here because it equals
the top coefficient of the original $P_+$. The displayed
factors therefore belong to the rational polynomial ring
in $t$ and have relatively prime reductions
$1+\xi^k,1+\xi^k+\xi^{2k}$ at $q_A$. A nonconstant
factor common across the two different reductions would
retain positive degree in reduction, which is impossible.

### Comparing the first coefficients at both ends

Write $V=P_-/P_+$ in the rescaled variable,
$S_\pm=Z_\pm$ and
$S_\pm^*(s)=s^h S_\pm(1/s)/\rho$.
By reciprocity on the circle of the roots of $Z$,
$S_\pm^*(s)=S_\pm(\rho^{-1/d}s)$.
Equation (3) and the word read at infinity give
$$
 \begin{aligned}
  S_+ V &=1+\gamma s^d+O(s^{d+1}),\\
  S_+^* V(1-c_0 s^d)
   + s^{2k}S_-^* V^{-1}(1+c_0s^d)
     &=\frac{1+s^{a+h+k}/(\lambda\rho)}{1+s^a},
       \qquad c_0=\frac{u}{(1+u)\gamma}.
 \end{aligned}                                                \tag{14}
$$
The second identity follows by replacing $s$ by $1/s$
in $(Q-E)F_++(Q+E)F_-=2U$ and using
$V(1/s)=s^{-k}V(s)$.

If $k<d$ and $a=3k$, $V$ starts with $1-2s^k$.
Comparison at index $k$ in (14) gives
$2\rho^{-k/d}-2=0$, impossible by $v_2(\rho)<0$.
If $k<d$ and $a=k$, we get $1-\rho^{-k/d}=-1$.
Thus $\rho^{-k/d}=2$ and $d/k=1-2\eta>3$.
Now $S_+$ starts with $1-s^k+s^{2k}$ through index $2k$.
The second equation has coefficient $4-2+1=3$ there,
whereas its right side has coefficient 1.

Finally suppose $k\ge d$. All coefficients of $S_+$ at
indices strictly between 0 and $d$ vanish. By reciprocity
and the product $S_+S_-=1+\rho^2 s^{4d}$,
$$
                  S_+=1+b_1s^d+\rho s^{2d},\qquad
                  b_1^2=2\rho .
$$
For $k>d$, (14) gives $b_1=\gamma$, $b_1/\rho=c_0$,
so $\gamma c_0=2$, impossible. For $k=d,\ a=k$
we get $b_1=\gamma-1$ and $c_0=2/b_1+2$.
Positivity requires $\gamma>1$, again contradicting
$\gamma c_0<1$. For $k=d,\ a=3k$, $b_1=\gamma+2$
and $c_0=2/b_1-2<0$. This finishes the case $j=0$.

<a id="last"></a>

## 6. One coefficient read from both ends

We have exhausted $j<a$, including
[$j=d<a,\eta=0$](a1-outer-cyclotomic.md#result).
It remains to exclude $j=a\le d$. In this case $P=1$,
$0<u<1$ and there are positive constants $b,c,\rho,\tau$
such that
$$
   Q=1+b t^a,\qquad E=c t^{a-d},\qquad
   R=\rho t^{2d},\qquad U=1+\tau t^{a+2d+k}.
$$
The strict bound $u<1$ follows here from $D/A=u$ exactly.
Use the signed square root
$$
       Y=W/E=(Q/E)T-H .
$$
It is a polynomial: the formula for its square in (2)
has only nonnegative indices. Since $T$ has order $d$
and $ET$ has order $a$, we have $H(0)=1$ by (2)
and $Y(0)=-1$. At infinity $Y$ has degree $3d+k$
with positive leading coefficient, because $H,T$ have
degree $2d+k$ with positive leading coefficients.

At zero,
$$
 Y^2=1-\frac{2b}{c^2}t^{2d-a}
       -\frac{b^2}{c^2}t^{2d}+O(t^{2d+1}).
$$
Thus $[t^{2d}]Y>0$. Indeed in the expansion of
$-\sqrt{1-X}$ every coefficient after the constant is
positive and the displayed term at $2d$ contributes
strictly.

At infinity put $z=1/t$. The very same identity gives
$$
 z^{6d+2k}Y(1/z)^2
   =\frac{\tau^2}{c^2}
       -\frac{\rho^2}{c^2}z^{2k}(b+z^a)^2
       +O(z^{d+k+1}).
$$
Indeed the corrections from $R^2$ and the middle term
of $U^2/E^2$ start at indices $2d+2k$ and $a+2d+k$.
The constant term is positive even for $k=0$, by the
degree and sign already verified. All the subsequent
coefficients through index $d+k$ are nonpositive.
Taking the positive square root preserves this sign
condition by the same binomial expansion. But its
coefficient at $d+k$ is $[t^{2d}]Y$, a contradiction.

This excludes (1). Together with
[the positive first length case](a1-outer-weights.md#result)
it proves under (V), with an ineffective constant,
$$
           \boxed{\qquad
               m_1+m_2\ll 1+\mathfrak r(r_1/r_3)
                      \quad\text{in all A1}.\qquad}
$$
