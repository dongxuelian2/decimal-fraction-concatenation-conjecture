# DD and A1. Rationality of the surface and its boundary curves

<a id="result"></a>

## 1. The function field of a small-amplification sequence

Assume [(V)](window-torus.md#scope). As in the
[small amplification theorem](word-small-amplifications.md#result)
suppose
$$
   S=m_1+m_2\longrightarrow\infty,\qquad |s_2|+|s_3|=o(S).
$$
Use the small field $F$, the weighted numerator and denominator
points $\mathcal A,\mathcal B$ and the sphere point $W$ from
[the weighted equations](word-amplifications.md#result).
Let $X$ be a smooth projective model of
$$
                    E=F(\mathcal A,\mathcal B,W).
$$
This is a surface. We prove
$$
        \boxed{\quad X_{\bar F}\ \text{is rational}.\quad}     \tag{1}
$$
In particular this conclusion applies to a resolution of the
[singular incidence image](word-incidence.md#result), with no
restriction on the singularities. Rationality here is over
the algebraic closure. It does not supply a parametrization
over $F$.

Take a model resolving the maps and let $B$ be the reduced
normal crossings boundary obtained by removing the simultaneous
zeros $A_i=C_i=0$ in the two projective triples. One can
include further closed loci with negligible truncated outside
count, resolving again. Then

* **every geometric component of $B$ is rational**, and
* the dual graph of $B_{\bar F}$ has at most one independent
  cycle in total, counting a separate edge for each intersection.

Consequently **every curve above any coordinate line in the
denominator plane which dominates the line has genus zero**,
where genus refers to the normalization. In fact such curves
are in the boundary by the
[twelve-point calculation](word-incidence.md#open).
This includes components on a finite normalization of the
plane in $E$, by taking their strict transforms.

<a id="valuation"></a>

## 2. What a nonzero logarithmic volume implies at a place

Write $\nu_\infty(f)=-\lim S^{-1}\log_{10}|f|$ and
$\nu_p(f)=\lim S^{-1}v_p(f)$ for $p=2,5$ in the
[sequence field](window-torus.md#scale). These valuations
are trivial on $F$. Recall the following consequence of
the [volume argument](window-curve.md#height). On a smooth
projective model with reduced normal crossings boundary $B$
of truncated outside count $o(S)$, suppose there is a
nonzero section $\Psi$ of $l(K_X+B)$ over $F$, $l>0$.
Then at each of the three places the local height of
$$
                 \operatorname{div}(\Psi)+lB
$$
is $o(S)$, with $\Psi$ viewed as a rational tensor of
ordinary top differentials. This remains so on each
fixed further smooth resolution, taking the full reduced
inverse image of $B$. Indeed this is the effective divisor
of the log section. In the proof over a small coefficient
base wedge each top form with the base differential before
taking tensor powers. Base errors contribute $o(S)$ and
(V) bounds the total height by $o(S)$, since the boundary
count is negligible. All summands are bounded below up
to the same errors. A fixed effective divisor through
the centre of one of the valuations has strictly positive
normalized local height there, by a local equation.
The same argument applies on models of other dimensions.

In particular, at a place where the valuation is nontrivial,
its centre must lie on the polar set of the form. To see this,
we can add any further normal crossings components to the
boundary for the **local estimate**. Their multiplicities
pay the extra truncated outside count in (V), leaving the
full contribution at the three places. Alternatively blow
up a smooth centre of codimension at least two where the
form is regular. The Jacobian gives a zero on the exceptional
divisor. For a codimension-one centre of regularity simply
include that divisor in the local estimate. All comparisons
can be made after resolution as in the
[top differential test](window-torus.md#volume).

In dimension two, if a form has only a simple pole along
one smooth curve, a nontrivial valuation must have the
**generic point** of that curve as centre. Indeed at a
closed point of the curve the blowup gives an exceptional
divisor on which the pulled-back form is regular, since
one Jacobian zero cancels the simple pole. This divisor
is in the inverse image of the boundary and has positive
coefficient in the log divisor. The argument also applies
at closed points over finite extensions, by blowing up the
closed point over $F$.

Now take **empty** boundary. Since $\nu_\infty(A_3/A_1)=1$,
no positive pluricanonical degree can have a nonzero
section, using base change of global sections. By the
[Castelnuovo–Enriques theorem, part I of Theorem 1.1](https://arxiv.org/pdf/1703.00293#page=4),
$X_{\bar F}$ is birational to $C\times\mathbb P^1$ for
a smooth projective curve $C$.

<a id="base"></a>

## 3. A ruling with a positive-genus base

Suppose $g(C)>0$. The ruling descends as a fibration to
a curve over $F$. Indeed over $\bar F$ the subfield
$\bar F(C)$ is intrinsic. Any other such ruling is constant
on the general rational fibre by Riemann–Hurwitz, and the
reverse containment follows by symmetry. Thus the subfield
is invariant under descent. More explicitly take a finite
Galois field of definition of the product presentation.
The base subfield there is stable by the same argument.
Taking invariants and extending constants back recovers it
by Galois descent for vector spaces. This gives the base
field $K'\subset E$ of a smooth projective curve $C_0/F$
of positive genus, with geometrically integral genus-zero
generic fibre. Resolve the map to $C_0$.

A nonzero regular differential on $C_0$ and Section 2 with
empty boundary show that
$$
           \nu_\infty|_{K'}=\nu_2|_{K'}=\nu_5|_{K'}=0.       \tag{2}
$$
In fact $g(C_0)=1$ by the
[dimension bound](window-torus.md#dimension) on that curve.
Use on $X$ the removals of Section 1. In particular remove
all zeros of $A_i$ when the part of $b_i$ outside 2 and 5
has logarithm $o(S)$, and likewise for $C_i,a_i$.
The [open graph argument](word-fibre.md#models) gives
logarithmic Kodaira dimension at most zero. Therefore the
geometric generic fibre over $C_0$ has **at most two points
missing**, by [curve subadditivity, Theorem 6.3](https://arxiv.org/pdf/2402.04595#page=29).
We use just this bound on the number of points, so any
additional removals made above cause no problem.

By (2) each nontrivial valuation in the list is now a
positive multiple of the order at a closed point of the
smooth projective generic fibre over $K'$. Put
$$
      r=\lim m_1/S,\qquad s=\lim m_2/S,\qquad m=\lim m_3/S .
$$
At the real centre $P$, the orders of $A_i/A_1$ and of
$C_i/C_1$ are $(0,r,1)$ in the normalization $\nu_\infty$,
by the [length comparison](word-small-amplifications.md#result).
Thus $P$ is missing. At a decimal prime put $e_i=\nu_p(b_i)$.
The orders of the three denominator terms before projective
normalization are
$$
                    s+m+e_1,\qquad m+e_2,\qquad e_3 .         \tag{3}
$$

### Positive first length

If $r>0$, the point $P$ maps to $[1:0:0]$. It is not
$K'$-rational. Otherwise its sphere point would give
$L_1^2-1$ as a sum of two squares in the ordered field
$K'$, impossible by [rational evaluation](word-sphere.md#result)
since $K'$ is still a subfield of the sequence field.
So both missing geometric points lie above $[1:0:0]$.

For clarity the argument at the finite places works over
$K'$ as follows. If $e_3<m$, the reduction is $[0:0:1]$
so the centre is on the open curve. For $s=0$ we removed
all zeros of $A_2$. For $s>0$ the
[open order rule](word-sphere.md#contacts) instead forces
$e_2=s+e_1$ and $\nu_p(p_1/p_2)=0$. But $a_2$ is a unit
and $p_1/p_2=a_1 b_2/(a_2 b_1)$ has order at least $s$.
Thus $e_3\ge m$ at both primes, and equality holds at both
by the digit length. All zeros of $A_3$ have been removed.

If $s>0$, $A_1$ vanishes in the projective reduction at 2
by (3), and $C_1$ does too since $\nu_2(a_3)=0$ by reduction
or by $m=0$. This contradicts the images of the two missing
points. If $s=0$, both $A_2,A_3$ have all their zeros at
those two conjugate points. They have equal divisors since
they have the same degree and equal multiplicities at conjugate
points. Thus $A_2/A_3$ is constant over $K'$ and positive.
A zero of $A_1$ exists since the denominator map on the fibre
is nonconstant. It is on the open part and forces
$A_2+A_3=0$, impossible.

<a id="zero"></a>

### Vanishing first length

Suppose $r=0$, so $s=1$. We can remove $A_1=0$ since $b_1$
has negligible length. The denominator image is nonconstant
by the order of $A_3/A_1$. Thus some point over $A_1=0$
is missing, distinct from $P$. Both points must be rational
over $K'$ as they are distinguished by the first coordinate.

Use a parameter $u$ on this projective line over $K'$ with
$P$ at zero and the other point at infinity. Choose the sign
so that $u>0$ in the sequence ordering. Then
$$
              D=A_2/A_1,\qquad C'=A_3/A_1
$$
are polynomials in $u$, since their only possible pole is
at infinity. Also $C'(0)=0$, so $\deg C'>0$. We have
$$
                         \deg D\ge\deg C'.                   \tag{4}
$$
Indeed the denominator entries retain a common sign along
the positive parameter ray by the
[first-zero argument](word-parameter.md#sign). Here one
only needs the argument on this single fibre. Away from
the two ends a first zero would be either a single zero
requiring the sum to vanish, or a double zero requiring
$H=0$ on the real sphere. Both are impossible. Hence
for arbitrarily large positive $u$,
$$
              L_1^2+L_2^2 D^2\ge (1+D)^2+2(1+D)C'
$$
by the sphere and the word. This proves (4) by degree.

At a decimal prime with $\nu_p(u)\ge0$, the polynomial
$C'$ has nonnegative order by (2), giving $e_3\ge1+m$.
If $\nu_p(u)<0$, the highest terms determine both orders
by (2). Now (4) gives
$$
             e_3-1-m=\nu_p(C')\ge \nu_p(D)=e_2-1.
$$
Thus again $e_3\ge m$ at both primes, forcing equality
and negligible logarithm of the part of $b_3$ outside 2
and 5. The same is already true of $b_1$. Every prime power
in the [shared integer](word-shares.md#result) uses one
of these two denominators. The
[amplification criterion](word-amplifications.md#result)
would give algebraicity over $F$, a contradiction.
This excludes the last positive-genus base, proving (1).

<a id="boundary"></a>

## 4. The boundary curves

Work first geometrically. By rationality
$H^0(X,K_X)=H^1(X,K_X)=0$, the latter by duality.
The residue sequence for $K_X+B$ and duality on the
nodal curve $B$ give
$$
   h^0(X,K_X+B)=h^0(B,\omega_B)=h^1(B,\mathcal O_B)
                       =\sum_i g(B_i)+b_1(\Gamma_B).         \tag{5}
$$
The last equality follows from the normalization sequence,
with $\Gamma_B$ the geometric dual graph. By the dimension
bound the left side is at most one. These statements also
apply to a union of components of $B$.

If a component has positive genus, it must therefore be a
single invariant smooth component $D$ of genus one. In
particular it descends to $F$. By (5) for $D$ alone and
base change, a nonzero top form over $F$ exists with no
poles except a simple pole along $D$. Section 2 forces
every nontrivial valuation among our three places to be
a positive multiple of the same divisorial order.

This is impossible. The order of $A_3/A_1$ at the real
place is 1. At least one of the two decimal orders is
strictly negative. In fact their weighted mean with weights
$\log_{10}p$ is
$$
        \sum_{p=2,5}(e_3-s-m-e_1)\log_{10}p\le -s .
$$
Equality to zero requires $s=0$ and the whole third length
accounted for at 2 and 5. Then the second and third blocks
of the denominator have negligible logarithmic size outside
these primes. This again contradicts the shared integer
criterion. The two signs thus exclude $D$. Formula (5)
now proves both boundary assertions.
