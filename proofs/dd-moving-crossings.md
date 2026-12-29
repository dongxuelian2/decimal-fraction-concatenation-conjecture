# DD. Two crossings for a moving common divisor

<a id="result"></a>

## 1. A displacement bound and a one-third slope

Use the [one-variable DD reduction](word-specialization.md#one)
for sequences with $S=m_1+m_2\to\infty$ and convergent
length ratios. For arbitrary lifts this requires
[(V)](window-torus.md#scope) and algebraicity of the two
denominator ratios $B/c,b/c$ over the field of the minimal
decimal torus, where $B=b_1,b=b_2,c=b_3$. For
[odd one-digit tails](dd-odd-one-parameter.md#result)
it suffices to assume (V) and algebraicity of $\gcd(B,b)$
over that field. The calculations on polynomial identities
below do not use (V).

Write $k=s_2+s_3$ and assume
$$
              h=m_3+v_2(b)-v_2(c)>0 .
$$
Then $\kappa=\lim k/m_2$ is positive and rational by the
reduction. We obtain the following bound on the displacement
on the set of rational coefficient specializations:
$$
      \boxed{\quad u=k-\kappa(m_2+m_3+v_2(B)-v_2(c))\le0 .\quad}      \tag{1}
$$
In the odd one-digit case this reads $k\le\kappa(m_2+1)$.

There is a stronger test when a term of the common divisor
becomes large in the dyadic valuation. Normalize its polynomial
$D$ by $D(0)=1$ as in Section 2. Give
$T=10^{m_2+m_3}B(0)/c$ weight $q$ and let $\nu_q$ be the
corresponding Gauss valuation. If $\nu_h(D)<-h$, then
$$
 \boxed{\quad
      0<\kappa\le1/3,\qquad
      \frac{\deg D}{d}\ge\frac{1+\kappa}{2},\qquad
      u<-1-(1+\kappa)h ,\quad d=\deg T .
      \quad}                                                   \tag{2}
$$
The condition on $\nu_h$ says that the second denominator
term reaches the weight of the last term while the first
still has strictly higher weight. In particular (2)
concerns only one of the possible orders of the crossings.
We give additional restrictions at equality in Section 5.
The [exact first indices](dd-moving-indices.md#result) and
[gap below equality](dd-moving-gap.md#result) further require
$\kappa\le7/29$ or $\kappa=1/3$ in (2).
The [root discs](dd-moving-discs.md#result) give equality
in the degree bound throughout (2), with
[three possible slopes](dd-moving-list.md#result) when
both quotients have roots at the second crossing.
For $h=1$ the [endpoint coefficient](dd-moving-endpoint.md#result)
excludes $\kappa=1/3$ in either case. The
[power sum contradiction](dd-moving-half-degree.md#result)
excludes the entire unpaired case at this height.
The [intermediate binomial](dd-moving-intermediate.md#result)
and [outer coefficient calculation](dd-moving-final-pair.md#result)
then exclude the remaining paired cases. Thus for $h=1$
we always have $q_A\ge q_I$ and $\nu_1(D)\ge-1$.
For both kinds of second crossing a
[cubic at the inner roots](dd-moving-cubic.md#result) gives
$\ell\ge2h$ and odd $h$. Thus in (7) below one also has
$u\le-2h-(1+\kappa)\alpha$.
The [root depth interval](dd-moving-depths.md#result) gives
two candidates for $\ell$ for each possible number of roots
of depth one.
In the [opposite order](dd-moving-last-disc.md#result),
$\deg D>0$ forces $\nu_\alpha(G)\ge0$.
At an outer root of $D$ the [descent](dd-moving-descent.md#result)
then gives an overlap with $g$ when $\nu_q(G)\le-1$ and
$\nu_q(L)<-1$. At [the weight of $G$ equal to minus one](dd-moving-outer-touch.md#result)
this forces multiple least terms of $g$ in the strict range.
For $h=1$ the [intermediate weight](dd-moving-middle.md#result)
also restricts the initial indices at $\alpha$.
When $\alpha<\beta<1$ with $\nu_\beta(TLA)=0$, the
[orders below $\alpha$](dd-moving-outer-orders.md#result)
force a unique $\sigma$ with $\nu_\sigma(G)=\nu_\sigma(L)=-1$.
The [strict bound](dd-moving-strict-slope.md#result) then
requires $\kappa>1/2$ and $-1<\nu_1(D)<0$.
At $\sigma$ the [cancellation](dd-moving-cancellation.md#result)
fixes both leading fractions. There must be a root of $Y$
strictly between these two weights $\sigma$ and $\alpha$.
The [coincidence calculation](dd-moving-coincidence.md#result)
excludes $\alpha=\beta<1$.
The [two alternatives](dd-moving-high.md#result) show
$0<\alpha\le1$ and $-1\le\nu_1(D)<0$ at height one,
including $\beta\ge1$. Thus there must be a
[root of $D$ above weight one](dd-moving-high.md#root).
When $\alpha<1$ and $\nu_\alpha(G)=0$, the
[support at one](dd-moving-unit-parity.md#result) also requires
$m_2+v_2(B)-v_2(b)$ even.

<a id="data"></a>

## 2. A normalized polynomial system

The six blocks $B,b,c,x,y,z$ are polynomials in a parameter
$s$ evaluated at $10^j$ with $j$ comparable to $S$. In fact
$c,z$ are positive constants in this parameter. We use
individual rational coefficient identities supplied by
the reduction. The degrees are fixed, the logarithmic
coefficient heights are $o(S)$, and all fixed polynomial
identities and nonvanishings can be retained. In particular
the valuations of $B,b$ at the decimal point are those of
their nonzero constant coefficients. Put
$$
 \begin{gathered}
  A=B/B(0)=DX,\qquad I=b/b(0)=DY,
      \qquad D=\gcd(A,I),\quad D(0)=1,\\
  T=10^{m_2+m_3}B(0)/c,\quad \delta=10^{m_3}b(0)/c,\quad
      L=10^k,\qquad Z=10^{s_3},\\
  f=xc/(zB(0)),\quad g=yc/(zb(0)),\quad
      F=f/A,\quad G=g/I,\quad N=c\mathcal R/z .
 \end{gathered}
$$
The decimal powers $T,L$ denote monomials with the specified
values at evaluation, of degrees $d,m>0$ respectively. Thus
$$
 \deg I=d,\quad \deg g=M=d+m,\qquad \kappa=m/d,\quad
                  v_2(\delta)=h,\quad v_2(Z)\ge1 .
$$
These degrees follow from the digit lengths, since
$m_3,n_3=o(S)$, $m_2\gg S$ and $k\gg S$ in the reduction.
The normalized sphere and word are
$$
  N^2=1+F^2+G^2,\qquad
  P N=1+TL f+\delta Z g,\quad P=1+T A+\delta I .               \tag{3}
$$
We use
$$
                 X\mid1+\delta I,\qquad Y\mid1+TA .            \tag{4}
$$
Indeed $f,A$ are coprime as polynomials by reducedness
at evaluation and [the width estimate](window-torus.md#division).
Likewise $g,I$ are coprime. At any irreducible factor of $X$
the pole order of $F$ strictly exceeds the pole order of
$G$, including any common factor with $D$. Thus $N$ has
that same pole order and (3) makes $P$ divisible by that
power of the factor. This gives the first divisibility and
the second follows by interchanging the two poles.

Write $T=T_0s^d$, $a=v_2(T_0)$. We have
$$
           \nu_q(s)=(q-a)/d,\qquad \nu_q(L)=u+\kappa q .
$$
For a polynomial its valuation is continuous and piecewise
linear in $q$, with slope the index of a least term divided
by $d$ wherever the index is unique. At an irrational $q$
the least index $i_H$ of each nonzero polynomial $H$ is
unique. For rational functions use differences of the
indices. The value group does not contain $1/2$.

We record two facts about (3). First
$$
                     \ell:=v_2(f(0))\ge1,\quad v_2(g(0))\ge1              \tag{5}
$$
with valuation $+\infty$ allowed for a zero constant.
Otherwise the lesser valuation $v\le0$ gives a sum of the
two squares at zero of valuation at most $2v+1$. But
$(1+\delta Zg(0))^2-(1+\delta)^2$ has strictly greater
valuation, contradicting the word since $1+\delta$ is a unit.

Second, at every irrational $q$ exactly one of $1,F,G$
has least weight and $N$ has that weight. If two or three
tie at the minimum $b_*$, use
$$
       (N+1+F+G)^2=2\big(N^2+N(1+F+G)+F+G+FG\big).
$$
When two tie, $N$ has higher weight by the sphere and
one of the three pairwise products leads on the right.
When all three tie, their normalized residues and that
of $N$ are 1 in $\mathbb F_2$, and the seven terms inside
the parentheses still give weight $2b_*$. In either case
the square would have weight $1+2b_*$, impossible. By
continuity $\nu_q(N)=\min(0,\nu_q(F),\nu_q(G))$ holds also
at rational weights.

<a id="first"></a>

## 3. The first crossing from the constant terms

Let $q_A$ be the zero of $\nu_q(T A)$ and $q_I$ the zero
of $\nu_q(\delta I)$. Both are unique. For $q_I$ use
$h>0$ and the unit constant term of $I$, so that the
function has strictly positive slope until it reaches $h$.
Set $\alpha=\max(q_A,q_I)$. We have $q_A\ge0$ by
$A(0)=1$. For irrational $q$ just below $\alpha$ the
minimum of the two weights is negative and equals $\nu_q(P)$.
Indeed
$$
     \nu_q(T A)-\nu_q(\delta I)=q-h+\nu_q(X)-\nu_q(Y)
$$
has strictly positive slope when $\deg D>0$, since
$\deg Y=d-\deg D<d$. Here $\deg D>0$ follows from the
[shared prime bound](dd-shared-squares.md#result).
If the polynomial gcd were constant, the numerical gcd
outside 2 and 5 would have logarithm $o(S)$ by a polynomial
Bézout identity with small coefficients, and the primes
shared with $c$ have total log weight $o(S)$ as well.
Equivalently one may impose $\deg D>0$ as part of the
polynomial problem.

If $\nu_q(L)>0$ there, every term on the right in the word
has greater weight than $PN$, since
$\nu_q(Z)>0$ and $N$ has the minimum weight of $1,F,G$.
This proves $u\le-\kappa\alpha\le0$, giving (1).

### When the second term comes first

Suppose $\nu_h(D)<-h$. Then $q_I>h$ since $Y(0)=1$.
For $q>q_I$, (4) implies $\nu_q(X)=0$ since $X$ and the
quotient have unit constant terms. At $q_I$ this still holds,
and $\nu_{q_I}(D)\ge-h$. Thus $\nu_{q_I}(T A)>0$.
It follows that $\alpha=q_I>q_A$ and (4) implies $Y$ has
only its constant term at minimum weight there. Hence
$\nu_\alpha(D)=-h$. Conversely if $q_I>q_A$, at $q_I$
we have $\nu(X)=\nu(Y)=0$ by (4) and continuity from
the right. Thus $q_I>h$, $\nu_{q_I}(D)=-h$ and
$\nu_h(D)<-h$ by positive slope at negative values.

Take irrational $q$ just below $\alpha$ and abbreviate
$\nu_q$ to $\nu$. The term $\delta I$ alone leads in $P$.
In the word only $TL f$ can match the negative weight of
$PN$, since $\nu(Z)>0$ and $\nu(G)\ge\nu(N)$.
If 1 gives the minimum in the sphere then $M+i_f=i_I$,
impossible since $\deg I=d<M$. If $F$ gives it then
$M+i_f=i_I+i_f-i_A$, again impossible. Thus $G$ leads,
and $M+i_f=i_g$. Since $\deg g=M$, we obtain
$$
         i_f=0,\qquad i_g=M,\qquad
        \nu(TL f)=h+\nu(g),\qquad \nu(G)<0 .                 \tag{6}
$$
In particular $\ell$ is finite. The two index conclusions
persist separately, $i_f=0$ for larger weights, $i_g=M$
for smaller ones.

At $\alpha$ we have $\nu_\alpha(G)=0$. Otherwise it is
still negative just to the right. There $F$ has positive
weight since $\nu(f)=\ell$ and $\nu(A)\le0$. Also $P$ is
a unit and $i_I>0$ since $\nu(I)$ is still negative.
The word would force $M=i_g-i_I<M$. By (6) we have
$$
      \nu_\alpha(g)=-h,\qquad
             u= -\ell-(1+\kappa)\alpha<-1-(1+\kappa)h .       \tag{7}
$$

<a id="degree"></a>

## 4. The reduction at $\alpha$

For a rational weight $q$ write $\theta=(q-a)/d$ and
substitute $s=2^\theta S_0$ over an algebraic closure of
$\mathbb Q_2$ to take residues. Every term of weight zero
in a polynomial over $\mathbb Q$ has coefficient 1 after
reduction since its dyadic power cancels exactly.
At $\alpha$ put
$$
                 U=\overline{\delta I},\qquad V=\bar G .
$$
The polynomial $U$ has zero constant term and degree at most
$\deg D$ since the initial form of $Y$ is 1. By (7),
$TL f$ reduces to $S_0^M$, since $f$ still has its constant
term alone at $\alpha$ by (6). We have $\nu_\alpha(F)\ge2$
and $Z\delta g$ has positive weight. Thus
$$
             \bar N=1+V,\qquad (1+U)(1+V)=1+S_0^M .           \tag{8}
$$
Although $V$ was defined by a quotient, it is polynomial.
Indeed $UV=\overline{\delta g}$ is polynomial and $U$
is coprime to $1+U$. Both $U,V$ are nonzero and vanish
at zero. No uniqueness of the leading term of $g$ at the
crossing itself is needed.

Let $E=N-1-G$. It has positive weight and
$$
                    E^2/2=F^2/2-G-(1+G)E .
$$
Hence $\nu_\alpha(E)=1/2$ and $E^2/2$ reduces to $V$.
Write $\theta$ in lowest terms with denominator $b_*$.
Then $b_*$ is even and, writing $v=S_0^{b_*}$, the polynomial
$V$ uses only **odd powers of $v$**. To see this, every
weight-zero rational function has reduction in $\mathbb F_2(v)$,
by extracting a least term from the denominator. The monomial
$2^{(1-b_*\theta)/2}s^{b_*/2}$ has weight $1/2$. Dividing
$E$ by it shows $V\in v\,\mathbb F_2(v)^2$, which gives
the assertion for a polynomial. Also $U\in\mathbb F_2[v]$
and $b_*\mid M$ by (8).

We claim
$$
             J:=\deg_{S_0} U\ \ge M/2,\qquad
             \deg_{S_0} V=M-J .                              \tag{9}
$$
Put $n_*=M/b_*$. In $v$, $1+V$ is squarefree since
$v V'=V$. For even $n_*$ it divides $1+v^{n_*/2}$
by (8), so its degree is at most $n_*/2$.
For odd $n_*$ use $U(1+V)=v^{n_*}+V$. The right side is
$v$ times a square since all its exponents are odd. Every
root of $1+V$ therefore occurs in $U$, and $U(0)=0$
gives strict inequality $\deg U>\deg V$. This proves (9).
In particular $\deg D\ge M/2$.

<a id="second"></a>

## 5. The second crossing and the endpoint

For $q<\alpha$ the highest term of $g$ leads by (6).
Thus $\nu_q(G)$ is strictly increasing with slope at least
$m/d$, and there is a unique $\sigma<\alpha$ with
$\nu_\sigma(G)=-1$. At that weight
$$
                          \nu_\sigma(F)>0 .                   \tag{10}
$$
Indeed take irrational weights nearby. If $\delta I$ leads
in $P$, the same index calculation as in (6) forces $f$
to lead at its constant, giving $\nu(F)\ge\ell$.
If $TA$ leads, then $\nu(L)=u+\kappa q<-\ell-\alpha$.
In the word $TL f$ must lead on the right since $P$
has negative weight and the other two terms have higher
weight than $PN$. If $F$ gave the least weight of the
sphere, this would instead make $TL f$ strictly lower
than $PN$. Hence $G$ gives the least weight, and
$\nu(F)=\nu(G)-\nu(L)$. This proves (10) by continuity,
including if the two terms of $P$ tie at $\sigma$.

Use the equation
$$
               (N-G)^2+2G(N-G)=1+F^2 .
$$
At $\sigma$ the coefficient $2G$ has weight zero and
the right side is a unit, so $N-G$ is a unit too.
Divide by $4G^2$ and take residues with the convention
of Section 4 at this new weight. For
$W=\overline{1/(2G)}$ and $H=\overline{(N-G)/(2G)}$ we get
$$
                 H^2+H=W^2,\qquad
                 (H+W)^2+(H+W)=W .                           \tag{11}
$$
Now $W$ is a nonzero Laurent polynomial supported on
$$
                          [-(M-J),-m].
$$
Indeed the highest term of $g$ leads alone and the least
indices of $I$ at $\sigma$ lie in $[J,d]$, by (9) and
monotonicity since $\sigma<\alpha$.
The rational function $H+W$ has no poles except at zero
by (11) and has no positive powers. In a nonconstant
expression $K^2+K$ of this form the largest pole order
is twice that of $K$ and the smallest positive pole order
is the same as that of $K$. Thus
$$
                         2m\le M-J\le M/2 .
$$
This gives $3m\le d$ and proves (2).

At equality $3m=d$, we have $M=4m$, $J=2m$. The even
$n_*$ case of Section 4 must give $1+V=1+v^{n_*/2}$.
Hence $U=V=S_0^{2m}$, and $2m/b_*$ is odd. In particular
$m\theta$ at the first crossing is a half-integer outside
$\mathbb Z$. At the second crossing (11) forces
$$
                         W=S_0^{-2m}+S_0^{-m}.
$$
Indeed $H+W$ then has just one nonconstant term, of degree
$-m$. In particular the index $2m$ of $I$ is least at
both crossings. Its weight and that of the leading term
of $g$ vary linearly throughout, so
$$
                           \alpha-\sigma=d/(2m)=3/2 .
$$
The [root calculation](dd-moving-roots.md#result) now
requires $\deg D=2m$ and leaves four possible limiting
length ratios. For $h=1$ they are all
[excluded](dd-moving-endpoint.md#result).

The [finite checks](../checks/dd/moving_crossings.py)
verify the weight identities and the characteristic-two
comparisons, allowing several indices to tie at both crossings.
