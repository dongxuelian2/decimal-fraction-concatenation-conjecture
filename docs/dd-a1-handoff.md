# DD and A1 continuation notes

**Both branches remain open.** The target in [C01](../proofs/common.md#c01)
is emptiness, including isolated solutions. Even ruling out every
unbounded sequence would leave a possible finite exceptional set.
The arguments here give no effective cutoff for checking it.

<a id="joint"></a>

## Start here for both branches

The proof index is [C12](../proofs/common.md#c12). Set $S=m_1+m_2$.
The [joint finite exclusion](../proofs/word-trailing-blocks.md#result)
gives $m_2+m_3\ge7$ for every possible DD or A1 lift.
At equality only $(m_2,m_3)=(1,6),(5,2),(6,1)$ remain unchecked.
For fixed $m_1,m_2$ both branches have effective length bounds.
In DD the [effective tail bounds](../proofs/dd-effective-tail.md#result)
give $n_3-m_3<4S+2$ and $n_3<183S/25+7$.
Use [C11](../proofs/common.md#c11) for the remaining lengths. In A1 the
[opposite-sign calculation](../proofs/a1-effective-signs.md#result)
gives $g<10^8S$, $k<2g+10S$, $m_3\le g+6S+3$.
The middle range uses a [rational certificate](../checks/a1/effective_signs.py)
on 53 closed intervals. The [outer bound](../proofs/outer-effective.md#result)
gives $m_2<10^{2000(m_1+m_3)}$ in A1. With [C11](../proofs/common.md#c11)
this makes **any two denominator lengths** sufficient for an
effective upper bound on the four remaining lengths in A1.
The DD bound $m_2<10^{5000(m_1+n_3)}$ still involves $n_3$.
These results leave $S$ unbounded.
Two unconditional results are the [DD bound](../proofs/dd-last-share.md#result)
$\limsup n_3/S\le 6$ and the
[count for fixed denominators](../proofs/word-separation.md#result)
of at most $10^{o(m_1+m_2+m_3)}$ projective numerator points
in either branch. Proportional triples count once.
With $M=m_1+m_2+m_3$, [planes through the origin](../proofs/word-denominator-planes.md#result)
give $10^{M/2+o(M)}$ after summing over denominators with this
convention. The [count with all multiples](../proofs/word-gap-divisors.md#result)
is at most $10^{(318/389)M+o(M)}$. A nontrivial shared factor
permits [recovery from one numerator and a gap](../proofs/word-gap-divisors.md#divisors).
The [integer certificate](../checks/word/gap_divisors.py) covers 96 cases.
For fixed lengths, [one reduced basis per local choice and sign](../proofs/word-line-search.md#result)
suffices whenever $A\le10^{2(M+\max(s_2,s_3)-6)}$ in that notation.
The [input filter](../proofs/word-line-search.md#filter) makes
this work for all sufficiently large surviving inputs.
At the [DD endpoint](../proofs/dd-last-share.md#endpoint)
$n_3/S\to 6$ requires $m_2+n_1=o(S)$, $n_2/S\to1$ and
$11/4\le\liminf m_3/S\le\limsup m_3/S\le3$.

The rest of this joint argument assumes the
[truncated height inequality (V)](../proofs/window-torus.md#scope).
Start with the terms of the two words, retaining the positional
weights inside each term. Put
$$
\begin{gathered}
 A=(10^{m_2+m_3}b_1,10^{m_3}b_2,b_3),\qquad
 C=(10^{n_2+n_3}a_1,10^{n_3}a_2,a_3),\\
 (L_1,L_2,L_3)=(10^{s_2+s_3},10^{s_3},1),\qquad
 w_i=(a_i/b_i)/\mathcal R .
\end{gathered}
$$
The sphere and the word then read
$$
 \sum w_i^2=1,\qquad \sum (L_i w_i-1)A_i=0,\qquad
 [C]=[L_i w_i A_i]_{i=1}^3 .
$$
With the [small field](../proofs/window-torus.md#scale) $F$ at scale
$S$, use $K_0=F(L_1,L_2)$ and $E=K_0([A],[C],w_1,w_2,w_3)$.
The [last gap ratios](../proofs/word-last-gap-ratios.md#result)
give a lower bound for the primes of two quantities in either
prefix order. In the notation above these are
$$
    \frac{A_i(A_i+A_j)}{A_jA_3},\qquad
    \frac{(A_i+A_j)(1-w_3)}{A_j w_i},
    \qquad \{i,j\}=\{1,2\}.
$$
The sum of the logarithms of the primes outside 2 and 5 in
their reduced numerators and denominators is $\gg S$.
This excludes the DD endpoint under (V).

The [projection theorem](../proofs/word-amplifications.md#result)
gives $h=\operatorname{trdeg}_{K_0}E\le2$. Either projective point
or the sphere point alone gives the same $h$. The
[fixed correspondences](../proofs/word-fixed-correspondences.md#result)
also bound the number of opposite projective points uniformly for
given $L_1,L_2$ and one point. The prescribed data can still vary.

### What is left in each dimension

* **Zero.** Test algebraicity using the shared integer $J$ in the
  [projection theorem](../proofs/word-amplifications.md#result).
  In DD use the [polynomial reduction](../proofs/word-specialization.md#one).
  The [shared prime bound](../proofs/dd-shared-squares.md#result)
  excludes negligible total log weight of the distinct shared
  primes. Algebraicity of $J$ alone does not impose that bound.
  In A1 use the [gap field equivalences](../proofs/a1-gap-field.md#result).
* **One.** Check the base field before applying the
  [split curve](../proofs/word-parameter.md#result) or
  [genus-one](../proofs/word-genus-one.md#result) arguments.
  They use the full decimal field $K=K_0(10^{m_2},10^{m_3})$.
  Adjoining these powers may lower the relative dimension.
  Conjugate missing points also require a separate argument.
* **Two.** The [incidence image](../proofs/word-incidence.md#result)
  of the denominator and the sphere must be singular. The
  [degree over the denominator plane](../proofs/word-quadratic-cover.md#result)
  is even. A resolution can be smooth while the image is singular,
  so applying the smooth adjunction calculation to the resolution
  would require controlling the change of canonical divisor.

### Last proved step and open questions

If $|s_2|+|s_3|=o(S)$ then $K_0=F$ and
[only the surface remains](../proofs/word-small-amplifications.md#result).
Its [smooth projective model](../proofs/word-rational-surface.md#result)
is geometrically rational. Each component of the resolved boundary
is rational and its dual graph has at most one independent cycle.
The [residue argument](../proofs/word-residue-cycle.md#result)
forces a pole on the open graph above some coordinate vertex.
After removing the common gcd of the denominators, shared primes
of total log weight $\gg S$ still remain when one excludes the
roots of any prescribed nonzero polynomial over $F$ in the
reduced direction $A_j/A_k$ for each shared pair. The bound is
for the union of the three pairs. It does not select a fixed pair.

There is a further constraint on quadratic extensions.
The [square-value inequality](../proofs/word-square-values.md#test)
forces the branch curve to be singular at the first or third
vertex. In the sublinear range a double cover must have
**branch degree at least six**. The
[quartic vertex test](../proofs/word-quartic-vertices.md#result)
forces a double point at the first vertex. The
[remaining equations](../proofs/word-quartic-equations.md#result)
reduce to a single quartic with $L_2=1$, excluded by
[the plane calculation](../proofs/word-quartic-plane.md#result).
In every remaining degree the branch equation must also have
[a triple point in the torus or a triple root on a Newton edge](../proofs/word-branch-triangles.md#result),
allowing higher multiplicities in both alternatives. The proof
uses a [mixed area bound](../proofs/word-newton-area.md#result)
with the two decimal places kept separate. After the
[side contacts](../proofs/word-branch-contacts.md#result) the
only small polygons to test lie in
[triangles](../proofs/word-branch-conic.md#triangles) or
[parallelograms](../proofs/word-branch-parallelograms.md#first).
The [checks](../checks/word/branch_area.py) cover the support
identity, the area gains and the coefficient comparisons.
For the remaining cases use the
[local refinement](../proofs/word-branch-jets.md#result).
Check the torus singularities, the three side contacts and
the strict transforms over the vertices. A triple point on
the torus only matters if it persists after the first blowup.
For an edge at one of the three distinguished places the
ratio in that direction has to satisfy (1) there.
For $J_1,J_3>0$ and $E_1=E_2$ there is a stronger
[edge condition](../proofs/word-branch-multiplicity.md#result)
if the branch curve has multiplicity at most one at each
$P_i$ with $U_i>0$. A nonzero root on an edge must have
multiplicity at least three and at least as large as every
multiplicity on the torus. The proof uses
[auxiliary curves](../proofs/word-branch-auxiliary.md#auxiliary)
of consecutive degrees. When $J_2/(J_1+J_3)$ is an integer
the [equality polygons](../proofs/word-branch-multiplicity-equality.md#genus)
give a genus contradiction. The
[checks](../checks/word/branch_multiplicity.py) include both
mixed area formulas and the two supporting lines.
In the same range the [actual contact](../proofs/word-branch-direction.md#result)
must be in the single direction $(1,1)$. At infinity, 2 or 5
the ratio $A_1 A_3/A_2^2$ is exponentially close to a nonzero
element of $F$. This forces $2U_2\le J_2$ and
$J_2+U_1+U_3\le J_1+J_3$. The
[width checks](../checks/word/branch_direction.py) also cover
the column bound at both axis directions.
In fact this range is [excluded](../proofs/word-branch-pencil.md#result).
Substituting $x=\xi+T_0/z$ through the actual root $T_0$
gives a second bound on the degree available for local
differentiation. The [area comparison](../proofs/word-branch-axes.md#result)
uses this bound also at a second contact on a horizontal edge.
The [checks](../checks/word/branch_pencil.py) include both
orientations and the small degrees.
Thus for a remaining quadratic cover at least one of $J_1,J_3$
vanishes, $E_1\ne E_2$, or the branch curve has multiplicity
at least two at some $P_i$ with positive $U_i$.
The extension degree can also be even and greater than two,
where no square root description of the whole field is available.

The next question is whether the required pole can occur on a
singular incidence image with this boundary. Keep the boundary
separate from the full polar divisor of
$d\log(A_1/A_3)\wedge d\log(A_2/A_3)$. The
[single-cycle argument](../proofs/word-residue-cycle.md#cycle)
for that larger divisor uses a contradiction hypothesis.

One approach is to project to $\lambda=A_j/A_k$.
For a quartic double cover and a ratio of negligible outside
support, the [two missing points](../proofs/word-quartic-vertices.md#ratio)
force a conic. The [coefficient test](../proofs/word-quartic-equations.md#conic)
needs the additional small length and nonsquare hypotheses there.
For the remaining index $i$, poles of $A_k/A_i$ on a generic
fibre lead to $\lambda(L_j p_j-H)+(L_k p_k-H)=0$ in homogeneous
sphere coordinates. To use the
[enlarged torus](../proofs/word-extra-parameters.md#result),
first justify negligible outside prime support of $\lambda$
or account for its cost. The residue theorem does not supply
this hypothesis. Even with it, check the
[quadratic field of the ends](../proofs/window-units.md#split)
before splitting the curve. A square root of a new parameter
need not be available in the rational sequence field.
These steps remain open in general.

## Earlier results for particular families

Use the [frontier table](frontier.md) for the unconditional windows.
The [joint scan](../proofs/a1-pure-scan.md#result) supersedes the
[earlier check through $e=18$](../proofs/a1-balanced-windows.md#pure)
for balanced pure equal prefixes.

| Family | Last proved result | Proof entry point |
|---|---|---|
| First JS contact wall | Finite under (V), including failure of `(2S)` | [Above $2g$](../proofs/a1-js-deep.md#result) and [at or below $2g$](../proofs/a1-js-exclusion.md#equal) for $n_3$ |
| Balanced pure equal prefixes | Finite under (V) for all three depth cases. Unconditional on the prescribed rays in the strict range | [Positive differences](../proofs/a1-pure-large.md#result), [zero displacements](../proofs/a1-pure-finite.md#result) |
| First JS shells with $b_2=10^\nu$ | Finite under (V) on both shells for $n_3\le2g$ and on radius for $k\ge5.947g$ | [Curvature](../proofs/a1-curvature-crossing.md#result), [Wronskian](../proofs/a1-js-wronskian.md#finish), [depths](../proofs/a1-js-high.md#result), [area](../proofs/a1-js-surface.md#result) |
| Odd one-digit DD | Finite under (V) if the common divisor has prime factors in a fixed finite set | [Radical bound](../proofs/dd-radical.md#result) and [complementary estimate](../proofs/dd-common-growth.md#result) |

The proposed next steps below are open. The notation is local to
each section.

<a id="dd"></a>

## DD with a moving common divisor

Use [the conic notation](../proofs/dd-moving-divisor.md#result).
Take $t=m_2$, $n=n_3>1$, $B=b_1$, $b=b_2$, $c=b_3$,
$D=\gcd(B,b)$ and $K$ the decimal torus field. Keep
$w=v_2(5(10^t B+b)+c)$. This includes $c=5$ and the high
depths $w=2n-2$ and $w\ge2n$. The projective numerator point
is algebraic over $K(B,b)$. Split by the transcendence degree
of $K(B,b)$ over $K$.

* **Zero.** [Laurent reduction](../proofs/dd-moving-divisor.md#laurent)
  gives $n=o(t)$ and [the depth estimate](../proofs/dd-common-moving.md#depth)
  gives $w=o(t)$. Algebraicity of $D$ alone
  [suffices](../proofs/dd-moving-surface.md#result) to reach this case.
  The [leading coefficient obstruction](../proofs/dd-odd-one-parameter.md#result)
  leaves just one polynomial parameter and a positive rational limit
  of $k_{12}/t$. The [two crossings](../proofs/dd-moving-crossings.md#result)
  require $k_{12}\le\kappa(t+1)$ with $\kappa=\lim k_{12}/t$.
  If $\nu_1(D)<-1$ for the normalized polynomial gcd,
  the [exact indices](../proofs/dd-moving-indices.md#result)
  and [binomial divisor test](../proofs/dd-moving-gap.md#result)
  give $\kappa\le7/29$ or $\kappa=1/3$. The
  [two signs of the sphere](../proofs/dd-moving-endpoint.md#result)
  exclude all four endpoint ratios since $h=1$ here.
  The [disc argument](../proofs/dd-moving-discs.md#result)
  fixes $\lim(\log_{10}D)/m_2=(1+\kappa)/2$ for all slopes
  in this order. In the unpaired case the
  [overlap condition](../proofs/dd-moving-unpaired.md#result)
  and [half-degree term](../proofs/dd-moving-half-degree.md#degree)
  force a gap in the residue polynomial, contradicting
  [the power sums of its roots](../proofs/dd-moving-half-degree.md#power).
  In the paired rows $(s_3,\kappa)=(3,1/20),(3,1/44)$
  of [the list](../proofs/dd-moving-list.md#result) the
  [intermediate binomial](../proofs/dd-moving-intermediate.md#result)
  determines the reductions of the two sign factors.
  The [outer coefficient comparison](../proofs/dd-moving-final-pair.md#eighth)
  would make $18/5$ or $32/11$ an integer. Thus the entire
  order $\nu_1(D)<-1$ is excluded.
  The [cubic at a root of the gcd](../proofs/dd-moving-cubic.md#result)
  and [depth interval](../proofs/dd-moving-depths.md#result)
  apply also at higher positive heights in this order.
  In the [opposite order](../proofs/dd-moving-last-disc.md#result)
  the last passage through one excludes $\nu_\alpha(G)<0$
  for every positive slope. For $q_A\ge q_I$,
  $\nu_\alpha(G)\ge0$ the [outer root descent](../proofs/dd-moving-descent.md#result)
  forces common initial roots of $D$ and $g$ when
  $q<\alpha$, $\nu_q(G)\le-1$ and $\nu_q(L)<-1$.
  At a [crossing](../proofs/dd-moving-outer-touch.md#strict)
  $\nu_\sigma(G)=-1$, $\nu_\sigma(L)<-1$, the polynomial $g$
  must have multiple least terms. For $h=1$ let $\beta$
  be the zero of $\nu_q(TLA)$. In the
  [open interval case](../proofs/dd-moving-middle.md#result)
  $\alpha<\beta<1$ the sum of the extreme least indices
  of $D$ at $\alpha$ is at most $m$ and $\nu_\alpha(G)=0$.
  The [orders at every outer root](../proofs/dd-moving-outer-orders.md#orders)
  are nondecreasing from $Y$ to $D$ to $g$. This forces
  $\nu_\sigma(L)=-1$ at the unique $\sigma$ with $\nu_\sigma(G)=-1$.
  The [two slope bounds](../proofs/dd-moving-strict-slope.md#bounds)
  and [half slope exclusion](../proofs/dd-moving-strict-slope.md#half)
  require $\kappa>1/2$ and $-1<\nu_1(D)<0$.
  The [cancellation at the outer equality](../proofs/dd-moving-cancellation.md#result)
  gives $g'=S^m I'$ and $f'=A'$ at $\sigma$ in the scaled variable.
  The [slope sum](../proofs/dd-moving-cancellation.md#leaving)
  requires a root with $d_0\le g_0<d_0+y_0$ strictly between
  $\sigma$ and $\alpha$. The first change of slope has a
  square condition on the reduction of $F$.
  The [finite checks](../checks/dd/moving_descent.py) include
  the simultaneous equalities on a translated disc.
  The [coincidence calculation](../proofs/dd-moving-coincidence.md#result)
  excludes $\alpha=\beta<1$. It forces $m=d$ before the
  [coefficient of degree $3d/2$](../proofs/dd-moving-coincidence-gap.md#half)
  gives a contradiction. The [checks](../checks/dd/coincidence.py)
  recover the second numerator from the word and verify the
  coefficient comparison for both signs.
  For every $\alpha<1$ the [higher crossing](../proofs/dd-moving-high.md#result)
  forces $-1<\nu_1(D)<0$. The same interior root condition
  holds if $\nu_\alpha(G)=0$, even if $\beta\ge1$.
  In this alternative the [two ranges at one](../proofs/dd-moving-unit-parity.md#result)
  force $m_2+v_2(B)-v_2(b)$ even, hence $m_2$ even for odd
  one-digit tails.
  Otherwise $\beta>1$, $1/2\le\alpha<1$, $m<d$ and
  $\nu_q(G)=1+\nu_q(D)$ throughout $\alpha<q<1$.
  Both alternatives require [a square at the highest root](../proofs/dd-moving-high.md#root)
  in the variable of the residue field. The
  [degree checks](../checks/dd/high_crossing.py) cover both
  reductions at one. It remains to control these roots above
  one and the separate case $\alpha=1$.
* **One.** The [two conjugate ends](../proofs/dd-moving-ratio.md#result)
  give $\lim w/t<1$, hence $\lim n/t<1/2$ at the two high depths.
  The degree count concerns the original denominators. Adjoining
  $D$ need not preserve it. When it does, a
  [constant norm parameter](../proofs/dd-odd-one-parameter.md#constant)
  in the Laurent description again forces a single decimal parameter.
* **Two.** Start with [the sphere image](../proofs/dd-sphere-image.md#result),
  [the gap pairs](../proofs/dd-gap-independence.md#result) and
  [the two coordinate projections](../proofs/dd-axis-independence.md#result).
  For $U=10^{t+1}B/c$ and $V=10b/c$, the last proof gives an
  affine line as the normalized base of either pencil.
  A next test is to use $dU\wedge d(x/z)$ and $dV\wedge d(y/z)$
  against the torus volume. Nonvanishing follows from the coordinate
  projections. The unresolved calculation is the cost of the poles
  at $z=0$ relative to the local gains.

<a id="shells"></a>

## A1 on the first JS shells

Keep the [shell definitions](../proofs/a1-js-high.md#result) and
$\nu=k-g+s-1$. Separate the cases $b_2=10^\nu$ and $b_2>10^\nu$
before using the following two reductions.

* **Pure second denominator and $n_3\le2g$.**
  [The low-tail reduction](../proofs/a1-js-shells.md#result)
  and [exclusion of the fixed families](../proofs/a1-curvature-crossing.md#result)
  give finiteness under (V) on both first shells. The new square
  has order at least $2(2p+k')$. A [rational square with a gap](../proofs/a1-curvature-crossing.md#lemma)
  handles the strict crossing. At $v(Z)=0$ the last reduction
  cancels through degree $2a$ in the low-degree quotient.
  The [cubic coefficient](../proofs/a1-curvature-crossing.md#lift)
  excludes it. This leaves the ineffective exceptional set.
* **Pure second denominator and $n_3>2g$.** Put
  $d_p=v_p(b_3)-\nu$. Outside a finite set one needs
  $g<d_2\le m_3-2$ and $g<d_5<m_3$.
  In the [dependent case](../proofs/a1-js-high.md#circle)
  use (13) on the remaining nonreal curve. On radius in the
  independent case use [the signed forms](../proofs/a1-js-angles.md#bounds)
  and [the Wronskian](../proofs/a1-js-wronskian.md#cost).
  The next issue is the two conjugate boundary curves over
  $v=0$ when each meets $b=\infty$ only once.
* **Moving second denominator.** Restart from
  [JS3–JS5](../proofs/a1.md#a1-04). Writing $b_2=10^\nu+j$ with
  $j>0$ gives $`j<0.535\,10^{\nu-2k}`$ and $\nu>2k$.
  Keep the extra $10^{k+g+1}j$ in $U_2$. A possible next
  calculation is to bound the cost at primes shared by two
  denominators in the volume form of the three denominators.

<a id="pure"></a>

## A1 with two pure equal prefixes

Return to $b_1=b_2=10^e$, $b_3=10^{e+\delta}j$ and
$L=e+\mathrm{digits}(j)$ with $e\ge1$ and $(j,10)=1$.
The [finiteness theorem](../proofs/a1-pure-finite.md#result)
covers this whole family under (V). The remaining problem
even under that hypothesis is to exclude isolated lifts.
The [unconditional scan](../proofs/a1-pure-scan.md#result) covers
all depths through $e=21$ and every $e\le43$ with odd $e$
or $\delta\le g+1$.
At fixed $e,j,g,k$ a
[common plane](../proofs/a1-pure-plane.md#result) gives at most two
directions in total for $\delta\le g$. For odd $e$ the entire
balanced pure family takes $\tau(10^{e+1}+1)\operatorname{poly}(e)$
bit operations after factoring $10^{e+1}+1$, with multiples
represented by intervals and a coprimality condition.
The [one-variable reduction](../proofs/a1-pure-torus.md#statement)
and [slope bounds](../proofs/a1-pure-norm.md#result) leave
$\delta\le g$ and $2g\ge L+\epsilon e$ for unbounded families
under (V). [Reflection](../proofs/a1-pure-reflection.md#result)
gives further parity restrictions when $e$ is even.

The [positive-difference theorem](../proofs/a1-pure-large.md#result)
gives finiteness for $\delta>g$ under (V), unconditionally
on prescribed polynomial rays in the stated strict range.
For $\delta\ge g+2$ the key step is the
[equality of four Gauss valuations](../proofs/a1-pure-large.md#equal).
The [choice of weight](../proofs/a1-pure-large.md#weight) then
prevents cancellation of the high coefficients of $PBx$ in
the word.

For $\delta\le g$ the [initial term](../proofs/a1-pure-bound.md#location)
and the [second sphere difference](../proofs/a1-pure-negative.md#result)
give $\ell/2<\gamma\le\ell<2$ with $\gamma=\lim g/e$
and $\ell=\lim L/e$. In particular $2Y<R$ for the
displacements from these slopes at $e+1$. The degree of $10^L$
in the polynomial parameter is even. When $L$ is even, the
[high coefficient of the first numerator](../proofs/a1-pure-negative.md#even)
also requires $R\ge0$ and $R+2Z_0\ge0$.

The [two weights at 5](../proofs/a1-pure-five.md#result) require
even $d=\deg_s 10^{e+1}$ and $R\ge0$. For even $e$ this combines
with reflection to give $g\le(1-\eta)e$ outside a finite set,
for some absolute $\eta>0$ under (V). The proof uses the
[zero weight obstruction](../proofs/a1-pure-zero-weight.md#result)
to choose the order of the two weights at odd degree. The
[last step](../proofs/a1-pure-five.md#pair) separates the
roots of two conjugate polynomials over the 5-adic field.

The [local degree test](../proofs/a1-pure-overlap.md#factor)
gives odd reduced denominator of $\ell$ for both parities of $e$.
Write $R=L-\ell(e+1)$ and $Z_0=k-\kappa(e+1)$.
The [displacement equality](../proofs/a1-pure-displacement-equality.md#result)
gives $2Z_0=\kappa R$. The strict case at a positive balanced
weight uses the [two copies at 5](../proofs/a1-pure-copies.md#result),
the [low dyadic indices](../proofs/a1-pure-second-equality.md#parity)
and [reflection at the two-term reduction](../proofs/a1-pure-second-reflection.md#roots).
At a nonpositive balanced weight the
[higher of the two conjugates](../proofs/a1-pure-displacement-equality.md#change)
has an impossible index. Finally the
[constant coefficient](../proofs/a1-pure-zero-pair.md#constant)
and [real comparison](../proofs/a1-pure-zero-pair.md#real) leave only
$R=Z_0=0$ with $l>d$, or $R=2$, $k=e+2$, $\kappa=1$.
The [half-weight reflection and evaluation at two fifths](../proofs/a1-pure-exact.md#result)
exclude the second possibility. Thus $L=\ell(e+1)$ and
$k=\kappa(e+1)$ exactly, and $\log j\gg e$ outside a finite set.
At these two zero displacements let $J$ be the reduction of
$j/j(0)$ in the variable $S$ with $M=S^d$ at 5. Put
$r=d/\gcd(d,l,p,\operatorname{supp}J)$, where $p=\deg Z$.
The [determinant at both ends](../proofs/a1-pure-residue.md#ends)
reduces the problem to a necessary conic test in degree $r$ or $2r$.
The [coefficient calculation](../proofs/a1-pure-residue-test.md#result)
gives $r>48$ and $r\mid\gcd(d,e+1)$ independently of the last step.

The [negative dyadic weight](../proofs/a1-pure-dyadic-ends.md#negative)
gives an upper bound on the degree of the first reduced numerator
for **every** $r$. The [conjugate factors](../proofs/a1-pure-dyadic-divisors.md#pair)
explain which part of the divisor must divide that numerator.
The [reversed word](../proofs/a1-pure-finite.md#reverse) has
only three possible positions for the leading term of the other
unknown, and the divisibility conditions exclude all three.

### Unequal decimal orders in the third denominator

Allow arbitrary $b_3$ with $b_1=b_2=10^e$. Under (V) put
$\delta_p=v_p(b_3)-e$ for $p=2,5$, $r=\delta_2-\delta_5$
and $L=m_3-\delta_2$. The [gap field and local comparisons](../proofs/a1-unbalanced-tail.md#result)
and the [upper-depth exclusion](../proofs/a1-unbalanced-high.md#result)
give $0<\delta_5<\delta_2<g$, $r=o(e)$ and $L=g+\delta_2$
outside a finite set.
On taking limiting slopes the [two different weights](../proofs/a1-unbalanced-five.md#result)
give $g/e\le3\ell/4+o(1)$ and $R_5=L+r-\ell(e+1)$ is an
even nonnegative integer bounded in a fixed reduction.
For $R_5>0$ one needs $5\mid e+1$. The [endpoint test](../proofs/a1-unbalanced-lower.md#result)
gives $1<\ell<2$ and $R_2=L-\ell(e+1)\ne0$. At $R_5=0$
the difference $r$ is odd. For [even positive $R_2$](../proofs/a1-unbalanced-positive.md#result)
one needs $Z_0=-R_2/2$ and $r>R_5/2$.
The [checks](../checks/a1/unbalanced_tail.py)
include both presentations of the word and the local alternatives.

**Norm correction.** For arguments relying on the former
leading-coefficient rule, use the [counterexample and gap condition](../proofs/window-dyadic-norm.md#gap).
Evenness of the leading exponent alone does not give the residue
of the coefficient. The [DD application](../proofs/dd-dyadic-gap.md#weights)
and [pure A1 comparison](../proofs/a1-pure-norm.md#comparison)
give the replacement arguments.
