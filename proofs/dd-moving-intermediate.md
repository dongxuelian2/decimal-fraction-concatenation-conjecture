# DD. The factors at the intermediate crossing

<a id="result"></a>

## 1. Statement

Assume $h=1$ and $q_I>q_A$ in the
[normalized DD system](dd-moving-crossings.md#data).
By [the power sums at the first crossing](dd-moving-half-degree.md#result)
only the two [paired cases](dd-moving-list.md#three)
with $s_3=3$ remain. We use the following notation for them.
$$
\begin{array}{c|cc}
 d/m &20&44\\ \hline
 J/m &21/2&45/2\\
 b/m &17/2&37/2\\
 N_0/m &1&2\\
 k_0/m &0&1\\
 e_0/m &7/2&15/2
\end{array}
\qquad
 \begin{gathered}
       n=J/2,\qquad l=b/2=n-N_0,\\
       t=J\theta_\alpha\ \text{odd},\qquad r=m\theta_\sigma\ \text{odd},\\
       \eta=\theta_\alpha-\theta_{q_P}
           =3/(2J)-1/(2b),\\
       \Delta=\theta_{q_P}-\theta_\sigma=1/(2b),\\
       u=J\eta=1-N_0/b,\qquad 1/2<u<1 .
 \end{gathered}
$$
The roots of $Y$ at $q_P$ are the $b$ roots between the two
crossings $\alpha$ and $\sigma$, counted with multiplicities.
Let $x=2^{-\theta_{q_P}}s$. We prove
$$
 \boxed{\qquad
       t\equiv3\bmod4,\qquad r\equiv7\bmod8,\qquad
                       8\mid m,\qquad
       \overline Y^{\,q_P}=1+x^b .
       \qquad}                                                 \tag{1}
$$
We also specify the two factors of $Y$ on both outer circles.
[Comparing the coefficients on these circles](dd-moving-final-pair.md#result)
then excludes both rows.
The calculations are on identities, retaining
[the original hypotheses](dd-moving-crossings.md#result) for
arbitrary sequences.

<a id="two"></a>

## 2. Signs and factor assignments

As in [the sign argument](dd-moving-endpoint.md#signs), take
the sign of $G$ such that $N/G\to1$ at infinity, changing
$Z$ as well if needed. Indeed $F$ has degree at most zero
with $G$ of degree $m$. Below $\sigma$, $TA$ leads in the
word denominator and the weight of $F$ equals that of $G$
minus that of $L$. It is constant there since the two slopes
agree. At $\sigma$ put $v=\nu_\sigma$ and use
$z=2^{-\theta_\sigma}s$. We have
$$
 \begin{gathered}
 v(\delta D)=-3/2,\quad v(Y)=-1/2,\quad v(X)=-1/2,\quad
 v(\delta I)=v(TA)=-2,\\
 v(F)=\ell+3\ge5,\qquad v(G)=-1 .
 \end{gathered}                                                 \tag{2}
$$
These follow by the root counts, $\deg D=J$, $e_0=J/3$
and the [weight of $f$](dd-moving-crossings.md#second)
on the interval above $\sigma$.

Put
$$
 R=Y(N-G),\qquad R'=Y(N+G),\qquad
 R'-R=2g/D,\qquad RR'=Y^2(1+F^2).
$$
The two signs have degrees $J-2m,J$ at infinity. For
$\theta<\theta_\sigma$ the sum of their weights is twice
the weight of $Y$ and their difference $2g/D$ has weight
strictly less than that of $Y$. Thus by continuity the
smaller weight belongs to $R'$ throughout this interval.
Both signs have weight $-1/2$ at $\sigma$.
Writing $P_0=1$ or $1+z^m$ according to the table, we have
$$
 \begin{aligned}
    \overline{\sqrt2 Y}&=z^b P_0(P_0+z^{N_0}),\\
    \overline{\sqrt2 R}&=z^b P_0^2,\qquad
    \overline{\sqrt2 R'}=z^b(P_0+z^{N_0})^2 .
 \end{aligned}                                                 \tag{3}
$$
The first identity is the [paired list](dd-moving-list.md#three).
For the other two use their sum $z^J$ in reduction from the
leading terms of $g,D$, their product from the first identity
and their different slopes on the left.

There is a factorization $Y=P Q$ over the rationals in the
original variable with $P(0)=Q(0)=1$ such that
$$
 \begin{gathered}
 \deg P=n-m,\quad\deg Q=n,\quad
  v(P)=v(Q)=-1/4,\qquad
 \overline{2^{1/4}P}=z^l P_0,\quad
 \overline{2^{1/4}Q}=z^l(P_0+z^{N_0}),\\
 P^2\mid R,\qquad Q^2\mid R'
                 \quad\text{at the roots of }Y .
 \end{gathered}                                                 \tag{4}
$$
We give the details because roots of $X$ and $Y$ can now reduce
to the same unit at $\sigma$.

First consider weight $q_P$. There $D,X,g$ all have monomial
initial forms and $F$ has positive weight. At every point on
this circle $2g/D$ has weight $1-u>0$. Hence the reductions
of $R,R'$ are both $\bar Y$ by the product formula.
At each root of $Y$ the signs are regular, their difference is
nonzero and the product vanishes to twice the multiplicity.
Consequently the roots go to the two signs with equal counts
in each residue class. To see this, both signs have no pole
in such a class, so each has as many zeros there as the order
of its reduction. There are no other zeros since $F$ remains
small there. Thus each sign takes $l$ roots of $Y$ on this
circle.

At a unit residue root of $P_0(P_0+z^{N_0})$ at $\sigma$,
let $v_*$ be a translated valuation increasing the weight of
the difference from a chosen point of this class. Write
$w=v_*(X)-v(X)$. The [paired-root calculation](dd-moving-pairs.md#separate)
gives
$$
     v_*(Y)-v(Y)=\min(w,2)
$$
whenever $w\ne2$. Indeed $XU_1=1+\delta D Y$ and
$U_1=(1+\delta I)/X$ has monomial initial form. Along a path
centred at a root of $Y$, $w$ never exceeds 2. Along a path
centred at a root of $X$, $w$ increases to infinity.
Throughout $0<w<5/2$ we have $v_*(F)\ge v(F)-w>0$.
The difference of the two normalized signs $\sqrt2 R,\sqrt2 R'$
is a unit, and their product has positive weight. Hence one
is a unit, the other has positive weight, with the choice
unchanged by continuity. The unit sign at the start of each
path is specified by (3), using cancellation of equal orders
in numerator and denominator for a nonvanishing reduction.
Thus all roots of $Y$ in that class are assigned to the sign
vanishing in (3), with doubled multiplicity. Their counts
come directly from the first line of (3).

These assignments are rational, obtained by taking gcds with
the numerators of $R,R'$ before scaling the variable. They
give (4), since $l+k_0=n-m$ and $l+N_0=n$. At $q_P$ they give
$$
         \overline P^{\,q_P}=\overline Q^{\,q_P}=p(x),
   \qquad p(0)=1,\quad \deg p=l,\qquad
                      \overline Y^{\,q_P}=p^2 .                \tag{5}
$$

<a id="poles"></a>

## 3. Estimating the poles after dividing out the two factors

The rational function $R/P^2$ has degree zero and all its
poles lie in $D X$. Put $c=(R/P^2)(\infty)$, a rational
dyadic unit by (3)–(4), using the leading terms from the
left of $\sigma$. We claim
$$
                R/P^2=c+\rho,\qquad \nu_\alpha(\rho)>1 .       \tag{6}
$$
For the proper fractions with poles in $D$ and the part of
$X$ at $\alpha$, apply [monic division at the inner poles](dd-moving-endpoint.md#inner).
All factors of $P$ have constant reduction 1 at $\alpha$.
Thus dividing by $P^2$ preserves the estimates for these poles.

The extra poles are at roots of $X$ on the circle at $\sigma$.
At each take a translated disc as in Section 2 with
$2<w<5/2$. The roots of $Y$ are outside. Put $D_0=2g/D$.
Here
$$
        v_*(D_0)=-1/2,\qquad v_*(Y)=3/2,\qquad v_*(F)>5/2 .
$$
The two signs have weights $-1/2$ and $7/2$.
If $R$ is the smaller in absolute value, the entire residue
class of roots of $Y$ went to $P$. Thus $v_*(Q)=-1/4$ and
$$
       R/P^2=\frac{Q^2(1+F^2)}{D_0+R}
                          \equiv Q^2/D_0 .
$$
If $R$ is larger in absolute value, $v_*(P)=-1/4$ and
$$
                  R/P^2=(R'-D_0)/P^2\equiv-D_0/P^2 .
$$
In both cases the error has weight at least four, since the
ratio of the smaller sign to $D_0$ has that weight. The
approximants have no pole in the disc. Thus the part with
poles in this disc has weight at least four by
[monic division in a translated variable](dd-moving-endpoint.md#outer).
Use the disjoint maximal discs among the chosen ones. For each,
going back to $\sigma$ preserves this bound since the part
is proper in the translated variable. Going further to $\alpha$
also preserves it since all these poles are units in $z$.
The parts from the inner poles also retain their bound when
passing from $\alpha$ back to $\sigma$, by properness and
full degree of the denominator in reduction at $\alpha$.
Thus $\nu_\sigma(\rho)>1$ as well. This proves (6).

<a id="half"></a>

## 4. A shorter truncation for the first crossing

We apply [the calculation at $\alpha$](dd-moving-half-degree.md#sign)
with the same notation there, using $z$ now for
$2^{-\theta_\alpha}s$. Equations (2)–(4) there still hold.
Indeed (6) gives the pole bound, $v_2(Z)=3$ and
$\nu_\alpha(TA)=4b\eta>1$ from its weight zero at $q_P$.
The leading coefficients $a,u$ in that calculation are
rational units, since $J\theta_\alpha=t$ and
$n\theta_\alpha=t/2$. In particular
$a\equiv-1\bmod4$ by the same Gaussian norm. The reduction
of $U=(Q-P)/\sqrt2$ at $\alpha$ is again $z^n$.

There is one change in [the support argument](dd-moving-half-degree.md#degree).
The coefficients of $P$ at degree $i$ now have weight at least
$i\eta$ at $\alpha$, using integrality at $q_P$. In the
notation there retain just the terms through degree $n$ of
$y=Y-1$, writing the truncation $y_0$. Put
$$
               r_*=\min(1/2,\nu_\alpha(S),\nu_\alpha(y_0)).
$$
In the term $U^2 y^2/Y$ on the right of (4) there, the
comparison at weight $2r_*$ and degrees below $2J$ uses
only $z^J y_0^2$. Indeed $y-y_0$ has weight greater than
$n\eta>1/4$. Its square times $S$ has weight greater than
$r_*+1/2$, and times $z^J$ has no terms in the comparison.
Cross terms have weight greater than one and division by
$Y$ preserves the truncation. All other terms work unchanged.

For $r_*<1/2$, the degree $n$ term in the truncated reduction
could now occur from a square in $P$. But this would require
$i=n/2$ and $0<2\nu_\alpha([z^i]P\cdot z^i)<1/2$ in the
scaled variable, impossible since $2i\theta_\alpha=t/2$
is a half-integer. Thus the same disjoint support argument
gives $r_*=1/2$. At this weight comparing degree $J$ in
(4) there again forces the term at $n/2$ in $Q-P$ of
weight $3/4$. Consequently $n$ is even and $t\equiv3\bmod4$.
The rest of [the half-degree argument](dd-moving-half-degree.md#half)
applies with $y_0$. In particular for $0<i\le n/2$ the term
of degree $i$ in $P$ has weight greater than $1/4$ at $\alpha$.
We will also use the resulting bounds on the deviations in
[the degree comparison](dd-moving-half-degree.md#degree),
$
  \nu_\alpha(D_1),\nu_\alpha(S)\ge1/2,\qquad
  \nu_\alpha(D_1+S)\ge1 .                                     \tag{7}
$

We get $8\mid m$ from $n=21m/4$ or $45m/4$. In addition
$2t-3=21r$ or $45r$, so $r\equiv7\bmod8$.

<a id="intermediate"></a>

## 5. The intermediate binomial

Any positive index $i\le n/2$ in $p$ of (5) gives
$i\eta>1/4$. Since $l<n$ and $n\eta<1/2$, this implies
$\operatorname{ord}_0(p+1)>l/2$. Also
$$
                p^2\mid1+x^{4b}=(1+x^l)^8,                   \tag{8}
$$
by $Y\mid1+TA$ and the initial form $x^{d+J+e_0}=x^{4b}$
of $TA$ at $q_P$.

Here is a useful elementary rule. If a degree $l$ polynomial
$p$ over $\mathbb F_2$ has constant term 1, all its roots
are $l$-th roots of unity and $p-1$ has order greater than
$l/2$, then $p=1+x^l$. Indeed the sums of powers of the
inverse roots vanish for $1\le i\le l/2$ by the logarithmic
derivative. They vanish for every $i<l$, since for $l/2<i<l$
repeated doubling modulo $l$ strictly decreases the index
until it reaches this interval. The sum at $l$ is $l\bmod2$.
By periodicity the logarithmic derivative $xp'/p$ is therefore
$l x^l/(1+x^l)$. For odd $l$ coprimality forces
$1+x^l\mid p$. For even $l$ take a square root of $p$ and
halve $l$. The roots have odd order so the hypotheses persist.
This proves the rule by descent and finishes (1).
