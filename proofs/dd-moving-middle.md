# DD. The interval where the first multiplier pays for the denominator

<a id="result"></a>

## 1. A restriction on the opposite order at height one

Use the [normalized DD identities](dd-moving-crossings.md#data)
with $h=1$, $\deg D>0$, $d=\deg I$, $m=\deg L$,
$M=d+m=\deg g$. By the [two orders](dd-moving-crossings.md#result)
and [last disc](dd-moving-last-disc.md#result) we have
$q_A\ge q_I$, $\alpha=q_A\in[0,1]$ and $\nu_\alpha(G)\ge0$.
The same reduction hypotheses apply to sequences as in the
crossing theorem.

Write
$$
 p=\nu_q(TA),\quad w=\nu_q(\delta I),\quad
 \lambda=-\nu_q(L)=-u-\kappa q,\qquad \kappa=m/d .
$$
Let $\beta$ be the zero of $p-\lambda=\nu_q(TLA)$.
It is unique by strict increase, and $\beta\ge\alpha$.
In fact [coincidence below one](dd-moving-coincidence.md#result)
is impossible.
We prove that if
$$
                         \alpha<\beta<1,                      \tag{1}
$$
then throughout $\alpha<q<\beta$ we have
$$
 \boxed{\quad
       \nu_q(G)=p,\qquad \nu_q(F)\ge\lambda,\qquad
                    i_g=d+2i_D\quad(q\text{ irrational}) .
       \quad}                                                 \tag{2}
$$
Here $i$ denotes the least index at an irrational weight.
In particular, writing $l,j$ for the smallest and largest
least indices of $D$ at $\alpha$,
$$
      \nu_\alpha(G)=0,\qquad l+j\le m,\qquad
               \nu_q(D)\le-\alpha+(q-\alpha)m/(2d)
                                 \quad(q\ge\alpha).           \tag{3}
$$
The second numerator has at least $d$ as its least
index throughout $q<\alpha$. If $\nu_\sigma(G)=-1$
with $\sigma<\alpha$ and $\lambda(\sigma)>1$,
the [outer reduction](dd-moving-outer-touch.md#strict)
must therefore be inseparable.
In fact the [outer orders](dd-moving-outer-orders.md#result)
force $\lambda(\sigma)=1$ at a unique such weight, and the
[strict slope](dd-moving-strict-slope.md#result) gives
$m/d>1/2$ and $\nu_1(D)<0$.
For $\alpha<1\le\beta$ the [higher crossing](dd-moving-high.md#result)
extends this conclusion in case I and gives a different pair
of slopes throughout case II.

<a id="positive"></a>

## 2. Two possible leading terms

For $q>\alpha$, $X,Y$ have only their constant terms leading,
by the two divisibilities. Put $a=\nu_q(D)\le0$. We have
$p=q+a$, $w=1+a$, and
$$
              \nu_q(F),\nu_q(G)>0\quad(q\text{ irrational}).  \tag{4}
$$
Here are details for this last assertion. If the sphere minimum
is negative on an irrational interval, $P$ is a unit there.
Only $TLf$ can attain the negative weight of $N$ in the word.
A minimum at $F$ would give $p-\lambda=0$ throughout the
interval. A minimum at $G$ gives
$M+i_f=i_g-i_D$, so $i_g=M$ and $i_f=i_D=0$.
The leading index $M$ of $g$ persists towards smaller weights,
where $G$ then has strictly positive slope. This contradicts
$\nu_\alpha(G)\ge0$. Thus $F,G$ have nonnegative weights,
strict at irrational weights by the minimum rule.

On an irrational interval let $t=\min(\nu_q(F),\nu_q(G))$.
Then
$$
                  \nu_q(N-1)\ge\min(t,1).
$$
For $t<1$ equality holds if the minimum is unique, by
$(N-1)(N+1)=F^2+G^2$. A tie with $t<1$ forces $t>1/2$
and $\nu_q(N-1)\ge1$. Indeed the two normalized leading
coefficients are both 1 in characteristic two and the
valuation of their sum of squares is $2t+1$.
If this is below two it requires a valuation $t+1/2$,
impossible at an irrational weight.

Now $\alpha<q<\beta$ gives $0<p<1$, $w>p$,
$\lambda>p$. In
$$
        P(N-1)=TLf-TA-\delta I+\delta Zg                       \tag{5}
$$
the four weights are $p+\nu_q(F)-\lambda,p,w$ and a
number greater than one. If $\nu_q(F)<\lambda$, the
first is less than both $p$ and $\nu_q(F)$. Thus
$\nu_q(G)=p+\nu_q(F)-\lambda<p$. Conversely $\nu_q(G)<p$
also forces $\nu_q(F)<\lambda$ and the same equality.
It would give $i_g=M+i_D+i_f$, hence $i_D=i_f=0$,
$i_g=M$. In that case $\nu_q(G)-p$ has strictly positive
slope $\kappa$ everywhere on its negative set in this
interval. It starts nonnegative at $\alpha$, an impossibility
by continuity. This proves
$$
                      \nu_q(F)\ge\lambda,\qquad \nu_q(G)\ge p .
$$
At least one is an equality by (5). On irrational weights
exactly one holds, giving the following possibilities.
$$
 \begin{array}{c|c|c}
       &\text{equality}&\text{indices}\\ \hline
  \mathrm{I}&\nu_q(G)=p&i_g=d+2i_D,\quad 2i_D\le m\\
  \mathrm{II}&\nu_q(F)=\lambda&i_f=i_D-m,\quad i_D\ge m
 \end{array}                                                  \tag{6}
$$

<a id="switch"></a>

## 3. A switch inside the interval

As $q$ increases the index $i_D$ cannot increase. A switch
can therefore be only from II to I. Suppose it takes place
at $q_*$, with largest least index $j_*$ of $D$ there.
Use $S_0$ for the scaled variable and primes for the
initial forms at this weight. At the switch $\nu(F)=\lambda>p$,
$\nu(G)=p<1$, so $N-1$ has the same leading form as $G$
by the sphere. Equation (5) yields
$$
                   g'=S_0^d D'(D'+S_0^m f').                 \tag{7}
$$
All initial forms are normalized by powers of 2 as in the
[root calculation](dd-moving-roots.md#roots).
Since $\deg g'\le M$ and $j_*\ge m$, we need $j_*=m$
and $D'+S_0^m f'=1$. By the left index in (6),
$f'=1$. Thus $D'=1+S_0^m$ and $a=0$. We have
$\lambda(q_*)=v_2(f(0))\ge1$.
Moreover the top term of $g$ leads alone for every $q<q_*$
by (7). Take $\sigma<\alpha$ with $\nu_\sigma(G)=-1$.
Then $\lambda(\sigma)>1$, contradicting the
[multiple-term theorem](dd-moving-outer-touch.md#result).

<a id="middle"></a>

## 4. The weight $\beta$

It remains to exclude II throughout the interval. At $\beta$,
$p=\lambda\in(0,1)$, $\nu(F)=p$, $\nu(G)\ge p$.
Since $\nu(N-1)\ge p$, the sphere reduced at weight $2p$
equates the square of the leading part of $N-1$ to the
sum of the corresponding squares of $F,G$. Equation (5)
therefore gives
$$
            f'+g'=S_0^d D'(D'+S_0^m f') .                   \tag{8}
$$
Here the reductions of $f,g$ are at weight $p+a$,
permitting $g'=0$. Put $j_*=\deg D'$. The left interval
gives $\deg f'=j_*-m$. This is positive since
$p+a<1$ and $v_2(f(0))\ge1$. Hence $j_*>m$ and
the right side if nonzero would exceed degree $M$.
Thus $D'=S_0^m f'$ and $g'=f'$.

Immediately to the right of $\beta$ the minimum $t$ is
less than $p$, by the equality of the initial forms
and their smallest indices. In fact throughout $\beta<q<1$
we must have
$$
           \nu_q(F)=\nu_q(G)=\lambda,\qquad
                         \lambda\ge1/2 .                      \tag{9}
$$
For if $t<p$, we have $p-\lambda>0$ and (5) gives
$\nu_q(N-1)>t$ at irrational weights. The tie calculation
forces $t>1/2$ and $\nu_q(N-1)\ge1$. Then the first two
terms in (5) must tie, proving (9). By continuity the
strict condition $t<p$ cannot stop before 1 since
$\lambda<p$ throughout. This proves (9) also at $q=1$
by taking limits.

<a id="one"></a>

## 5. The weight one

We first have $\nu_1(D)=0$. Otherwise $p=w<1$ here.
Since $\nu_1(N-1)\ge1$, the reduction of (5) requires
$$
                 S_0^M f'=(1+S_0^d)D' .
$$
The smallest index on the right is at most $d$, impossible.
Thus $p=w=1$, and $\lambda_1=\lambda(1)<1$ since
$\lambda$ decreases and $\lambda(\beta)<1$.
Write $j_1=\deg D'$ now at weight one. By (9),
$$
            \deg f'=\deg g'=j_1-m,\quad
                   \nu_1(f)=\nu_1(g)=\lambda_1 .
$$

If $\lambda_1>1/2$, then $\nu_1(N+1)>1$. To check the
sign, at $q>1$ sufficiently close to one, (5) gives
$\nu_q(N-1)=1$ since $TLf$ has strictly increasing weight
and $\delta I$ leads alone. By continuity
$\nu_1(N-1)=1$, giving the stated strict bound on $N+1$.
Reducing $P(N+1)$ after division by 2 gives
$$
                         1+(1+S_0^d)D'=S_0^M f' .
$$
Thus $D'=1+S_0^d$ by its degree. This forces $I=D$
and $\nu_q(I)=q$ for all $q<1$. At the last weight
$\sigma<\alpha$ where $\nu_\sigma(G)=-1$ we have
$\lambda(\sigma)>1$, since for $q<1$ the slope of
$\nu_q(G)$ is at most $\kappa$ and
$$
      1\le\nu_\alpha(G)-\nu_\sigma(G)
          \le\kappa(\alpha-\sigma)=\lambda(\sigma)-\lambda(\alpha).
$$
The [outer equation](dd-moving-outer-touch.md#strict)
would give $K^2+K=W$ with $W$ a nonzero constant numerator
over a nonconstant polynomial. Indeed the initial form of
$I$ is just $S_0^d$ and the least index of $g$ exceeds
$d$ by the positive slope immediately to the right.
This is impossible as in (5) of the
[descent](dd-moving-descent.md#word).

Finally suppose $\lambda_1=1/2$. Write $\theta_1$ in
lowest terms with denominator $b$. Then $b$ is even.
Put $V=S_0^b$. The polynomial $D'$ belongs to
$\mathbb F_2[V]$ while $f',g'$ belong to
$S_0^{b/2}\mathbb F_2[V]$. The sphere gives
$\nu_1(F+G)\ge1$ by $(F+G)^2=N^2-1+2FG$, so $f'=g'$.
Both
$$
          U=\overline{(N-1)/2},\qquad
          W=\overline{(Y f+Xg)/2}
$$
belong to $\mathbb F_2[V]$, using $N=H/(XY)$ with
$X,Y$ reducing to 1. Divide the sphere by four after
subtracting 1. This gives
$$
                     (U^2+U)D'^2=W^2+f'^2 .
$$
All terms of $f'^2$ are odd powers of $V$. Taking the
odd powers therefore shows $D'^2\mid f'^2$, contrary
to $\deg f'=j_1-m$. This proves (2).

<a id="bounds"></a>

## 6. The end indices

Taking the limit in (2) gives $\nu_\alpha(G)=0$.
At $\alpha$ the smallest least index of $g$ is $d+2l$,
so in particular the least indices stay at least $d$
to its left. The sphere in (2) of the
[disc calculation](dd-moving-descent.md#disc) gives
$D'\mid X'g'$ since $\nu_\alpha(F)=\lambda(\alpha)>0$.
Here $X'=1$ because $\alpha<1$. Thus
$d+2l+j-l\le M$, proving $l+j\le m$.
Finally $\nu_\alpha(D)=-\alpha$ and all slopes to its
right are at most $l/d\le m/(2d)$ by concavity.
In particular if $\nu_1(D)=0$, then
$\alpha\le m/(2d+m)$.
