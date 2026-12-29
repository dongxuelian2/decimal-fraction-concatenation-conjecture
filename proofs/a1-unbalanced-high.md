# A1. Excluding the larger dyadic depth for any last denominator

<a id="result"></a>

## 1. The remaining order

Assume [(V)](window-torus.md#scope). For $b_1=b_2=10^e$,
$e\ge1$, and **any** $b_3$, outside a finite set
$$
             \boxed{0<\delta_5<\delta_2<g,\qquad
                   m_3=g+2\delta_2 .}                        \tag{1}
$$
Use the [two decimal orders](a1-unbalanced-tail.md#result).
We need only exclude $\delta=\delta_2>g$ in that reduction.
In particular $L=2\delta$, $r=\delta_2-\delta_5>0$,
$m=10^\delta$, $W=m^2$, $v=\delta-g\ge1$ and
$$
       f=l/2,\quad \gamma=\ell/2,\quad 1\le\ell<2,\quad
       Y=R/2-v,\qquad R=L-\ell(e+1).
$$
We work on the rational polynomial identities there. Put
$P=10^v$, $j'=j/5^r$, $j'_0=j'(0)$, $h_0=Q/j'$,
$U=(H-z)/W$ and $n=d+f+p$. The [primitive degrees](a1-pure-reflection.md#primitive)
and the [two equations](a1-pure-large.md#data) are
$$
 \begin{gathered}
  \deg x=d+f-h,\quad \deg y=n-h,\quad
  \deg z=2f-h,\quad \deg U=2f+p-h<n,\\
  (1+h_0W)U+h_0z=PBx+Py,\\
  Qj'(x^2+y^2)-2(PBx+Py)U+(h_0W+2)U^2=0 .                   \tag{2}
 \end{gathered}
$$
Here $B=MGZ$, $h\ge0$, and $H(0)=z(0)\ne0$. Indeed
$5^r$ has degree zero, and the original $H-z$ has dyadic
order $2\delta$, so the same vanishing argument applies.
At each of 2 and 5 the constant terms of $x,y,z$ have the
same valuation. Their evaluated ratios are units by reducedness
and $\delta_5>0$, and evaluation of each polynomial at $10^b$
retains its nonzero constant term to relative precision
tending to infinity, since the coefficient heights are $o(e)$
on the logarithmic scale and $b\asymp e$.

<a id="positive"></a>

## 2. Two dyadic lower bounds

We have
$$
                      R\ge0,\qquad R+2Z_0\ge0 .              \tag{3}
$$
Give $M$ weight $\lambda>0$ at 2. Then
$$
       \nu W=R+\ell\lambda,\qquad
       \nu(PB)=R/2+Z_0+(1+\ell/2+\kappa)\lambda .
$$
For $R<0$ we have $Z_0+(1+\kappa)\lambda_2<0$ at
$\lambda_2=-R/\ell$. This is the
[strict comparison at the zero of the weight of $W$](a1-pure-negative.md#even).
In detail $\lambda_2<\lambda_b$ and $\nu(GQ)<0$ there.
A positive value of $Z_0+(1+\kappa)\lambda_2$ violates
[inequality (6)](a1-pure-norm.md#comparison). For equality
use a nearby irrational $\lambda>\lambda_2$, where
$2\nu(B/(GQ))=2(1+\kappa)(\lambda-\lambda_2)>\nu W$.
Then [the second sign test (8)](a1-pure-norm.md#sign)
gives the same contradiction since $R<0$ and $0<\nu W<1$.

Thus if (3) fails, $\nu(PB)$ has a positive zero with
$\nu W>0$. Immediately above it take an irrational weight with
$$
              0<\nu(PB)<\min(v,\nu W,\lambda/d) .
$$
The [completed square](a1-pure-large.md#equal) in (2) gives
$\nu x=\nu y=\nu U=\nu z$. The proof only needs positive
$\nu m,\nu(PB),v$ and dyadic units $j',Q$.
Now $PBx$ has all degrees at least $n$. The terms $Py,h_0WU$
have larger weight. Neither $U$ nor the constant of $h_0$
times $z$ reaches $n$, while all other terms of $h_0$ have
weight at least $\lambda/d$ by the common root valuation of
$Q$. This proves (3).

<a id="five"></a>

## 3. A degree bound from the other prime

Use the [weights and variables at 5](a1-unbalanced-five.md#weights)
with $R_2=R$, $R_5=R+r$ and $u=f=l/2$. Denote the variables
called $P,B,n$ there by $P_5=z/m_5$, $B_5=f-h$ and
$n_5=d+l+p$ respectively, where $m_5=m/5^r$.
In particular $X=jx$, $D=jy$, $V=(H-z)/m_5$.
We have $\lambda_5=-(R+r)/2<-R/2=\lambda_2<\lambda_b$,
$q(\lambda_5)<0$ and $2Z_0\le\kappa R$ by the same comparison.
We claim
$$
               f+p+h\le d,\qquad 0<\kappa\le1-\ell/2 .       \tag{4}
$$
Otherwise [the first weight argument](a1-pure-five.md#first)
applies with $t=2d$, since
$$
     2d+B_5<n_5,\quad B_5+u\le l<2d,\qquad
                  n_5-u-2B_5=d-f+p+2h>0 .
$$
These are the degree and width bounds used there, including
at a possible equality in the open interval. Thus at the
zero of $w_5+q$ we have $\nu P_5\ge\nu V$.
The [leading word (10)](a1-pure-five.md#second) would now
give $\deg\bar x\le f-d-h<0$ with $\bar x\ne0$, proving (4).

<a id="sign"></a>

## 4. The signs at zero

Take $x(0),y(0),z(0)$ to be dyadic units by common scaling.
At zero, (2) or the original sphere gives
$$
    (j'_0)^2(x(0)^2+y(0)^2)
                      =2z(0)(P y(0)-z(0)/j'_0).
$$
Divide by two and reduce modulo four. We obtain
$j'_0\equiv1\bmod4$ for $v=1$, and $j'_0\equiv3\bmod4$
for $v\ge2$. Since $j'_0\equiv j\bmod4$ at the original
argument, $v\ge2$ requires even $e$.

For $v=1$, the [first sign test](a1-pure-norm.md#sign)
and (3) give $R\in\{0,1,2\}$. The digit lower bound
$j'_0\ge(1-o(1))10^R$ excludes $R=2$ since
$\Delta(0)=1-j'_0/50\ge0$.
For $R\ge2$ we therefore have $v\ge2$ and even $e$.
The [simple root test (7)](a1-pure-inert.md#angular)
then gives $Z_0<1-R/2$ since $R-1-2Y=2v-1\ge1$.
It gives $Y<0$ too, since $Y\ge0$ requires $Z_0>0$
by the balanced comparison. For $R\le1$ we have $Y\le-1/2$
and $Z_0\le\kappa/2\le1/4$. In all cases
$$
             Y<0,\qquad \lambda_b>0,\qquad Z_0<r-R/2 .       \tag{5}
$$

<a id="short"></a>

## 5. A constant divisor

If $\ell=1$, then $j$ is a constant unit at 5.
Scale the constant terms of $x,y,z$ to be units at 5.
Put $b_*=\nu P_5$, $a_*=\nu V$ as functions of $\lambda$.
At $\lambda_5$, $b_*\le a_*$ by the
[first comparison](a1-pure-overlap.md#weights).
The proof uses $0<p\le B_5\le u<d$, $\deg V<n_5$
and $\lambda_b>0$.

If equality holds, the [low coefficients](a1-pure-overlap.md#overlap)
give $\operatorname{ord}_0 V_*=2d-\rho$ with
$-\rho=\operatorname{ord}_0(P_5)_*$ and
$d-B_5\le\rho\le u$. Since $u=f=d/2$, this forces $\rho=f$.
This lowest possible index remains leading up to weight zero,
where $b_*(0)=r-R/2$ by the unit constant of $z$.
Also $b_*$ decreases and $\nu X$ is nondecreasing.
At $\lambda_5$ the word and sphere gave $\nu X>b_*$.
More precisely the word gives $\nu X\ge b_*-q(\lambda_5)$
there. Hence the Gauss value of $X$ at $\lambda=0$ is
strictly greater than $r-R/2-Z_0>0$ by (5), contradicting
its unit constant.

If $b_*<a_*$, use the [earlier equality](a1-pure-overlap.md#early)
up to the width comparison. In this case its bound on the
degree of the earlier $V_*$ is $2B_5-p<d$. Consequently at
$\lambda=0$ we have $a_*=b_*+R_5$, $\nu(TD)>a_*$ and the
negative part of $\bar P_5$ is nonempty with degree at most
$B_5-d\le-f$. Thus again $b_*(0)=r-R/2$. Here the word at
zero gives $\nu X\ge b_*(0)-Z_0>0$, the same contradiction.

This excludes $\ell=1$. The
[remaining displacement test](a1-unbalanced-high-end.md#result)
excludes $1<\ell<2$, proving (1).
