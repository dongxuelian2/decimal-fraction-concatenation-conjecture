# A1. Finiteness for all pure equal prefixes under (V)

<a id="result"></a>

## 1. Scope

Consider A1 lifts with
$$
 b_1=b_2=10^e,\qquad b_3=10^{e+\delta}j,\qquad e\ge1,\quad (j,10)=1.
$$
Use $g=-s_3$, $k=s_2+s_3$ and $L=e+\mathrm{digits}(j)$.
Allow all the numerators and the divisor $j$ to vary.

* Under the [truncated height inequality (V)](window-torus.md#scope),
  **there are only finitely many such lifts**, with no restriction
  on the relative sizes of $\delta$ and $g$.
* On a [prescribed arithmetic ray](a1-pure-rays.md#result)
  with a fixed divisor or cofactor polynomial, finiteness is
  **unconditional** throughout the strict range there. This
  includes every such ray with $\delta\le g$.
* The exclusion of the resulting one-variable polynomial
  identities uses no height conjecture and has no degree cutoff.

The finiteness assertions are ineffective. They allow isolated
lifts and concern only the displayed denominator family.
For an [arbitrary third denominator](a1-unbalanced-high.md#result)
the two decimal orders must satisfy $e<v_5(b_3)<v_2(b_3)<e+g$
outside a finite set under (V).

The [elementary bounds](a1-balanced-windows.md#pure) give a finite
search for each $e$ and bounded length ratios as $e$ grows.
For $\delta>g$ use the [positive-difference theorem](a1-pure-large.md#result).
In the other two cases a putative infinite sequence with
$e\to\infty$ gives the polynomial data after taking convergent
length ratios and using the [reduction under (V)](a1-pure-torus.md#rank),
or the [unconditional ray reduction](a1-pure-rays.md#conclusion)
when applicable. The [exact-length theorem](a1-pure-exact.md#result)
then gives $R=Z_0=0$, $Y<0$ and $d<l<2d$. We exclude this last
possibility below. The calculation does not use the
[finite conic test at 5](a1-pure-residue-test.md#result).

<a id="reverse"></a>

## 2. Reversing the initial word

By the [two endpoint bounds](a1-pure-dyadic-ends.md#result),
over $\mathbb F_2$ we have
$$
 \begin{aligned}
    S^{d+p}x&=(J+S^l Q)a+Hz,\qquad Q=1+S^d=JH,\\
    t&=\deg J=l-d,\qquad n=\deg H=d-t,\qquad 0<t<d,\\
    a(0)&=z(0)=1,\qquad A=\deg a\le2d+t,\qquad \deg z<l,\\
    l/2&\le\operatorname{ord}_0 x\le\deg x=l+A-p<d .
 \end{aligned}                                               \tag{1}
$$
Let $X$ be the reversal of $x$ at its actual degree and $B$ the
reversal of $a$ at degree $A$. Then
$$
                X(0)=B(0)=1,\qquad w=\deg X<n/2 .
$$
Write $T$ for the reversed variable, and use $J,H,Q$ also
in $T$, since they are reciprocal. By the
[divisor lemma](a1-pure-dyadic-divisors.md#result),
$$
   J=J_0J_1,\qquad J_0\mid B,\qquad J_1\mid X,\qquad
                                     (J_0 H,J_1)=1 .          \tag{2}
$$
Reverse the first line of (1) at degree $l+d+A$. This gives
$$
  X=(Q+T^{2d}J)B+H T^{l+A+t}z(1/T).
$$
As $\deg z\le l-1$, two consequences are
$$
   B\equiv\frac{X}{1+T^d+T^{2d}J}\pmod{T^{A+t+1}},\qquad
                           H\mid X+JB .                     \tag{3}
$$
For the divisibility use $T^d\equiv1\bmod H$.

Modulo $T^{3d}$ the series on the right is
$$
                     X+T^d X+T^{2d}(1+J)X .                 \tag{4}
$$
This follows by multiplication in characteristic two.
Each of the three displayed polynomials after its shift
has width less than $d$, since $w+t<d$.
We need its coefficient at $A$, which must be one, and the
vanishing of the next $t$ coefficients whenever visible
in (4).

<a id="cases"></a>

## 3. The three possible positions of $A$

### $A<d$

The first congruence in (3) says $B$ is the truncation of
$X$ through degree $A$. If $A<w$, the nonzero coefficient
at $w$ requires $A+t<w$. Then $\deg(JB)<w$ and $X+JB$
has degree $w<n$, contradicting (3).

Thus $B=X$. By (2), $J\mid X$, so $t\le w$.
But $X+JB=(1+J)X$ is nonzero of degree $t+w<n$.

### $d\le A<2d$

Write $A=d+b$. We have $B=X+T^d Y$ where $Y$ is the
truncation of $X$ through $b$, with $\deg Y=b$.
If $Y=X$, (3) would give $H\mid X$, impossible.
Otherwise the coefficient at $d+w$ forces $b+t<w$.
Now $H\mid X+J(X+Y)$. This polynomial has constant term one
because $X(0)=Y(0)=1$, and degree at most $t+w<2w<n$.
This is again impossible.

### $2d\le A\le 2d+t$

Write $A=2d+b$, $0\le b\le t$. This time
$$
          B=QX+T^{2d}Y,\qquad
          Y=(1+J)X\bmod T^{b+1},\qquad \deg Y=b .
$$
In particular $Y(0)=0$. If $Y=(1+J)X$ then $b=t+w\le t$,
so $w=0$, $X=1$ and $J_1=1$. By (2), $J\mid B$, hence
$J\mid Y=1+J$, a contradiction.

Otherwise the nonzero coefficient at $2d+t+w<3d$ requires
$b+t<t+w$, that is $b<w$. By (2) we have $J_0\mid Y$,
so $\deg J_0\le b$. By (3) and $J_1\mid X$,
$$
                          HJ_1\mid X+JY .
$$
Indeed both factors divide the right side and they are
coprime. The polynomial on the right has constant term
one. Its degree is at most $\max(w,t+b)$. Since $w<n$,
divisibility requires
$$
             n+\deg J_1\le t+b,\qquad n\le\deg J_0+b
                                    \le 2b<2w<n .
$$
This last contradiction exhausts (1), proving Section 1.

The [independent checks](../checks/a1/pure_finite.py) use direct
division of the original word as well as the reversed series.
