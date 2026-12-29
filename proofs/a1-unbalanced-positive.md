# A1. Positive displacement at 2 with unequal orders

<a id="result"></a>

## 1. An interval of width one

Work with [the two displacements](a1-unbalanced-lower.md#result)
for $b_1=b_2=10^e$ and arbitrary $b_3$, after reduction.
Throughout this note let $R=R_2\ge2$. Then
$$
 \boxed{\quad \lambda_b>0,\quad e\text{ even},\quad
       j'=j/5^r\equiv7\bmod8,\qquad
       0\le R/2+Z_0<1 .\quad}                                \tag{1}
$$
The congruence concerns the original evaluated number.
Moreover
$$
 \boxed{\quad R\text{ even}\quad\Longrightarrow\quad
             Z_0=-R/2,\qquad L\text{ odd},\qquad
                   R\le(1-\gamma-\kappa)R_5 .\quad}           \tag{2}
$$
In particular $r\ge (\gamma+\kappa)R_5>R_5/2$ in (2).
As usual, [(V)](window-torus.md#scope) is used to pass from
unbounded sequences to the identities.

<a id="real"></a>

## 2. The real comparison and the unit

Since $R_5=R+r>0$ we have
$$
      f+p+h\le d,\qquad \gamma<1,\qquad
                0<\kappa<1/2,\qquad Z_0\le\kappa R/2
$$
by the [separate weights](a1-unbalanced-five.md#result).
We first show that $\lambda_b$ must be positive.

Suppose $\lambda_b=-T\le0$. By
[the real bound (9)](a1-pure-overlap.md#real) we have
$$
       Z_0>(1/2+\kappa)T+\log_{10}\sqrt2,\qquad T<R/4 .
$$
For $R\ge3$ the [dyadic sign](a1-pure-norm.md#sign) makes
$j'\equiv3\bmod4$. For $R=2$ we have
$T<(\kappa-0.15)/(1/2+\kappa)<0.35$, so $R-2T>1$.
Also $-2\nu(GQ)=2(Z_0-\kappa T)>2T$ at this weight by
$1+10^{-0.35}>\sqrt2$, as in the same real bound.
Thus the first sign test again gives $j'\equiv3\bmod4$.
Consequently $e$ is even.

With $q_*=\gcd(d,e+1)$ odd, the
[real cofactor estimate (10)](a1-pure-overlap.md#real)
now gives
$$
         1\ge0.999(1+10^{-T})\,
                    10^{2Y-(2\gamma-(\ell+1)/2)T} .           \tag{3}
$$
Only positivity, normalized factors of $1+M$, and the digit
bound for $j'_0$ enter (3). For $R\ge3$ this gives
$2Y<T+0.001<R-2$. For $R=2$ the same estimate before removing
the first summand of (10) gives $2\ge7.996\cdot10^{-2Z_0}$,
so $\kappa\ge Z_0>0.30$, $\gamma<0.70$. The exponent of $10$
in (3) is thus greater than $2Y-0.14$ and
$0.999(1+10^{-0.35})10^{-0.14}>1$ gives $2Y<0=R-2$.
In both cases $Z_0>0$ and $2Y<R-2$ contradict
[the simple root comparison (7)](a1-pure-inert.md#angular).

Hence $\lambda_b>0$, $Y<0$ and $w_2(\lambda_b)>2$.
The first sign test gives $j'\equiv3\bmod4$ and even $e$ here
too. The simple root comparison now forces $Z_0<1-R/2$.

Use the [two copies at 5](a1-unbalanced-five.md#positive)
with the integer $j$. At $\lambda_5=-R_5/2$ the leading
coefficient of $C=W_5Q/j$ is that of
$5^r 10^{R+2a}s^{2d}/j(0)$. Scaling by powers of 5, we need
$-2^{1+R+2a}/j(0)$ to be square modulo 5 by
[the two-copy identity (4)](a1-pure-copies.md#copies).
By the same Jacobi symbol computation as for
[zero displacement at 5](a1-unbalanced-lower.md#parity),
$$
                \left(\frac{-2}j\right)=(-1)^{R+1}.
$$
As $j\equiv3\bmod4$ and $R\equiv r\bmod2$, this gives
$j'\equiv7\bmod8$.

<a id="left"></a>

## 3. Neither parity permits a negative sum

Suppose $R+2Z_0<0$. We give the details which allow **odd**
$R$ in the [small-index argument](a1-pure-second-equality.md#parity).
Use its notation with $j'$ at 2. Thus $X=j'x$, $D_1=j'y$,
$P=z/m$, $V=(H-z)/m$, where $m=10^{\delta_2}$.
At $\nu M=0$ set $D=d/q_*$, $\tau=S^D$, using $s=10^{-a/d}S$.
Write $J,H_0$ for the normalized reductions of $j',Q/j'$ in
$\tau$. They are coprime and squarefree with product $1+\tau^{q_*}$
and degrees $t/D,(2d-l)/D$, where $t=l-d>0$.

By [tracking to zero](a1-pure-zero-weight.md#track),
for $b_*=\nu P$ we have $\nu V=b_*+R$, $\nu X>b_*+R/2$,
and $\nu D_1\ge b_*+R/2$. The sphere gives strict inequality
also for $D_1$ since $\nu(V(V+2P))=2b_*+R+1$.
Equations (5) and (7) of the small-index argument give
$$
       V_*+S^l H_0 P_*=\mathcal A,\qquad
       E^2/2=VP+XD_1-VE,\quad E=X+D_1-V .
$$
Here $\mathcal A$ comes from $WMZx$. Only $VP$ leads on
the right of the second equation. In particular
$\nu(E/V)=(1-R)/2$. Consequently $S^l P_*/V_*$ uses
**only even** powers of $\tau$. Indeed the monomial removed
from $E/V$ to give value zero has a square of exponent
$(1-R)D$ modulo $2D$ since $a/q_*$ is coprime to $D$
and a half-integral value requires even $D$.
Also $l/D\equiv L-R\equiv1-R\bmod2$ since $L$ is odd
by [the positive weight test](a1-pure-negative.md#even).
This proves the even-power property in both parities.

Since $J^2\mid V_*P_*$, the same width calculation as in
[the small-index argument](a1-pure-second-equality.md#parity)
gives
$$
          \operatorname{ord}_S(\mathcal A/V_*)\ge(l+p)/2+h.
$$
Thus $(1+\mathcal A/V_*)/H_0=S^l P_*/V_*$ agrees with
$1/H_0$ through half the degree of **either** factor in $\tau$.
One factor has even positive degree, since $q_*$ is odd.
By reciprocity and squarefreeness it has an odd index with
nonzero coefficient through half its degree. This is impossible
since $1/H_0=J/(1+\tau^{q_*})$ and inversion preserves
the first odd index. This proves (1).

<a id="even"></a>

## 4. The even displacement

If $R$ is even the [negative weight comparison](a1-pure-second-equality.md#positive)
rules out $R+2Z_0>0$. Its inputs are even $R\ge2$,
$Z_0<0$, $Y<0$, $\deg V<d+l+p$ and coprimality of $J,H_0$
in dyadic reduction, all proved above. In particular at
$\lambda=-(R/2+Z_0)/(1+\kappa)$ the leading coefficient
bound there still gives $\deg X_*\le l-f-h-p$.
Thus $Z_0=-R/2$.

Now $L$ must be odd. Otherwise the
[second reflection](a1-pure-second-reflection.md#parity)
gives a contradiction. In fact $l/D$ is even since $L,R$
are even, and $D\mid p$ since $Z_0$ is integral. At even
$d$ the [parity of the positive crossing](a1-pure-zero-weight.md#right)
then gives even $f$. Reflection and its root count divide all
degrees by two with the same $j'_0$, signs, degrees in ratio,
and displacements. At odd $d$ the
[dyadic obstruction](a1-pure-zero-weight.md#obstruction)
would require $f\ge d+h$, impossible. This last step uses
only the comparison at 2. The only role of 5 in the original
reflection proof was to supply parity and degree bounds.

Finally, if $R>(1-\gamma-\kappa)R_5$, return to the
[precision inequalities at 5](a1-unbalanced-five.md#precision).
Now with $b_*=\nu P$ in those variables,
$$
        \nu X\ge b_*+R/2+(\kappa+\gamma)R_5/2>b_*+R_5/2 .
$$
There $\nu V=b_*+R_5$ and $\nu(V+CP)>b_*+R_5$.
Thus the initial form of $(jy)^2$ equals that of $-2CP^2$.
As in the [parity test at 5](a1-pure-second-reflection.md#five),
the normalized cofactor in the variable of degree $D$ has
even degree. This forces even $l/D$ and even $L$, the
contradiction just proved. This finishes (2).
