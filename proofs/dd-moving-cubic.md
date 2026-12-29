# DD. A cubic obstruction inside the first crossing

<a id="result"></a>

## 1. Root depths and numerator divisibility

In the [normalized DD system](dd-moving-crossings.md#data) suppose
$h>0$ and $q_I>q_A$, equivalently $\nu_h(D)<-h$. Use
$J=(d+m)/2$, $\ell=v_2(f(0))$ and $\theta_\alpha=(\alpha-a)/d$.
For **every root** $\xi$ of the common divisor $D$ we have
$$
    \boxed{\quad 0<2J(v_2(\xi)-\theta_\alpha)
                       <\frac{2\ell+2h+1}{3}.\quad}           \tag{1}
$$
In particular
$$
    \boxed{\quad \ell\ge 2h,\qquad h\ \text{odd}.\quad}        \tag{2}
$$
This covers both the paired and the unpaired cases in the
[second crossing list](dd-moving-list.md#result).
For $h=1$ it also requires $v_2(g(0))\ge2$ and $v_2(2+\delta)\ge3$.
In the [odd one-digit case](dd-odd-windows.md#depth) this removes
the entire depth $w=1$ in this order of the crossings.
The [lower bound on the root depths](dd-moving-depths.md#result)
also gives a finite list for $\ell$ at fixed $J,h$.

The calculation uses polynomial identities. The application to
general lifts retains [(V) and the algebraicity assumptions](dd-moving-crossings.md#result).
In particular this does not eliminate $w=1$ in other orders or
on loci outside the reduction.

<a id="lemma"></a>

## 2. A cubic in characteristic two

Let $U$ be a nonconstant polynomial over an algebraically closed
field of characteristic two. For constants $c\ne0$ and $e$,
there is no rational function $K$ with
$$
                     K^2+K=cU^2(U+e).                        \tag{3}
$$
Indeed $K$ has no finite pole, so it is polynomial, of degree
$3\deg U/2$. Differentiating gives $K'=cU^2 U'$. A nonzero
right side has degree at least $2\deg U$, impossible. Thus
$U'=K'=0$. Taking square roots of both polynomials and constants
gives another equation of the same form with a smaller positive
degree. This proves the assertion by descent, including $e=0$.

<a id="disc"></a>

## 3. Choosing a disc at a root of the common divisor

Recall from the [first crossing](dd-moving-crossings.md#first)
and the [root theorem](dd-moving-discs.md#result) that
$$
 \begin{gathered}
    \deg D=J,\qquad \nu_\alpha(D)=-h,\qquad
        v_2(\xi)>\theta_\alpha \text{ for all roots of }D,\\
    \alpha>h,\qquad \ell\ge1,\qquad
    \nu_\alpha(TL f)=0,\qquad \deg(TL)=2J .
 \end{gathered}
$$
The constant term of $f$ is nonzero and least at $\alpha$.
Both $X,Y$ have weight zero there and constant term 1.
Consequently for $\theta>\theta_\alpha$ all three polynomials
lead at their constant terms alone.

Put
$$
             b=\frac{2\ell+2h+1}{3},\qquad
             r=\frac{b-1}{2}=\ell+h-b .
$$
We have $b>h$. In fact the word at zero gives
$$
  (1+\delta)^2(f(0)^2+g(0)^2)
          =(1+\delta Zg(0))^2-(1+\delta)^2 .                 \tag{4}
$$
The right side has valuation at least $h+1$ by
$v_2(g(0))\ge1$ and $v_2(Z)\ge1$. The left side has valuation
at most $2\ell+1$ by the two-square rule over the rationals.
Hence $2\ell\ge h$ and $b>h\ge1$.

Suppose there is a root $\xi$ with
$t=v_2(\xi)-\theta_\alpha$ satisfying $2Jt\ge b$. Give
$s-\xi$ variable weight $\tau\ge v_2(\xi)$ as in the
[translated valuations](dd-moving-discs.md#setup), writing $v$
for the resulting Gauss valuation. At the starting weight
$v(\delta D)\le h$ by $D(0)=1$. It increases continuously and
strictly to infinity since $D(\xi)=0$. Choose $\tau$ so that
$$
                          v(\delta D)=b .
$$
It is rational and strictly larger than $v_2(\xi)$. After
$s=\xi+2^\tau S$, write $U$ for the reduction of
$2^{-b}\delta D$. It is nonzero with zero constant term, hence
nonconstant. Here and below the powers of 2 can be taken in
a common finite extension of $\mathbb Q_2$.

In this valuation $X,Y$ reduce to 1, and $f$ has constant
initial form of weight $\ell$. The monomials $T,L$ also have
constant initial forms. Thus
$$
 \begin{gathered}
   v(F)=r,\qquad v(\delta I)=b,\qquad
   v(TA)=\alpha+dt+b-h>b,\qquad v(TL f)=2Jt\ge b .
 \end{gathered}                                               \tag{5}
$$

<a id="sphere"></a>

## 4. The two signs of the sphere

First $v(G)\ge r$. Otherwise write $y=v(G)<r$. Since
$P=1+TA+\delta I$ is a unit, the word gives
$$
 v(N-1)\ \ge\ x=\min(b,b+v_2(Z)+y).
$$
Both $2x$ and $1+x$ are strictly larger than $2y$. For $x=b$
use $2y<2r=b-1$, and in the other case $y<0$.
Thus $v(N^2-1)>2y$, whereas $F^2+G^2$ has weight $2y$.

Now $\delta Zg$ has weight greater than $b$. The word
$$
           P(N-1)=TL f+\delta Zg-TA-\delta I
$$
shows that $2^{-b}(N-1)$ reduces to $e+U$ with $e$ constant.
This includes equality $2Jt=b$, when $TL f$ contributes a
nonzero constant. The reduction is nonconstant, so $v(N-1)=b$.
As $b>1$, $(N+1)/2$ reduces to 1.

Adjoin $\mathrm i$ with $\mathrm i^2=-1$ and put
$$
             E=\frac{G}{\mathrm i F},\qquad K_*=\frac{E-1}{2}.
$$
The sphere gives
$$
          K_*^2+K_*=-\frac{N^2-1}{4F^2}
             =-\frac{(N-1)(N+1)D^2X^2}{4f^2}.                \tag{6}
$$
The right side has valuation $b+1-2-2r=0$, so $K_*$ is integral.
By the reductions above its residue solves (3) with a nonzero
constant $c$. This contradiction proves (1).

<a id="sum"></a>

## 5. Summing the root depths

Factor $D$ with constant term 1. Since all its roots are above
$\theta_\alpha$, counting with multiplicities gives
$$
          \sum_{D(\xi)=0}(v_2(\xi)-\theta_\alpha)
                          =-\nu_\alpha(D)=h .
$$
Summing (1) gives $2h<b$, or $2\ell>4h-1$. This proves the first
inequality of (2) by integrality.

For $h>1$ the right side of (4) has valuation exactly $h+1$
from $-2\delta$. Since $2\ell\ge4h$, the term in $g(0)^2$
must give this valuation by itself. In particular $h$ is odd.
For $h=1$ the right side of (4) has valuation at least three
since $v_2(2+\delta)\ge2$. Thus $v_2(g(0))\ge2$ as $\ell\ge2$.
Returning to (4) gives $v_2(\delta(2+\delta))\ge4$ and
$v_2(2+\delta)\ge3$.

In an odd one-digit specialization $\delta=10b(0)/c$ with $c$
odd. The evaluated $b_2$ agrees with $b(0)$ modulo 4, by the
small coefficient heights and the growing decimal argument.
Since $m_2\ge2$ eventually,
$w=v_2(5(10^{m_2}b_1+b_2)+c)\ge2$ as claimed.

The [finite checks](../checks/dd/moving_crossings.py) include
the identity (6), the strict comparisons in Section 4 and a
search for (3) over $\mathbb F_2$.
