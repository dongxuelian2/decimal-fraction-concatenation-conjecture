# A1. Vanishing of both displacements for pure equal prefixes

<a id="result"></a>

## 1. Exact lengths

Use the [pure polynomial data](a1-pure-five.md#setup) with
$b_1=b_2=10^e$, $b_3=10^{e+\delta}j$, $(j,10)=1$ and $\delta\le g$.
Then
$$
 \boxed{\quad L=\ell(e+1),\qquad k=\kappa(e+1),\qquad 1<\ell<2 .\quad}
                                                               \tag{1}
$$
In particular, under [(V)](window-torus.md#scope) for every fixed
$C$ only finitely many lifts in the pure family have $j\le C$.
In fact $j\ge10^{\eta e}$ outside a finite set for some absolute
$\eta>0$. This follows by taking converging length ratios on a
putative sequence with $\log j=o(e)$, using the
[bounded ratios](a1-balanced-windows.md#pure),
[positive-difference finiteness](a1-pure-large.md#result) and
[polynomial reduction](a1-pure-torus.md#rank). On such a sequence
$\ell=1$, contradicting (1). The constants are ineffective.
The argument on the polynomial identities is unconditional, also
in the range of the [prescribed ray reduction](a1-pure-rays.md#conclusion).

By the [two possibilities](a1-pure-zero-pair.md#result) it suffices
to exclude $R=2$, $Z_0=1$, $\kappa=1$. Here $p=d$, $Z=10M$,
$W=100M^\ell$ at positive arguments, and the polynomial
$$
 \Delta=1-G^2\big(Q^2+2Qj/W-100M^4\big),\qquad Q=1+M
                                                               \tag{2}
$$
is nonnegative on the real line. Write $M=10^a s^d$,
$D=d/\gcd(a,d)$, $s_0=10^{-a/d}$, and $j=j_0 J$ with $J(0)=1$.
We know $d$ is [even](a1-pure-five.md#result) and $\ell=l/d$
has [odd reduced denominator](a1-pure-overlap.md#factor), so $l$
is even. We use $j_0/100\ge0.999$, as in the
[real estimate](a1-pure-overlap.md#real).

<a id="point"></a>

## 2. Evaluation at two fifths

We show that **neither** sign $\sigma\in\{1,-1\}$ can give
$J(\sigma s_0)\ge1$. Suppose there is such a sign.
Take $x=2/5$ and $s=\sigma s_0 x^{1/d}$.
Then $M=x$, $G^2=10^{2Y}x^{2\gamma}$ and $W=100 x^\ell$.
The roots of $J(\sigma s_0 X)$ have modulus one. Multiplying
$|1-z\zeta|^2\ge z|1-\zeta|^2$ for $z=x^{1/d}$ and those unit
roots gives
$$
       J(s)\ge x^{(\ell-1)/2},\qquad
                   j(s)/W(s)\ge0.999 x^{-(\ell+1)/2}\ge0.999/x .
$$

In either parity we have $G^2\ge x^2$.

* If $e$ is even, the [simple root test](a1-pure-inert.md#result)
  gives $Y>0$ since $Z_0>0$ and $R\ne1$.
  Also $\gamma<1$ by [reflection and odd degree](a1-pure-five.md#result).
* If $e$ is odd, put $T=-\lambda_b=(Y+1)/(2+\gamma)>0$.
  At the balanced weight $w=a_*=2-2T$.
  For $T<1/2$ the [first sign test](a1-pure-norm.md#sign)
  forces even $e$. Thus $Y\ge\gamma/2$, giving
  $G^2\ge(10x^2)^\gamma>1$.

Now (2) requires
$$
  1\ge x^2\big((1+x)^2+2(1+x)\,0.999/x-100x^4\big)
                      =1.02288 ,
$$
a contradiction. For even $e$, the
[odd factorization](a1-pure-inert.md#factor) gives $J(s_0)\ge1$
directly, since its value is a positive integer. Hence $e$ is odd.

<a id="descent"></a>

## 3. Removing the possible split factors

If $4\nmid D$, the [cyclotomic coefficient argument](a1-pure-negative.md#real)
gives a sign as in Section 2. Indeed the coefficients of
$J(s_0 X)$ are algebraic integers in a cyclotomic field.
A nonzero coefficient at index $i$ requires $D\mid 2i$ since
a real radical of 10 of reduced denominator greater than two
cannot generate a Galois extension. For odd $D$ all coefficients
are rational. For $D$ twice an odd integer, the even coefficients
are rational and the odd coefficients are rational multiples of
$\sqrt{10}$. Thus $J(s_0)J(-s_0)$ is a positive integer in either
case, since $Q$ has no real roots.

Suppose $4\mid D$. Every rational irreducible factor of $Q$ is
even by the same coefficient argument. Also $4\mid l$, and
$L=2+\ell(e+1)$ is even since $e$ is odd. Therefore $f$ is even by
$$
       1\le v_2(2g-L)<v_2(2f-l)
$$
from the [positive zero of the second weight](a1-pure-zero-weight.md#right).
It follows that $u$ is even. We can apply the
[reflection calculation](a1-pure-second-reflection.md#reflection),
with $p=d$, to get a polynomial
$$
      I=\rho\rho'-tt'-xx'-yy',\qquad \deg I\le2(d-f-h)
                                                               \tag{3}
$$
if nonzero. Here primes denote evaluation at $-s$, $x,y$ are now
the primitive numerator polynomials, and $\rho=H/(mj)$, $t=z/(mj)$.
At a root $s_1$ of $\Delta$ with $Q(s_1)\ne0$,
$I(s_1)=0$ whenever $s_1^2$ has odd normalized integral order
in $\mathbb Q_2(s_1^2)$, by the same calculation.

Give $M$ dyadic weight $-1/2$. At this weight the only least terms
of $\Delta$ are the highest terms of $-G^2Q^2$ and $-2G^2Qj/W$,
of degrees $2f+2d$ and $2f$. Both have weight $2Y-\gamma-1$,
whereas $B^2=(MGZ)^2$ has weight $2Y-\gamma$. To see the common
weight is negative, take the **positive real** point $M=1/\sqrt{10}$.
Here $MZ=1$, $j/W>0$ and (2) gives
$$
     10^{2Y-\gamma}(2/\sqrt{10}+1/10)<1,
                      \qquad 2Y-\gamma<1 .
$$

In $w=s^2$ the two least indices differ by $d$, and the weight
of $w$ is $(-1-2a)/d=A/B'$ in lowest terms, $B'>0$.
Both $A$ and $d/B'$ are odd. By the
[two-term root count](a1-pure-second-reflection.md#roots)
there are $d$ distinct roots $w$ of this valuation, each of
ramification index $B'$ and hence of odd normalized order.
Indeed grouping by the residue of $2^{-A}w^{B'}$ gives $d/B'$
groups of $B'$ roots with multiplicity, each a single orbit over
a finite unramified extension by the denominator of the valuation.
All $2d$ corresponding values of $s$ have $Q\ne0$.
Thus (3) gives $I=0$ since $f>0$.

The [same descent](a1-pure-second-reflection.md#roots) makes
$x,y,z,H$ even by primitivity and their constant terms. Replace
$s$ by $s^2$ and halve the degrees, preserving the original
evaluations and all displacements. In particular $D$ halves
because $4\mid D$ implies $v_2(d)>v_2(a)$, and the new $d$ is
still even. Repeating while $4\mid D$ gives the sign excluded
in Section 2. This proves (1).

The [algebra checks](../checks/a1/pure_equality.py) include the
real margin, opposite-argument identity and the two-term counts.

For (1), [reduction to a conic at 5](a1-pure-residue.md#result)
gives an independent [finite calculation](a1-pure-residue-test.md#result).
The [dyadic word proof](a1-pure-finite.md#result) excludes (1)
in every degree.
