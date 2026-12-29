# DD. Crossing at or above weight one

<a id="result"></a>

## 1. A dichotomy for all first crossings below one

Use the [normalized DD identities](dd-moving-crossings.md#data)
with $h=1$, $\deg D>0$, $q_A\ge q_I$ and $\alpha=q_A<1$.
Keep
$$
   p=\nu_q(TA),\qquad w=\nu_q(\delta I),\qquad
   \lambda=-\nu_q(L),\qquad M=d+m .
$$
Write $\beta$ for the zero of $p-\lambda$. We have $\beta>\alpha$
by the [coincidence exclusion](dd-moving-coincidence.md#result).
We show, **without an upper bound on $\beta$**, that
$$
        \boxed{\quad 0<\alpha<1,\qquad -1<\nu_1(D)<0 .\quad}  \tag{1}
$$
In particular $D$ must have a root above weight one. There are
only two possibilities. Below $i$ denotes the index of the
least term at an irrational weight.

* **I.** On $\alpha<q<\min(\beta,1)$ we have $\nu_q(G)=p$.
  All the [strict slope bounds](dd-moving-strict-slope.md#result)
  and the [outer cancellation](dd-moving-cancellation.md#result)
  hold. In particular $m/d>1/2$, $\nu_\alpha(G)=0$ and there
  is a root of $Y$ strictly between $\sigma$ and $\alpha$.
  For $\beta\ge1$ we also have $\alpha>2/3$.
  The [two ranges at weight one](dd-moving-unit-parity.md#result)
  force $m_2+v_2(B)-v_2(b)$ even in this alternative.
* **II.** Necessarily $\beta>1$, $1/2\le\alpha<1$ and $m<d$.
  Throughout $\alpha<q<1$ we have
  $$
     \boxed{\quad \nu_q(F)=\lambda,\qquad \nu_q(G)=w,\qquad
              i_f=i_D-m,\qquad i_g=2i_D .\quad}              \tag{2}
  $$
  In particular $m\le i_D\le M/2$ and $\nu_\alpha(G)=1-\alpha>0$.

The arguments apply to individual identities. As before,
their use on arbitrary sequences has
[extra hypotheses](dd-moving-crossings.md#result).

<a id="common"></a>

## 2. The two alternatives

On $\alpha<q<\min(\beta,1)$ the
[two alternatives](dd-moving-middle.md#positive) and
[no switch](dd-moving-middle.md#switch) apply verbatim.
They use only $0<p<1$, $p<w$, $p<\lambda$ on that interval.
Thus either I holds, or $\nu_q(F)=\lambda$, $\nu_q(G)\ge p$
there with $i_D\ge m$. In the second case $\beta\ge1$ by
[the middle calculation](dd-moving-middle.md#middle).

Throughout both cases the largest least index $j$ of $D$ at
$\alpha$ satisfies $j<d$. Indeed if $j=d$, then $I=D$ leads
at degree $d$ alone below $\alpha$. On that interval $\nu_q(G)$
is concave with slopes at most $m/d$. Since $\nu_\alpha(G)\ge0$
and $\lambda(\alpha)>0$, at $\nu_\sigma(G)=-1$ we have
$\lambda(\sigma)>1$ and both one-sided slopes of $\nu_q(G)$
are positive. The [outer equation](dd-moving-outer-touch.md#strict)
would give $K^2+K=I'/g'$ at $\sigma$. The right side in the
scaled variable has constant numerator and nonconstant
denominator since the smallest index of $g'$ exceeds $d$.
This contradicts the [reduced numerator](dd-moving-descent.md#word).

<a id="first"></a>

## 3. Alternative I

For $\beta<1$ the claims are proved in the
[strict slope argument](dd-moving-strict-slope.md#result).
Suppose $\beta\ge1$. On $\alpha<q<1$, the equality
$\nu_q(G)=p$ and $\nu_q(F)\ge\lambda$ give the same
[end indices](dd-moving-middle.md#bounds) by continuity at
$\alpha$. In particular $g_-=d+2l$ there, with $l$ the
smallest least index of $D$, and $l+j\le m$.

These data suffice for the [outer orders](dd-moving-outer-orders.md#inside).
The initial identity (4) there uses only $\lambda(\alpha)>0$,
$w(\alpha)>0$, $\nu_\alpha(G)=0$ and the indices just obtained.
All subsequent arguments there are at or below $\alpha$.
Thus the same orders and $\lambda(\sigma)=1$ follow.
For the [bound on $f$](dd-moving-strict-slope.md#right), now use
$$
          \nu_1(f)\ge\lambda(1)+\nu_1(D)
                           \ge1+2\nu_1(D)
$$
directly. This is the only input from the right of $\alpha$
needed for the [remaining slope comparisons](dd-moving-strict-slope.md#bounds).
Consequently the strict bounds, (1), and the
[cancellation and interior root](dd-moving-cancellation.md#result)
follow unchanged. In particular $\lambda(\alpha)<1/2$ by
[the slope sum](dd-moving-cancellation.md#leaving), since
$t\le\deg Y-e<m$ in that notation. Here
$\deg Y-e\le\deg D-j\le m-2j-e$.
But $\lambda(1)\ge 1+\nu_1(D)\ge1-\alpha$. Thus
$(1+m/d)(1-\alpha)\le\lambda(\alpha)<1/2$
and $\alpha>2/3$.

<a id="second"></a>

## 4. Alternative II at weight one

Take $a=-\nu_1(D)\in[0,\alpha]$, $r$ the largest least index
of $D$ at one and $\lambda_1=\lambda(1)$. We have
$$
 \begin{gathered}
 m\le r\le j<d,\qquad \deg f'=r-m,\qquad
 \lambda_1\ge1-a,\qquad \nu_1(f)=\lambda_1-a,\qquad
 \nu_1(g)\ge1-2a .
 \end{gathered}                                               \tag{3}
$$
Primes in this section use the scaled variable $S$ at weight
one. We reduce $f$ at its actual weight, $g$ at $1-2a$,
allowing $g'=0$ unless indicated. Recall that $\nu_q(G)>0$
at irrational $q>\alpha$. For $q$ just above one the term
$\delta I$ leads alone in
$$
             P(N-1)=TL f-TA-\delta I+\delta Zg .               \tag{4}
$$
Indeed at one the weight of $TLf$ equals $1-a$ and its
slope is at least $M/d>1$, while the slope of $w$ is at most
one. At one itself the weight of $N-1$ is at least $1-a$.

### If $a=0$

Here $\nu_1(F),\nu_1(G)\ge1$. Set $U=\overline{(N-1)/2}$.
The word and sphere give
$$
      U=D'+S^d(D'+S^m f'),\qquad
                 D'^2(U^2+U)=(f_*+g')^2 ,
$$
where $f_*=f'$ for $\lambda_1=1$ and zero otherwise.
Since $D'(0)=1$, we have $\deg U=d+\deg(D'+S^m f')>r$.
It follows that
$$
           r+d+\deg(D'+S^m f')=\deg(f_*+g')\le M .
$$
Thus $r=m$ and $g'$ has degree $M$. The top term of $g$
leads alone below one. At any $\sigma<\alpha$ with
$\nu_\sigma(G)=-1$ we have $\lambda(\sigma)>\lambda_1\ge1$,
contrary to [the multiple term condition](dd-moving-outer-touch.md#result).

### If $a>0$

Now $0<1-a<1$. Reducing (4) and the sphere at this weight gives
$$
        f_*+g'=D'^2+S^dD'(D'+S^m f'),                        \tag{5}
$$
where $f_*=f'$ for $\lambda_1=1-a$ and zero otherwise.
Indeed the initial form of $N-1$ at $1-a$ is the sum of
those of $F,G$, by squaring at $2(1-a)$.

If $D'+S^m f'\ne0$, the right side has degree at least
$d+r>2r$. Therefore $r=m$ and $g'$ has degree $M$.
Now $\deg f'=0$ implies $\lambda_1-a=v_2(f(0))\ge1$.
Again the top term of $g$ below one is impossible.
We conclude
$$
                             D'=S^m f' .                       \tag{6}
$$
If $\beta=1$, then $\lambda_1=1-a$ and $\nu_1(F)=1-a$.
Just to the right, $\nu_q(N-1)=w<1$ by (4), forcing
$\nu_q(F)\ge w$ by the [tie calculation](dd-moving-middle.md#positive).
Writing $r_0$ for the smallest index in $D'$, the right
slopes therefore require the smallest index in $f'$ to
be at least $2r_0$. But it is $r_0-m$ by (6). Thus
$\beta>1$ and (5) gives $g'=D'^2$.

<a id="propagate"></a>

## 5. Following the second numerator to the left

For irrational $\alpha<q<1$ we have $\lambda>w$ since
$\lambda_1>w(1)$. In
$$
             P(N-1)=T(Lf-A)-\delta I+\delta Zg                \tag{7}
$$
the last term has weight greater than $w$. If $\nu_q(G)>w$,
both fractions have weight greater than $w$ and $w<1$.
Thus $T(Lf-A)$ must tie with $\delta I$. This is impossible
since its least index is at least $d$ while $i_I=i_D\le j<d$.

If $\nu_q(G)<w$, then $\nu_q(N-1)=\nu_q(G)$ and (7) gives
$$
                  i_g-i_D=d+i_{Lf-A}\ge d .
$$
Since $i_D\ge m$, we need $i_g=M$, $i_D=m$ and $i_f=0$.
This gives $\lambda=v_2(f(0))-\nu_q(D)>1$ and again a lone
top term of $g$ at a smaller $\sigma$ with $\nu_\sigma(G)=-1$.
This is impossible as before. Thus $\nu_q(G)=w$, proving (2).
Equation (7) now implies $\nu_q(T(Lf-A))\ge w$. The constant
coefficient of $Lf-A$ is $-1$, so $q\ge w$. Taking the limit
at $\alpha$ gives $\alpha\ge1-\alpha$, proving the last bound.

<a id="root"></a>

## 6. The highest root of $D$

Both alternatives give (1). In fact the results of this section
also apply at $\alpha=1$. There $\nu_1(D)=-1$ by the first
crossing, with $X,Y$ of weight zero by continuity from the
right. Since $\nu_1(G)\ge0$, the [outer word](dd-moving-outer-touch.md#result)
gives $\nu_1(F)=\lambda(1)$ by continuity. Thus
$\nu_1(TLf)=w(1)=0$.

Let $\rho>1$ be the largest weight of a root of $D$.
At one $\nu_1(TLf)\ge w(1)$ also in I,
since $\nu_1(F)\ge\lambda(1)$ when $\beta\ge1$ and
$\nu_1(F)\ge p(1)>\lambda(1)$ otherwise.
Thus (4) gives $\nu_q(N-1)=w<1$ throughout $1<q<\rho$.
At irrational weights exactly one of $F,G$ has this weight.
With $C=N-1-F-G$, the identity
$$
             C^2/2=-F-G-FG-(1+F+G)C
$$
gives $\nu_q(C)=(1+w)/2$. Indeed $\nu_q(C)>w$ by
squaring $N-1$ at weight $2w$. As $w=1+\nu_q(D)$, this forces
both $i_D$ and $v_2([s^{i_D}]D)$ to be even on each open piece.

At $\rho$ we have $\nu_\rho(D)=0$,
$\nu_\rho(f),\nu_\rho(g)\ge1$, and
$\overline{(N-1)/2}=D'$ by (4). Taking $f',g'$ at weight one
and writing $V=S^b$ for $b$ the denominator of $\nu_\rho(s)$,
the sphere gives
$$
  D'^2(D'^2+D')=(f'+g')^2,\qquad
  \boxed{\quad D'=B^2,\qquad f'+g'=B^3(B+1),
                            \quad B\in\mathbb F_2[V] .\quad}   \tag{8}
$$
Indeed all reductions belong to $\mathbb F_2[V]$ and the first
identity forces $D'$ to be a square there.

The [finite tests](../checks/dd/high_crossing.py) check the
degrees in (3)–(6) and the square condition at the highest root.
