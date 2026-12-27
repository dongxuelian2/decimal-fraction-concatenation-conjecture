# DD and A1. Real specialization with a free parameter

<a id="result"></a>

## 1. The geometric statement

Assume [the truncated inequality (V)](window-torus.md#scope).
Use the [sequence fields and notation](word-curve.md#result).
Write $E=K(B/c,b/c,x/z,y/z)$ and put
$$
             M=T/U,\qquad L=P/T,\qquad N=V/U .
$$
Suppose $E$ has transcendence degree one over the decimal
torus field $K$. By [algebraicity](word-curve.md#result)
this is equivalent to transcendence degree one of the
denominator point.

Take a smooth model over the torus, with function field $E$,
keeping both projective points. We require the point to have
truncated boundary count $o(S)$ outside $2,5$, in the sense
of [the logarithmic dimension argument](window-torus.md#dimension).
For example resolve the closure of the graph over the torus
and remove the loci $a_i=b_i=0$ in the two projective planes.
The two triples can be made numerically primitive, so reducedness
keeps the sequence away from these loci. The strict transforms
in [the four-line model](word-conic.md#outside) can be removed
as well.

Suppose the geometric generic fibre is a projective line
missing two points, **both rational over the relative constant
field**. We prove the following.

* **DD is impossible.**
* **A1** requires
  $$
        r,s,k,G>0,\qquad k/G\in\mathbb Q,\qquad m\le3G,
        \qquad G=-d=\lim g/S .
        \tag{1}
  $$
  Over the divided torus the ratios $b/B,c/B$ are bounded
  above as the positive curve parameter varies at the original
  torus point. At a suitable second torus point the same is
  true of $B/b,c/b$. No denominator ratio is a nonconstant
  monomial in the curve parameter over the torus field.

In particular, **in either branch**, if one denominator ratio
$t$ satisfies
$$
       \sum_{p\ne2,5,\ v_p(t)\ne0}\log_{10}p=o(S),
       \qquad\text{then}\qquad t\text{ is algebraic over }K
       \tag{2}
$$
in transcendence degree one. Only the support of this one
ratio is counted. In DD the same assertion holds for *every*
$t\in E^\times$.

The bound $m\le3G$ in A1 also holds in transcendence degree
zero. The arguments do not require individual blocks or
their common factors to be fixed.

<a id="volume"></a>

## 2. Coefficients in the free parameter

The relative constant field inside the sequence field is
contained in the field of divided decimal powers by
[the finite-cover argument](window-torus.md#covers).
Indeed for any algebraic element one can first multiply by
the leading coefficient of its equation over the Laurent ring
to obtain a monic equation. The resulting element has small
denominator outside $2,5$. Adjoin the required divided powers
and take the component given by the sequence. Denote the new
rational function field over $F$ by $K$ again.

The completed curve with its two rational points is a
projective line over $K$. Use a coordinate $w$ with these
points at zero and infinity. We may invert $w$ and choose
its sign, in particular making it positive. The field is
now $K(w)$, with $w$ transcendental. We record two facts.

1. At $\infty,2,5$ every Laurent polynomial
   $\sum f_j w^j$ with $f_j\in K$ has the order of its
   largest local term, up to $o(S)$. In particular one
   can compute all three orders of a rational function by
   taking the difference of the orders of two such sums.
2. If the evaluated sum has small denominator outside $2,5$,
   each $f_j w^j$ has denominator of logarithmic size $o(S)$
   outside $2,5$.

Here is the proof in the present setting. Use
$\Omega=\theta\wedge d\log w$ with $\theta$ the torus
volume. This is regular over the open model. At a vertical
divisor the possible residue vanishes by restriction of
$\theta$, and horizontally the zero and pole were removed.
The [local height argument for the squared volume](window-curve.md#height)
gives
$$
 \log^+|(\partial f)/f|_v=o(S),\qquad
 \partial=w\,d/dw,\quad v=\infty,2,5
$$
for nonzero rational functions $f$. The argument applies to the
projective charts used here. In detail, take a compactification
resolving the boundary. At an outside prime meeting that
boundary the effective logarithmic divisor of the volume
can lose the truncated count, of total weight $o(S)$.
At all other outside primes its ordinary zeros pay the
remaining count after enlargement as in the cited argument.
For the denominator assertion we also need control of the
*multiplicities* of possible poles at the original boundary.
We give this detail next.

### Poles of an individual term

Write $f=\sum f_j w^j$. Each term is obtained from $f$
by a polynomial in $\partial$ with rational coefficients,
by interpolation at the finitely many indices $j$. Iterating
the local derivative bound proves fact 1 by the triangle
inequality in both directions.

For fact 2 resolve a proper compactification also keeping
the maps to the torus completion and to the projective lines
of $f$ and its terms. Over the torus, at any horizontal
divisor the pole of a single term is bounded by the pole
of $f$, since only the two ends can contribute and the
exponents are distinct there. At a vertical divisor over the
torus $\Omega$ is regular. If it has order zero, $\partial$
preserves the order filtration of rational functions there.
Indeed for any $h\ne0$
$$
                  \Omega\,\partial h/h=\theta\wedge d\log h
$$
is regular by vanishing of the residue on the right.
Thus the same pole comparison holds by interpolation.
Consequently
$$
   (f_j w^j)_\infty\le (f)_\infty+
                C\,(\operatorname{div}\Omega)_+
$$
over the torus for a fixed constant $C$, with pole divisors
on the two sides. The positive part on the right has full
outside local heights of total size $o(S)$. Indeed in the
absolute height argument take the enlarged boundary to
contain the support of this divisor as well. At outside
primes meeting it, the boundary pays the truncated count,
leaving the entire zero multiplicity. At the other outside
primes one can lose at most the original small truncated
count, since the poles of the volume are confined to the
original boundary. The base divisor errors are $o(S)$ and
the torus boundary has negligible outside height. This proves
fact 2 by pulling back the pole divisors on the projective
lines. In particular full multiplicity control on the removed
ends was unnecessary.

<a id="sign"></a>

## 3. Positive directions and small decimal powers

Over $F$ use the Laurent ring of the divided torus coordinates
and $w$. Represent each projective triple by a primitive
Laurent triple. For the two triples no numerator shares a
nonunit factor with its corresponding denominator.

For factors involving $w$ this follows by removing the
common zero locus on the generic open curve. Its truncated
outside count is negligible by reducedness. A third missing
point would contradict [subadditivity for curves](window-torus.md#covers)
and [the dimension bound](window-torus.md#dimension).
For factors on the torus we first rescale the parameter.

In fact for every nonunit irreducible $Q$ of the base Laurent
ring there is a vertical prime divisor over $Q=0$ in the
open model, with $\Omega$ nonvanishing at its generic point
and with none of the three simultaneous zeros there.
Otherwise on a resolution keeping these loci removed, the
zero divisor of $Q$ over the torus would be supported on
zeros of the volume and vertical components of the removed
boundary. Both have full outside heights $o(S)$ in total.
For a vertical component of the removed boundary, the volume
is regular there, and the possible subtraction of one copy
of the truncated count costs $o(S)$ because this is original
boundary. This would contradict the positive width of $Q$,
which gives positive limiting log weight outside $2,5$ by
the product formula.

At the resulting divisor, $Q$ has order one and the residue
of $w/Q^j$ for $j=\operatorname{ord}(w)$ is transcendental
over the function field of $Q=0$. This is the
[vertical volume calculation](window-units.md#split).
Briefly, a centre of codimension at least two, or order at
least two for $Q$, would make $\theta\wedge d\log w$ vanish.
With $Q$ a uniformizer replace $w$ by $w/Q^j$ in the wedge.
Dependence of the residue would again force vanishing.
Thus at this divisor orders of Laurent sums in $w/Q^j$
are the minimum of their coefficient orders.

Make the replacements $w\mapsto w/Q^j$ simultaneously for
the finitely many $Q$ at which either primitive triple has
a common factor of a corresponding numerator and denominator.
Here a base factor in an entry means that it divides all its
coefficients. Re-primitive each triple. The minimum order at
the chosen divisor is now zero in each triple, and a common
base factor in the corresponding entries would contradict
the choice of the divisor. The other base primes are unaffected.
We retain the notation $w$, changing its sign if necessary.
The volume and Section 2 are unchanged.

### Specialization

Apply the [first-zero argument](word-specialization.md#zero)
to these triples in all the variables, including $w$.
Starting at the ordered generic point, multiply the variables
by arbitrary integral powers of a positive parameter.
The denominator entries retain a common sign along this ray.
Indeed the rescaling is an automorphism after adjoining the
new parameter and its inverse. At a first zero of one or two
entries the corresponding fractions have poles while the
denominator word stays nonzero. The real sphere forbids this.
The same argument works on any coordinate path in the
positive orthant avoiding simultaneous zeros. Equivalently
the resulting inequality
$$
   (Lu)^2+(Nv)^2\ge(u+v)^2+2(u+v),\qquad
           u=TB/c,\quad v=Ub/c
   \tag{3}
$$
holds along every such ray, with $u,v>0$.

For the order comparisons at $p=2,5$ take the direction
given by $\nu_p$ on the variables, using fact 1 of Section 2.
If a weight is zero or two weights coincide, choose a rational
direction preserving the finite list of equalities and strict
inequalities needed, and clear denominators. This is possible
since all constraints on weights are rational linear ones.
Ratios of orders of blocks are computed by differences,
for instance $x/z$ has order $\nu_p(x)-\nu_p(z)$ in
the original weights. Fact 1 excludes cancellation of the
terms of least weight at evaluation. On the generic ray
the same conclusion follows from algebraic independence.
The real direction uses the limiting logarithms at infinity
in the same way, with largest weights for leading terms.

We will also use leading points over $F$ when the direction
can be perturbed to separate all monomials. In that case
substitute pure powers with coefficient 1 into the rational
identities. To justify positivity for this substitution, it
suffices to observe that each dominant monomial in the
original ray has the sign of its coefficient because the
variables are positive. Thus all strict dominance comparisons
are preserved, and the leading projective sphere point is
defined over $F$.

<a id="dd"></a>

## 4. DD. Reading the highest coefficient

At either decimal prime, if $m>0$ and $\nu_p(c)=0$, both
$u,v$ have positive order at zero. The factors $L,N$
stay bounded, contradicting (3). If $\nu_p(c)>0$, $z$
is a unit and $\alpha/z=1+(Px+Vy)/z$ tends to 1 since
$n\ge m$. The real sphere implies
$$
           |1+(Px+Vy)/z|\ge1+u+v . \tag{4}
$$
Thus both $u,v$ must tend to zero, again impossible by (3).
We obtain $m=0$. Now $s>0$ by [C04](common.md#c04),
so $u$ tends to zero and $v$ has nonnegative order.
If $n>0$ then $N$ tends to zero, contradicting (3)
whether $v$ vanishes or has positive limit. Hence $n=0$.

We have $r>0$ by [the middle length estimate](word-specialization.md#middle).
Also $k>0$. Indeed if $k=0$, $L\in F$ and the first
denominator term dominates at real infinity since $r>0$.
Take a nearby direction separating monomials while retaining
this dominance. With $N\in F$ the leading sphere point
$[p:q:j:h]$ of $[x/B:y/b:z/c:\mathcal R]$ satisfies
$$
                p^2+q^2+j^2=h^2,\qquad h=Lp .
$$
Thus $p\ne0$ and $L^2-1$ is a sum of two squares over $F$.
Specializing to the rational sequence contradicts
$L^2-1\equiv3\bmod4$, since $L$ is a positive power of 10.

As $m=n=0$, $c,z,U,V$ belong to $F$. We can remove the
loci where the projective last entries vanish. This still
has negligible outside count since $c,z$ are small integers.
No additional point of the generic open curve can thereby
be removed, again by subadditivity. Thus the actual $B,b$
belong to $K[w,w^{-1}]$.

At least one varies. Invert $w$ if necessary so at least
one has a pole at infinity. Write
$$
               B=\sum B_i w^i,\qquad b=\sum b_i' w^i .
$$
We claim that their highest indices are a common $j>0$ and
$$
                    \mu(b_j')=s+\mu(B_j). \tag{5}
$$
Here $\mu$ on $K$ is the lowest weight in the divided
decimal variables, extended by quotients.

For the proof, send the decimal variables toward zero
in their order direction while $w$ grows with arbitrarily
large exponent. In terms of weights at infinity, use the
**negative** of the original decimal weights and a large
positive weight for $w$. We may perturb slightly, keeping
$L\to0$ and separating monomials. At least one of $MB,b$
dominates the constant $c/U$. If $MB$ strictly dominates
$b$ then (3) fails, after division by $u^2$. If $b$ strictly
dominates $MB$, the leading sphere point over $F$ has
$h=Nq$, impossible by the same modulo 4 argument since
$N$ is a positive power of 10. A strict inequality of
the highest indices or a failure of (5) gives one of these
strict dominances. This proves the claim.

Now extract the actual terms of index $j$. By Section 2
at each decimal prime
$$
     \nu_p(b_j' w^j)=s+\nu_p(B_j w^j)\ge s ,
$$
where (5) compares coefficients and integrality of $B$
gives the inequality. The limiting real size exponent of
$b_j' w^j$ is at most $s$ and it has small denominator
outside $2,5$. Therefore $b_j' w^j/M$ has height $o(S)$
by the product formula. It lies in $F$, contradicting
transcendence of $w$. This proves the DD assertion.

<a id="a1"></a>

## 5. A1. Bounds from two choices of the powers

First we prove $m\le3G$. The same proof applies in
transcendence degree zero using the
[original real specialization](word-specialization.md#zero)
and ordinary Laurent orders. Suppose $m>3G$.
Then $n=m-G>2G$. If $\nu_p(c)=0$ the orders of $u,v$
are at least $m$. Otherwise $z$ is a unit and
$(Px+Vy)/z$ has order at least $n$. By (4) both $u,v$
then have orders at least $n$. In either case the order
of $(Lu)^2$ exceeds that of $u$ and the order of $(Nv)^2$
exceeds that of $v$, contradicting (3).

At the original torus point $N\le1$ and $L>1$. With
$A=TB$, $D=Ub$, $C=c$, inequality (3) gives
$$
                 (L^2-1)A^2\ge2A(D+C).
                 \tag{6}
$$
All bounds here are in a real closure at fixed torus values,
uniform in the positive parameter. Indeed along variation of
$w$ alone all three entries are nonzero with the same sign
by Section 3. If $r=0$, $B$ is a small integer and by
removing its zero locus as in Section 4 the actual $b,c$
are Laurent polynomials in $w$. By (6) they are bounded at
zero and infinity, hence constant on the curve. This would
contradict transcendence degree one. Therefore $r>0$.

If $k=0$, at real infinity the first denominator term
dominates and $N$ stays bounded. As in Section 4 one may
separate monomials to get $h=Lp$ over $F$, impossible.
Thus $k>0$. Since a direction making $L<1$ and $N\le1$
is impossible by (3), we also have $G>0$, and the exponent
vectors of $L,N$ must point in opposite directions.
Otherwise either $N\in F$ is at most 1 or a rational
linear functional makes both exponents negative.
This proves $k/G\in\mathbb Q$.

We can now fix a torus point with $L<1$ and $N>1$.
For example rescale one decimal variable at the ordered
generic point by a sufficiently large or small positive
factor. We may keep the resulting torus point generic
by using an independent positive indeterminate over the
ordered field. Section 3 first along this direction and
then along $w$ gives
$$
                 (N^2-1)D^2\ge2D(A+C). \tag{7}
$$
If $s=0$, $b$ is small and $B,c$ are Laurent polynomials
in $w$. By (7) both would be constant, again impossible.
This proves (1). The two bounds (6) and (7) imply all the
stated ratio restrictions, since a nonconstant monomial
in $w$ is unbounded at one end, as is its reciprocal
at the other.

### Prime support

Finally let $t\in E^\times$ have the support in (2)
and suppose it is transcendental over $K$. Resolve its
map to the projective line and remove the zero and pole
loci. The outside truncated count is still $o(S)$.
By [the argument for a nonconstant unit](window-torus.md#covers)
the geometric generic curve is rational with exactly two
points removed. Each is rational over the relative constants,
one being the unique zero and the other the unique pole.
Thus $t$ is a constant times a nonzero power of $w$ on
this curve. Section 4 excludes DD, and Section 5 excludes
a denominator ratio of this kind in A1. This proves (2).
