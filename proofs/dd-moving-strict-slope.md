# DD. Strict slope and negative weight at one

<a id="result"></a>

## 1. Bounds inside the middle interval

Keep the notation and hypotheses of the
[outer orders](dd-moving-outer-orders.md#result), so
$h=1$, $\deg D>0$, $\alpha<\beta<1$.
We show
$$
 \boxed{\qquad
  -1<\nu_1(D)<0,\qquad
  \frac12<\frac{d+3j+e}{2d}\le\kappa<1+\frac{2l}{d}.
 \qquad}                                                     \tag{1}
$$
In particular $0<\alpha<1$ and $0<l\le j<d$.
As in the crossing theorem the
[sequence reduction](dd-moving-crossings.md#result) has extra
hypotheses. The proof here concerns the polynomial identities.
The [next calculation](dd-moving-cancellation.md#result) determines
the two fractions at the outer equality.

At $\alpha$ the normalized initial forms in variable $S$ satisfy
$$
       J=U=S^d D',\qquad
       g'=S^d D'^2Y',\qquad f'=S^{d-m}D'^2.                 \tag{2}
$$
Indeed $j<m$, $n=\deg J\le M-\deg D-e<M$ and $\deg U<M$
by the [degree bounds](dd-moving-outer-orders.md#result).
In $(1+U)(1+J)=1+S^M f'$ the odd powers of
$V=S^b$ give $U+J=0$, since both polynomials have only
odd powers and $UJ$ has only even powers.
This proves (2) and $n=d+j$, hence $2m\ge d+3j+e$.
Since $\lambda(\alpha)<1$ the weight of $f$ is
$\lambda(\alpha)-\alpha<1$. Its constant term has valuation
at least one, so (2) gives $d-m+2l>0$.

<a id="right"></a>

## 2. A lower bound at weight one

Put $a=-\nu_1(D)\in[0,\alpha]$. We need
$$
                         \nu_1(f)\ge 1-2a .                  \tag{3}
$$
To see this write $p=\nu_q(TA)$, $\lambda=-\nu_q(L)$ and
$t=\min(\nu_q(F),\nu_q(G))$. At $\beta$ we have $t=p$
by the [middle interval](dd-moving-middle.md#result).
For $\beta<q<1$, on any open part where $t<p$, the
[word and tie calculation](dd-moving-middle.md#middle)
forces $t=\lambda$ at irrational weights and hence throughout
that part. In detail $p-\lambda>0$, so $\nu_q(N-1)>t$
and the fractions must tie with $\nu_q(N-1)\ge1$.
Since $p<1$, $TLf$ must tie with $TA$.
Such a part cannot start at an interior point where
$p>\lambda$. Nor can it start at $\beta$. At $\beta$
we have $p=\lambda<1$. Reducing the sphere and word as
in (8) of the same calculation gives
$$
              (1+S^M D') f'=g'+S^dD'^2 .
$$
Here $f',g'$ are taken at weight $\nu_\beta(D)+p$.
Writing $j_*=\deg D'$ at $\beta$, we have
$\deg g'=d+2j_*$ from the left interval, with $2j_*\le m$.
Thus $M+j_*>d+2j_*$ and $f'=0$. In particular
$\nu_\beta(F)>p$, precluding a tie immediately to the right.
Taking the limit of $t\ge p$ at one proves (3).

<a id="bounds"></a>

## 3. Comparing the two sides

Put $B=1-\lambda(\alpha)=\kappa(\alpha-\sigma)>0$.
By the smallest index in (2),
$$
   1-2a\le\nu_1(f)
     \le 1-B-\alpha+(1-\kappa+2l/d)(1-\alpha).
$$
On the other side, for $q<\alpha$ the difference $i_g-i_D$
is at most $M-\deg D$ by [the orders](dd-moving-outer-orders.md#orders)
and $i_Y\ge e$. Since $2\deg D\ge d+j-e$, we have
$$
            i_g-i_I\le m+(d-j-e)/2 .
$$
Integrating the slope of $\nu_q(G)$ between $\sigma$ and
$\alpha$ gives
$$
 \frac{\kappa}{\kappa+(1-x-e/d)/2}
     \ \le B\le\
  1-\kappa+2l/d-\alpha(2-\kappa+2l/d)+2a,\qquad x=j/d.        \tag{4}
$$
If $a=0$, the lower bound is at least
$(1+3x)/(2+2x)$ since $2\kappa\ge1+3x+e/d$.
The upper bound is at most $(1+x)/2$, using $2-\kappa+2l/d>1$.
The difference of these two bounds is $x(1-x)/(2+2x)$.
Since $x<1$, this forces $x=0$ and equality throughout.
Consequently
$$
        j=e=l=\alpha=0,\quad d=2m,\quad
        B=\lambda(\alpha)=1/2,\quad \sigma=-1 .               \tag{5}
$$

<a id="half"></a>

## 4. The half slope

In (5), $\deg D=\deg Y=m$ by the
[degree bounds](dd-moving-outer-orders.md#result).
The counts $y_0\le d_0\le g_0$ below $\alpha$ have equal
totals $m$ by (2), so all three orders agree at each
nonzero point of every reduction there.
In particular $i_g-i_I=d-i_D$. Equality in the integration
in (4) forces $i_D=0$ throughout $-1<q<0$. At $\sigma$,
$$
      Y'=D',\quad I'=D'^2,\quad g'=S^dD',\quad
      D'(0)=1,\quad \deg D'\le m .
$$
Here $\nu_\sigma(G)=-1$, $\nu_\sigma(F)=0$ and
$\lambda(\sigma)=1$. The [outer equation](dd-moving-outer-touch.md#strict)
must keep both terms. For $E=(N-G)/(2G)$ the sphere gives
$$
   E^2+E=(1/(2G))^2+(F/(2G))^2 .
$$
The two fractions on the right before squaring reduce to
$S^{-d} D'$ and $S^{-m}$ respectively, the latter by
$LF\sim G$. Thus for $K=\bar E+S^{-d}D'+S^{-m}$,
$$
                       K^2+K=S^{-2m}D'+S^{-m}.
$$
The right side is a polynomial in $1/S$ of degree $2m$
with no term below degree $m$. Hence $K$ has no pole away
from zero, and after removing a constant its highest and
lowest degrees in $1/S$ are both $m$. Thus $K=S^{-m}$
up to that constant and $D'=1$.

Now take the largest weight of a root of $D$. It is below
$\sigma$ since $\deg D>0$. At this weight $w=1$,
$\lambda>1$, $\nu(G)<-1$ and $d_0=y_0=g_0$ at every nonzero
residue point. These are precisely the conditions for the
[last translated disc](dd-moving-outer-orders.md#equal).
There $v(N)=-1-c_Y$ is replaced by $v(N)=\nu(G)-c_Y<0$,
and the difference $v(Yf)-v(DH)=\lambda+c_Y-c_D$ is
unchanged. The same remainder contradiction excludes (5).

This proves $0<a\le\alpha<1$, hence $l>0$ and (1).
The [finite checks](../checks/dd/moving_descent.py) include
the parity at the top index, the two bounds in (4) and the
last polynomial in $1/S$.
