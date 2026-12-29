# A1. An obstruction at zero weight for the remaining pure depths

<a id="result"></a>

## 1. Odd parameter degree and the displacement

Use the [pure polynomial identities](a1-pure-bound.md#notations)
with $\delta\le g$. Let $d$ be the degree of $M=10^{e+1}$
in the parameter $s$. We prove that **odd $d$** requires
$$
 \boxed{\begin{gathered}
 R=L-\ell(e+1)\ \text{and }L\ \text{both odd},\\
 R<0\ \Longrightarrow\ e\ \text{even},\quad Y<0,\quad Z_0<0,\\
 R>0\ \Longrightarrow\ f\ge d+h,\quad 2Z_0<-R .
 \end{gathered}}                                             \tag{1}
$$
In particular $R<0$ for $f<d$ at odd degree. When $e$ is even
and $\gamma\ge1$, [reflection](a1-pure-reflection.md#reflection)
gives an odd $d$, so $L$ is odd and the reduced numerator
of $\ell$ is even throughout that range. In particular $\ell>1$.
For any $d$ there is also the following restriction on the
actual integer difference $2g-L$ and its degree. We have
$$
                        v_2(2g-L)<v_2(2f-l).                 \tag{2}
$$

In either sign of $R$ at odd $d$, the
[strict crossing](a1-pure-strict-crossing.md#result)
will also require $e$ even and $k<\kappa(e-2)-3$.
The [two weights at 5](a1-pure-five.md#result) use (1)
to exclude both signs at odd $d$.

We assume [(V)](window-torus.md#scope) for the reduction on
arbitrary unbounded sequences with convergent length ratios.
All assertions on individual indices are on the set of
coefficient specializations supplied by the reduction. On
[prescribed polynomial rays](a1-pure-rays.md#conclusion) the
argument is unconditional. The degree in (1) and (2) is in
the parameter **after** the passage to rational functions,
including any division of powers needed for that passage.
In particular odd slope of $e$ on a prescribed ray alone
does not imply odd $d$.

### Equations and conventions

Write $d,f,p,l,u$ for the degrees of $M,G,Z,W,m$, and $h$
for the degree loss, as in the
[displacement bound](a1-pure-negative.md#result). Thus
$$
 \begin{gathered}
 d\le l<2d,\quad l\ \text{even},\quad l/2<f\le l,\quad
 p>0,\quad u=f\ \text{or}\ l-f,\\
 Q=1+M,\quad h_0=Q/j,\qquad C=j/(WQ),\quad
 D_0=MZ/Q,\quad A=1/(GQ),\quad B=MGZ,\\
 U=V/j,\quad V=(H_1-z)/m,\qquad t=z/(mj).
 \end{gathered}
$$
For the primitive polynomials $x,y,z,H_1$ we have
$$
 \begin{aligned}
 (1+C)U+t&=D_0x+Ay,\\
 x^2+y^2&=U^2+2Ut,\\
 (x+y+U)^2/2&=xy+U(x+y)+U(D_0x+Ay-CU),                     \tag{3}\\
 \deg x&=d+f-h,\qquad \deg y=d+f+p-h,\\
 \deg z&=l+u-f-h,\qquad \deg V=l+f+p-h .
 \end{aligned}
$$
Give $M=10^a s^d$ dyadic weight $\lambda$, so
$\nu(s)=(\lambda-a)/d$. Recall the functions
$$
 \begin{aligned}
 w&=-\nu C=R+\ell\lambda+(2-\ell)\min(0,\lambda),\\
 \beta&=w/2+\nu A,\qquad \epsilon_0=w/2+\nu D_0,\qquad
 a_0=\nu U-w/2 .
 \end{aligned}
$$
At a rational weight we may replace $s$ by $2^{\nu(s)}S$
over an algebraic closure of $\mathbb Q_2$. To take the
initial form, divide by a scalar of the indicated weight
and reduce. We use compatible powers of 2 in this convention.
Initial forms of rational functions are rational functions
of $S$ over the residue field. Terms of strictly larger
weight give zero. A monomial with coefficient a power of 10
reduces to the power of $S$ of the same degree after removing
its weight. At irrational weights write $i_F$ for the unique
least index of a polynomial $F$.

<a id="right"></a>

## 2. The positive zero of $\beta$

By $2Y<R$ the positive zero occurs at
$$
            \lambda_c=(R-2Y)/(2\gamma-\ell).
$$
There $w,\epsilon_0>0$. Indeed
[there is a positive weight](a1-pure-negative.md#even)
with $w,\epsilon_0,\beta>0$, and the first two increase
while $\beta$ decreases on the positive axis. Put
$$
 \mathcal X=GQx/U,\quad \mathcal Y=GQy/U,\quad P=GQ,\quad
 T=G^2/W .
$$
By [the lower bound on the two coordinates](a1-pure-bound.md#location)
at nearby weights on the left,
$\nu\mathcal X,\nu\mathcal Y\ge0$ at $\lambda_c$. Also $\nu P=w/2>0$, $\nu B=\epsilon_0>0$
and $\nu T=0$. The last identity in (3) before the degree
formulas becomes
$$
 \frac{(\mathcal X+\mathcal Y+P)^2}{2}
  =\mathcal X\mathcal Y+P(\mathcal X+\mathcal Y)
                  +B\mathcal X+\mathcal Y-TQj .              \tag{4}
$$
The left side has nonnegative weight. Thus
$\mathcal X,\mathcal Y$ have equal residues, say $F$.
If the reduced denominator of $\nu(s)$ were odd the value
group would not contain $1/2$, and the left side would
have positive weight. Since $j(0)$ is a dyadic unit,
reduction would give
$$
                         F^2+F=S^{2f-l}.
$$
This is impossible. $F$ could have no finite poles, and
replacing $F$ by $F+S^i$ whenever the right side is
$S^{2i}$ would eventually give a right side of odd positive
degree.
Thus the denominator is even. At the original argument
$s=10^b$, the monomial $T$ takes the value $10^{2g-L}$.
Consequently $\nu(s)=b-(2g-L)/(2f-l)$ at this weight.
This proves (2).

<a id="track"></a>

## 3. Tracking the third numerator across zero

Assume $R>0$. If $f<d+h$ or $R+2Z_0\ge0$ we will prove
$$
  \boxed{\nu t=\nu U-w,\qquad
    \min(\nu x,\nu y)\ge a_0,\qquad
    \nu(WMZx/V)\ge0\quad\text{at }\lambda=0.}                 \tag{5}
$$
This includes the case $\epsilon_0<0$, where the previous
[location argument](a1-pure-bound.md#location) does not apply.
No parity of $d$ is required in this section.

Take $0<\lambda<\eta$ for sufficiently small positive $\eta$.
Here $w,\beta>0$ by $2Y<R$. If $R+2Z_0\ge0$, then
$\epsilon_0>0$ as well. The location argument gives the
first two statements already on this interval and the last
by $\nu(D_0x)-\nu(CU)\ge\epsilon_0$.

For the other case define
$$
       D=\nu t-\nu U+w,\qquad F=\nu(WMZx/V)
                         =\nu(D_0x)-\nu U+w .
$$
These are continuous piecewise linear functions. For irrational
weights the sphere gives
$$
       c=\min(\nu x,\nu y)\ge
       \nu U+\tfrac12\min(0,D-w).                             \tag{6}
$$
Indeed if this fails, both $U^2$ and $Ut$ have weight
strictly above $2c$. Hence $\nu x=\nu y=c$ by (3).
In the last square of (3) replace $D_0x+Ay-CU$ by $U+t$.
The term $xy$ alone leads at weight $2c$, impossible since
the value group does not contain $1/2$.

Compare the word to the term $CU$. The relative weights
of $U,t,D_0x,Ay$ are respectively
$$
                   w,\quad D,\quad F,\quad
                 \text{at least }\ \beta+\min(w,D)/2 .
$$
If $D<0$, we must have $F=D$. But equality of the weights
of $t$ and $D_0x$ forces equality of the coefficients of
the irrational number $\nu(s)$. For $\lambda>0$ this gives
$$
                    i_z-u=d+p+i_x ,
$$
impossible since $i_z-u\le l-f-h<d$.
Thus $D\ge0$, and $F\ge0$ follows from the word.

At irrational weights with $D>0$ we must have $F=0$, hence
$$
                       i_V=l+d+p+i_x .                        \tag{7}
$$
This requires $f\ge d+h$ by the degree of $V$.
Thus under either stated hypothesis $D=0$ at all small
positive irrational weights and we obtain (5) by continuity
and (6). Moreover at these small positive weights
$$
              i_V=i_z-u+l\le2l-f-h .                         \tag{8}
$$

<a id="obstruction"></a>

## 4. Odd degree at weight zero

Assume $d$ is odd and continue with $R>0$ and either
$f<d+h$ or $R+2Z_0\ge0$.
At weight zero write $\bar Q=1+S^d$, $\bar J$ for the
reduction of $j$ and $\bar H$ for that of $h_0$.
These have constant coefficients one and
$\bar Q=\bar J\bar H$ by the
[odd factorization](a1-pure-inert.md#factor).
Here $\bar H$ is squarefree of positive even degree $2d-l$,
and reciprocal. Thus the first odd index $r$ of $\bar H$
with nonzero coefficient satisfies
$$
                    0<r\le (2d-l)/2 .
$$
In this section indices are in $S$, including the factor
$d/\gcd(a,d)$.

Put $K=WMZx/V$ and reduce it at weight zero. By (5) this
gives a rational function $\bar K$, possibly zero.
If nonzero its order at $S=0$ is
$$
         l+d+p+i_x-i_V\ \ge\ d+p+f+h-l>r,                    \tag{9}
$$
where the indices are taken just to the right of weight zero.
Indeed the smallest index among those tied for minimum
weight is selected by a small increase of $\lambda$.
We used (8) and $f>l/2$.

Multiply the completed square in (3) by $W/U^2$.
After reduction, the left side is a square, counting zero
as a square. This uses even $l$ for the monomial factor.
The terms from $U(x+y)$ and $UAy$ have positive weight
after scaling by (5) and $w,\beta>0$. The term $Wxy/U^2$
is also a square in reduction. If it contributes, then
$\nu x=\nu y=a_0$ and the two initial forms coincide
by the sphere, since $\nu(U^2),\nu(2Ut)>2a_0$.
The remaining terms therefore give a square
$$
          \frac{1+\bar K}{\bar H}\quad
                    \text{in }\overline{\mathbb F}_2(S).     \tag{10}
$$
Multiplying by $\bar H^2$ would make
$(1+\bar K)\bar H$ a square. Its expansion at zero has
a nonzero coefficient at the odd index $r$ by (9).
This contradiction proves that $R>0$ requires both
$f\ge d+h$ and $R+2Z_0<0$.

<a id="tie"></a>

## 5. The zero displacement

Suppose $d$ odd and $R=0$. Since $\ell=l/d$ has even
reduced numerator and $\ell(e+1)$ is integral, $L$ is even.
The [positive weight test](a1-pure-negative.md#even)
requires $Z_0\ge0$. Since $Y<0$, a positive $Z_0$ would
force $R>0$ by the [displacement signs](a1-pure-inert.md#signs).
Thus $Z_0=0$.

At all sufficiently small positive weights we now have
$w,\beta,\epsilon_0>0$. Taking the limit gives
$\nu x,\nu y\ge\nu U$ at weight zero. Let $X,Y_1$ be the
residues of $x/U,y/U$ there. The sphere gives $X+Y_1=1$.
The value group is contained in $\frac1d\mathbb Z$, so
the last square in (3) divided by $U^2$ has positive weight
since its right side is integral. As $\nu A>0$, reduction
gives
$$
             X^2+X+1+S^{d+p}X/\bar Q
                                     +\bar J/(S^l\bar Q)=0.
$$
With $\Xi=\bar Q X$ this becomes
$$
             \Xi^2+(\bar Q+S^{d+p})\Xi
                        =\bar Q^2+S^{-l}\bar Q\bar J .        \tag{11}
$$
The rational function $\Xi$ has no pole away from zero
and infinity by this monic equation. Its lowest degree
is $-l/2$ by the pole at zero. The right side has a nonzero
term of odd degree $-l+r<-l/2$ since
$\bar Q\bar J=\bar J^2\bar H$ and $r\le(2d-l)/2<l/2$.
The square on the left has only even degrees and the other
summand has no term this low. This excludes $R=0$.

For $R<0$ or for $R>0$ with $R+2Z_0<0$, $L$ is odd
by the [even length restriction](a1-pure-negative.md#even),
so $R$ is odd too. In the case $R<0$ the [sign test](a1-pure-norm.md#result)
makes $e$ even, $2Y<R$ gives $Y<0$, and $Z_0>0$ is
excluded by the displacement signs. In fact $Z_0=0$
would make $GQ$ of strictly smaller weight than both
$1$ and $B$ at all sufficiently small positive weights,
contradicting the [sphere comparison](a1-pure-norm.md#comparison)
since $w<0$. This proves (1).

The [algebra checks](../checks/a1/pure_displacements.py)
verify (4), the index inequalities and the two odd
coefficients used in (10) and (11).
