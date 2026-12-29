# DD. A lower bound and a finite list for the first numerator depth

<a id="result"></a>

## 1. The interval and its exception

In the [normalized polynomial system](dd-moving-crossings.md#data)
assume $h>0$ and $q_I>q_A$. Keep $J=(d+m)/2$, put
$t=J\theta_\alpha$ and write
$$
 \ell=v_2(f(0)),\qquad H=\ell+h,\qquad
 \lambda_\xi=2J(v_2(\xi)-\theta_\alpha)
       \quad\text{for each root of }D.
$$
Here $J$ is even, $t$ is an odd integer,
$\deg D=J$, $h$ is odd and $\ell\ge2h$ by the
[first indices](dd-moving-indices.md#result),
[root discs](dd-moving-discs.md#result) and
[cubic obstruction](dd-moving-cubic.md#result).
We prove
$$
  \boxed{\quad
    \lambda_\xi=1\quad\text{or}\quad
    \frac{2H-3}{3}\le\lambda_\xi<\frac{2H+1}{3} .
  \quad}                                                       \tag{1}
$$
If $H>3$, every root of depth one must also satisfy
$v_2(2+(TLf)(\xi))>1$.

Even allowing depth one, **for fixed $J,h,t$ there is a finite
list for $\ell$**. Put $r=\gcd(2t+1,J)$ and let $c$ count the
roots of depth one, with multiplicities. Then
$$
 \boxed{\begin{gathered}
    c=4jJ/r,\qquad 0\le 4j<r,\qquad j\in\mathbb Z,\\
    \mu=1+(2h-1)\frac{r}{r-4j},\qquad
    \frac{3\mu-1}{2}-h<\ell\le\frac{3\mu+3}{2}-h .
 \end{gathered}}                                               \tag{2}
$$
This gives two consecutive integer candidates for each $j$.
In particular if $c=0$, as always happens for $r=1,3$,
then $\ell\in\{2h,2h+1\}$. One can take the union over the odd
divisors of $J$ without knowing $t$.

All conclusions hold for identities. The passage from general lifts
uses the [same hypotheses](dd-moving-crossings.md#result)
on heights and algebraicity as the crossing theorem. The list
does not bound $J$ or give existence at any listed depth.

<a id="lower"></a>

## 2. A disc just past the depth of the root

The upper bound and positivity are the [cubic bound](dd-moving-cubic.md#result).
Suppose $0<\lambda=\lambda_\xi<(2H-3)/3$. We use a
[translated valuation](dd-moving-discs.md#setup) $v$,
giving $s-\xi$ weight $\tau$. At $\tau=v_2(\xi)$ the weight
$w=v(\delta D)$ is at most $\lambda/2$, by the term of degree
$J$ that has weight zero at $\theta_\alpha$. As $\tau$ increases,
$w$ increases continuously and strictly to infinity. Take a
rational $\tau>v_2(\xi)$ with $w$ just above $\lambda$. Then
$$
 \begin{gathered}
   v(\delta I)=w,\qquad v(TA)>w,\qquad v(TL f)=\lambda,\\
   v(F)=H-w>1+\min\left(\lambda,\frac{1+\lambda}{2}\right).
 \end{gathered}                                                 \tag{3}
$$
Indeed $X,Y$ reduce to 1 and $f$ leads at its constant term.
The translated $TL f$ has constant initial form, given by its
value at $\xi$. The strict comparison follows from
$3\lambda<2H-3$.

Write $y=v(G)$ and $P=1+TA+\delta I$. Since $P$ is a unit, the word
$$
       P(N-1)=TL f+\delta Zg-TA-\delta I                        \tag{4}
$$
gives $v(N-1)\ge x=\min(\lambda,w+v_2(Z)+y)$.
If $y\le0$, both $2x$ and $1+x$ exceed $2y$ while
$v(F^2+G^2)=2y$, contrary to the sphere. Thus $y>0$ and
$N-1$ has the same initial form as $TL f$.

Suppose either $\lambda\ne1$ or $v_2(2+(TL f)(\xi))=1$
at $\lambda=1$. Then $N^2-1$ has constant initial form and
weight $\min(2\lambda,1+\lambda)$. By (3), $G^2$ has this same
initial form. The normalized reduction of $G$ is consequently
a nonzero constant and $v(F)>v(G)+1$.

Now use
$$
           D^2\mid(Xg)^2+(Yf)^2
$$
from the [first crossing calculation](dd-moving-indices.md#first).
In the translated variable the normalized reductions of $Xg$
and $D$ are proportional, the latter vanishing at the origin.
The reduction of $Yf$ after removing its weight is a nonzero
constant and $v(Yf)-v(Xg)=v(F)-v(G)>1$. The
[remainder lemma](dd-moving-indices.md#lemma) requires the order
of the reduction of $Xg$ to exceed that of $D$ at the origin,
a contradiction. This proves (1) and the cancellation assertion.

<a id="counts"></a>

## 3. Even differences of intercepts

Give $s$ ordinary Gauss weight $\theta>\theta_\alpha$ and
write $v$ for this valuation. Now
$$
    0<w=v(\delta D)\le h,\qquad
    v(TL f)=2J(\theta-\theta_\alpha)\ge2w,\qquad
    v(F)=H-w\ge\ell .
$$
Again $v(TA)>w$, $v(\delta I)=w$. The argument at (4) with
$x=\min(w,w+v_2(Z)+y)$ excludes $y\le0$. Thus $v(N-1)=w$.
With $E=N-1-G$ the sphere gives
$$
      E^2=2(N-1)(1+E)-F^2,\qquad 2v(E)=1+w ,                   \tag{5}
$$
since $v(E)>0$ and $2\ell>1+h$.

For irrational $\theta$, the weight of any rational function
over $\mathbb Q$ has integral slope and integral intercept on
the linear piece containing $\theta$. Thus by (5) each such
piece of $w$ has even slope and **odd intercept**. When
$\theta$ passes a group of $n$ roots of $D$ at a common
valuation $\theta_*$, the slope drops by $n$ and the intercept
increases by $n\theta_*$. Hence
$$
                    n\in2\mathbb Z,\qquad
                    n\theta_*\in2\mathbb Z .                  \tag{6}
$$
In particular at $\theta_*=(2t+1)/(2J)$ the count $c$
is divisible by $4J/r$.

There is also a restriction on individual residues at this
weight. For $S=2^{-\theta_*}s$ the reduction of
$2^{-1/2}\delta D$ is $S^J$ times a polynomial in
$S^{-4J/r}$. Indeed (1) gives $w=1/2$ there. By (4) and (5)
the reduction equals the square of the reduction of
$2^{-3/4} E$. Divide $E$ by a rational monomial of weight
$3/4$ and degree $J/2$, which exists since $t$ is odd.
The resulting reduction lies in $\mathbb F_2(S^{2J/r})$,
because least indices of the numerator and denominator are
congruent modulo the denominator of $\theta_*$. Squaring proves
the restriction, using $\deg D=J$. Each nonzero residue root
therefore has multiplicity divisible by $2^{2+v_2(J)}$.
For $H>3$ such a residue root must also satisfy $1+S^{2J}=0$
by Section 2, since $(TLf)/2$ reduces to $S^{2J}$.

Finally $\sum_\xi\lambda_\xi=2hJ$ by
[summing the depths](dd-moving-cubic.md#sum). In particular
$c<J$. Removing the $c$ copies of 1 leaves the mean
$(2hJ-c)/(J-c)=\mu$. Applying the interval of (1) to that mean
gives exactly (2).

The [finite checks](../checks/dd/moving_crossings.py) test (5),
the weight comparisons and the arithmetic of (2) and (6).
