# A1. Two tests at different dyadic weights for the outer pair

<a id="result"></a>

## 1. Statement and polynomial data

Assume [(V)](window-torus.md#scope). For every fixed $\epsilon>0$
the remaining [outer fraction ratio](word-fraction-ratio.md#outer)
satisfies
$$
 \boxed{\quad m_1\ge\epsilon(m_1+m_2)\quad\Longrightarrow\quad
      m_1+m_2\ll_\epsilon 1+\mathfrak r(r_1/r_3).\quad}          \tag{1}
$$
Here $\mathfrak r$ sums the logarithms of the distinct primes
other than 2 and 5 of the reduced numerator and denominator.

Suppose otherwise and use the one-variable description in
the cited proof. Change units from normalized logarithms
to **integer polynomial degrees**. Use $a$ for the degree
corresponding to $1$, and $r,s,d,k,n$ for the degrees
corresponding to the respective lengths there. In particular
$$
 a=r+s,\qquad r>0,\quad k>0,\quad h=2d>0,\qquad
       j=\max(r,n)\le\min(s,h).
$$
Only $n$ can still be nonintegral, in which case $n<r$
and we use it just as an upper bound.

Use the following notation, with $G=10^g$, $L=10^{s_2+s_3}$.
$$
 \begin{gathered}
 A=A_0t^a,\qquad D=D_0t^j P,\quad P(0)=1,\quad
       P\mid 1+A,\quad \deg P=s-j,\\
 R=r_1/r_3=R_0t^h,\quad G=G_0t^d,\quad L=L_0t^k,\\
 Q=1+A+D,\qquad U=1+LAR,\qquad E=D/G,\qquad Z=1+R^2,\\
 H=\mathcal R/r_3,\qquad T=r_2/r_3,\qquad
 (w_1,w_2,w_3)=(R,T,1)/H .
 \end{gathered}
$$
In this proof $U,T$ denote functions in the following
two equations, replacing the earlier positional powers:
$$
       QH=U+ET,\qquad H^2-T^2=Z .                            \tag{2}
$$
In particular
$$
          (QT-EH)^2=U^2-ZQ^2+ZE^2 .                         \tag{3}
$$
We use both (3) and the original point (2).

There is a polynomial $C$ of degree at most $n$, with
$C(0)=1$, such that $PC$ clears all poles of $T,H$ away
from zero and infinity. Indeed $T=(Vy/z)G/D$ where
$V=10^{n_3}$. The nonunit part of the reduced denominator
of $Vy/z$ in this character has degree at most $n$.
To see this take the [primitive numerator triple](word-specialization.md#orders)
on the full torus. Its last entry has width at most $n$.
Extend the divided gap character to a lattice basis, dividing
again if necessary. The reduced denominator in the gap
variable divides that entry up to Laurent units, and widths
add. This proves the assertion for $T$, then (2) gives it
for $H$. When $j=2d$ both functions are also regular
at zero. A pole of one would force equal pole orders by
(2), whereas $E(0)=0$ and $Q(0)=1$ in that case.

Specialize the small coefficients to their rational values
along the ultrafilter, preserving all identities, degrees
and signs as in [the DD sign argument](dd-signed-ratio.md#result).
The coefficients $L_0,G_0$ are integral powers of ten
with possibly negative exponents. The specialization at
a positive $t$ with $G=1$ must have $L>1$. Indeed $P$ has
no positive root, so $D>0$ there. The $w_i$ have no
real poles by the sphere and $Q=LAw_1+Ew_2+w_3$
would be impossible for $L\le1$ by Cauchy–Schwarz.

<a id="weights"></a>

## 2. Where the numerator binomial changes its leading term

Give $t$ weight $q$ and use the minimum term weight $v$
with the dyadic valuation on rational coefficients, extended
to quotients. Write
$$
  \alpha=vA,\quad \beta=vD,\quad x=vR,\quad
          l=vL,\quad p=vG .
$$
If $q_A$ is the zero of $\alpha$ then
$$
 \alpha=a(q-q_A),\qquad
 \beta=\beta(q_A)+j(q-q_A)+(s-j)\min(q-q_A,0).
$$
This follows from $P\mid 1+A$. Since $0<j\le s<a$,
$$
                vQ=\min(0,\alpha,\beta).                    \tag{4}
$$
There is no cancellation even at the breaks since the
three supports are disjoint. Let $q_G$ be the zero of $p$.
The real test at $G=1$ gives $l(q_G)>0$ since both leading
coefficients are powers of ten.

Use [the dyadic sphere rule](dd-signed-ratio.md#weight):
all $v(w_i)\ge0$. Just below $q_G$, $l>0$ and $p<0$.
Thus (4) and $Q=LAw_1+Ew_2+w_3$ force $\alpha,\beta\ge0$
and $v(w_3)=0$, hence $x\ge0$. In particular the zero $q_c$
of $l+\alpha+x$ is strictly below $q_G$.
For all $q<q_G$, $vE>vQ$ and $Q=Uw_3+Ew_2$ give
$$
                 vH=\min(0,l+\alpha+x)-vQ .                  \tag{5}
$$
At $q_c$ this forces $\alpha,\beta,x\ge0$.

At least one of $\alpha,\beta$ vanishes at $q_c$.
Otherwise on $q<q_c$ the slope of $vH$ increases in total
by $a$ by (4), (5), since the first minimum in (5) is
affine there. But $v(PCH)$ is concave, being the minimum
of affine functions, and the total drop of slope of
$v(PC)$ is at most $s-j+n\le s<a$.
Writing $q_D$ for the zero of $\beta$, we conclude
$$
                       q_c=\max(q_A,q_D).                    \tag{6}
$$

For initial forms use $\xi$ for the variable and reduce
the minimal terms over $\mathbb F_2$ as in
[the sign calculation](dd-signed-ratio.md#weight).
A bar on a unit means this reduction. For weights other
than zero we record the weight separately. Two rules will
be useful.

* If $Y^2=1+4F$ with $vF\ge0$, the reduction of $F$
  is $B^2+B$ for some $B\in\mathbb F_2(\xi)$. Indeed
  $v(Y-1)\ge1$ by the difference of squares and one can
  take $B$ from $(Y-1)/2$. A single nonconstant Laurent
  monomial cannot occur. More generally a nonzero polynomial
  supported in an interval of positive indices $[u,v_0]$
  with $v_0<2u$ cannot occur. A solution would be polynomial
  by its poles and after removing its constant term would
  have lowest index $u$ and highest index $v_0/2$.
* At $q_c$ let $b$ be the denominator of $q_c$ in lowest
  terms and write $z=\xi^b$. Reductions of units lie in
  $\mathbb F_2(z)$. The function
  $$
                 \sum_{i<j}\bar w_i\bar w_j
  $$
  has zero even part there, where a positive-weight $w_i$
  reduces to zero. Indeed $J=1-\sum_i w_i$ has weight at
  least $1/2$ and
  $J^2/2+J\sum_i w_i+\sum_{i<j}w_i w_j=0$.
  An initial quotient of weight $1/2$ has all its numerator
  indices shifted relative to its denominator by $b/2$
  modulo $b$. This requires $b$ even, and squaring gives
  only the odd part in $z$. This proves the assertion using
  $\mathbb F_2(z)=\mathbb F_2(z^2)\oplus z\mathbb F_2(z^2)$.

<a id="palindrome"></a>

## 3. A reciprocal reduction

Put $M=a+h+k$. Suppose $\beta(q_A)\ge0$. Then $q_c=q_A$
and $x(q_c)>0$. To check strictness suppose $x(q_c)=0$.
We would have $l(q_c)=0$. For $q<q_c$ the unique minimal
term of $Q$ is $A$ and (5) gives $v(w_1)=-l$,
$v(w_3)=-l-x$. At $l=-1$ the first is 1 with initial
monomial $\xi^{-k}$, and the second exceeds 1. Apply
the first rule to $w_2^2=1-w_1^2-w_3^2$. This is impossible.

Whenever $x(q_c)>0$, set $F=\bar H=\bar U/\bar Q$
at that weight. Then $\bar w_1=0$, $\bar w_3=1/F$ and
$\bar w_2=1+1/F$. For $\partial=z\,d/dz$ the second rule
gives
$$
                         \partial F=F+1.                     \tag{7}
$$
In fact $\bar w_2\bar w_3=(F+1)/F^2$ has zero even part.
If $\bar Q$ is reciprocal of degree $u$ in $z$, then
$$
             F(1/z)=z^{-v_0}F(z),\qquad v_0=M/b-u>0 .
$$
Apply (7) also at $1/z$ and differentiate this relation
to get $v_0 F=1+z^{v_0}$ in characteristic two. Thus $v_0$
is odd and
$$
                         F=1+z^{v_0}.                        \tag{8}
$$
In particular
$$
              \beta(q_A)>0\quad\Longrightarrow\quad h+k=a.  \tag{9}
$$
Indeed $\bar Q=1+\xi^a$, so multiplying (8) by $\bar Q$
and comparing with $1+\xi^M$ forces the two middle terms
to cancel.

<a id="second"></a>

## 4. A second weight excludes $j<h$

Assume $j<h$. On $q>q_c$, $\alpha,\beta,x$ are strictly
positive and $D$ has only its lowest term in the initial
form. Choose the unique $q>q_c$ with
$$
     1+\beta-p=\min(B,(1+B)/2),\qquad B=\min(\alpha,\beta).
                                                                    \tag{10}
$$
Indeed the left side starts strictly higher and has slope
$j-d<j/2$, whereas each slope on the right is at least
$j/2$. We have
$$
 p\ge1,\qquad 2p\ge1+\beta,\qquad x>2p,\qquad l>0 .
$$
The third comparison follows from $x(q_c)\ge0>2p(q_c)$
and equal slopes. The last follows from $q>q_G$.
In particular $U-1$ has weight greater than $1+B$.

Divide (3) by $E^2$ and apply the first rule of Section 2.
The reduction of
$$
            \frac{U^2-ZQ^2+R^2 E^2}{4E^2}                   \tag{11}
$$
must be of the form $Y^2+Y$. The denominator in (11) has
weight $\min(2B,1+B)$. Only the terms
$-2(A+D)-(A+D)^2$ can contribute. Indeed $v(R^2E^2)$
exceeds $2+2vE$ since $x>2p\ge2$, and the other discarded
terms have strictly higher weight too.
Write $I$ for the sum of $\xi^a$ if $\alpha=B$ and
$\xi^j$ if $\beta=B$. Then the reduction in (11) is
$$
 \xi^{h-2j}
 \begin{cases}
     I^2 & B<1,\\
     I^2+I & B=1,\\
     I & B>1 .
 \end{cases}                                                  \tag{12}
$$

We cannot have $\alpha\le\beta$. Otherwise
$2p\ge1+\beta>\alpha$ forces $h>a$ by comparing slopes
from $q_c$. Also $\alpha(q_A)<\beta(q_A)$ since $a>j$
and $q>q_A$. This contradicts (9).
Thus $I=\xi^j$. For $B\ne1$ we get a single monomial
of positive degree, impossible. For $B=1$ we have
$\beta=p=1$. Comparing from $q_c$ gives $d>j$.
Thus the two indices $h-j,h$ have ratio less than two,
also impossible. This proves $j=h$.

<a id="equality"></a>

## 5. The boundary $j=h$

At zero in $t$ we have $H(0)=1$ and $T(0)=0$ by (2).
In fact $T$ has order exactly $d$. In
$$
           (Q^2-E^2)T^2-2UE T+ZQ^2-U^2=0
$$
the three coefficients have orders $0,d,2d$, respectively,
the last since $a>j=2d$. Taking initial coefficients gives,
for $c_*=D_0/G_0^2$ and $\zeta=(T/G)(0)$,
$$
           \zeta^2=2c_*(\zeta-1),\qquad
           v_2(c_*)=\beta(q_c)-2p(q_c)>0 .                  \tag{13}
$$
In particular $v_2(\zeta)>0$.

If $j>r$, then $n=j$ and $b_2,b_3$ both have positive
limiting dyadic and 5-adic depths. Indeed the orders of
$b_2/b_1,b_3/b_1$ are $j-r,n+d-r$. Hence $y,z$ in the
original numerator word are units at both primes.
At the actual sequence argument the lowest term computes
the exact valuations of $D/G^2,T/G$ since all coefficients
are small and the character has positive limiting weight.
Consequently
$$
         n_3-2g=v_2(c_*)+v_2(\zeta)>0
$$
by $(D/G^2)(T/G)=10^{n_3} y/(G^2 z)$.
But the [two-prime comparison](word-last-difference.md#a1)
gives $n_3\le2g-2$: the second denominator has greater
depth than the first at both primes and the second term
dominates $10^{m_2}b_1+b_2$ there since $j<a$.
The orders of $10^{m_3}(10^{m_2}b_1+b_2)/b_3$ are $j>0$.
So necessarily
$$
                   r=j=h,\qquad a\ge2h.                      \tag{14}
$$

If $\beta(q_A)<0$, (6) gives $q_c=q_D>q_A$ and
$\bar Q=1+\xi^h$. For $x(q_c)>0$, (8) forces $M=2h$,
impossible. For $x(q_c)=0$ set $X=\xi^h$.
We have $\bar w_3=(1+X)/\bar U$, $\bar w_1=X\bar w_3$,
$\bar w_2=1+(1+X)\bar w_3$. Hence the sum in the
second rule of Section 2 is
$$
           \frac{(1+X)^2}{\bar U^2}\,(\xi^M+X+X^2).
$$
The factor in parentheses has a nonzero even part in
$\mathbb F_2(z)$ because $M>2h$ and $b\mid h$.
This too is impossible.

If $\beta(q_A)=0$, then $q_c=q_A$ and $\bar Q$ is
reciprocal of degree $a/b$. Indeed $\bar P$ is reciprocal:
after rescaling $t$ over the reals to make $A=t^a$,
a real factor of $1+t^a$ with constant 1 has roots paired
by inversion, hence symmetric coefficients. Equivalently
before rescaling the coefficients of $P$ at complementary
indices have identical dyadic weights at $q_A$, by the
same symmetry (raise the coefficient relation to the
$a$-th power). Since $P$ has degree $a-2h$, the reduction
of $D$ is symmetric in degree $a$. Now $x(q_c)>0$ by
Section 3, and (8) gives
$$
                 (1+\xi^{h+k})\bar Q=1+\xi^M .
$$
The term of index $h$ in $\bar Q$ cannot cancel. This leaves
$\beta(q_A)>0$, so $h+k=a$ by (9).

At $q<q_c=q_A$ we have $v(w_1)=-l$ and $v(w_3)=-l-x$.
Their smaller valuation decreases strictly from infinity
to zero. Where it equals 1, we must have $x=0$. Otherwise
only one initial monomial contributes in the first rule of
Section 2 applied to $w_2^2$. Write $q_R$ for this weight.
Then $l(q_R)=-1$ and $x(q_R)=0$, and the same rule requires
$\xi^{-2k}+\xi^{-2(k+h)}$ to be of the form $Y^2+Y$.
Thus $(k+h)/k$ is a power of two, by successively halving
even indices modulo such functions until only odd indices
remain. Distinct odd negative indices cannot occur alone
since the largest pole order would be odd.
By (14) and $h+k=a$ we have $h\le k$, so
$$
         h=k=a/2,\qquad P=1,\qquad
         q_c-q_R=1/a,\qquad l(q_c)=-1/2 .                   \tag{15}
$$
The distance follows from $l+x=0$ at $q_c$.

<a id="signs"></a>

## 6. The two factors of $1+R^2$

Write $F_\pm=H\pm T$. Their product is $1+R^2$.
At infinity $H,T$ have positive leading coefficients
and degree $h+k=a$, so $F_+,F_-$ have degrees $a,0$
respectively, counting degree of numerator minus
degree of denominator. At zero $F_\pm(0)=1$.
Every finite pole is a zero of $Q+E$ or $Q-E$
by (2), since $T/H=\pm1$ there. The Gauss weights of
these two polynomials are both $\min(0,\alpha)$:
at $q_c=q_A$ the interior terms $D,E$ have strictly
positive weights and both indices are strictly between
0 and $a$. Thus the only break for any denominator
factor is $q_c$. Similarly every nonconstant factor
of $1+R^2$ has its only break at $q_R$.

Write
$$
                  F_\pm=Z_\pm\, B_\mp/B_\pm ,
         \qquad Z_+ Z_-=1+R^2 ,
$$
with constant terms 1, $B_\pm$ the coprime pole
polynomials and $Z_\pm$ polynomials. This follows from
the product identity. In particular $B_+B_-\mid C$.
At $q_R$ we have $vH=-1$ and $2H$ has initial form
$\xi^{2h}$ by (5) and the word. Since $v(F_+F_-)=0$
and $v(F_++F_-)=0$, both signs have weight zero.
Their reductions have sum $\xi^{2h}$ and product
$1+\xi^{2h}$, so they are $1,1+\xi^{2h}$ in some order.
Each $Z_\pm$ has nonzero initial constant term there.
The $B_\pm$ have only their top terms initial since
$q_R<q_c$. Comparing orders at $\xi=0$ shows
$\deg B_+=\deg B_-=e$.

Now $Z_-=1$ by the degree of $F_-$ at infinity.
But $F_--1$ has order $d$ at zero by (2) and Section 5,
since $H-1$ has order at least $2d$.
Hence $e\ge d$, while $2e\le\deg C\le n\le j=2d$.
Thus $e=d$. A rational polynomial of degree $d$ with
constant 1 and only break at $q_c$ requires
$d q_c\in\mathbb Z$ by its two extreme terms.
This contradicts $k q_c\in\mathbb Z+1/2$ from (15)
since $k=2d$. This completes the proof of (1).
