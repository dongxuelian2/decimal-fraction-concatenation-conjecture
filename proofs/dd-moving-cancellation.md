# DD. Cancellation at the outer equality

<a id="result"></a>

## 1. A prescribed monomial

Use the [strict slope bounds](dd-moving-strict-slope.md#result)
in the [middle interval](dd-moving-middle.md#result). Thus
$h=1$, $\deg D>0$, $\alpha<\beta<1$, $M=d+m$. Denote the
smallest and largest least indices of a polynomial by subscripts
$-,+$ at the weight in question. Keep $l=D_-$, $j=D_+$ and
$e=Y_+$ at $\alpha$. Write $\lambda=-\nu_q(L)$.
The [outer orders](dd-moving-outer-orders.md#result) give a
unique $\sigma<\alpha$ where $\nu_\sigma(G)=\nu_\sigma(L)=-1$.

Use $S$ for the scaled variable, with normalized reductions
denoted by primes. At $\sigma$ we have
$$
       \boxed{\quad g'=S^m I',\qquad f'=A'.\quad}              \tag{1}
$$
In particular $\nu_q(F)=0$ and $\nu_q(G)=-\lambda(q)$ on a
neighbourhood of $\sigma$. However, in the **open interval**
$\sigma<q<\alpha$ there must be a nonzero residue point with
$$
                  d_0\le g_0<d_0+y_0 ,                       \tag{2}
$$
where the orders are those of $D',g',Y'$ at that point.
The first weight at which $\nu_q(F)$ leaves zero has a
[parity restriction](#leaving) as well. These statements
apply to the polynomial identities. For general sequences
we retain the [reduction hypotheses](dd-moving-crossings.md#result).

<a id="residue"></a>

## 2. A fraction at infinity

For now take all indices at $\sigma$. The word gives $LF\sim G$
by the [outer calculation](dd-moving-outer-touch.md#result),
where $\sim$ means equality of leading parts.
Put $z=1/S$ and write
$$
       W=\overline{1/(2G)}=I'/g'=z^r A_0/B_0,\qquad
       r=g_+-I_+,
$$
with $A_0,B_0$ relatively prime polynomials in $z$ with
constant terms one. Write $a,b$ for their degrees. As
$\overline{F/(2G)}=z^m$, the sphere for $E=(N-G)/(2G)$ gives
$$
       E^2+E=(1/(2G))^2+(F/(2G))^2,\qquad
       K^2+K=W+z^m,\qquad K=\bar E+W+z^m .                    \tag{3}
$$
Here $E$ is integral by its equation, and all reductions in
(3) are over $\mathbb F_2$ by scaling with powers of two.

For $B=D,Y,g$ write $w_B=B_+-B_-$. By the
[orders at nonzero roots](dd-moving-outer-orders.md#orders),
$y_0\le d_0\le g_0$. Cancelling $D'$ away from zero gives
$$
                   a\le w_Y\le w_D,\qquad b\le w_g-w_D .
$$
On the whole interval to the left of $\alpha$ the difference of
the leading indices of $g$ and $D$ is nondecreasing towards
smaller weights. By [the initial forms at $\alpha$](dd-moving-strict-slope.md#result)
it starts at $d+j+e$ and ends at $M-\deg D$.
Also $g_-\ge d+2j+e$, $Y_-\ge e$ and
$2\deg D\ge d+j-e$. Thus
$$
 \begin{aligned}
 r-b &\ge g_- - I_+ + w_D\ge 2j+e+w_D>a,\\
 r &\ge d+j+e-\deg Y=\deg D+j+e
                  \ge (d+3j+e)/2>m/2,\\
 r+a &\le g_+-D_+-Y_-\le M-\deg D-e<2m,\\
 b &\le (M-\deg D)-(d+j+e)<m/2 .
 \end{aligned}                                               \tag{4}
$$
The strict comparisons use $j\ge l>0$ and
$d+3j+e\le2m$, $m<d+2l$.

<a id="gap"></a>

## 3. A missing coefficient

Suppose $W+z^m\ne0$. By (3) we may choose $K$ vanishing at
zero in $z$, adding one if necessary. Write $K=U/V$ in lowest
terms. Since $(U(U+V),V^2)=1$, we have $B_0=V^2$ and
$$
           \operatorname{ord}_0 U\ge\min(r,m),\qquad
           2\deg U\le\max(r+a,m+b)<2m .
$$
Indeed if $\deg U\le\deg V$ the degree bound already follows
from $\deg V=b/2$. Otherwise use the numerator in (3).
In particular $r<m$. As $r+a<2r$ by (4), we must have
$2r\le m+b$. Hence
$$
                     a<r-b\le m-r<r .
$$
Writing $U=z^r C$ in (3) now gives
$$
          A_0+z^{m-r}V^2=CV+z^r C^2 .
$$
The coefficient of degree $m-r$ is one on the left and zero on
the right, since $\deg(CV)\le m/2+b-r<m-r$. This contradiction
proves $W=z^m$, and the word gives (1). Both extreme indices
therefore match in the two identities, proving the assertion on
a neighbourhood.

<a id="leaving"></a>

## 4. Leaving weight zero

For $q<\alpha$ we have $\nu_q(F)=\nu_q(G)-\nu_q(L)$.
Across a rational weight $q$ in $(\sigma,\alpha)$ the jump
of its slope, multiplied by $d$, is
$$
               c_q=\sum_{x\ne0}(d_x+y_x-g_x) ,
$$
by counting the nonzero roots of the normalized reductions
over the algebraic closure. Only finitely many weights contribute.
Integrating from the interval in (1) gives
$$
             0<d\lambda(\alpha)=\sum_q(\alpha-q)c_q .         \tag{5}
$$
This proves (2). In particular, with $t=Y_-(\sigma)-e$,
$$
        0<t\le\deg Y-e,\qquad
        \lambda(\alpha)<\frac{t}{m+t}.
$$
Indeed the positive contributions to $\sum c_q$ total at most
$t$ by $d_x\le g_x$, and $m(\alpha-\sigma)=d(1-\lambda(\alpha))$.

Take the first weight $\tau>\sigma$ at which $c_\tau\ne0$.
Such a weight exists by (5). There $\nu_\tau(F)=0$,
$\nu_\tau(G)=-\lambda$ with $0<\lambda<1$.
Write $\Phi=\bar F$ at $\tau$. Then
$$
       \Phi(\infty)=1,\qquad
       \operatorname{ord}_0\Phi=c_\tau,\qquad
                S^{-m}(1+1/\Phi)\in\mathbb F_2(S)^2 .         \tag{6}
$$
The first two statements follow from the slopes on the two
sides. For the last put $B=(N-G-1-F)/G$. We have
$$
 B^2+2(1+(1+F)/G)B=-2((1+F)/G+F/G^2) .
$$
The right side has weight $1+\lambda<2$ because $\Phi$ is
nonconstant. The square therefore gives its leading part.
Since $LF\sim G$, this proves (6).

For even $m$ the whole fraction $\Phi$ is a square. In
particular every excess $d_x+y_x-g_x$ at this weight is even.
For odd $m$ the order $c_\tau$ must be positive and odd by
(6) at zero. Differentiating (6) gives
$S\,d\Phi/dS=\Phi+\Phi^2$, so each finite nonzero pole of
$\Phi$ is simple. Thus at this first change all positive
excesses in (2) equal one in the odd case.

The [finite checks](../checks/dd/moving_descent.py) include
the coefficient comparison in (3) and both parity cases of (6).
