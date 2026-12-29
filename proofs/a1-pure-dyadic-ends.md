# A1. The two ends of the first numerator at zero displacement

<a id="result"></a>

## 1. A short interval at the dyadic place

Use the [polynomial data](a1-pure-five.md#setup) with $\delta\le g$
and the [exact lengths](a1-pure-exact.md#result)
$$
  R=Z_0=0,\qquad Y<0,\qquad d<l<2d,\quad l/2<f\le l,\quad p>0.
$$
Write $t=l-d$, $n=d-t$. Here $t,n$ are degrees.
We show that the identities give nonzero polynomials
$J,H,a,x,z$ over $\mathbb F_2$ with
$$
 \begin{gathered}
        JH=1+S^d,\qquad \deg J=t,\qquad \deg H=n,\\
        S^{d+p}x=(J+S^l(1+S^d))a+Hz,                         \tag{1}\\
        a(0)=z(0)=1,\qquad \deg z<l,\qquad
        \boxed{\quad l/2\le\operatorname{ord}_0 x
                              \le\deg x<d .\quad}             \tag{2}
 \end{gathered}
$$
Moreover $J,H$ are reciprocal and
$$
                       A=\deg a\le 2d+t .                    \tag{3}
$$

The lower endpoint in (2) comes from small positive weights.
For the upper endpoint, a term of too high a degree would make
the last numerator negligible at a **negative** weight, giving
an impossible Artin–Schreier equation. The
[divisor calculation](a1-pure-dyadic-divisors.md#result) and
[reversal of (1)](a1-pure-finite.md#reverse) will exclude the
whole interval. This is an argument on the polynomial identities.
The hypotheses for passing to them are listed in the
[finiteness theorem](a1-pure-finite.md#result).

<a id="positive"></a>

## 2. Approaching zero from the right

Use $M=10^{a_0}s^d$ and give $M$ dyadic Gauss weight $\lambda$.
Denote this valuation by $\nu_\lambda$, with $\nu_\lambda(2)=1$.
Before reduction use the notation
$$
 \begin{gathered}
       Q=1+M,\quad X=jx_1,\quad D=jy_1,\quad
       P=z_1/m,\quad V=(H_1-z_1)/m,\\
       C=WQ/j,\quad K=WMZ/j,\quad T=W/(Gj),\\
       KX+TD=(1+C)V+CP,\qquad X^2+D^2=V(V+2P) .              \tag{4}
 \end{gathered}
$$
Here $x_1,y_1,z_1,H_1$ are the primitive polynomials.
Write $u=\deg m\in\{f,l-f\}$ and $h\ge0$ for the degree loss.
We have
$$
    \operatorname{ord}_0 V\ge u,\qquad
           \operatorname{supp}P\subseteq[-u,B],\qquad B=l-f-h.
$$

For small positive irrational $\lambda$, the
[location bound](a1-pure-bound.md#location) gives
$$
  \nu_\lambda V=\nu_\lambda P+l\lambda/d,\qquad
  \min(\nu_\lambda X,\nu_\lambda D)
                    \ge \nu_\lambda P+l\lambda/(2d) .         \tag{5}
$$
Indeed $\nu_\lambda C=l\lambda/d>0$,
$\nu_\lambda(MZ/Q)=(1+\kappa)\lambda>0$ and
$\nu_\lambda(GQ)=Y+(f/d)\lambda<0$. In particular at zero
$\nu_0 V=\nu_0 P=b$ and $\nu_0 X,\nu_0 D\ge b$.

Set $s=10^{-a_0/d}S$ using compatible roots in the algebraic
closure of $\mathbb Q_2$. Then $M=S^d$, $W=S^l$, $Z=S^p$.
Reduce $V,P,X,D$ after division by $10^b$, using stars.
The reductions have coefficients in $\mathbb F_2$. At a
surviving term the total exponent of 10 used to scale the
rational coefficient is the negative of its integral valuation.
The factors $j,Q/j$ have unit constant coefficients and all
roots have absolute value one at 2. Their reductions $J,H$
have unchanged degrees. They are reciprocal since before
reduction the constant-normalized factors are real with
roots on the complex unit circle and leading coefficient one,
as in the [factor calculation](a1-pure-residue.md#reduction).

Put $i=\operatorname{ord}_0 P_*$. The right derivatives in
(5) give
$$
       \operatorname{ord}_0 V_*=l+i,\qquad
       i\ge\max(-u,u-l)=f-l,\qquad
       \operatorname{ord}_0 X_*\ge i+l/2 .                   \tag{6}
$$
Indeed an initial polynomial's smallest exponent divided
by $d$ is the right derivative of its value at zero.
We have $B-i\le2(l-f)-h<l$.

The sphere gives $X_*+D_*=V_*$. Both terms on the left
are divisible by $J$ in the Laurent ring, by (4).
Thus write
$$
      V_*=S^{l+i}J a,\qquad P_*=S^i z,\qquad X_*=S^i J x .
$$
These $a,z,x$ are polynomials by (6). As $\nu_0 T=-Y>0$,
the reduced word gives (1). In particular $x$ is nonzero.
Indeed the term $S^l(1+S^d)a$ has degree $l+d+A$,
strictly above those of both $Ja$ and $Hz$. Hence
$$
                          \deg x=l+A-p .                     \tag{7}
$$

<a id="negative"></a>

## 3. The negative weight

We claim that
$$
                             \deg X_*\le B .                  \tag{8}
$$
If $\deg X_*>B$, then for every $\lambda<0$
$$
       \nu_\lambda P\ge b+B\lambda/d>
                b+(\deg X_*)\lambda/d\ge\nu_\lambda X .
$$
Now $\nu_\lambda C=2\lambda<0$,
$\nu_\lambda K=\nu_\lambda C+\kappa\lambda<\nu_\lambda C$
and $\nu_\lambda T>\nu_\lambda C$ since
$\nu_\lambda(GQ)=Y+(1+f/d)\lambda<0$.
If $\nu_\lambda V\ge\nu_\lambda X$, the sphere gives
$\nu_\lambda D\ge\nu_\lambda X$ and $KX$ is strictly lowest
in the word. Consequently
$$
                 \nu_\lambda V<\nu_\lambda X<\nu_\lambda P .
$$
The sphere gives $\nu_\lambda D=\nu_\lambda V$ with
$\overline{D/V}=1$. In the word $KX$ must match $CV$,
so $X/V$ has the initial form of $Q/(MZ)$.

Take $\lambda=-1/\kappa$ and put
$s=10^{(\lambda-a_0)/d}S$. Then $Z=10^{-1}S^p$ and
$Q/M$ reduces to one. Thus
$$
                \overline{X/(2V)}=S^{-p},\qquad
                         \nu_\lambda(P/V)>1 .
$$
For $U=(X+D-V)/(2V)$ the sphere gives the exact identity
$$
                     U^2+U=\frac{P}{2V}+\frac{XD}{2V^2}.
$$
The right side has weight zero, so $U$ is integral at this
valuation and its reduction satisfies
$$
                        \bar U^2+\bar U=S^{-p}.
$$
This is impossible even with algebraically closed residue
constants. For even $p$, adding $S^{-p/2}$ to the unknown
halves $p$. For odd $p$ the order of the pole at zero
cannot be odd on the left. This proves (8).

<a id="degree"></a>

## 4. Bounding the other degree

By (8), $i+t+\deg x\le l-f-h$. Therefore
$$
                m_0=d-\deg x\ge f+h+i\ge 2f-l+h>0 .
$$
This finishes (2). Also $p\le l+u+f-h\le l+2f-h$ by
[the difference at infinity](a1-pure-negative.md#result).
Indeed the nonzero polynomial $H_1-mj y_1$ has degree
$l+u+f-p-h$. By (7),
$$
        A=p-t-m_0\le l+2f-h-t-(2f-l+h)=2d+t-2h ,
$$
giving (3). In particular no bound on $d$ has been used.
