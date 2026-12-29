# A1. A nonzero dyadic displacement for every third denominator

<a id="result"></a>

## 1. Two missing endpoints

Assume [(V)](window-torus.md#scope), and take the
[remaining case](a1-unbalanced-high.md#result)
$$
          b_1=b_2=10^e,\qquad 0<\delta_5<\delta_2<g .
$$
We use the [polynomial reduction](a1-unbalanced-tail.md#parameter)
and [two displacements](a1-unbalanced-five.md#result), so
$R_2=L-\ell(e+1)$, $R_5=R_2+r$, $L=g+\delta_2$,
$r=\delta_2-\delta_5$ and $j= b_3^{(10)}$. Then
$$
                \boxed{1<\ell<2,\qquad R_2\ne0.}              \tag{1}
$$
In particular there is an absolute $\eta>0$ such that outside
a finite set both $j$ and $(1+10^{e+1})/j$ are at least
$10^{\eta e}$. This follows by taking convergent subsequences
and using $\log_{10}j=(\ell-1)e+o(e)$. The statement includes
arbitrary last denominators, with no restriction on $g,k$.
There is no effective value of $\eta$ in this argument.

In the same reduction put $q_*=\gcd(d,e+1)$ and $D=d/q_*$.
Then we also have
$$
 \begin{aligned}
     R_2<0&\ \Longrightarrow\ e\text{ even},\quad L\text{ odd},
                         \quad Y<0,\quad
                      Z_0<(1+\kappa)R_2/\ell ,\\
     R_5=0&\ \Longrightarrow\ r\text{ odd},\quad
                     l/D\text{ even},\quad j\equiv3\bmod8 ,  \\
     R_2\ge2&\ \Longrightarrow\ \lambda_b>0,\quad e\text{ even},
                  \quad j/5^r\equiv7\bmod8,\quad
                            Z_0<1-R_2/2 .                    \tag{2}
 \end{aligned}
$$
Here $Y=g-\gamma(e+1)$ and $Z_0=k-\kappa(e+1)$.
For the last implication and its refinements see
[positive displacements](a1-unbalanced-positive.md#result).

<a id="negative"></a>

## 2. The short factor

For $R_2<0$ the [dyadic sign](a1-pure-norm.md#sign) forces
$j/5^r\equiv3\bmod4$, hence $j\equiv3\bmod4$ and $e$ even.
Here and below use $j'=j/5^r$ in the dyadic identities.
As explained in the [comparison](a1-unbalanced-tail.md#norm),
its constant is a dyadic unit with the required digit bound,
and its normalized polynomial is identical to that of $j$.
The [positive weight test](a1-pure-negative.md#even) requires
even $l$ and odd $L$, and gives the strict bound on $Z_0$
at $\lambda=-R_2/\ell$. That argument only uses the dyadic
unit, the real comparison and the word degrees. The balanced
weight is positive, so $Y<0$.

If $\ell=1$, then $R_5=0$ by $2f-l+h>0$ in the
[positive case at 5](a1-unbalanced-five.md#result).
Thus $R_2=-r$ and the digit bounds are
$$
                 10^{-r}\le j/5^r<10^{1-r}.
$$
So $1\le j<10/2^r\le5$ and $j\equiv3\bmod4$ would give
$j=3$, whereas $10^{e+1}+1\equiv2\bmod3$. The other endpoint
$\ell=2$ was already [excluded](a1-unbalanced-tail.md#direction).

<a id="zero"></a>

## 3. The zero at 2

Suppose $R_2=0$. Now $R_5=r>0$, so
$f+p+h\le d$ by the [separate weights](a1-unbalanced-five.md#result).
In particular $f<d$. We have $Y<0$ and $Z_0\le0$ by
[the order of the two zeros](a1-unbalanced-five.md#weights).

If $Z_0<0$ the same positive weight test forces $L$ odd,
so $e$ is even by the [odd reduced denominator](a1-pure-overlap.md#factor)
of $\ell$. This is exactly case (i) in the
[small-index proof](a1-pure-second-equality.md#parity)
with $j'$ in place of $j$. In that proof the only inputs
from the balanced family before the dyadic calculation are
$e$ even, $f<d$, $Y<0$ and $l>d$. We have just checked all
four. The coprime dyadic factors of $1+M$ are unchanged.
Thus the reduction would force all odd coefficients of the
normalized divisor in the variable of degree $D$ to vanish,
contradicting squarefreeness.

If $Z_0=0$ the [two dyadic endpoints](a1-pure-dyadic-ends.md#result)
and [reversed word](a1-pure-finite.md#reverse) apply directly.
Indeed $W=M^\ell$ and $Z=M^\kappa$ at positive arguments,
with $m=10^{\delta_2}$ of degree $u=l-f$. The
[division by squares](a1-pure-dyadic-divisors.md#signs)
only uses $J=j'/j'_0$, the coprimality of $j'$ with the last
numerator polynomial, and the two signs at its roots.
Coprimality follows from the same
[primitive argument](a1-pure-reflection.md#primitive) since
the actual numerator is coprime to the evaluated $j$, and
the scalar $5^{-r}$ is constant in the polynomial parameter.
Thus the three positions in that proof all give contradictions.
This establishes (1).

<a id="parity"></a>

## 4. The zero at 5

Let $R_5=0$. Then $R_2=-r<0$. Use the integer $j$ at 5
and the notation $D_1=jy$, $V,P,C$ of the
[weight-zero calculation](a1-unbalanced-five.md#zero).
At $\nu M=0$ set $s=10^{-a/d}S$ with compatible roots.
We have $W_5=2^{-r}S^l$. Reduce $V,P,D_1$ at their common
weight $b$ and put $i=\operatorname{ord}_0 P_*$.
Indeed the word gives $\operatorname{ord}_0 V_*=l+i$,
and the sphere gives
$$
           (D_1)_*^2=V_*(V_*+2P_*),\qquad
                    \operatorname{ord}_0(D_1)_*=l/2+i .
$$
The right side is nonzero, verifying the common weight.
Since the coefficients before substitution are rational,
any two terms of the same weight have exponents congruent
modulo $D$, the reduced denominator of $a/d$. Thus $D\mid l/2$.
Now $L=R_2+(l/D)(e+1)/q_*$ is odd, so $R_2=-r$ is odd.

At the least exponent the reduced word gives $V_*$ the
leading coefficient of $-2^{-r}P_*/j(0)$, using the residue
of $j(0)$. Therefore $-2^{1-r}/j(0)$ is a square in
$\mathbb F_5^\times$. The reductions are over this field by
[the scaling calculation](a1-pure-residue.md#reduction).
Since $r$ is odd, $j$ is a square modulo 5. For every prime
divisor of $j$ the odd power $10^{e+1}$ is $-1$ modulo that
prime. As in the [Jacobi symbol calculation](a1-pure-copies.md#parity),
$$
          \left(\frac{-2}{j}\right)=\left(\frac5j\right)
                              =\left(\frac j5\right)=1 .
$$
Together with $j\equiv3\bmod4$ this gives $j\equiv3\bmod8$.
