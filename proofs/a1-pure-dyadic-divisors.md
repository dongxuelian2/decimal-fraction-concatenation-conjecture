# A1. Keeping the divisor through dyadic reduction

<a id="result"></a>

## 1. The two parts of $J$

Use the [dyadic reduction and its word](a1-pure-dyadic-ends.md#positive)
$$
        S^{d+p}x=(J+S^l(1+S^d))a+Hz,\qquad JH=1+S^d .
$$
There is a factorization over $\mathbb F_2$ into reciprocal
polynomials, allowing either factor to be one, such that
$$
 \boxed{\quad J=J_0J_1,\quad (J_0H,J_1)=1,\qquad
                  J_0\mid a,\qquad J_1\mid z,\quad J_1\mid x .\quad}     \tag{1}
$$
The issue is that different factors in characteristic zero can
have the same reduction at 2. When they carry opposite signs
from the sphere, we use the precision of their **squares**.

<a id="signs"></a>

## 2. The two signs before reduction

In the primitive identities write
$$
    X=jx_1,\quad D=jy_1,\quad V=(H_1-z_1)/m,\quad P=z_1/m,
                  \qquad j^2(x_1^2+y_1^2)=V(V+2P).
$$
By [primitivity and coprimality](a1-pure-reflection.md#primitive),
$(j,z_1)=1$. Hence each rational irreducible factor of $j$
has its square dividing exactly one of $V,V+2P$ in the
Laurent ring. Here $j$ divides the separable polynomial
$1+10^{a_0}s^d$. We partition these factors by that choice.

After $s=10^{-a_0/d}S$ normalize each factor at zero.
Its coefficients are in $\mathbb Z[\sqrt{10}]$.
Indeed all roots belong to the $2d$-th roots of unity, so the
coefficients are algebraic integers in the cyclotomic field.
They are rational multiples of rational powers of 10, whose
nonzero occurrences have reduced denominator at most two
by the [cyclotomic argument](a1-pure-negative.md#real).
A rational multiple $c\sqrt{10}$ that is integral has integral
$c$ since its square is integral and 10 is squarefree.

Group the roots of $1+S^d$ by their exact order $2^{v+1}b$,
where $v=v_2(d)$ and $b$ runs over divisors of the odd part
of $d$. Distinct groups have disjoint reductions, since a
root of that order reduces to one of exact odd order $b$.
Indeed the roots of unity of odd order retain their orders
at 2 by separability of the corresponding binomial in the
residue field. Each group is a single orbit over $\mathbb Q$
and hence one orbit or two conjugate orbits over
$\mathbb Q(\sqrt{10})$. The portions belonging to either sign
and the portion belonging to the complementary divisor of
$1+S^d$ are unions of these latter orbits.

<a id="pair"></a>

## 3. When the signs differ

If a group meets both signs, it consists exactly of two
conjugate orbits, one for each sign. Let $B_+,B_-$ be
their polynomials normalized at zero with $B_+^2\mid V$
and $B_-^2\mid V+2P$ after the substitution.
They are conjugate under $\sqrt{10}\mapsto-\sqrt{10}$.
Their coefficients are integral in $\mathbb Z[\sqrt{10}]$
by the same integrality argument, or by the ring of integers
of this quadratic field. Therefore for integral polynomials
$B,C$ we have
$$
      B_\pm=B\pm\sqrt{10}C,\qquad B_+^2-B_-^2=4\sqrt{10}BC.
$$
In particular their common reduction is $\bar B$ and
the difference of squares has Gauss valuation strictly
greater than one.

Divide $V,P$ by the same scalar as in the
[initial forms](a1-pure-dyadic-ends.md#positive), obtaining
$\tilde V,\tilde P$ of Gauss valuation zero. We have
$$
        \tilde V=B_+^2 U,\qquad \tilde V+2\tilde P=B_-^2 W,
$$
where $U,W$ are integral Laurent polynomials at 2 by
multiplicativity of the Gauss valuation. Thus
$$
       2\tilde P=B_-^2(W-U)+(B_-^2-B_+^2)U .
$$
It follows that $W-U$ has valuation at least one. Divide
by 2 and reduce to see that $\bar B^2\mid P_*=S^i z$.
This is **the entire part of $J$ contributed by this group**.
The word now gives $\bar B^2\mid x$ as well.

<a id="finish"></a>

## 4. The other groups

Let $J_1$ be the product in $J$ from the groups meeting
both signs. These groups are whole cyclotomic factors and
their reductions are disjoint from those of all other groups.
In any remaining group the part used by $j$ belongs to only
one sign if nonempty. Its square divides one of $\tilde V$
and $\tilde V+2\tilde P$, both of which reduce to
$V_*=S^{l+i}J a$. Since different groups reduce to coprime
polynomials, we have $J_0^2\mid V_*$ for $J_0=J/J_1$.
Coprimality with $J_1$ gives $J_0\mid a$. The whole factors
in $J_1$ are reciprocal, and $J$ is reciprocal, proving (1).
