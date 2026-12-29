# A1. The upper depth and a nonconstant last factor

<a id="result"></a>

## 1. The three ranges

We finish the [upper-depth proof](a1-unbalanced-high.md#result)
when $1<\ell<2$. We keep $j'=5^{-r}j$ in the word and Gaussian
norm throughout. From (3)–(5) there,
$$
 R\ge0,\quad 0\le R+2Z_0,\quad
 2Z_0\le\kappa R,\qquad 0<\kappa\le1-\ell/2<1/2.
$$
For $R\ge2$ we also have $v=\delta_2-g\ge2$, even $e$
and $R-1+2Z_0<1$. For $R=1$ we again have even $e$, since
$L=2\delta_2$ and $\ell$ has
[odd reduced denominator](a1-pure-overlap.md#factor).
Use the norm
$$
      F=\frac{10^{2v}}2\Delta
       =\frac{10^{2v}}2+\frac{(PB)^2}2
                             -\frac W2 Q^2-j'_0 QJ,\qquad
                J=j'/j'_0,\quad P=10^v .                      \tag{1}
$$
The scalar is a Gaussian norm. In each calculation below
the constant $j'_0$ is a rational dyadic unit. All factorizations
of $Q$ are taken with constant terms one, so they are unchanged
by the scalar $5^{-r}$.

<a id="positive"></a>

## 2. Positive $R$

Put $q=\gcd(a,d)$, $D=d/q$, $T=10^{a/q}s^D$, $l_0=\ell q$.
Now $q$ is odd, and
$$
       Q=1+T^q=J(T)H_0(T),\qquad W=10^R T^{l_0}
$$
by the [odd factorization](a1-pure-inert.md#factor).
Here $H_0$ is nonconstant of degree $2q-l_0<q$ and
$l_0\equiv R\bmod2$. Write
$$
          N=(2+\ell+2\kappa)q,\qquad \beta=R-1+2Z_0 .
$$

* If $R=1$, $Z_0\ge0$, then $0\le Z_0<1/4$.
  At weight zero on $T$ the terms below weight one of
  $\Delta/G^2$ are those of
  $$
        (MZ)^2-Q^2-(j'_0/5)T^{-l_0}QJ ,
  $$
  since $1/G^2$ has weight $2v-1\ge1$.
  For $Z_0=0$ the [two ends in reduction](a1-pure-next.md#boundary)
  have opposite parity. For $0<Z_0<1/4$ the
  [single-square comparison](a1-pure-displacements.md#positive)
  through the [cofactor calculation](a1-pure-binomial.md#cofactor)
  forces $Z_0=(1-2^{-i})/2$ for some integer $i\ge1$. This
  is at least $1/4$. Neither step uses a short-divisor check.
* If $R\ge2$ and $\beta\ge0$, then $0\le\beta<1$.
  The [zero case](a1-pure-upper-crossing.md#zero) for (1)
  gives a simple root for $\beta=0$. For $0<\beta<1$ use
  the [recursion and final odd equation](a1-pure-upper-crossing.md#recursion).
  In detail, the two omitted terms $10^{2v}/2,-WQ^2/2$
  have weight at least one at weight zero on $T$.
  The remaining monomial besides $-j'_0 QJ$ has degree
  $ND$ and weight $\beta$. The recursion requires
  $\beta=1-2^{-i}$ with $v_2(D)\ge i+1$.
  The [reflection](a1-pure-displacements.md#reflection)
  used to descend to equality applies to
  [equations (2)](a1-unbalanced-high.md#result) with $Qj'$
  in place of $Qj$. The roots of $j'$ and the evenness of
  their factors are unchanged, $H(0)=z(0)\ne0$, and all
  degree and order bounds there are identical. Thus (7) of
  the [final equation](a1-pure-upper-crossing.md#last)
  contradicts $N>2l_0$.
* In the remaining case $-1\le\beta<0$, give $T$ weight
  $\alpha=-\beta/N$. The $PB$ term in (1) now has weight zero.
  The [crossing at the constant](a1-pure-displacements.md#crossing)
  gives $i_0\alpha\ge1/2$ for the first odd index $i_0$ of
  $H_0$ modulo two. Indeed the constant $10^{2v}/2$ still
  has weight at least one even for $v=1$. For $R=1$ the
  extra term $T^{l_0}Q^2$ in the crossing calculation starts
  after $\deg H_0$. But $i_0<q$ and $\alpha\le1/N<1/(2q)$.

<a id="zero"></a>

## 3. Zero $R$

Now $Z_0=0$. Replace $q$ by the **odd part** of $\gcd(a,d)$,
and redefine $D,T,l_0$ accordingly. Thus $W=T^{l_0}$.
Give $M$ weight $1/\ell$. At this weight
$$
         \nu(10^{2v}/2)=2v-1\ge1,\qquad
         \nu((PB)^2/2)=2(1+\kappa)/\ell>1 .
$$
So below weight one (1) has just the two contributions
from $-j'_0 QJ$ and $-(W/2)Q^2$. This works for **every**
$v\ge1$. In the crossing ring $W/2$ has the same image as
$W/50$, since $25$ is an odd unit.

If $J\in\mathbb Q[T]$, the
[principal part (4)](a1-pure-zero.md#residue) thus applies.
Its distances are multiples of $E=d'/l_0$ with largest
$d'$, using $d'$ for the denominator of the weight on $s$.
For odd $l_0$ the largest is unmatched. For even $l_0$ use
$(l_0-i_0)E$ as there, since the first odd index of $Q/J$
modulo two satisfies $i_0\le(2q-l_0)/2<l_0/2$.

Otherwise the [split factorization](a1-pure-split.md#result)
and the [same crossing ring](a1-pure-split.md#crossing) give
its principal part (6) with only the **first** summand.
Here the term involving $N$ in (5) of that note comes from
$J$ itself. The term with exponent $I$ is absent by the
strict weight bound above. The [degree test](a1-pure-split.md#bound)
rules this out for both parities of $l_0$.
This finishes the proof.
