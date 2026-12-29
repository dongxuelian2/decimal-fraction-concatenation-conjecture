# A1. The constant coefficient at a simultaneous zero

<a id="result"></a>

## 1. Two possibilities

Under the [pure equal-prefix polynomial reduction](a1-pure-five.md#setup)
with $\delta\le g$ one has
$$
 \boxed{\quad
   (R,Z_0)=(0,0)\quad\text{or}\quad
   (R,Z_0,\kappa)=(2,1,1).
 \quad}                                                       \tag{1}
$$
Thus a positive displacement requires $k=e+2$ exactly.
In the first case $L=\ell(e+1)$ and $k=\kappa(e+1)$ exactly.
When $R=0$ one has $l>d$, since $l=d$ would leave a
[single-digit divisor](a1-pure-second-equality.md#notation).
The [last positive pair](a1-pure-exact.md#result) is excluded
by reflection at a different weight.

The proof uses the [displacement equality](a1-pure-displacement-equality.md#result).
As there, general sequences use [(V)](window-torus.md#scope)
and convergent length ratios. The calculation on polynomial
identities is unconditional.

<a id="constant"></a>

## 2. Taking a constant coefficient over the residue field

Suppose $R>0$. We have $R=1$ or 2 and $2Z_0=\kappa R$.
Use the [normalized system](a1-pure-five.md#setup),
giving $M=10^a s^d$ dyadic Gauss weight $\lambda$.
Then at $\lambda_0=-R/2$ the two functions
$$
       w=\nu C,\qquad q=\nu(MZ/Q)
$$
vanish simultaneously. We have $\nu(GQ)<0$ since
$\lambda_0<\lambda_b$ by $w(\lambda_b)>0$.
At irrational weights immediately to the right,
$w,w/2+q,w/2-\nu(GQ)$ are positive.
Taking the limit in [the location bound](a1-pure-bound.md#location)
after multiplying by $j$ gives
$$
                 \nu V=\nu P,\qquad \nu X,\nu D\ge\nu V
                      \quad\text{at }\lambda_0 .
$$
Reduce with $s=2^{(\lambda_0-a)/d}S$ using compatible powers
of 2. Write $F=\overline{X/V}$. The sphere and word give
$$
       \overline{D/V}=1+F,\qquad
             \overline{P/V}=1+S^{-2d}+S^pF .                 \tag{2}
$$
Here $C$ reduces to $S^{2d}$, $K/C$ to $S^p$, and
$\nu T>0$. For $E=X+D-V$ we have
$E^2/2=VP+XD-VE$. Thus $E/V$ has positive weight and
$$
     \overline{E^2/(2V^2)}=F^2+(1+S^p)F+1+S^{-2d}.
$$
Put $D_0$ equal to the reduced denominator of
$(\lambda_0-a)/d$, and $\tau=S^{D_0}$. The displayed
reduction is either zero or belongs to
$\tau\mathbb F_2(\tau)^2$, since in the nonzero case $E/V$
has weight $1/2$. Indeed a monomial of weight $1/2$ has
twice its exponent an odd multiple of $D_0$.
Also $F\in\mathbb F_2(\tau)$ and $D_0\mid p$ since $MZ/Q$
has weight zero. Divide by $(1+S^p)^2$ and take the
constant coefficient of the Laurent expansion at zero.
On the left it is zero since the divisor is a square in $\tau$.
The terms from $F$ give $A^2+A$ with $A=F/(1+S^p)$,
again with constant coefficient zero over $\mathbb F_2$.
Hence
$$
             0=[S^0]\,\frac{1+S^{-2d}}{(1+S^p)^2}
                            =1+[p\mid d] .
$$
Thus $p\mid d$. Since $D_0\mid p$, $d\,\nu(s)$ is
integral, ruling out $R=1$. For $R=2$ we have
$Z_0=\kappa=1/n$ for a positive integer $n$.

<a id="real"></a>

## 3. Excluding $n\ge2$

First $\lambda_b<0$. Otherwise $Y<0$ and $w(\lambda_b)\ge2$,
so the [first dyadic sign test](a1-pure-norm.md#sign)
gives $j\equiv3\bmod4$ and even $e$.
The [simple root test](a1-pure-inert.md#result) would give $R=1$.

Write $T=-\lambda_b>0$. The real bound at this weight gives
$$
    a_*=-2\nu(GQ)=2\kappa(1-T)>
       2\log_{10}(1+10^T)-\log_{10}2
                 \ge T+\log_{10}2 .                          \tag{3}
$$
Suppose $\kappa\le1/2$. Then $T<0.35$ by (3).
Consequently $w=2-2T>1$ and $a_*>2T$ because
$1+10^{-0.35}>\sqrt2$. The first sign test again gives
even $e$. Then $Y>0$ by the simple root test, and $\gamma<1$
by [reflection and odd degree](a1-pure-five.md#result).
Hence
$$
         T=\frac{Y+\kappa}{1+\gamma+\kappa}>
                \frac{\kappa}{2+\kappa},\qquad
                     (1+\kappa)T-\kappa>-1/5 .
$$
We can use the [real lower bound (10)](a1-pure-overlap.md#real)
because $e$ is even. It only uses $T\ge0$, $Z_0$ and
the lower bound on the normalized divisor there. With
$A_0=1+10^{-T}$ it gives, for sufficiently large specializations,
$$
  2\ge 10^{2(1+\kappa)T-2\kappa}
       \big(A_0^2+2\cdot0.999 A_0\,10^{(\ell+1)T/2}\big)
     >10^{-2/5}\big(2+4\cdot0.999\big)>2 .
$$
Here $A_0>\sqrt2$ and $A_0\,10^T\ge2$.
This proves $n=1$ and (1). The comparison uses the
original digit estimate $j_0/10^R\ge0.999$ from the reduction.
