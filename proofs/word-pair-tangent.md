# DD and A1. The double pole of the remaining denominator

<a id="result"></a>

## 1. A quadratic differential

We prove the [matched pair theorem](word-pair-surface.md#result)
when $L_k=1$. Use the notation, open model and
[order convention](word-pair-surface.md#forms) there.
The pole of $v$ on the general line is now double:
$$
           v=-(1+\lambda)R/2,\quad R=z^2-2cz+1,\quad
           c^2=I,\qquad c=\frac{L_i\lambda t+L_j}
                                {(1+\lambda)\sqrt{1+t^2}} .
$$
For a local parameter $s$ of the base curve $C$ use
$$
                  \Psi=\frac{(ds\wedge dz)^{\otimes2}}{R}.
$$
This descends through the sign of the square root. It
has at worst logarithmic horizontal poles, since $R=0$
and $z=\infty$ are missing generically.

Here are its base pole allowances, listed in units for
the **quadratic** differential, twice the normalized
allowances of the preceding note.

1. An incompatible zero or pole of $\lambda$ gives 2,
   and a compatible one of multiplicity $e$ gives $\min(e,2)$.
2. A simple zero of $1+\lambda$ gives 1. Any zero of
   $1+\lambda$ where $L_i\lambda t+L_j$ is nonvanishing
   (including a pole) gives at least 1.
3. Away from these points a zero of $1+t^2$ gives 1
   if $L_i\lambda t+L_j\ne0$ there. It also gives 1
   if the two orders are respectively at least 5 and 1
   with the latter **exactly** 1.

### Proof of the allowances

At a vertical valuation write $m=\nu(s)$,
$b=\nu(z)$ and $g=\nu(R)$. For every such valuation
$$
                              w(\Psi)\ge m .                  \tag{1}
$$
Indeed $ds\wedge dz=ds\wedge d(z-c)$, and
$ds\wedge dR=2(z-c)\,ds\wedge dz$.
The [logarithmic estimates](word-pair-surface.md#forms)
give both bounds $m+\nu(z-c)-g/2$ and
$m+g/2-\nu(z-c)$. This also works at a double root
of a specialized $R$.

Consequently for an allowance 1 we need only an extra
$1/2$ at **interior** valuations with $m=1$.
An allowance 2 requires $w(\Psi)\ge m+1$ there for
arbitrary $m$. At an incompatible point the interior
condition is empty. At a compatible point the
[endpoint orders](word-pair-surface.md#orders)
give $w(\Psi)\ge m+em/2$: the gain in $ds\wedge dz$
is at least $em$, and $g$ is either zero or $em$.
This proves the first rule.

For the other two rules take $m=1$. If $c$ has pole
order $\gamma>0$ at the base point and $g>-2\gamma$,
then
$$
                  w(\Psi)\ \ge\ 1+(g+2\gamma)/2.             \tag{2}
$$
In fact $(z-c)^2=R+c^2-1$ gives $\nu(z-c)=-\gamma$,
so use the second bound in (1).

Suppose first $1+\lambda$ vanishes to order $l$ and
$L_i\lambda t+L_j$ does not vanish there. Write
$h=\max(0,\operatorname{ord}(1+t^2))$. We have
$\gamma=l+h/2$ including when $t$ has a pole.
By the open orders $\nu(v)\ge-h/2$, so
$g=\nu(v)-l\ge-h/2-l$ and (2) suffices.
For a simple zero with $L_i\lambda t+L_j=0$, the value
of $t$ is real and $1+t^2$ is a unit. Thus $c$ is finite
and $0\le\nu(v)\le1$. We cannot have $b<0$ since this
would give $g=2b\le-2$ (here $b$ is integral). If $b=0$
then $g\ge0$, forcing $\nu(v)=1$ and a private zero of
$b_k$. This would put the sphere at the $k$-th axis,
where $z$ is zero or infinite, since
$z^2=(H+p_k)/(H-p_k)$. Thus $b>0$, $g=0$ and (3)
of the preceding note gives the required extra order.

Finally let $1+t^2$ vanish to order $h>0$ away from
the preceding points, and let $l'$ be the order of
$L_i\lambda t+L_j$. For the stated cases
$\gamma=h/2-l'>0$, and $g=\nu(v)\ge-\lfloor h/2\rfloor$.
Hence $g+2\gamma\ge\lceil h/2\rceil-2l'\ge1$,
as required. This proves all the rules.

<a id="degree"></a>

## 2. Base degree at least two

Recall that at most one endpoint is incompatible.
A positive-genus base is excluded by the first rule and
[the section count](word-pair-surface.md#forms).
Suppose $C$ has genus zero and set $l=\deg\lambda$.
When $l\ge2$ the endpoint allowances sum to at least 4.
A total strictly exceeding 4 gives log general type,
so assume equality. There can be no simple point over
$\lambda=-1$.

If $l>2$, equality requires just one zero and one pole,
both totally ramified. Then $\lambda$ is a power of a
coordinate over the algebraic closure and every point
over $-1$ is simple, a contradiction.
Hence $l=2$, with a double point over $-1$.

If both fibres at 0 and infinity consist entirely of
compatible endpoints, $D_0=\deg(I)/2\ge4$ by the zeros
of $c$. We mix $\Psi$ with
[the form on $R$](word-pair-surface.md#forms).
Indeed away from the endpoints the quadratic form has
no allowances charged here, so (1) gives the strict
boundary margin over $I=1$. This contradicts the
section count. If an incompatible point exists it must
be a double point, since an incompatible simple point
would increase the sum beyond 4. The other fibre consists
of two simple points by Riemann–Hurwitz. Now $D_0\ge2$
and the extra allowance 1 of the missing point yields
the same contradiction unless $I=1$ there.

### The possible missing double point

Exchange $i,j$ so the missing double point is over zero.
It is rational over $K$. The value $I=1$ there requires
$t=0$ and $L_j=1$: otherwise $L_j^2-1$ would be a nonzero
square at evaluation. Since $L_k=1$ as well, $L_i>1$.
Set $w_0=L_j/L_i$ so $0<w_0<1$.
Use a coordinate $x$ over an algebraic closure with
$$
                    x^2=\lambda/(1+\lambda).
$$
This exists since the zero and the pole on the right
are double. The points $x=\pm1$ are zeros of $t$
by compatibility and $x=0$ is a third zero.
At $x=\infty$ we have $t=w_0$ by rule 2, since no extra
allowance is possible. By rule 3, every preimage of
$t=\mathrm i$ lies over $\lambda=\mathrm i w_0$, and
likewise for $-\mathrm i$.

Put $n=\deg t\ge3$ and
$A=(w_0-\mathrm i)/(w_0+\mathrm i)$.
All zeros of $(t-\mathrm i)/(t+\mathrm i)$ are at the
two square roots of $B=\mathrm i w_0/(1+\mathrm i w_0)$,
all poles at the two square roots of its conjugate.
Evaluating the square of the factored function at zero
therefore gives
$$
                  1=A^2(B/\bar B)^n=A^{2-n}.
$$
This is impossible. On evaluation $w_0$ is a rational
strictly between 0 and 1, and $A$ is not among the
four roots of unity of $\mathbb Q(\mathrm i)$.
This completes the proof for $l\ge2$.


<a id="linear"></a>

## 3. The base line with $\lambda$ a coordinate

Let $l=1$. Orient the pair so that $\lambda=0$ is
compatible. Take the coordinate $x=L_i\lambda/L_j$.
We get at least 2 in quadratic allowances from the
endpoints and 1 from $\lambda=-1$. At the latter
rational point $t$ cannot be $\pm\mathrm i$.
Any zero of $1+t^2$ where $xt+1$ is nonzero gives
another 1, and so does its conjugate over a real
closure. The sum would exceed 4. Thus $t=\mathrm i$
only at $x=\mathrm i$ and $t=-\mathrm i$ only at
$x=-\mathrm i$. Neither value is possible at the
two rational endpoints.

Let $n=\deg t$. Since $t$ has a pole at zero, factoring
the zeros and poles gives
$$
            \frac{t-\mathrm i}{t+\mathrm i}
                =\left(\frac{1+\mathrm i x}
                              {1-\mathrm i x}\right)^n .       \tag{3}
$$
At the two nonreal points the multiplicity in $1+t^2$
is $n$. When $n>1$ the order of $xt+1$ is exactly 1
there since $t$ is stationary. Thus rule 3 excludes
$n\ge5$.

For $n=1$ the formula gives $t=-1/x$, impossible by
positivity. For $n=3$ it gives
$$
                  \frac{X_i a_i}{X_j a_j}
                   =xt=\frac{3x^2-1}{3-x^2} .
$$
The right side at rational evaluation is a unit at
both 2 and 5. This is immediate when $x$ is not a
unit at the respective prime. For a unit use
$x^2\equiv1\bmod 8$ at 2, and the two nonzero
square residues at 5. Consequently the numerator block
at the later position is divisible by the ratio of
the earlier to the later positional powers. This
power of ten is at least ten to the digit length of
that later block, impossible.

For $n=4$ the point at infinity is incompatible since
(3) gives a pole of $t$ there. The quadratic allowances
already sum to 4. We have
$$
                            D_0\ge 5-2-1=2 .
$$
Indeed on writing $t=T/U$ in coprime homogeneous forms
of degree 4, the expression for $c$ has numerator
of degree 5, proportional in affine coordinates to
$xT+U$. The denominator consists of the linear factor
for $\lambda=-1$ and the square root of $T^2+U^2$.
The two zeros of the latter square root cancel just
one order each with the numerator. This proves the bound.
If $I=1$ at infinity then $L_i=1$ there in the constant
field, and $I-1$ has a simple zero from the term
$-2/\lambda$ in the expansion, since $t$ has a pole.
Thus even with the possible correction the missing
point gives at least $1/2$ extra in (5) of the
[preceding note](word-pair-surface.md#forms).
At every other point over $I=1$ the quadratic form
after allowances retains at least $m/2$ on the boundary
by (1), as the compatible endpoint has $I=0$.
Mixing gives positive degree.

The last possibility, $n=2$, is exactly
$$
                         t=(x^2-1)/(2x) .
$$
The [explicit graph argument](word-pair-rotation.md#result)
excludes this case and finishes the proof.
