# Dyadic signs from even coefficient valuations

<a id="result"></a>

## 1. Two tests for Gaussian norms

Use a Gauss valuation $\nu$ with coefficient valuation $v_2$
normalized by $v_2(2)=1$ and any real weight on $s$.
Let $P$ be a nonzero Laurent polynomial over $\mathbb Q_2$
which is a sum of two squares in $\mathbb Q_2(s)$.

Suppose $P$ is presented as a sum of terms
$$
                n_i c_i s^{a_i},\qquad
         n_i\in\mathbb Z_2,\quad v_2(c_i)\in2\mathbb Z,
                 \quad \nu(c_i s^{a_i})\ge0 .                 \tag{1}
$$
Here the weight bound is **before** multiplying by $n_i$,
and several summands may have the same exponent.

* Every term of $P$ of weight strictly below one has **even
  exponent**. This improves the general
  [half-unit gap](a1-pure-reflection.md#odd) when $\nu(P)=0$.
* Suppose $P=c+\sum_i n_i c_i s^{a_i}$, where $c$ is a
  dyadic unit and all weights in (1) for the summands after
  $c$ are **strictly positive**. Then $c\equiv1\bmod4$.
  In particular the exponents after $c$ can have either sign.

The second test concerns a special situation in which products
involving both signs cannot contribute at weight one. In the
[general counterexample](window-dyadic-norm.md#gap) they can.

<a id="odd"></a>

## 2. Why the gap is one

First, any coefficient of $P$ of weight below one has even
valuation. For a fixed exponent take the smallest base
valuation $v_2(c_i)$ at that exponent. Any gain from the
factors $n_i$ or addition raises the weight by at least one.

As in the [Laurent factorization](window-dyadic-norm.md#gap)
we may choose the Gaussian factor to be Laurent polynomial.
Write it as $A+(1+\mathrm i)B$, with $A,B$ over $\mathbb Q_2$.
Then
$$
                     P=A^2+2B^2+2AB .
$$
Writing $u=\nu(A)$ and $v=\nu(B)$, we have
$\nu(P)=\min(2u,1+2v)$. The cross term is strictly higher
and the diagonal terms in the two squares have opposite
coefficient valuation parities, so cannot cancel at a tie.
The same formula with infinite valuation applies for a zero
polynomial. Thus $u\ge0$, $v\ge-1/2$.

If $v<0$, a least term of $2B^2$ has weight $1+2v<1$ and
odd coefficient valuation. The cross term $2AB$ has strictly
higher weight, and the internal mixed terms of both squares
have weight at least one. A diagonal term of $A^2$ of the
same degree cannot have equal weight by parity. It cannot
have smaller weight either, since the difference would be
at least one and $\nu(A)\ge0$. Thus the odd valuation survives,
contradicting the first paragraph. We conclude that $v\ge0$,
and only the diagonal terms of $A^2$ can occur below weight one.

<a id="sign"></a>

## 3. Why the constant has the indicated sign

In the second test perturb to an irrational weight, preserving
all strict inequalities, and divide by $c$. In the
[one-sided factorization](window-dyadic-norm.md#split)
of $P/c$ the constant factor is $1\bmod4$. Indeed every
nonempty product of the base terms $c_i s^{a_i}$ with total
exponent zero has strictly positive weight and even valuation,
hence valuation at least two. The iterations constructing
the factorization only multiply, add, project by exponent
and invert factors of the form $1+U$ with $\nu(U)>0$.
Expanding those inverses by geometric series, all nonconstant
corrections to 1 are sums of nonempty products with integral
multipliers. This includes the corrections in the constant
projection. Only finitely many products occur through any
fixed weight since there are finitely many positive base
weights. Thus no constant correction occurs through weight
one. The norm test with leading scalar $c$ now gives
$c\equiv1\bmod4$.
