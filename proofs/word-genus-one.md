# DD and A1. A complete curve of genus one

<a id="result"></a>

## 1. Result

Assume [the truncated inequality (V)](window-torus.md#scope).
Use $S=m_1+m_2$, the small field $F$, and the decimal torus
field $K=F(\mathbb T)$ as in
[the three projections](word-sphere.md#result). Let
$$
 E=K([B:b:c],[x:y:z]),\qquad
 \operatorname{trdeg}_K E=1 .
$$
Pass to divided decimal powers so that $K$ is relatively
algebraically closed in $E$, as in
[the graph construction](word-fibre.md#models).
The geometric genus of this function field is at most one.
We prove the following.

* In **DD** the genus is zero.
* In **A1** genus one requires, in the
  [length notation](word-parameter.md#result),
  $$
       r,s,k,G,n>0,\qquad k/G\in\mathbb Q,\qquad m\le3G .
       \tag{1}
  $$
  After further fixed division the curve is defined over
  the small field, with every nonzero rational function
  of that curve having order zero on scale $S$ at all
  three places $\infty,2,5$.

In both assertions the curve is the normalization of the
**joint** locus over the powers. In DD the individual image
curves also have genus zero by Riemann–Hurwitz.

The geometric step below applies to other sequence loci.
In genus one the usual logarithmic differential of a
free multiplicative parameter is unavailable. We use
two invariant tensors of degree twelve. One detects variation
of the elliptic invariant. The other detects ramification
even in the absence of a distinguished origin on the curve.

<a id="tensors"></a>

## 2. Two volume tensors

Take the open graph over the torus, retaining the two
projective points and removing the three simultaneous
zero loci $a_i=b_i=0$. Their truncated outside count is
negligible by reducedness. We may use any further proper
resolution of this open model. By
[the generic fibre bound](word-fibre.md#models), if the
genus is positive it is one, and the smooth generic curve
$C$ is complete. This remains true if we remove any further
closed set of negligible truncated outside count. In particular
no individual block can have digit length $o(S)$ in genus one.
Indeed the projective point of its triple varies by the
[projection theorem](word-sphere.md#result), so its coordinate
hyperplane meets $C$. Removing that hyperplane would cost
at most the logarithm of the block outside the decimal primes.

Write $\theta=\bigwedge_i d\log T_i$ for a volume form of
the torus. Over a finite extension of $K$ choose an origin
and a short Weierstrass equation for $C$,
$$
     y_0^2=x_0^3+A x_0+B_0,\qquad
     \omega=dx_0/(2y_0),\qquad D=4A^3+27 B_0^2\ne0 .
$$
The following tensors descend to $E$:
$$
   \Psi=D(\theta\wedge\omega)^{\otimes12},\qquad
   \Psi_1=A^3(\theta\wedge\omega)^{\otimes12}.                \tag{2}
$$
In fact translations preserve the invariant differential,
and under $x_0=u^2 x',\ y_0=u^3 y'$ the weights of
$A,B_0,\omega$ are $4,6,-1$. Base differentials disappear
against $\theta$. This proves independence of the choices
and Galois invariance.

Both tensors are logarithmic on a smooth completion and
regular over the torus. Here and below regularity is required
at divisors of the smooth open model. We give the details
of the order assertion to include singular reductions.
Horizontal divisors cause no trouble by completeness and
smoothness of the curve. At a vertical divisor extend the
valuation to the chosen finite extension, allowing further
finite extensions. Its restriction to the base is divisorial:
in a field extension of transcendence degree one the residue
transcendence degree can go up by at most one. The base
residue degree is therefore the dimension of the torus minus
one. Equivalently one can take a smooth birational base model
on which the centre is a divisor.

Rescale $x_0,y_0$ over the extended base so that $A,B_0$
are integral there and at least one is a unit. This only
requires dividing a valuation by 4 or 6. The Weierstrass
cubic now has smooth or nodal reduction. At a smooth point
of the reduction its relative differential is a regular
local frame, including at infinity. At the node it is a
unit times a logarithmic differential modulo base forms.
Indeed lift the critical root $a$ with $3a^2+A=0$ by an
étale extension. It is a unit. With $z_0=x_0-a$, factor
$$
    (y_0-z_0\sqrt{3a+z_0})(y_0+z_0\sqrt{3a+z_0})
                      =a^3+Aa+B_0 .
$$
The square root is a unit locally. Differentiating either
factor along the curve gives its logarithmic differential
as a unit times $\omega$ near the node, since
$d(z_0\sqrt{3a+z_0})/dz_0$ is a unit there. Properness
gives a centre on the cubic in all cases.

More explicitly, at the extended base divisor let $t$ be
a parameter and write $\theta=t^h$ times a local log frame
using $dt/t$ and regular transverse differentials. We have
$h\ge0$ by pulling back logarithmic differentials. If the
centre is in the torus and $P$ is a regular function
vanishing there, then $h\ge\operatorname{ord}_t P$ when
$P$ is a local parameter at a smooth point of its divisor.
More generally use local parameters of the smooth centre
at its generic point on the original torus. The sum of
their orders is a lower bound for $h$, by writing each
ordinary differential as its function times a log differential.
At the extended valuation $w$ the order of
$\theta\wedge\omega$ is at least $h w(t)-1$, since a
wedge of logarithmic differentials has at most one simple
pole. The two multipliers in (2) are integral. If $w$ has
ramification index $e$ over the original divisor and its
centre lies over the torus, $h w(t)\ge e$. This gives
regularity downstairs by the order formula
$$
        \operatorname{ord}_w\Psi
               =e\operatorname{ord}_{\rm down}\Psi+12(e-1).
$$
At the torus boundary $h\ge0$ gives log regularity by the
same formula. These arguments hold on further resolutions.

By [the logarithmic dimension bound](window-torus.md#dimension)
the ratio $A^3/D$ is constant in $F$ (including zero).
Indeed a nonconstant ratio would give two independent
sections. Thus the elliptic invariant is constant. In
particular after a finite extension the curve is isomorphic
to a fixed elliptic curve $C_*$ over $\bar F$: rescale a
nonzero coefficient to 1 and use the constant ratio for
the other coefficient.

<a id="descent"></a>

## 3. Descending the curve, including its translations

For every irreducible Laurent nonunit $P$ on the torus
over $F$, there exists a prime divisor $Z$ on the open model
over $P=0$ at which $\Psi$ has order zero. Indeed by the
[volume height argument](window-curve.md#height) all zeros
of $\Psi$ over the torus have total outside local height
$o(S)$, with full multiplicities. To see the application
here, use the twelfth power in place of the square in that
argument. Resolve a completion keeping the original removed
loci as boundary, and add the zeros to the reduced boundary
in (V). Ordinary regularity over the torus pays twelve
copies of the truncated count from the added boundary.
The original boundary costs $o(S)$ even if a point reduces
to its intersection with the added divisor. All extra
errors over a small coefficient base are $o(S)$ as there.
Thus zeros over the torus, including any on original
boundary components, have the asserted bound. Components
of the original boundary over the torus on which $\Psi$
has order zero also have negligible full outside height:
their coefficient in the logarithmic divisor is twelve,
and their truncated cost is negligible. If no $Z$ existed,
the whole pullback of $P=0$ over the torus would have
negligible outside height. This contradicts the positive
difference of highest and lowest weights of $P$, by the
product formula. The height comparison here can be made
on a common resolution; any discrepancies over the torus
boundary cost nothing outside $2,5$ up to small base errors.

The order estimate of Section 2 now forces the centre of
$Z$ to have codimension one and $\operatorname{ord}_Z P=1$.
After extending constants to $\bar F$ we have such a
divisor above **each** geometric prime of the torus:
extend components and use Galois conjugation.

Fix a $K$-rational divisor class of positive degree $d$ on
$C$, for example the pullback of a line in the denominator
plane. Over an algebraic closure choose an origin $O$
whose $d$-fold divisor $d[O]$ belongs to this class. Such
origins form a torsor under the $d$-torsion by the
identification of the elliptic curve with its degree-zero
Picard variety and surjectivity of multiplication by $d$.
Isomorphisms to $C_*$ taking an allowed origin to zero
therefore form a finite set. They differ by translations
by $d$-torsion and automorphisms fixing zero. All these
transformations are constant over $\bar F$. The group is
solvable: the translations are abelian, and the stabilizer
of zero acts by scalings of a short Weierstrass equation,
a cyclic group.

Work over $\bar F$ for the moment and let $L$ be the
splitting field of these isomorphisms over $\bar F(\mathbb T)$.
Its Galois group embeds in the group just described by
comparison with any one isomorphism. We show that $L$ is
unramified at every torus prime. Use $Z$ above that prime
and extend it to a valuation $w$ after adjoining $L$ to
the curve field. Write $e$ for its ramification index over
$Z$. On the product with $C_*$, (2) is a nonzero constant
times $(\theta\wedge\omega_*)^{\otimes12}$ for a fixed
invariant differential $\omega_*$. Hence
$$
            \operatorname{ord}_w(\theta\wedge\omega_*)=e-1 .
$$
The reduction of the map to $C_*$ is dominant even over
the residue field of the extended base valuation. Indeed
take $P$ a parameter for the geometric torus prime and
complete by transverse separating coordinates on the
torus. The factor $dP$ already contributes order $e-1$.
For equality the residue of $\omega_*$ must have nonzero
wedge with the transverse differentials, so the curve
coordinate in the residue field is transcendental over
the base residue field.

An inertia element at $w$ must therefore act trivially on
$C_*$. It fixes the residue field pointwise and the action
on $C_*$ is by constant automorphisms, so it fixes the
generic point as a residue-field-valued point. By faithful
action on the isomorphisms the element is the identity.
Here the compositum has the same Galois group since the
curve is geometrically integral. In characteristic zero
trivial inertia gives $e=1$. As $P$ has order one at $Z$,
this also proves ramification index one in $L$.

For clarity, we can split this particular cover using only
factorization in Laurent rings. Take a tower of cyclic
extensions using solvability. At each step we may first
enlarge the lower field to a divided torus field. The
compositum is still unramified at torus primes, since
division of the powers is étale there. The resulting
extension at this step is cyclic, possibly of smaller order.
For a cyclic extension of order $l$ the generator of the
group acts diagonally on the field as a vector space since
all roots of unity are available. Each eigenvector has
$l$-th power in the base. That power has order divisible
by $l$ at every torus prime by unramifiedness. It is
therefore an $l$-th power times a Laurent monomial and a
constant, by unique factorization. A further division
includes all the eigenvectors. Induction proves splitting.

Return to $F$ and perform the corresponding fixed division
of decimal powers. The curve is now isomorphic over
$F'(\mathbb T)$ to $C_*$ for a finite Galois extension
$F'/F$. Its descent maps are constant by the condition on
$d[O]$. In particular $C$ over the new $K$ comes from a
curve $C_0$ over $F$. One can see this by spreading out
the isomorphism over a nonempty open subset of the new
torus, then specializing at an $F$-rational point of this
open. The specialized isomorphism has the very same
descent maps, so composing with its inverse gives the
required isomorphism over $K$.

<a id="orders"></a>

## 4. Three places and specialization

Use the graph anew over the divided powers, with
$E=F(C_0)(\mathbb T)$ in this notation. Choose a nonzero
regular differential $\omega_0$ of $C_0$ over $F$.
Then $\Omega=\theta\wedge\omega_0$ is logarithmic on a
smooth completion and regular over the torus. We may keep
the map to the complete curve on a resolution. The
vertical conclusion of Section 3 applies to this form too,
since its twelfth power is a nonzero constant multiple of
$\Psi$. In particular for every torus prime we have on the
open model a divisor mapping dominantly to the product of
that prime with $C_0$, by the same order calculation.

Every $f\in F(C_0)^\times$ satisfies
$$
              |\log|f|_v|=o(S),\qquad v=\infty,2,5 .        \tag{3}
$$
The constant case is immediate. Otherwise put
$g=d\log f/\omega_0$. By the
[volume comparison](window-curve.md#height) with
$\theta\wedge d\log f$ we have $\log^+|g|_v=o(S)$.
Every zero or pole of $f$ on $C_0$ is a pole of $g$.
For instance the closed image of $(f,g)$ in the product
of two projective lines contains no point $(0,y)$ with
$y$ finite. Its equation in the affine chart thus has
nonzero constant specialization at $f=0$. With all
coefficients small, the equation rules out $|f|_v$
exponentially small. Apply this also to $1/f$ to get (3).

Use Laurent polynomials in the torus variables over
$F(C_0)$ for primitive representatives of both projective
points. Their orders are given by the smallest weights at
both finite places and their sizes by the largest weights
at infinity, by (3) and independence of the limiting
exponents. Corresponding entries $a_i,b_i$ cannot have
a common nonunit factor in this Laurent ring:

* A divisor of the product $\mathbb T\times C_0$ from such
  a factor which dominates the torus would give a forbidden
  simultaneous zero on the complete generic curve.
* A vertical one is the product of a prime of the torus
  with $C_0$, by dimension and geometric integrality.
  At the divisor above this product found in Section 3
  and the first paragraph of this section, primitivity
  ensures minimum order zero in each triple. A common factor
  again gives a forbidden simultaneous zero.

We can now hold the ordered curve field fixed and apply
[positive specialization](word-specialization.md#zero) in
the torus variables. Namely multiply the variables by
integral powers of a positive parameter in a direction
preserving the finitely many weight comparisons. Coprimality
survives this generic change of variables. A first denominator
zero would give a pole of a fraction while the sum of
the three denominator terms is still positive. Thus with
$u=TB/c,\ v=Ub/c,\ L=P/T,\ N=V/U$ we have throughout
$$
   (Lu)^2+(Nv)^2\ge (u+v)^2+2(u+v),\qquad
   |1+(Px+Vy)/z|\ge 1+u+v .                                 \tag{4}
$$
The second inequality is used where $z$ is nonzero.

We already know that all six normalized lengths are positive.
Take the direction toward zero and write $\nu_2(c)=\lim v_2(c)/S$.
If $\nu_2(c)=0$ the orders of $u,v$ are at least
$m$ directly. Otherwise $z$ is odd and $(Px+Vy)/z$ has
order at least $n$ by integrality and (3). The second
inequality of (4) with positive $u,v$ then shows that both
have order at least $n$. In particular both tend to zero.

This is impossible in DD since $L,N$ stay bounded at zero.
In A1 the same argument excludes $m>3G$: in that case
$n=m-G>2G$ so $(Lu)^2$ has higher order than $u$ and
$(Nv)^2$ higher order than $v$. In particular $G>0$.
If $k=0$, then $L$ is small and at infinity $TB$ dominates
the denominator word by $r>0$. The leading sphere point
over $F(C_0)$ has first coordinate $1/L$ on the unit
sphere. This follows by taking leading Laurent terms in
the sphere and the weighted word, since $N$ stays bounded.
It would make $L^2-1$ a sum of two squares in $F(C_0)$,
hence at evaluation a sum of two rational squares, impossible
modulo 4 for a positive decimal power $L\ge10$.
Finally the exponent vectors of $L,N$ must be opposite
rational multiples. Otherwise we can send both to zero
in an integral direction, contradicting (4) even without
bounds on $u,v$. This proves (1).
