# DD and A1. Lines and weighted averages of the denominator terms

<a id="result"></a>

## 1. Three coefficients

Assume [(V)](window-torus.md#scope) throughout.
Use the [sequence setting](word-extra-parameters.md#result)
at scale $S=m_1+m_2$ and write
$$
     A_1=TB,\qquad A_2=Ub,\qquad A_3=c,\qquad
     \beta=A_1+A_2+A_3 .
$$
Let $K$ be the original decimal field, $F$ its small
coefficient field, and $E$ the field of both projective
triples over $K$. We prove the following.

* In **both branches** a relation
  $$
              e_1 A_1+e_2 A_2+e_3 A_3=0,\qquad
                    e_1 e_2 e_3\ne0                           \tag{1}
  $$
  with coefficients algebraic over $K$ is equivalent
  to algebraicity of both triples over $K$.
* The same equivalence holds with $K$ replaced throughout
  by $K_*$, obtained by adjoining any finite list of
  rational parameters of height $O(S)$ satisfying
  $$
            \mathfrak r(t)=
             \sum_{p\ne 2,5,\ v_p(t)\ne0}\log_{10}p=o(S).
  $$
  Moreover in **DD** even with these coefficients the
  conclusion is algebraicity over the original $K$.
  In particular adjoining these parameters cannot make
  the two projective triples algebraic unless they
  already were.

These results allow arbitrary nonzero coefficients in the
indicated fields. They also apply to the unweighted
denominators since the positional powers are in $K$.
The condition on **all three** coefficients matters in
the geometric argument.

### Proof

Use $K_*$, allowing also the empty list. We can take
finite extensions within the sequence field, including
the relative constants of the graph, as in
[the torus construction](word-extra-parameters.md#result).
This includes the coefficients of (1).

If the denominator point is algebraic, the numerator
point is algebraic over the same base up to finite
extension by [the conic theorem](word-curve.md#result).
Conversely if the denominator point is algebraic, one
can take, for instance, $e_1=A_3/A_1,\ e_2=A_3/A_2$
and $e_3=-2$ in (1). In DD the descent of the algebraic
case to $K$ follows from
[the highest coefficient argument](word-extra-parameters.md#apply).

Suppose (1) holds and the denominator point is still
transcendental. The joint locus over the base is then a
curve by the same conic theorem. The denominator point
maps it dominantly to the line (1). This line avoids
the three coordinate vertices because no coefficient
vanishes. It meets the three coordinate axes in
**three distinct points**. At most one of them is on
$\beta=0$ since the line is not that line, by positivity.

On the open graph none of the other intersections is
allowed. Indeed a single denominator zero forces the
denominator word to vanish by
[the open order calculation](word-sphere.md#contacts).
A point on a curve can be tested on its normalization.
Thus two coordinate sections, say $A_i,A_j$, have all
their zeros outside the generic open curve.
The ratio $A_i/A_j$ is a nonconstant unit on it.

By [curve subadditivity](window-torus.md#covers) and
the logarithmic dimension bound the geometric generic
curve must be a projective line with exactly two points
removed. The support assumption on the extra parameters
is enough for that bound by the
[enlarged torus argument](word-radical.md#torus).
One omitted point is the unique zero of $A_i/A_j$
and the other its unique pole. Thus they are both
rational over the relative constants and this ratio
is a nonconstant monomial in a coordinate with these
two ends. This is impossible in both branches by
[the two models with a logarithmic volume](word-extra-parameters.md#result).
This proves the assertions.

<a id="average"></a>

## 2. Weighted averages

Let $d_i>0$ and $\sigma_i\ge0$ belong to $F$, with
the $\sigma_i$ not all equal. Form the rational number
$$
                      Z=\frac{\sum_i d_i\sigma_i A_i}
                              {\sum_i d_i A_i}.
$$
For **arbitrary** such weights and values we have
$$
                  \boxed{\quad
                     \mathfrak r(Z)=o(S)
                         \ \Longleftrightarrow\ Z\in F .
                  \quad}                                    \tag{2}
$$
The implication from right to left follows by height.
Suppose the support is small and $Z\notin F$.
Adjoin $Z$ to the torus. The coefficients
$d_i(\sigma_i-Z)$ in (1) are all nonzero. By Section 1
both projective triples are algebraic over the enlarged
torus, and after a finite étale cover they are rational
in monomial coordinates. In particular $Z$ is itself a
monomial times a small coefficient.

Use [positive rescaling](word-extra-parameters.md#volume).
Since the numerator and denominator of $Z$ use the
same entries $A_i$ with a common sign, the value
of $Z$ stays between the smallest and the largest
$\sigma_i$ throughout the positive rescaling of any
one torus coordinate. A monomial of nonzero degree in
that coordinate cannot do this. This already implies
$Z\in F$, a contradiction.

<a id="monotone"></a>

## 3. A prime support bound

If $\sigma_1,\sigma_2,\sigma_3$ are monotone in the
order of the word, with equality allowed between adjacent
values, then
$$
                         \mathfrak r(Z)\ne o(S) .             \tag{3}
$$
In particular for any fixed such rational coefficients
$$
                    \boxed{\quad
                          m_1+m_2\ll 1+\mathfrak r(Z)
                        \quad}                               \tag{4}
$$
in both branches. The constant is ineffective. Taking
$d_i=1$ gives (4) for each of
$$
         \frac{TB}{\beta},\qquad \frac{c}{\beta},\qquad
         \frac{TB+Ub}{\beta},\qquad \frac{Ub+c}{\beta}.
$$
The prime factors counted are those of the numerator
and denominator **after cancellation**. A fixed finite
support for any one of these quantities therefore
suffices for finiteness under (V).

### Proof

Suppose (3) fails. By (2), $Z\in F$.
It is strictly between the extreme values by positivity.
It cannot equal the middle value $\sigma_2$ either.
Indeed if that is an interior value, the equality
would make $A_1/A_3$ small in height, although its
real size exponent is 1. Thus (1) again has all three
coefficients nonzero, this time over $K$, and both
projective points are algebraic over $K$.

Use [the normalized lengths](word-curve.md#cost).
If $r=\lim m_1/S>0$ then $Z-\sigma_1$ is exponentially
small at infinity since $A_2/A_1,A_3/A_1$ have negative
exponents. This is impossible for a nonzero element of
$F$. Thus $r=0$ and $s=1$. In DD algebraicity gives
$m=n=0$ by [specialization](word-specialization.md#zero),
contradicting [the middle length bound](word-specialization.md#middle).

In A1, $B$ is small, and after division of decimal powers
$b,c$ are Laurent polynomials by integrality and
[Laurent divisibility](window-torus.md#division).
At the small end of the powers $A_1/A_3$ has order at
least $s=1$, since $c$ has order at most $m$ by its
size and $TB$ has order $s+m$. Also $A_2/A_3$ has
nonnegative order. In the direction toward zero the
three entries retain a common sign by
[positive specialization](word-specialization.md#zero).
Consequently their constant weighted average $Z$ lies
in the closed interval with endpoints $\sigma_2,\sigma_3$.
At the large end $A_1,A_2$ have the same highest weight
and $A_3$ has strictly lower weight. Thus $Z$ belongs to
the interval with endpoints $\sigma_1,\sigma_2$.
These interval assertions can equally be read from the
leading coefficients, choosing an integral direction
preserving the finitely many order comparisons. Monotonicity
makes the intersection just $\{\sigma_2\}$, already excluded.

This proves (3). Failure of (4) for fixed coefficients
would give a sequence with $S\to\infty$ violating (3).
Finiteness for fixed support follows using the
[relative length bounds](word-conic.md#result).
