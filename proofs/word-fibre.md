# Over the decimal torus. Excluding a fibre of log general type

<a id="result"></a>

## 1. A geometric observation

Let $f:X\to Y$ be a surjective morphism of smooth projective
varieties over a field of characteristic zero, with connected
geometric fibres. Suppose $Y$ is a product of projective lines,
$D_Y$ its reduced coordinate boundary at zero and infinity,
and $D_X$ a reduced simple normal crossings divisor containing
the support of $f^*D_Y$. Write $F_0$ for the geometric generic
fibre and $D_{F_0}$ for the restriction of $D_X$. Then
$$
  K_{F_0}+D_{F_0}\ \text{big}
       \quad\Longrightarrow\quad
  \kappa(X,K_X+D_X)\ge\dim F_0.                               \tag{1}
$$
We give the argument because the open variety in the
[sphere projection](word-sphere.md#result) need not be affine.
We use the numerical-dimension theorem with a rational
boundary and then change the boundary to pass to ordinary
Kodaira dimension.

Work over the complex numbers, as in the
[geometric base change argument](window-torus.md#covers).
The data can be descended to a finitely generated field and
a complex fibre sufficiently general for all multiples of
the divisors can be used. Set $A=f^*D_Y$.
Decrease the coefficients of $D_X$ outside the support of
$A$ by a sufficiently small positive rational amount, giving
$D'$. The restriction of $L=K_X+D'$ to $F_0$ is still big
by openness of the big cone. We have a log canonical pair
and $\operatorname{Supp} f^* D_Y\subset\lfloor D'\rfloor$.
By [Fujino, corrigendum, Theorem 2.3](https://arxiv.org/pdf/1904.11639),
with $\kappa(Y,K_Y+D_Y)=0$,
$$
                       \kappa_\sigma(X,L)\ge\dim F_0 .       \tag{2}
$$

For some positive integer $m$, $L+mA$ is big. Indeed, fix
a very ample divisor $B$ on $X$. For large divisible $n$,
$nL-B$ has a section on the generic fibre by bigness there.
Existence descends from the geometric generic fibre by
base change of sections. Its poles on $X$ are vertical,
so they can be covered with a pullback of a sufficiently
large multiple of $D_Y$ up to linear equivalence, since
$D_Y$ is ample. This gives the assertion by the big divisor
criterion. Take an effective big rational divisor
$G\sim_{\mathbb Q} L+mA$.

Choose a small rational $\epsilon>0$ with
$D'-2\epsilon A\ge0$. The coefficients of $D'-\epsilon A$
are all strictly below 1. Add a general effective rational
divisor $B'\sim_{\mathbb Q}\epsilon A$ so that
$(X,D'-\epsilon A+B')$ is klt. This is possible since $A$
is semiample, by dividing a general member of a sufficiently
large base point free multiple. Now choose a sufficiently
small rational $\delta>0$ with $m\delta<\epsilon$. Then
$$
              \Delta=D'-(\epsilon+m\delta)A+B'+\delta G
$$
is effective and big, and $(X,\Delta)$ is klt. For the last
assertion one can first add $\delta G$ on a fixed log resolution,
using openness for small positive coefficients, then subtract
$m\delta A$. We have
$$
                 K_X+\Delta\sim_{\mathbb Q}(1+\delta)L .
$$
For a projective klt pair with big boundary the ordinary
and numerical Kodaira dimensions of the adjoint divisor
agree, by the minimal model argument of
[Fujino, proof of Proposition 4.1 and the BCHM results cited there](https://arxiv.org/pdf/1406.2759).
In particular, in the pseudo-effective case a good minimal
model computes both dimensions. Applying this to $\Delta$
and using invariance under positive rational scaling gives
$\kappa(X,L)=\kappa_\sigma(X,L)$. Since $D_X\ge D'$, (2)
proves (1).

<a id="models"></a>

## 2. Use on a sequence locus

Assume [the truncated inequality (V)](window-torus.md#scope)
in the decimal sequence setting there. The decimal powers
give a split torus with coordinate field $K$ over the small
field. Take a projective graph over that torus, removing closed
loci met in reduction outside $2,5$ only at primes of total
logarithmic weight $o(S)$. Resolve over the open graph and
compactify compatibly over the product of projective lines.
Keep the full reduced boundary, including the inverse image
of the torus boundary. Then the logarithmic Kodaira dimension
of the resulting open variety is at most zero by the
[dimension argument](window-torus.md#dimension).
That argument requires only the indicated truncated count.
Indeed the projective graph provides a centre at every good
prime. A proper resolution over the retained locus introduces
no further boundary contacts at such primes.

We may assume $K$ relatively algebraically closed in the
function field of the graph. Here is the detail when divided
decimal powers are needed. The relative algebraic closure
is finite, and the [finite cover argument](window-torus.md#covers)
embeds it in a fixed division of the decimal powers.
Adjoin that division to all fields inside the sequence field.
The field of the graph was regular over its relative constants
in characteristic zero, so after this base change it is
regular over the new torus field. Its transcendence degree
over the powers is unchanged. One can take the graph anew
over the divided torus. The removed-locus condition is unchanged
for the projective coordinates under consideration.
In particular the map from a smooth projective completion to
the smooth complete torus model has connected fibres by
Stein factorization. If the relative dimension is positive,
(1) now excludes log general type on the geometric generic
fibre.

<a id="affine"></a>

## 3. When the generic open has regular functions

There is a second option if some useful functions are regular
on the generic open fibre. Each of a finite list of such
functions over $K$ can be multiplied by a nonzero Laurent
polynomial on the torus so as to become regular on the
resolved open graph. Indeed the finitely many divisorial
poles are vertical, so their images are contained in proper
closed subsets of the torus. Clear the poles with suitable
multiplicities and use normality. The new functions have
truncated outside denominator count $o(S)$ by the same
centre argument. Their scaling factors are nonzero constants
on the generic fibre.

Suppose that together with $K$ these functions generate a
field over which the function field of the graph is finite.
Take the affine locus of the scaled functions together with
the torus and its inverses, and normalize in that finite
extension. It is a normal affine variety. Its logarithmic
Kodaira dimension, computed on a proper smooth resolution,
is at most zero. Indeed the normalization is finite and
the point is integral outside the same exceptional primes
up to small coefficient errors, by monic equations.
By the [affine subadditivity argument](dd-moving-surface.md#fibre)
the geometric generic fibre of this affine model has
logarithmic Kodaira dimension at most zero. This uses
[Fujino, Corollary 1.6](https://arxiv.org/pdf/1406.2759),
retained in the [corrigendum](https://arxiv.org/pdf/1904.11639)
after Theorem 2.3.

Thus on this **affine model** even two independent log
pluricanonical sections of the same degree on the generic
fibre are impossible. In applying this observation one has
to check regularity also at the additional points of the
affine model. The functions selected in
[the sphere argument](word-sphere.md#affine) serve precisely
this purpose.
