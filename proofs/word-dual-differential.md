# DD and A1. The curve obtained by fixing the numerators

<a id="curve"></a>

## 1. A cubic section of the sphere

Put
$$
 X=(P,V,1),\qquad Y=(T,U,1),\qquad
 L_i=X_i/Y_i,\qquad S_i=Y_i a_i,\qquad \alpha=\sum_i X_i a_i .
$$
Here $T=10^{m_2+m_3}$, $U=10^{m_3}$, $P=10^{n_2+n_3}$ and
$V=10^{n_3}$. In particular $L_1\ge10$. Throughout, indices
$i,j,k$ in cyclic formulas are taken in positive cyclic order.

Given the projective numerator point $[a_1:a_2:a_3]$, set
$w_i=(a_i/b_i)/\mathcal R$. We have
$$
       \sum w_i^2=1,\qquad \sum S_i/w_i=\alpha,\qquad
       [b_1:b_2:b_3]=[a_1/w_1:a_2/w_2:a_3/w_3].
       \tag{1}
$$
Thus, with $w_i=p_i/H$, the projective fibre is
$$
   \sum p_i^2=H^2,\qquad
   \alpha p_1p_2p_3=H\sum_i S_i p_jp_k .              \tag{2}
$$

**For any positive DD or A1 lift, (2) is a smooth geometrically
irreducible curve of genus four.** This assertion is unconditional.
It holds also over the ordered field of sequences used in the
[application to moving numerators](word-dual.md#result).

Indeed
$$
              \alpha>\left(\sum S_i^{2/3}\right)^{3/2}. \tag{3}
$$
Hölder gives the weak inequality in (1). Equality requires
$w_i^2=S_i/(\alpha w_i)=Y_i b_i/\beta$, where
$\beta=\sum Y_i b_i$. This would give $w_1^2>1/2$,
whereas $\alpha>P a_1$ and $\beta<2T b_1$ give $w_1<1/5$.
At a singular point in the torus the three $S_i/w_i^3$
must be equal, necessarily to $\alpha$ by (1).
Taking complex absolute values in $\sum w_i^2=1$ contradicts
(3). Over an ordered field use the complexification of its
real closure for this argument.

When $H=0$ exactly one $p_i$ is zero, and the derivative of the
cubic in that coordinate is nonzero while the quadric derivative
there vanishes. When $H\ne0$ and one $p_i$ vanishes, two do,
and a derivative of the cubic in one of those two coordinates
is again nonzero. This proves smoothness. The section has
bidegree $(3,3)$ on the geometric quadric. It is connected
since a decomposition into disjoint effective divisors would
have zero intersection across the decomposition, impossible
in this bidegree. Adjunction gives the canonical bundle
$\mathcal O(1,1)$ and genus four.

<a id="velocity"></a>

## 2. The differential and its logarithmic expressions

On (1) use the derivation over the numerator point and the
powers given by
$$
       \partial\log w_i=\widetilde W_i,\qquad
       \widetilde W_i=\frac{S_j}{w_j}w_k^2-\frac{S_k}{w_k}w_j^2 .
$$
These are the cross product of the two logarithmic gradients
up to sign and a constant. The derivation preserves (1).
Its dual differential $d\log w_i/\widetilde W_i$ is, up to
a nonzero rational constant, the complete intersection residue
with linear numerator $H$. In the chart $H=1$ this follows by
differentiating the sphere and the cubic in the two other
variables. The cubic contributes the factor $w_1w_2w_3$
when written using the second equation of (1).
By adjunction this differential has divisor $\{H=0\}$
on the smooth generic fibre.

We will bound the order of this differential in a family.
For the calculation allow any representative $(p_1,p_2,p_3,H)$
and any common scaling of $S_i/p_i$, writing
$$
       T_i=c_0 S_i/p_i,\quad W_i=T_jp_k^2-T_kp_j^2,\quad
       \lambda_i=T_i/p_i^2 .
$$
Then $W_i=c_0H\widetilde W_i$. Define the following list of
velocities $\mathcal W$ by evaluating $c_0H\,\partial\log F$
on the indicated functions $F$.
$$
\begin{array}{c|c}
 F & c_0H\,\partial\log F\\ \hline
 w_i & W_i\\
 \lambda_i/\lambda_j-1&
 -3(W_i-W_j)\lambda_i/(\lambda_i-\lambda_j)\\
 S_3/(\alpha w_3^3)-1&
 \displaystyle\frac{3T_3H^2W_3}{W_1-W_2}
\end{array}                                                     \tag{4}
$$
Use cyclic permutations and both orders of the ratio in
the second row. The last row follows by differentiating
$w_3^{-3}$ and using
$$
       W_1-W_2=(T_1+T_2+T_3)p_3^2-T_3H^2,\qquad
       T_1+T_2+T_3=c_0\alpha/H.
$$
In particular a product of two velocities has no differences
in its denominator. Take the second row with $i=2,j=3$
and the last row with index 1 instead of 3. Their product is
$$
                       -9T_1 T_2 H^2 p_3^2 .
$$
The scale cancels in all functions on the left of (4).
These functions are nonconstant on the generic curve, since
neither a coordinate $w_i$ nor a ratio $w_i/w_j$ can be
constant on a curve of bidegree $(3,3)$.

<a id="outside"></a>

## 3. The estimate away from the decimal primes

Use the [sequence field and decimal torus](window-torus.md#scale)
with small field $F$ and torus field $K$. Suppose the denominator
point is transcendental over $K([a])$, where $[a]$ denotes
the numerator point. By Section 1 the point is generic on (2)
over this field. We will only need
$\operatorname{trdeg}_K K([a])=0$ or $1$.
Let $\theta$ be the logarithmic volume form on the torus.
Use
$$
  \eta=\theta\quad\text{in dimension zero},\qquad
  \eta=\theta\wedge d\log(a_i/a_j)
       \quad\text{in dimension one},                       \tag{5}
$$
where the indicated ratio is transcendental. In the second
case let $\ell$ be the remaining index. In the first case
choose any $\ell$. Consider the top differential
$$
             \Omega=a_\ell\,\eta\wedge
                    \frac{d\log w_k}{\widetilde W_k}.
$$
This is independent of projective scalings and of $k$.
The last quotient can equally be $d\log F_0/(\partial\log F_0)$
from any row of (4), since the difference is killed by $\eta$.

On a resolution of the graph with the torus and the three
projective points $[a],[b],[p:H]$, keep the open part above
the torus where $a_s,b_s$ never vanish together for any $s$.
Denote by $A_s$ the hyperplane of $a_s$ and by $H_0$ that of
$H$, pulled back to the resolution. We claim
$$
 \begin{array}{ll}
 \operatorname{div}(\Omega)\ge A_\ell
       &\text{in dimension zero},\\[2pt]
 \operatorname{div}(\Omega)\ge A_\ell+H_0-A_i-A_j
       &\text{in dimension one}.
 \end{array}                                                    \tag{6}
$$
In particular the full zero along $H_0$ can be kept in the
second estimate. The next two sections prove this assertion.
They do not assume that the special fibres are smooth.

### Reduction to a valuation with all coordinates units except $H$

Work at any divisorial valuation $v$ over the indicated open
part, normalized to have group $\mathbb Z$. Use local projective
representatives of minimum order zero. Write $h=v(H)$.
At least one $p_s$ has order zero by the sphere. Set
$t=\max_s v(b_s)$ and choose $c_0=1$ in (4). From (1) and
the open condition we have
$$
 v(p_s)=t+v(a_s)-v(b_s),\qquad v(T_s)=v(b_s)-t .          \tag{7}
$$
Let $\mu$ be the least order in the list $\mathcal W$.
The quotient in $\Omega$ expressed with the corresponding
logarithmic differential has coefficient of order $h-\mu$.
A wedge of logarithmic differentials has at worst a simple
pole. If $t>0$, take one index with $v(b_s)=t$ and another
with $v(b_s)=0$. Their mixed expression $W_k$ has order $-t$,
so even this possible pole is paid for. If $t=0$ and some
$a_s$ vanishes, the same argument with two different $p_s$
orders gives $\mu\le0$.

At a valuation trivial on the base field $K([a])$ the claim
already follows from the smooth generic fibre calculation.
Otherwise, when $\eta$ is a wedge of regular base differentials
in the local chart, its wedge with one logarithmic differential
is regular. Indeed the restriction of the base volume to the
divisor vanishes, since the image in the base has smaller
dimension. This kills the possible residue. In (5) the
differentials are regular whenever $a_i,a_j$ are units,
using the graph with the indicated projective maps. In the
other case $A_i+A_j$ pays for the simple pole. This proves
(6) whenever $t>0$ or some $a_s$ vanishes, and also whenever
$\mu\le0$.

It remains to treat $t=0$, all $a_s,p_s$ units, $\mu>0$.
Write $b=\min_s v(W_s)\ge\mu$. The second row of (4) gives
$$
                v(W_i-W_j)\ge b+\mu
                \qquad(i\ne j),                            \tag{8}
$$
since $\lambda_i,\lambda_j$ are units and their difference has
the order of $W_k$. All $W_s$ now have order $b$. Necessarily
$$
                            h\ge\mu .                       \tag{9}
$$
This follows by taking the order of the product just after
(4), since all $T_i,p_i$ are units. This suffices for the dimension zero case.

<a id="critical"></a>

## 4. Recovering the zero along $H_0$

In dimension one we need to gain back $\mu$ in the base
wedge. We first locate its centre. Write $B_*=\sum_s T_s$.
By
$$
       W_1-W_2=B_*p_3^2-T_3H^2,\qquad
       \alpha=H B_*,
$$
we have $v(B_*)\ge2\mu$ and $v(\alpha)\ge3\mu$.
In a finite local extension take cube roots $z_s$ of
$S_s/S_j$ congruent to $p_s/p_j$ in the residue field,
with $z_j=1$. This is possible since the $\lambda_s$
are congruent units. We have
$$
             v\left(\sum_s z_s^2\right)\ge2\mu.             \tag{10}
$$
Indeed their squares are
$(p_s/p_j)^2(\lambda_s/\lambda_j)^{2/3}$.
The constant term in the expansion sums to $H^2/p_j^2$.
The linear term is a unit multiple of
$B_*-\lambda_j H^2$, and higher terms already have order
at least $2\mu$.

Put $z=z_i$ and choose $y$ satisfying
$1+z^2+y^2=0$ with $v(y-z_\ell)\ge2\mu$ by (10).
Consequently
$$
          v(\Phi)\ge2\mu,\qquad
          \Phi=L_j+L_i z^3+L_\ell y^3 .                    \tag{11}
$$
Here we used $\sum L_s z_s^3=\alpha/S_j$.
The function $z$ is transcendental over $K$ by (5).
Thus the torus times the open conic $1+z^2+y^2=0$ with
$zy\ne0$ is a model of a base field after adjoining roots.
Up to a nonzero constant the form $\eta$ is
$\theta\wedge d\log z$, since $Y_i/Y_j$ is a torus
monomial times a constant.

### The divisor of $\Phi$

On this product
$$
                   \frac{\theta\wedge d\log z}{\Phi}
                   \quad\text{is logarithmic}.             \tag{12}
$$
Here logarithmic means that after resolution the form has
at most simple poles along a normal crossings divisor.
To see this, the derivative of $\Phi$ in the conic direction
is $3z(L_i z-L_\ell y)$. At a zero of both it and $\Phi$,
$$
             L_i z=L_\ell y=L_j,\qquad
             1+(L_j/L_i)^2+(L_j/L_\ell)^2=0 .
$$
The second derivative along the conic is nonzero, being
$3L_j(1+z^2/y^2)$. Near this point solve the critical-point
equation in the conic direction. With
$D=L_i^{-2}+L_\ell^{-2}$ the critical value is $L_j-C$,
where $C^2=-1/D$ and $C=L_j$ at the point. Thus the critical
value is a unit times $1+L_j^2D$. After translating the conic
coordinate to the critical point the remaining term is a
square times a unit, by the nonzero second derivative.

The last trinomial $1+L_j^2D$ on the torus is either a
nonzero constant, smooth at its zeros, or has only double
zeros in one character. Indeed if the two exponent vectors
are independent then its gradient cannot vanish. Otherwise
write it in a single primitive character. Group equal powers,
whose coefficients have positive signs in the ordered field.
Three distinct powers cannot have a triple zero off zero,
by the Vandermonde determinant of the first three logarithmic
derivatives, including order zero. For two powers the same
argument gives simple zeros. In the double case the local
equation of $\Phi$ is therefore a sum of two squares of
independent parameters with unit coefficients. It has normal
crossings after étale localization. This proves (12).

Pulling (12) back and wedging with one further logarithmic
differential gives at worst a simple pole. This can be
checked after the finite root extensions above. Under a
finite extension of divisorial valuations of ramification
index $e$, the order of a top form **plus one** is multiplied
by $e$ in residue characteristic zero, as follows from a
local uniformizer and a separating residue basis. Hence the
order bound descends. By (11) the order of $\eta$ wedged
with the chosen logarithmic differential is at least
$2\mu-1\ge\mu$. Combined with $h-\mu$ this proves (6).

The [application](word-dual.md#result) uses (6) together with
estimates for the same velocities at infinity, 2 and 5.
