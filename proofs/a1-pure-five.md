# A1. Two weights at 5 for the remaining pure equal prefixes

<a id="result"></a>

## 1. Exclusion at odd degree

Take $b_1=b_2=10^e$, $b_3=10^{e+\delta}j$ with $\gcd(j,10)=1$,
$L=e+\mathrm{digits}(j)$ and $g=-s_3$. Use the
[polynomial identities](a1-pure-bound.md#notations) with $\delta\le g$.
Write $d,f,p,l$ for the degrees of $10^{e+1},10^g,10^k,10^L$
and $h$ for the loss of degree in the primitive representatives.
Use the slopes and displacements
$$
 \begin{gathered}
 \gamma=f/d,\quad \kappa=p/d,\quad \ell=l/d,\\
 Y=g-\gamma(e+1),\qquad Z_0=k-\kappa(e+1),\qquad
 R=L-\ell(e+1).
 \end{gathered}
$$
We prove the necessary conditions
$$
 \boxed{\begin{gathered}
       d\ \text{even},\qquad R\ge0,\\
       R>0,\quad Z_0<\kappa R/2
               \quad\Longrightarrow\quad f+p+h\le d .
 \end{gathered}}                                               \tag{1}
$$
Here the degree is in the actual polynomial parameter, including
any divisions made in passing to rational functions.
The odd-degree exclusion also applies after
[reflection](a1-pure-reflection.md#reflection). Thus, under
[(V)](window-torus.md#scope), for some absolute $\eta>0$
all sufficiently large pure equal-prefix lifts with **even $e$**
have
$$
                             g\le (1-\eta)e .                 \tag{2}
$$
Indeed $\delta>g$ already gives [finiteness](a1-pure-large.md#result).
If (2) fails, the [elementary bounds](a1-balanced-windows.md#pure)
give convergent length ratios on a subsequence with $\gamma\ge1$.
Reflection then supplies odd $d$, a contradiction.
The same exclusion on an individual
[prescribed ray with a fixed divisor polynomial](a1-pure-rays.md#conclusion)
in the range of that reduction is unconditional. These are
ineffective assertions about sequences. They do not rule out
individual lifts.

The [common root test](a1-pure-overlap.md#result) strengthens
the last line of (1) to require $5\mid\gcd(d,e+1)$ and $l>d$.
It also gives odd reduced denominator of $\ell$ without
a parity assumption on $e$.

The argument uses two different weights at $5$. At the second one,
either the leading part of the last numerator has a term of very
low degree, or a pair of conjugate polynomials has two different
reductions. In the first case we have to continue varying the weight.
In the second case **all** roots of one member of the pair must
belong to a single circle. Conjugation then forces a polynomial
of too small degree to contain both members.

<a id="setup"></a>

## 2. Polynomial data and the two weights

Work at a rational coefficient specialization, with no further
use of (V). Write
$$
 \begin{gathered}
 M=10^a s^d,\quad Q=1+M,\quad G=10^g,\quad Z=10^k,\quad
 W=10^L,\quad m=10^\delta,\quad h_0=Q/j,\\
 d\le l<2d,\qquad l/2<f\le l,\qquad p>0,\qquad
 u=\deg m\in\{f,l-f\}.
 \end{gathered}
$$
The displayed powers denote monomials with the given values
at $s=10^b$, so $a=e+1-bd$ and similarly for the others.
The degree bounds follow from [the displacement inequality](a1-pure-negative.md#result).
The polynomial $j$ divides $Q$, has degree $l-d$ and has
5-adic unit constant term. For the last claim use the unit
value $j(10^b)$, as $b$ grows proportionally to $e$ and the
coefficient heights are $o(e)$ logarithmically.

Use the [primitive polynomials](a1-pure-reflection.md#primitive)
$x,y,z,H$ over $\mathbb Q$. Set
$$
 X=jx,\quad D=jy,\quad P=z/m,\quad V=(H-z)/m,\quad
 C=W h_0,\quad K=WMZ/j,\quad T=W/(Gj),\qquad n=d+l+p .
$$
In particular $P$ is a Laurent polynomial. We need the following
identities and bounds from [the word and sphere](a1-pure-bound.md#notations):
$$
 \begin{aligned}
 KX+TD&=(1+C)V+CP,\\
 X^2+D^2&=V(V+2P),\\
 \operatorname{ord}_0 V&\ge u,\qquad V\in\mathbb Q[s],\\
 \operatorname{supp}P&\subseteq [-u,l-f-h],\\
 \deg y&=d+f+p-h,\quad \deg V=l+f+p-h,\quad
 \deg H=l+u+f+p-h .
 \end{aligned}                                                  \tag{3}
$$
For example, the first identity follows by multiplying the word
by $WQ$. For $u>0$ the order of $V$ uses $H(0)=z(0)\ne0$
and $(H-z)(H+z)=m^2j^2(x^2+y^2)$.

Give $M$ weight $\lambda$ for the 5-adic Gauss valuation $\nu$.
Thus $\nu(s)=(\lambda-a)/d$. At a rational weight substitute
$s=5^{\nu(s)}S$ over an algebraic closure, using compatible roots.
After removing the weight of a nonzero polynomial, its reduction
has precisely the monomials of minimum weight. We also use reduction
at a specified lower bound, giving zero if the weight is higher.
Orders and degrees of reductions refer to $S$. As $\lambda$
increases, the indices of the least terms of a Laurent polynomial
are nonincreasing. The slope on an interval with unique index $i$
is $i/d$.

All roots of $Q$ have valuation $-a/d$. Consequently $j$ and
$h_0$ have just their constant terms leading at positive $\lambda$
and just their highest terms at negative $\lambda$. This gives
$$
 \begin{aligned}
 w=\nu C&=R+\ell\lambda+(2-\ell)\min(0,\lambda),\\
 q=\nu(MZ/Q)&=Z_0+\kappa\lambda+\max(0,\lambda),\\
 \nu K&=w+q,\qquad \nu T=w-\nu(GQ).
 \end{aligned}                                                  \tag{4}
$$
The weights of these expressions are the same as at 2.
Use the balanced weight $\lambda_b=-(Y+Z_0)/(1+\gamma+\kappa)$.
By [the balanced comparison](a1-pure-norm.md#comparison)
$$
        \nu(MGZ)=0,\qquad \nu(GQ)<0,\qquad w>0
                      \quad\text{at }\lambda_b .
$$
In particular $q>0$ there, and $\nu(GQ)<0$ for $\lambda\le\lambda_b$.

Let $\lambda_0$ be the zero of $w$. We will prove impossibility
under the three conditions
$$
 \lambda_0\ne0,\qquad q(\lambda_0)<0,\qquad
        \lambda_0<0\ \Longrightarrow\ f+p+h>d .                \tag{5}
$$
Then $\lambda_0<\lambda_b$. There is a unique zero $\lambda_1$
of $w+q$ strictly between them. Up to but excluding $\lambda_b$,
$$
                  \nu K<\nu T
$$
by $K/T=MGZ$.

For $R<0$ we have $\lambda_0=-R/\ell>0$ and $q(\lambda_0)<0$
by [the strict sign at this weight](a1-pure-negative.md#even).
That sign was obtained before imposing even $L$ in the coefficient
argument there. For $R>0$ we have $\lambda_0=-R/2$ and
$q(\lambda_0)=Z_0-\kappa R/2$. Thus exclusion under (5)
proves the displacement assertions in (1). If $d$ is odd,
[the zero weight test](a1-pure-zero-weight.md#result) requires
odd $R$, and for $R>0$ it gives $2Z_0<-R$ and $f\ge d+h$.
This proves the odd-degree conclusion as well.

<a id="first"></a>

## 3. The first weight and the interval up to the second

Write $v=\nu V$ and $b_*=\nu P$. We claim
$$
        b_*>v \quad(\lambda_0\le\lambda<\lambda_1),
          \qquad b_*\ge v\quad(\lambda=\lambda_1).              \tag{6}
$$

At $\lambda_0$, the initial form of $C$ is $c S^t$ with
$c\ne0$, where $t=l$ for $\lambda_0>0$ and $t=2d$ otherwise.
By (5) and $d+f>l$,
$$
                             t+l-f-h<n .                      \tag{7}
$$
If $b_*<v$, the right side of the word has weight $b_*$.
We must have $\nu D>b_*$. Otherwise the sphere would force
$\nu X=\nu D$, and $KX$ would be strictly below $b_*$
and $TD$. Thus $KX$ must supply the leading term. All its
degrees are at least $n$, while those of $CP$ in reduction
are smaller by (7). This is impossible.

Suppose $b_*=v$ at some $\lambda_0\le\lambda<\lambda_1$.
Here $\nu K<0<\nu T$ and $\nu D\ge v$ by the same comparison.
The word now requires $\nu X>v$. At weight $v$ denote the
reductions by $P_*,V_*,D_*$. The sphere gives
$$
                       D_*^2=V_*(V_*+2P_*).                  \tag{8}
$$
Write $a_-,a_+$ for the smallest and largest exponents of
$P_*$ and $v_-,v_+$ for those of $V_*$.

At $\lambda_0$ the coefficients of
$$
                 V_*+c S^t(V_*+P_*)
$$
below degree $n$ vanish. By (7) we must have $v_-=t+a_-$.
Also $a_+-a_-<t$. This is immediate for $t=2d$ from (3).
For $t=l$, if $u=l-f$ the width is at most $2(l-f)-h<l$.
If $u=f$, use $a_-=v_--l\ge f-l$ for the same bound.
Thus $v_->a_+$, and cancellation at $t+a_+$ forces
$v_+\ge t+a_+$. This gives
$$
                      v_->a_+,\qquad v_++a_->2a_+ .           \tag{9}
$$

Strictly between the weights, $w>0$ and the leading word
requires $v_-\ge n$ since $KX=WMZx$. Again (9) holds, using
$$
                   n-u-2(l-f-h)\ge d+p+f-l+2h>0 .
$$
In either case (8) is impossible. Indeed
$\operatorname{ord}_0 D_*=(a_-+v_-)/2>a_-$, and
$\deg D_*=v_+$. Both factors of
$$
             (V_*+P_*-D_*)(V_*+P_*+D_*)=P_*^2
$$
have order $a_-$ and one has degree $v_+$, contradicting (9).
This proves (6) by continuity.

<a id="second"></a>

## 4. The second weight

Take $\lambda=\lambda_1$, where $\nu K=0<\nu T$ and $w>0$.
By (6) the right side of the word has weight $v$.
The sphere and word imply $\nu D\ge v$ and $\nu X=v$.
Use a bar for reduction, taking $P,D$ at weight $v$ even
if the reduction is zero. We have
$$
 \overline V=c_1 S^n\overline x,\qquad
 \overline X=\overline j\,\overline x,\qquad
 \overline X^2+\overline D^2=\overline V(\overline V+2\overline P),
                   \qquad c_1\ne0 .                           \tag{10}
$$
In particular $\overline x\ne0$. Put $i=\deg\overline x$,
$r=\deg\overline V=n+i$ and $b_j=\deg\overline j\le l-d$.
Then
$$
                     i\le f-d-h .                             \tag{11}
$$
The term $\overline V$ has strictly larger degree than
$\overline X,\overline P$. Thus for some choice of sign
$\overline D=\pm(\overline V+E)$ with $E$ polynomial
of degree less than $r$. By (10),
$$
               2(\overline P-E)=
                      \frac{\overline X^2+E^2}{\overline V}.    \tag{12}
$$
Here and below a zero has degree $-\infty$. By (11),
$$
       2\deg\overline X-r=i+2b_j-n
             \le f+l-4d-p-h<f-2d<0 .
$$
Consequently $\deg E\le l-f-h$ whenever $E\ne0$.
Indeed a larger degree on the left of (12) could not be
matched on the right. In particular
$$
                 2\deg E-r\le 2(l-f-h)-n<-u .                \tag{13}
$$

<a id="low"></a>

### A possible negative power

Suppose $\overline P-E\ne0$. It has order at least $-u$,
so (12) and (13) give
$$
                  -u\le\deg(\overline P-E)< f-2d .
$$
This rules out $u=l-f$ since $l<2d$. Thus $u=f$.
As $E$ is polynomial and $f<2d$, the reduction $\overline P$
is nonzero with a term of exponent strictly below $f-2d$.
In particular $b_*=v=\nu X$ at $\lambda_1$. At every
$\lambda>\lambda_1$ **all** leading indices of $P$ are
strictly below $f-2d$ by monotonicity. Hence
$$
 b_*<\nu X,\qquad
 \deg\big(\text{initial form of }CP\big)<f
                      \qquad(\lambda>\lambda_1)               \tag{14}
$$
since $X$ is a polynomial and $\deg C=2d$.

Track $b_*+w-v$ from its strictly positive value at $\lambda_1$.
Whenever this difference is nonnegative and
$\lambda_1<\lambda<\lambda_b$, we have $\nu(TD)>v$.
Otherwise $\nu D\le v-\nu T<v-w$, so
$2\nu D<\min(2v,v+b_*)$. The sphere forces
$\nu X=\nu D$ and then $\nu(KX)<v$, impossible in the word.

If the difference first vanishes inside this interval,
$CP$ contributes below degree $f$ by (14) and cannot cancel
against $V$ or $KX$, whose orders are at least $u=f$ and
$n$ respectively. Otherwise $v=\nu K+\nu X$ throughout the
interval, so by continuity
$$
                   b_*+w-v=b_*-\nu X-q<0
                              \qquad(\lambda=\lambda_b)
$$
by (14) and $q(\lambda_b)>0$. This again requires an earlier
zero. Thus $\overline P=E$ in (12).

<a id="pair"></a>

### Two conjugate polynomials

Equation (12) gives $\overline P=\pm\mathrm i\,\overline X$,
using $\mathrm i^2=-1$ in the residue field. From
$\deg\overline P$ and $\deg\overline D$ we have
$$
           b_j+i\le l-f-h,\qquad
           n+i\le b_j+d+f+p-h .
$$
Adding gives $i=h=0$ and both inequalities are equalities.
In particular $\overline x$ is a nonzero constant,
$\overline V$ is a monomial and $\overline j$ divides
$\overline V$ by (10) and $\overline D=\pm(\overline V+\overline P)$.
Therefore $\overline j$ is also a monomial. Dividing the last
identity by $\overline j$ now gives
$$
           \overline y=c_2 S^{d+f+p}\pm\mathrm i\,\overline x,
                    \qquad c_2\ne0,\qquad \nu y=\nu x .
$$
The binomial uses the full degree of $y$.

Choose a 5-adic embedding of $\mathbb Q(\mathrm i)$.
Of the two conjugate polynomials $y+\mathrm i x,y-\mathrm i x$,
one has reduction consisting of this highest term and a nonzero
constant, and the other has just the highest term.
Every root of the first has valuation $\nu(s)$ at this weight.
Indeed after scaling, the constant and leading coefficients
are units and every coefficient is integral, so a root could
have neither positive nor negative valuation. The second has
no root of this valuation, nor does $V$, since both reduce
to monomials.

The first polynomial therefore divides $H+z$ by
$$
         V(H+z)=m j^2(y+\mathrm i x)(y-\mathrm i x).
$$
The divisibility holds over $\mathbb Q(\mathrm i)$ by polynomial
division. Since $H+z$ has rational coefficients the other
polynomial divides it too. They are coprime by their disjoint
root valuations. This would require
$$
       2(d+f+p)\le l+u+f+p,
$$
impossible since $u\le f$ and $l<2d$. This proves (1).

The [algebra checks](../checks/a1/pure_five.py) cover the two word
coordinates, the Laurent degree comparisons and the conjugate
factor argument on small examples.
