# DD. Coincidence of the first two weights below one

<a id="result"></a>

## 1. The equality case

Keep the [normalized polynomial identities](dd-moving-crossings.md#data)
with $h=1$, $\deg D>0$, $q_A\ge q_I$ and $\alpha=q_A$.
As in the [middle interval](dd-moving-middle.md#result), $\beta$
denotes the unique zero of $\nu_q(TLA)$. We prove
$$
                  \boxed{\alpha=\beta<1\text{ is impossible}.}       \tag{1}
$$
For sequences we keep the [assumptions of the reduction](dd-moving-crossings.md#result).
The proof on identities first forces $\alpha=0$, $I=D$,
$m=d$ and the four initial forms in (7) below. The
[coefficient at half weight](dd-moving-coincidence-gap.md#result)
then gives the contradiction.

Write $p=\nu_q(TA)$, $w=\nu_q(\delta I)$, $\lambda=-\nu_q(L)$
and $M=d+m$. Coincidence means $\lambda(\alpha)=0$.
Use subscripts $-,+$ for the smallest and largest least
indices at $\alpha$. Let $l=D_-$ and $j=D_+$ there.

<a id="indices"></a>

## 2. A single term in the first numerator

On $\alpha<q<1$ we have $0<p<w$, $p<1$, $\lambda<0$,
and $X,Y$ have just their constant terms leading. By the
[positive weights](dd-moving-middle.md#positive),
$\nu_q(F),\nu_q(G)>0$ at irrational weights.
In the identity
$$
      P(N-1)=TLf-TA-\delta I+\delta Zg
$$
only $TA$ leads, so $\nu_q(N-1)=p$. By the tie calculation in
the same proof, exactly one of $F,G$ has weight $p$, the
other having strictly higher weight at irrational $q$.
In particular both have weight at least $p$ throughout,
including by continuity at $1$.

Now $\nu_\alpha(G)\ge0$ by the [last disc](dd-moving-last-disc.md#result).
Just to the left of $\alpha$, the
[outer word](dd-moving-outer-touch.md#result) gives
$$
              \nu_q(F)=\lambda(q)+\min(0,\nu_q(G)) .
$$
Thus $\nu_\alpha(F)=0$. At $\alpha$ we have $\nu(D)=-\alpha$
and $w=1-\alpha>0$, so $X$ still leads at its constant
term alone. The inequality $\nu_q(F)\ge p$ immediately to the
right now gives $f_-\ge d+2l$ by comparing right slopes.

If $\nu_q(G)\ge0$ immediately to the left we get
$f_+=j-m<d$. Hence $\nu_q(G)<0$ there and
$$
       d+2l\le f_-\le f_+=g_+-Y_+-m\le M-m=d .
$$
This forces $l=0$, $\alpha=0$, $Y_+=0$, $g_+=M$,
$f_-=f_+=d$, and $\nu_0(G)=0$. Just to the right it is $F$
that has weight $p$, so $g_->d$. We have also proved
$$
                         \nu_1(f),\nu_1(g)\ge1 ,              \tag{2}
$$
since $\nu_q(D)=0$ at nonnegative $q$.

On $q<0$ the leading term of $g$ is its top term alone.
The slope of $\nu_q(G)$ is at least $m/d$, so the unique
weight $\sigma$ with $\nu_\sigma(G)=-1$ satisfies
$\lambda(\sigma)\le1$. The [outer bound](dd-moving-outer-touch.md#weak)
gives equality. Thus $I$ leads at degree $d$ throughout
$(\sigma,0)$, proving $j=d$, $I=D$, $Y=1$.

<a id="degree"></a>

## 3. An upper bound on the slope

Put $x=\deg X\le d$ by $X\mid1+\delta D$. Write $k$ for
the degree of $F$ as numerator degree minus denominator degree.
The sphere gives degree $\max(k,m)$ for $N$ since leading
squares over the rationals cannot cancel. The word gives
degree $m+k$, since $\deg f\ge d>0$ and $\deg P=2d+x$.
Consequently $k=0$ and $N/G$ tends to a sign $\epsilon$ at
infinity. With $H=XN$ a [polynomial](dd-moving-discs.md#setup),
put
$$
                    K=DH-\epsilon Xg .
$$
We have
$$
     K(DH+\epsilon Xg)=f^2+(DX)^2,\qquad
     \deg K=d+x-m,\qquad m\le d+x\le 2d .                     \tag{3}
$$
Here the second factor on the left has degree $d+x+m$.

<a id="parity"></a>

## 4. The initial identity at zero

Use the scaled variable $S$ at $q=0$, with $\theta_0=\nu_0(s)$
of reduced denominator $b$. Set $V=S^b$, $u=S^d$ and $v=S^m$.
Both monomials have weight-zero lifts $T,L$, so $b\mid d,m$.
Write $B=D'$ for the normalized initial form of $D$, viewed as
a polynomial in $V$. Thus $B(0)=1$ and $\deg_V B=d/b$.
Write $g_*$ for the initial form of $g$. By Section 2,
$f'=u$, and $g_*$ starts strictly above $u$ in degree.

The sphere gives $\bar N=1+(u+g_*)/B$. Since $H=XN$ and
$X'=1$, this is a polynomial. Hence
$$
  \bar N=1+uJ,\qquad g_*=u(1+BJ),\qquad
       (1+uB)J=B+uv,\qquad J(0)=1 .                          \tag{4}
$$
The third equation follows from the word
$(1+uB)\bar N=1+u^2v$. Here $J$ is a polynomial in $V$.
Its degree gives $m\ge d$.

For $C=N-1-F-G$ we have $\nu_0(C)>0$ and
$$
       C^2/2=-F-G-FG-(1+F+G)C .
$$
The reduction on the right, after multiplication by $B^2$, is
$$
                 u\big(u+B(B+u)J\big).
$$
The bracket has constant term one, so $\nu_0(C)=1/2$.
The [dyadic parity rule](dd-moving-crossings.md#degree)
gives even $b$ and only odd powers of $V$ in this product.
In particular $c=d/b$ is odd, and
$$
                E=u+B(B+u)J\in\mathbb F_2[V^2].              \tag{5}
$$
By (4) we have $J\equiv B\bmod u$, so $E\equiv B^3\bmod u$.
The first odd exponent in $B$ would persist in $B^3$.
Thus $B=B_0+u$ with $B_0$ even in $V$ and $\deg_V B_0<c$.

<a id="comparison"></a>

## 5. Separating the two parities

Multiplying (5) by $1+uB$ and using (4) gives
$$
       E(1+u^2+uB_0)=u+u^3+B_0^3+uvB_0^2+u^2 vB_0 .           \tag{6}
$$
Write $n=m/b\in[c,2c]$ and $Q=1+u^2+B_0^2$ of degree $2c$
in $V$.

* If $n$ is even, the even and odd parts of (6) give
  $E(1+u^2)=B_0^3+u^2vB_0$ and
  $EB_0=1+u^2+vB_0^2$. Eliminating $E$ gives
  $Q^2=vB_0^2$, impossible by degrees.
* If $n$ is odd the two equations are
  $E(1+u^2)=B_0^3+uvB_0^2$ and $EB_0=1+u^2+uvB_0$.
  This gives $Q(Q+uvB_0)=0$. Thus
  $2c=c+n+\deg_V B_0$, forcing $n=c$ and $B_0=1$.

Consequently $m=d$, $J=1$ in (4), and the initial forms at
$q=0$ are
$$
             D'=1+u,\qquad f'=u,\qquad g'=u^2,\qquad
                             \bar N=1+u .                     \tag{7}
$$
The [next coefficient](dd-moving-coincidence-gap.md#result)
excludes these forms. The [checks](../checks/dd/coincidence.py)
include (4)–(6), with both parities of $n$.
