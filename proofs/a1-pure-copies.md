# A1. Two copies of the initial polynomial at 5

<a id="result"></a>

## 1. Statement

In the [pure equal-prefix reduction](a1-pure-five.md#setup)
with $\delta\le g$ consider the strict case
$$
          R>0,\qquad 2Z_0<\kappa R,\qquad \lambda_b>0 .
                                                                  \tag{1}
$$
Recall $R=L-\ell(e+1)$, $Z_0=k-\kappa(e+1)$,
$\lambda_b=-(Y+Z_0)/(1+\gamma+\kappa)$, $Y=g-\gamma(e+1)$.
Set $q_*=\gcd(d,e+1)$, $t=l-d$, $A=t+p$ and $B=l-f-h$.
In addition to the [overlap conditions](a1-pure-overlap.md#result)
we have
$$
 \boxed{\begin{gathered}
   R\text{ even},\quad e\text{ even},\quad j\equiv7\bmod8,\quad
   Z_0<1-R/2\le0,\\
        (f+h) R\le4d\,v_5(q_*),\qquad
                       R<8v_5(q_*)/\ell .
 \end{gathered}}                                                \tag{2}
$$
In particular $R$ is bounded along a reduction with fixed degrees.
For example, if $25\nmid q_*$ then only $2,4,6$ need be considered
for $R$. As usual the conclusions about arbitrary lifts use
[(V)](window-torus.md#scope) to obtain polynomial identities on
a subsequence. The coefficient argument applies also in the
unconditional range for [prescribed rays](a1-pure-rays.md#conclusion).

There are two steps. At the first weight the low part of the
last numerator is copied at a shift of exactly $d$. At the next
weight we use the square of the divisor **before reduction**.
This controls the loss even though the reduced divisor and its
cofactor have a common root.
The [dyadic comparison](a1-pure-second-equality.md#result)
and [reflection](a1-pure-second-reflection.md#result) use
these restrictions to exclude (1).

<a id="copies"></a>

## 2. A calculation in odd characteristic

Let $S$ be an indeterminate over a field of odd characteristic.
Take integers $0<A\le B<d$, $r>0$, $B+r<2d$.
Suppose $P_1,V_1,D_1$ are polynomials with
$$
\begin{gathered}
 P_1(0)\ne0,\quad \deg P_1\le B+r,\qquad
 U=(P_1)_{<A+r},\qquad V_1=-c S^{2d}U,\quad c\ne0,\\
 D_1^2=V_1(V_1+2P_1).
\end{gathered}                                                   \tag{3}
$$
The subscript truncates to the terms of degree strictly below
the indicated number. Then for some $a_1$ in the field
$$
 \boxed{\begin{aligned}
    &a_1^2=-2c,\qquad A+r\le d,\qquad \deg U\le B+r-d,\\
    &P_1=U(1+a_1 S^d),\qquad
      \pm D_1=V_1+a_1 S^d U .
 \end{aligned}}                                                 \tag{4}
$$
In fact $\deg V_1>\deg P_1$. Choose the sign of $D_1$ to
match the top coefficient of $V_1$. Then
$$
  D_1-V_1=S^d E,\qquad
  \deg E\le B+r-d<\min(d,A+r).
$$
The order at zero follows from (3). For the degree divide
$2V_1P_1$ by $D_1+V_1$. Substitution gives
$$
                  E^2=-2c U(P_1-S^d E).
$$
Modulo $S^{\min(d,A+r)}$ the right side is $-2c U^2$.
Take $a_1=E(0)/U(0)$ so $a_1^2=-2c$. Since $E+a_1 U$ has
nonzero constant term, $E\equiv a_1 U$ modulo this same power.
If $A+r\le d$ both degrees are smaller than the modulus degree.
Otherwise $P_1$ can have degree at least $d$, and we need an
extra observation to bound $\deg U$.

Put $Q_1=P_1-S^d E$. From $E^2=-2cUQ_1$ the two degrees
$\deg U,\deg Q_1$ cannot both be at least $d$ since $\deg E<d$.
When $A+r>d$, the coefficients of $Q_1$ and $U$ agree below
$d$, and $\deg Q_1+\deg U=2\deg E$. Either one of degree less
than $d$ therefore has degree exactly $\deg E$, by the
congruence for $E$. So the other also has degree $\deg E$.
In all cases $E=a_1 U$ and the equation gives $Q_1=U$.
Now $P_1=U+a_1 S^d U$ forces $A+r\le d$ by truncation.
This proves (4).

<a id="parity"></a>

## 3. The weight $\lambda_0=-R/2$

Use the [word and sphere](a1-pure-overlap.md#weights)
$$
 \begin{gathered}
 KX+TD=(1+C)V+CP,\qquad X^2+D^2=V(V+2P),\\
 X=jx,\quad D=jy,\quad P=z/m,\quad V=(H-z)/m,\qquad
 C=W h_0,\quad h_0=Q/j,\quad K=WMZ/j,\quad T=W/(Gj).
 \end{gathered}                                                 \tag{5}
$$
Give $M=10^a s^d$ weight $\lambda_0$ at 5. Here $a=e+1-bd$
with $10^b$ the original argument. Use compatible powers of
5 to scale $s=5^{(\lambda_0-a)/d}S$ and to remove weights.
In particular the reduced coefficients for rational polynomials
are in $\mathbb F_5$. At this weight $C$ reduces to $c S^{2d}$
and $K$ has weight $q_0=Z_0-\kappa R/2<0$, while $T$ has
positive weight.

By [the equality at this weight](a1-pure-overlap.md#overlap)
$V,P$ have the same weight $v_0$, $X$ has strictly larger
weight and $\nu D\ge v_0$. At weight $v_0$ let $V_*,P_*,D_*$
denote the reductions, and set $-r=\operatorname{ord}_0 P_*$.
Recall
$$
 \begin{gathered}
  0<A\le B<d,\quad d-B\le r\le l-f<d,\quad \deg P_*\le B,\\
  \deg V_*<n=2d+A,\quad
              \operatorname{ord}_0 V_*=2d-r .
 \end{gathered}                                                 \tag{6}
$$
For the upper bound on $r$ use the nonempty support in (8)
of that proof. The coefficients of $V_*+cS^{2d}(V_*+P_*)$
below $n$ vanish. Since $2d-r>d>A$, this determines **all**
of $V_*$. Multiplying $V_*,P_*,D_*$ by $S^r$ gives precisely
(3), including the polynomial property of $S^rD_*$ by (5).

By (4), $P_*$ contains nonzero coefficients at $-r$ and
$d-r$. Comparing their weights in the Laurent polynomial
with rational coefficients shows that $\lambda_0-a$ is
integral, so $R$ is even. For $j_0=j(0)$ the top coefficient
of $C$ is $10^{R+2a}/j_0$ by
[the leading term of the divisor](a1-pure-norm.md#norm).
Hence $c=2^{R+2a}/\bar j_0$ in $\mathbb F_5$. The square
condition on $-2c$ implies that $j_0$ is a nonsquare modulo 5.
The same holds for the evaluated integer $j$ by the small
coefficient heights and the growing decimal argument.

At $\lambda_b$ we have $w=R+\ell\lambda_b>2$, so the
[dyadic sign test](a1-pure-norm.md#sign) gives $j\equiv3\bmod4$
and even $e$. At every prime $p_0$ dividing the actual $j$,
$10^{e+1}\equiv-1\bmod p_0$, with $e+1$ odd. Consequently
the Jacobi symbols satisfy
$$
   -1=\left(\frac{j}{5}\right)=\left(\frac5j\right)
     =\left(\frac{-2}j\right).
$$
Together with $j\equiv3\bmod4$ this gives $j\equiv7\bmod8$.
Finally $Y<0$ by $\lambda_b>0$ and $\nu(GQ)<0$ there.
The [simple root bound](a1-pure-inert.md#result) now gives
$R<2+2\max(0,-Z_0)$, proving the bound on $Z_0$.

<a id="precision"></a>

## 4. Retaining precision at $\lambda=0$

Return to the 5-adic weights of (5). At $\lambda_0$,
$\nu X\ge v_0-q_0$ since the other terms of the word have
weight at least $v_0$. As the weight increases to zero,
every leading index of $P$ is at most $-r$. Also $X,D$
are products of $j$ with polynomials. Thus throughout this
interval $X,D$ each gain at least $tR/(2d)$ in total
and $P$ loses at least $rR/(2d)$. At zero weight write
$b_*=\nu P$. We have
$$
 \nu X\ge b_*-q_0+\eta,\qquad
 \nu D\ge b_*+\eta,\qquad
             \eta=\frac{(t+r)R}{2d},\quad 0<\eta<R .
$$
Since $\nu K=R+Z_0$, $\nu T=R-Y$ and $Y<0$,
both terms on the left of the word have weight at least
$b_*+R+\eta$. Therefore
$$
 \nu V=b_*+R,\qquad \nu(V+CP)\ge b_*+R+\eta,\qquad
       \nu\big(V(V+2P)+2CP^2\big)\ge 2b_*+R+\eta .           \tag{7}
$$
Here $\nu C=R>0$.

For this weight change variable to $s=10^{-a/d}S$ in an
algebraic closure of $\mathbb Q_5$. Put $D_0=d/q_*$ and
$\tau=S^{D_0}$. Since $e$ is even the
[odd factorization](a1-pure-inert.md#factor) supplies
$$
       Q=1+\tau^{q_*}=J(\tau)H_0(\tau),\qquad
       j=j_0 J(\tau),\qquad C=10^R S^l H_0(\tau)/j_0
$$
with $J,H_0$ monic integral and of constant coefficient one.
Here $\nu$ is the ordinary Gauss valuation in $S$.
Write $P_0$ for $P$ divided by a scalar of valuation $b_*$.

Work modulo $J(\tau)^2$ in Laurent polynomials in $S$.
Say a class has valuation at least $z$ if it has a
representative with every coefficient of valuation at least $z$.
Addition preserves a common lower bound, and multiplication
by integral Laurent polynomials preserves it too.
Since $j^2\mid V(V+2P)$ by (5), equation (7) says
$$
             H_0(\tau)P_0^2\ \text{has class valuation at least }\eta .
                                                                  \tag{8}
$$
We used that $2,j_0$ are units and powers of $S$ invertible.
Differentiate the factorization in $\tau$ **before** substituting
$S^{D_0}$. Then
$$
 q_*^2\tau^{2q_*-2}
   =(J'H_0+J H_0')^2
   \equiv H_0\big((J')^2H_0+2J J'H_0'\big)\pmod{J^2}.
$$
By (8) the class of $q_*^2P_0^2$ has valuation at least $\eta$.

If $\eta>2v_5(q_*)$, the reduction of $P_0^2$ is divisible
by $\bar J^2$ in the Laurent ring. Indeed $P_0^2$ differs
from a polynomial of positive weight by a multiple of $J^2$
over the field, and the quotient is integral by multiplicativity
of the Gauss valuation. Hence $\bar J\mid\bar P_0$. This is
impossible by the [support bound](a1-pure-overlap.md#overlap)
$$
 \operatorname{width}\bar P_0\le l-f-r
                 \le t-(2f-l+h)<t=\operatorname{width}\bar J .
$$
Changing the unit part of the scaling preserves the support.
Thus $(t+r)R\le4d\,v_5(q_*)$. Now $t+r\ge f+h>l/2$
by (6), proving (2).

The [checks](../checks/a1/pure_five.py) include (3)–(4),
the two parity tests and the differentiated congruence.
