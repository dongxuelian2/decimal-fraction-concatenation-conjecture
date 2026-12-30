# Three-Block Decimal Concatenation Exact Lift

Given three positive reduced fractions $r_i = a_i / b_i$ with $\gcd(a_i,b_i)=1$, $n_i = \mathrm{digits}(a_i)$, and $m_i = \mathrm{digits}(b_i)$, let $\alpha$ and $\beta$ be the base-10 concatenations of their numerators and denominators. We study the Exact Lift equation:

$$
\frac{\alpha}{\beta} = \frac{a_1 10^{n_2+n_3} + a_2 10^{n_3} + a_3}{b_1 10^{m_2+m_3} + b_2 10^{m_3} + b_3} = \sqrt{\left(\frac{a_1}{b_1}\right)^2 + \left(\frac{a_2}{b_2}\right)^2 + \left(\frac{a_3}{b_3}\right)^2} =: \mathcal{R}.
$$

The global conjecture states that this equation has no solutions in positive reduced rationals. All candidates partition into three exceptional branches (**A2**, **DD**, **A1**), and progress concentrates on the surviving one-parameter ray $r=24$, with a finite exclusion through $E=2418705$ and an exact test for each remaining sign branch.

---

## Core Results

- **DD and A1** have no lifts for $m_2+m_3\le6$ or $(m_2,m_3)\in\{(2,5),(3,4),(4,3)\}$. This [joint exclusion](proofs/word-trailing-blocks.md#result) includes all $1\le b_2,b_3\le999$ and allows every first denominator and all numerator lengths.
- **Common and global reductions**: The normal-digit region ($s_3 \le 0, s_2+s_3 \le 0$), same-base and pure power-of-10 rays $(b \cdot 10^{e_1}, b \cdot 10^{e_2}, b \cdot 10^{e_3})$, forbidden modulo-9 classes, one-digit trailing denominator pairs ($1 \le b_2, b_3 \le 9$, including all three-single-digit triples), and uniform effective height bounds for fixed $(m_2, m_3)$ are closed.
- **Branch A2 and the $r=24$ core ray**: Only 13 first blocks $(b_1, a_1)$ survive. Odd tails satisfy $m_3 \le 6$ and $m_2 < 10^{294400}$. Denominators with 1-to-4-digit significands leave only the double-minus ray $r=24$, and every fixed significand $r$ has finitely many solutions. On $r=24$, exponents $3 \le E \le 2418705$ are empty. The [interval certificate](proofs/a2-ray24-gap.md#window-certificate) uses 42 centres to cover the extension beyond $225000$. The [dual counting test](proofs/a2-ray24-returns.md) gives a sufficient intersection bound for the remaining exponents. At each larger exponent there are at most two solutions. A Euclidean stopping rule and a reduced Gaussian basis each determine whether the first pair exists on a given branch. Large-gcd subsets ($q \ge z^{1-\varepsilon}$), arbitrary-degree curves of genus $\le 1$, explicit cubic relations, $\lvert c \rvert \le 4$ cubics, and multiplicative windows $[E_1, \frac{38}{37}E_1 - 4]$ are effectively closed. The [joint count on two marked lines](proofs/a2-ray24.md#joint-count) makes the ray decidable assuming Theorem A of the December 2026 Vojta preprint. The [quartic sieve](proofs/a2-ray24.md#quartic-sieve) rules out the lowest remaining curve shape with coefficient maximum at most 6 or absolute sum at most 32 for every exponent. The full exceptional set remains open.
- **DD** has [effective tail bounds](proofs/dd-effective-tail.md#result) $n_3-m_3<4S_{12}+2$ and $n_3<183S_{12}/25+7$ at every size. The [global asymptotic bound](proofs/dd-last-share.md#result) gives $\limsup n_3/S_{12}\le 6$ without an effective cutoff. Under (V) the [last gap ratios](proofs/word-last-gap-ratios.md#endpoint) give a strict inequality. For [odd one-digit tails](proofs/dd-odd-depth.md), both prefix factors constrain the high dyadic depths. The [slope bound](proofs/dd-odd-slope.md#statement) gives $`w\le(1/(4\log_{10}2)+o(1))m_2`$ when $\log\gcd(b_1,b_2)=o(m_2)$. In the [one-variable reduction](proofs/dd-odd-one-parameter.md#result), the [two sign factors](proofs/dd-moving-final-pair.md#result) now force $q_A\ge q_I$ and $\nu_\alpha(G)\ge0$. In the canonical window $t_2=1$, $\delta\le1/2$, the [finite test](proofs/dd-odd-windows.md#canonical) covers $S\le8$ alongside the asymptotic entropy and $Z\equiv3\bmod4$ results.
- **A1** has [no lifts with one-digit outer denominators](proofs/a1-outer-digits.md#result) for any middle length. It has explicit bounds on all six lengths given any two denominator lengths. The [outer bound](proofs/outer-effective.md#result) is $m_2<10^{2000(m_1+m_3)}$. For the first two lengths use [the effective bound](proofs/a1-effective-signs.md#result) $g<10^8 S$, $k<2g+10 S$ and $m_3\le g+6 S+3$ with $S=m_1+m_2$, allowing all three numerators to move. The [first JS boundaries](proofs/a1-boundary-depth.md#bounds) satisfy $g\ll r$ on the contact wall and $k\ll g$ on the radius shell. The two JS constants are ineffective. [Balanced denominators](proofs/a1-balanced-windows.md) admit smaller length bounds for $b\ge1$, with [stronger results for pure equal prefixes](proofs/a1-pure-depth.md) and a [finite exclusion](proofs/a1-pure-scan.md#result) for every depth when $1\le e\le21$, also through $e=43$ when $e$ is odd or $\delta\le g+1$. Under (V) [the entire balanced pure equal-prefix family](proofs/a1-pure-finite.md#result) has only finitely many lifts.

---

## Repository Map

| Path | Responsibility and Contents |
|---|---|
| [docs/dd-a1-handoff.md](docs/dd-a1-handoff.md) | DD and A1 proof dependencies, open cases and starting points for further work |
| [proofs/word-trailing-blocks.md](proofs/word-trailing-blocks.md) | Joint finite exclusion with [C++17 and GMP](checks/word/trailing_blocks.cpp) and a table of reproduction counts |
| [proofs/word-gap-divisors.md](proofs/word-gap-divisors.md) | Unconditional DD and A1 count with exponent $318M/389+o(M)$ including all multiples, with an [integer certificate](checks/word/gap_divisors.py) |
| [proofs/word-denominator-planes.md](proofs/word-denominator-planes.md) | Planes through the origin give $M/2+o(M)$ in the exponent for denominator triples and primitive numerator directions, with [small checks](checks/word/denominator_planes.py) |
| [proofs/word-integral-count.md](proofs/word-integral-count.md) | Determinant and gap estimates for counting multiples, with [integer certificates](checks/word/integral_count.py) |
| [proofs/word-quotient-count.md](proofs/word-quotient-count.md) | Eliminating two shared factors from a count with one private factor fixed |
| [proofs/word-gap-count.md](proofs/word-gap-count.md) | Lattice planes through the integral difference between the radius and a coordinate |
| [proofs/word-sextic-count.md](proofs/word-sextic-count.md) | Denominator directions for given numerators by complementary minors and a local determinant estimate |
| [proofs/word-line-search.md](proofs/word-line-search.md) | DD and A1 line test with an explicit threshold and a [fixed-length search](checks/word/line_search.py) |
| [proofs/dd-moving-descent.md](proofs/dd-moving-descent.md) | DD root overlap by descent, [outer crossing](proofs/dd-moving-outer-touch.md), [intermediate weight](proofs/dd-moving-middle.md) and [checks](checks/dd/moving_descent.py) |
| [proofs/word-last-gap-ratios.md](proofs/word-last-gap-ratios.md) | Prime support of two last gap ratios in either prefix order for DD and A1 under (V) |
| [proofs/word-square-values.md](proofs/word-square-values.md) | Monomial inequality for square values under (V) and the necessary singularity of a branch divisor |
| [proofs/word-quartic-vertices.md](proofs/word-quartic-vertices.md) | The first vertex of a quartic double cover and the two missing points over a ratio |
| [proofs/word-quartic-equations.md](proofs/word-quartic-equations.md) | Reduction to one quartic with $L_2=1$ under (V) for sublinear excesses |
| [proofs/word-quartic-plane.md](proofs/word-quartic-plane.md) | Excluding that equation by the degree and base points of the map to the sphere |
| [proofs/word-newton-area.md](proofs/word-newton-area.md) | A degree-independent bound on Newton polygon area from the square-value inequality |
| [proofs/word-branch-triangles.md](proofs/word-branch-triangles.md) | Under (V) with sublinear excesses, a double cover requires a triple point on the torus or a triple edge root |
| [proofs/word-branch-jets.md](proofs/word-branch-jets.md) | Local test after blowing up a triple point and the directions actually used at infinity, 2 and 5 |
| [proofs/word-branch-pencil.md](proofs/word-branch-pencil.md) | Under (V) with sublinear excesses, exclude quadratic covers with $J_1,J_3>0$, $E_1=E_2$ and simple or absent contacts at the active sides by [projecting through an edge root](proofs/word-branch-axes.md) |
| [proofs/word-branch-contacts.md](proofs/word-branch-contacts.md) | Double contacts at the three sides, [triangles](proofs/word-branch-conic.md), [parallelograms](proofs/word-branch-parallelograms.md) and [algebra checks](checks/word/branch_area.py) |
| [docs/frontier.md](docs/frontier.md) | Three-tier open frontier map, six proven $r=24$ barriers, and paper outline |
| [proofs/common.md](proofs/common.md) | Carrier partition, integer sphere recovery, prime-power complement divisibility, Gaussian norm, and height bounds |
| [proofs/a2-reduction.md](proofs/a2-reduction.md) | A2 13 first blocks, odd-tail effective bound $m_2 < 10^{100000+32400 m_3}$, even-tail 2/5-adic split, and smooth closure |
| [proofs/a2-special-denominators.md](proofs/a2-special-denominators.md) | Reductions for $b_2 = r \cdot 10^t$, bidirectional recovery for $r=24$, and fixed-head 19D Subspace finiteness |
| [proofs/a2-ray24.md](proofs/a2-ray24.md) | First-pair tests, six-dimensional reduction, polynomial avoidance and the $E \le 2418705$ certificate |
| [proofs/a2-deep-even.md](proofs/a2-deep-even.md) | A2 deep-even local geometry, $q/f$-height collapse, minus-sign quartic $\mathcal{H}_4$, and fixed-3/shared-7 lifts |
| [proofs/outer-effective.md](proofs/outer-effective.md) | Explicit bounds for the middle length using a [quadratic factorization](proofs/word-quadratic-power.md), a [square root expansion](proofs/word-square-expansion.md) and [checks](checks/word/outer_effective.py) |
| [proofs/dd-effective-tail.md](proofs/dd-effective-tail.md) | Finite DD bounds from the integer gap and a dyadic quotient, with [exact checks](checks/dd/effective_tail.py) |
| [proofs/dd-last-share.md](proofs/dd-last-share.md) | Global DD length bound from the last denominator share and two divisibilities on the sphere |
| [proofs/dd.md](proofs/dd.md) | DD gap/surplus system, upper-cone exclusions, canonical Schmidt frontier, and asymptotic theorems |
| [proofs/a1.md](proofs/a1.md) | A1 rational-contact equation, four-layer partition, JS stability proof, and balanced/equal-prefix exclusions |
| [proofs/dd-odd-depth.md](proofs/dd-odd-depth.md) | DD complementary divisibilities, the tail 5 and prime powers of both prefix factors |
| [proofs/dd-first-factor.md](proofs/dd-first-factor.md) | Removing the surplus from the bound on the first prefix factor |
| [proofs/dd-odd-slope.md](proofs/dd-odd-slope.md) | DD joint asymptotic bound at 2 and 5 |
| [proofs/dd-slope-directions.md](proofs/dd-slope-directions.md) | Unconditional restrictions on limiting directions and rational strips for odd DD tails |
| [proofs/dd-moving-divisor.md](proofs/dd-moving-divisor.md) | Algebraicity of the projective numerator point under (V) for arbitrary common divisor |
| [proofs/dd-sphere-image.md](proofs/dd-sphere-image.md) | Independence of the sphere coordinates and a joint estimate at both finite places |
| [proofs/dd-radical.md](proofs/dd-radical.md) | A uniform bound in terms of the distinct prime factors of the common divisor away from 2 and 5 |
| [proofs/dd-axis-independence.md](proofs/dd-axis-independence.md) | Independence of the first two numerator ratios from their own denominators |
| [proofs/dd-gap-independence.md](proofs/dd-gap-independence.md) | Independence of the two pairs of signed gaps over the opposite denominator |
| [proofs/dd-gap-projection.md](proofs/dd-gap-projection.md) | Transcendence of both scaled gaps for independent odd denominators |
| [proofs/dd-moving-ratio.md](proofs/dd-moving-ratio.md) | The strict depth bound with only the two original denominators counted |
| [proofs/dd-moving-surface.md](proofs/dd-moving-surface.md) | A log surface argument reducing algebraicity of both DD denominators to that of their common divisor |
| [proofs/dd-odd-one-parameter.md](proofs/dd-odd-one-parameter.md) | A rational slope and a single decimal parameter for algebraic odd DD prefixes under (V) |
| [proofs/dd-moving-crossings.md](proofs/dd-moving-crossings.md) | A DD displacement bound with moving common divisor and a one-third slope in one crossing order |
| [proofs/dd-moving-roots.md](proofs/dd-moving-roots.md) | Four necessary length ratios at the one-third endpoint |
| [proofs/dd-moving-indices.md](proofs/dd-moving-indices.md) | The exact first indices and a root evaluation inequality for the polynomial common divisor |
| [proofs/dd-binomial-gap.md](proofs/dd-binomial-gap.md) | A binomial divisibility lemma over the two-element field with an exceptional family |
| [proofs/dd-moving-gap.md](proofs/dd-moving-gap.md) | Exclusion of $7/29<\kappa<1/3$ in the same crossing order |
| [proofs/dd-moving-discs.md](proofs/dd-moving-discs.md) | Exact degree of the DD common divisor at every slope in this order |
| [proofs/dd-moving-pairs.md](proofs/dd-moving-pairs.md) | The last digit excess and an extra binomial from the paired roots |
| [proofs/dd-moving-list.md](proofs/dd-moving-list.md) | Three possible slopes at the paired second crossing and a binomial condition in the other case |
| [proofs/dd-moving-cubic.md](proofs/dd-moving-cubic.md) | Root depth bounds for both second crossings, forcing odd $h$ and $\ell\ge2h$ |
| [proofs/dd-moving-depths.md](proofs/dd-moving-depths.md) | A lower bound on each root depth and two values of $\ell$ per count of roots of depth one |
| [proofs/dd-moving-endpoint.md](proofs/dd-moving-endpoint.md) | Exclusion of all four one-third ratios when $q_I>q_A$ and $h=1$ |
| [proofs/dd-moving-unpaired.md](proofs/dd-moving-unpaired.md) | A common factor in the unpaired binomial and nonintegral weight when $h=1$ |
| [proofs/dd-moving-half-degree.md](proofs/dd-moving-half-degree.md) | Power sums exclude the entire unpaired case at $h=1$ under the polynomial reduction |
| [proofs/dd-moving-intermediate.md](proofs/dd-moving-intermediate.md) | Sign assignments, extra poles and the exact binomial at the intermediate weight in the two paired cases |
| [proofs/dd-moving-final-pair.md](proofs/dd-moving-final-pair.md) | Two coefficient comparisons exclude both remaining paired slopes, giving $q_A\ge q_I$ and $\nu_\alpha(G)\ge0$ at $h=1$ under the reduction |
| [proofs/dd-moving-negative.md](proofs/dd-moving-negative.md) | The opposite crossing order with negative initial valuation of the second fraction |
| [proofs/dd-moving-last-disc.md](proofs/dd-moving-last-disc.md) | Exclusion of this negative case at all slopes by comparing multiplicities on a translated disc |
| [proofs/dd-common-moving.md](proofs/dd-common-moving.md) | Leading coefficients on relative curves and a strict depth bound for moving DD denominators |
| [proofs/dd-common-growth.md](proofs/dd-common-growth.md) | The complementary bound for large common divisors and two unconditional ranges at fixed prefix ratio |
| [proofs/dd-dyadic-gap.md](proofs/dd-dyadic-gap.md) | Both signs of the polynomial sphere at every dyadic depth, finite strips and $m_2\ll\log(2D)$ under (V) with a moving cofactor |
| [proofs/dd-two-weights.md](proofs/dd-two-weights.md) | Two dyadic weights on the polynomial sphere, both prefix orders, and the bound $m_2\ll\log(2DU)$ for $w\ge2$ under (V) |
| [proofs/dd-odd-descent.md](proofs/dd-odd-descent.md) | Reflection of the sphere, exclusion of square constants, and bounds on the prefix ratio at high depth |
| [proofs/dd-power-test.md](proofs/dd-power-test.md) | Two binomial tests, displacement on a ray, and a conditional bound on the last length at arbitrary dyadic depth |
| [proofs/dd-odd-torus.md](proofs/dd-odd-torus.md) | Conditional reduction for small common divisors and finiteness of the tail-5 progression |
| [proofs/dd-odd-windows.md](proofs/dd-odd-windows.md) | DD dyadic factors, finite exclusions and a canonical calculation |
| [proofs/a1-two-denominators.md](proofs/a1-two-denominators.md) | General A1 finiteness for fixed prefix denominators |
| [proofs/a1-boundary-depth.md](proofs/a1-boundary-depth.md) | A1 relative bounds on the three first JS boundaries |
| [proofs/a1-contact-windows.md](proofs/a1-contact-windows.md) | A1 contact wall, radius and curvature inequalities and finite checks |
| [proofs/a1-balanced-windows.md](proofs/a1-balanced-windows.md) | A1 effective length bounds and pure equal prefixes |
| [proofs/a1-pure-depth.md](proofs/a1-pure-depth.md) | Moving exponents and the two factors of the sphere when $\delta>g$ |
| [proofs/window-units.md](proofs/window-units.md) | Relative Laurent coordinates and reduction of the two missing points under (V) |
| [proofs/a1-shell-low.md](proofs/a1-shell-low.md) | Reduction to shallow first depths on both pure-second-block shells with $n_3\le2g$, $v_5(b_3)\ge\nu$ under (V) |
| [proofs/a1-shell-depth.md](proofs/a1-shell-depth.md) | Conditional finiteness on both first shells for exceptional tail depths with arbitrary first dyadic depth |
| [proofs/a1-js-deep.md](proofs/a1-js-deep.md) | Finiteness on the deep first contact wall under (V) by logarithmic derivatives |
| [proofs/a1-js-wronskian.md](proofs/a1-js-wronskian.md) | A Wronskian at fixed first denominator and the improved radius slope |
| [proofs/a1-js-angles.md](proofs/a1-js-angles.md) | Shared prime contributions for the two signs on the first radius shell |
| [proofs/a1-js-surface.md](proofs/a1-js-surface.md) | Sphere coordinates on the two high JS shells and the lower range of the 5-adic depth |
| [proofs/a1-js-high.md](proofs/a1-js-high.md) | An affine conic and the exceptional depths on both first JS shells above twice the depth |
| [proofs/a1-js-shells.md](proofs/a1-js-shells.md) | A 5-adic cancellation and comparison of both finite places on the first two JS shells |
| [proofs/a1-js-exclusion.md](proofs/a1-js-exclusion.md) | Excluding every first-wall polynomial family and bounding the slopes on curvature |
| [proofs/a1-curvature-crossing.md](proofs/a1-curvature-crossing.md) | Excluding all shallow curvature families and conditional finiteness on both first JS shells with a pure second block and $n_3\le2g$ |
| [proofs/a1-js-rays.md](proofs/a1-js-rays.md) | Fixed polynomial families for all six blocks on the ordinary JS boundaries under (V), with a square obstruction and uniqueness for fixed signs |
| [proofs/a1-js-polynomial.md](proofs/a1-js-polynomial.md) | Fixed polynomial parametrizations and exclusion of nonreal ends on the ordinary JS boundaries under (V) |
| [proofs/a1-curvature.md](proofs/a1-curvature.md) | Conditional finiteness on both sides of the shallow first curvature shell for $k\ge g$ |
| [proofs/a1-wall-curve.md](proofs/a1-wall-curve.md) | Conditional exclusion of a split curve and two local bounds on the regular contact wall |
| [proofs/window-curve.md](proofs/window-curve.md) | Constant-term extraction on a relative curve with two missing points under (V) |
| [proofs/a1-wall-depth.md](proofs/a1-wall-depth.md) | Six-term endpoint estimate and conditional finiteness at high first-block depth on the wall with $n_3\le2g$ |
| [proofs/a1-js-torus.md](proofs/a1-js-torus.md) | Conditional finiteness for the near-beta contact wall and two shallow JS shells |
| [proofs/window-dyadic-root.md](proofs/window-dyadic-root.md) | A simple root excluding a Gaussian norm under every power substitution |
| [proofs/window-dyadic-norm.md](proofs/window-dyadic-norm.md) | A dyadic trace test for quadratic norms at rational weights |
| [proofs/window-torus.md](proofs/window-torus.md) | A differential test and a torus reduction conditional on the truncated height inequality (V) |
| [proofs/a1-pure-directions.md](proofs/a1-pure-directions.md) | Unconditional restrictions on simultaneous limiting directions with a prescribed divisor or cofactor |
| [proofs/a1-pure-rays.md](proofs/a1-pure-rays.md) | Unconditional conic approximation for affine length families with a prescribed divisor polynomial |
| [proofs/a1-pure-displacements.md](proofs/a1-pure-displacements.md) | Reflection at the degenerate conics for $\delta\ge g+2$ |
| [proofs/a1-pure-bound.md](proofs/a1-pure-bound.md) | The upper bound $\limsup g/e<2$ for pure equal prefixes under (V) |
| [proofs/a1-pure-negative.md](proofs/a1-pure-negative.md) | The sharper bound $\gamma\le\ell$ and the displacement inequality $2Y<R$ |
| [proofs/a1-pure-zero-weight.md](proofs/a1-pure-zero-weight.md) | Odd displacement for odd parameter degree, including even $e$ with $\gamma\ge1$ |
| [proofs/a1-pure-strict-crossing.md](proofs/a1-pure-strict-crossing.md) | The strict crossing at odd degree forces $e$ even and negative displacements of both $g$ and $k$ |
| [proofs/a1-pure-five.md](proofs/a1-pure-five.md) | Two weights at 5 exclude odd parameter degree and give a strict upper slope for even $e$ under (V) |
| [proofs/a1-pure-overlap.md](proofs/a1-pure-overlap.md) | Odd reduced denominator of $\ell$ for all $e$ and a factor of 5 required by the strict displacement inequality |
| [proofs/a1-pure-copies.md](proofs/a1-pure-copies.md) | Two copies of the initial polynomial at 5 and an upper bound on the displacement when the balanced weight is positive |
| [proofs/a1-pure-exact.md](proofs/a1-pure-exact.md) | Both displacements vanish by the [small-index calculation](proofs/a1-pure-second-equality.md), [reflection](proofs/a1-pure-second-reflection.md), [two conjugates](proofs/a1-pure-displacement-equality.md), [constant coefficient](proofs/a1-pure-zero-pair.md) and [checks](checks/a1/pure_equality.py) |
| [proofs/a1-pure-residue.md](proofs/a1-pure-residue.md) | A conic at 5 with [reduced degree greater than 48](proofs/a1-pure-residue-test.md) by [linear equations over the residue field](checks/a1/pure_residue.cpp) |
| [proofs/a1-pure-finite.md](proofs/a1-pure-finite.md) | Finiteness of the entire balanced pure equal-prefix family under (V) by [two dyadic endpoints](proofs/a1-pure-dyadic-ends.md) and [conjugate factors](proofs/a1-pure-dyadic-divisors.md) |
| [proofs/a1-pure-scan.md](proofs/a1-pure-scan.md) | [Common plane](proofs/a1-pure-plane.md) and [finite exclusion](checks/a1/pure_plane.py) through $e=21$, also through $e=43$ for odd $e$ or $\delta\le g+1$ |
| [proofs/a1-unbalanced-tail.md](proofs/a1-unbalanced-tail.md) | Equal powers of ten with arbitrary third denominator under (V), including [the upper-depth exclusion](proofs/a1-unbalanced-high.md) and [the separate displacement at 5](proofs/a1-unbalanced-five.md) |
| [proofs/a1-unbalanced-lower.md](proofs/a1-unbalanced-lower.md) | Exponential size of both factors, nonzero displacement at 2 and [the positive interval](proofs/a1-unbalanced-positive.md) |
| [proofs/window-even-valuation.md](proofs/window-even-valuation.md) | A unit gap and a sign test for Gaussian norms with even base valuations |
| [proofs/a1-pure-large.md](proofs/a1-pure-large.md) | Finiteness for every $\delta>g$ under (V) and unconditionally in the stated polynomial ray range |
| [proofs/a1-pure-first-crossing.md](proofs/a1-pure-first-crossing.md) | Even displacement and the first odd index at all larger depths |
| [proofs/a1-pure-upper-crossing.md](proofs/a1-pure-upper-crossing.md) | Lower bound on the divisor length for $\delta\ge g+2$ under (V) |
| [proofs/a1-pure-inert.md](proofs/a1-pure-inert.md) | Separation from the large-divisor endpoint and dyadic restrictions on the displacements |
| [proofs/a1-pure-binomial.md](proofs/a1-pure-binomial.md) | Exclusion of the first displacement using a binomial cofactor and a characteristic-two order constraint |
| [proofs/a1-pure-split.md](proofs/a1-pure-split.md) | Finiteness at $\delta=g+1$ from two dyadic weights and the split cyclotomic factors |
| [proofs/a1-pure-ordinary.md](proofs/a1-pure-ordinary.md) | Excluding all divisors defined over the odd part of the decimal degree |
| [proofs/a1-pure-zero.md](proofs/a1-pure-zero.md) | Finiteness for even first depth one step above equal word depth |
| [proofs/a1-pure-next.md](proofs/a1-pure-next.md) | Gap at the short-divisor endpoint one step above equal depth, and the odd denominator of the divisor slope |
| [proofs/a1-pure-reflection.md](proofs/a1-pure-reflection.md) | Reflection of the three numerators and an odd-coefficient test for the limiting slopes |
| [proofs/a1-pure-norm.md](proofs/a1-pure-norm.md) | Real and dyadic comparison on pure A1 rays and conditional separation at equal word depth |
| [proofs/a1-pure-torus.md](proofs/a1-pure-torus.md) | Conditional finiteness for each fixed $g$ in the pure balanced family |
| [proofs/a1-moving-slope.md](proofs/a1-moving-slope.md) | The strict half-slope with moving $g$ |
| [proofs/a1-slope-directions.md](proofs/a1-slope-directions.md) | Unconditional finiteness in every fixed rational strip and finitely many positive limiting directions away from zero for bounded sign data |
| [proofs/a1-pure-slope.md](proofs/a1-pure-slope.md) | A strict half-slope bound at $g=0$ using the two factors of the sphere |
| [proofs/window-arithmetic.md](proofs/window-arithmetic.md) | Exact ternary quadratic enumeration for both branches |
| [proofs/a2-ray24-gap.md](proofs/a2-ray24-gap.md) | Exterior powers, successive minima and the interval certificate |
| [proofs/a2-ray24-minimal-frame.md](proofs/a2-ray24-minimal-frame.md) | Minimal dimension for positive formal contact gain and uniqueness of the six forms |
| [proofs/a2-ray24-intersection.md](proofs/a2-ray24-intersection.md) | Joint counting bounds, their rank restrictions and the remaining estimate |
| [checks/ray24/](checks/ray24/cayley_vojta.py) | Symbolic, quaternion, Bruhat, Cayley–Vojta, and C++/GMP 2D lattice audits for $r=24$ |
| [checks/a2/](checks/a2/rational_recovery.py) | Audits for special second denominators, Bugeaud exponent cycles, and quartic transport $\mathcal{H}_4$ |
| [checks/dd/canonical_asymptotics.py](checks/dd/canonical_asymptotics.py) | Shared-budget, two-sheet projection, and $Z \equiv 3 \pmod{4}$ audits for DD |
| [checks/a1/joint_surplus.py](checks/a1/joint_surplus.py) | Algebraic identities, parameter-grid regressions, and contact-wall audits for A1 |
| [checks/a1/curvature_crossing.py](checks/a1/curvature_crossing.py) | The two square expansions, degree comparisons and the cubic obstruction at 5 |

---

## Verification

The optional [marked-line audit](checks/ray24/joint_count.py) runs with `python3 checks/ray24/joint_count.py` in a SageMath Python environment. The [integer lemmas](checks/ray24/JointCount.lean) use Lean 4.36.0 with Mathlib on the import path.

The interval generators also require `cypari2` and `fpylll`. The quick coverage check reads the saved endpoints. The full run reconstructs six witnesses for each lattice. Run all three generators in the block below to cover the prefix, the next 34 centres and the final eight. The last generator also verifies the dual bound at its centres.

The following checks cover the contact and intersection arguments, including the algebra used in the conditional estimates. They do not verify the external preprints.

```bash
for check in angular angular_rank double_cover dual_returns fibre_bounds intersection \
    jet_flags joint_contacts kummer minima minimal_frame octic optimal_chains pencils \
    ramified_jets root_projection rotated_gram singular spectral_frame three_forms \
    variable_columns weighted_fibres; do
    python3 "checks/ray24/$check.py" || exit 1
done
```

The Python and lattice checks require Python 3.11+ (`sympy`, `gmpy2`) and `g++` with GMP C++ development headers (`gmpxx.h`) to compile [lattice_scan.cpp](checks/ray24/lattice_scan.cpp). Run from the repository root:

```bash
python3 checks/ray24/cayley_vojta.py
python3 checks/ray24/contact_subspace.py
python3 checks/ray24/marked_weights.py
python3 checks/ray24/six_frame.py
python3 checks/ray24/exterior_gap.py
python3 checks/ray24/check_windows.py      # Identities and coverage of the saved intervals
python3 research/ray24/prefix.py           # E=3..2000 and 82 interval centres
python3 research/ray24/run_windows.py      # Next 34 centres, through E=2037712
python3 research/ray24/three_sixteenths.py # Final eight, through E=2418705
python3 checks/ray24/quaternion_lifts.py
python3 checks/ray24/lattice_scan.py        # Audits 13 <= E <= 2000 and E=1285 boundary; pass --full for E <= 200000
g++ -std=c++17 -O3 -fopenmp checks/ray24/quartic_sieve.cpp -o /tmp/ray24-quartic
OMP_NUM_THREADS=12 /tmp/ray24-quartic      # All exponents, bounded quartic coefficients
python3 checks/ray24/first_pair.py          # E=200010..225000, optional cypari2 acceleration
python3 checks/ray24/lattice_scan.py --advance 100   # Advance the older individual scan from checks/ray24/scan_state.txt
python3 checks/a2/rational_recovery.py
python3 checks/a2/decimal_divisor.py
python3 checks/a2/decimal_rays.py
python3 checks/a2/quartic_transport.py
python3 checks/dd/canonical_asymptotics.py
python3 checks/dd/effective_tail.py
python3 checks/dd/moving_crossings.py
python3 checks/dd/endpoint_signs.py
python3 checks/dd/unpaired_overlap.py
python3 checks/a1/joint_surplus.py
python3 checks/a1/pure_displacements.py
python3 checks/a1/curvature_crossing.py
python3 checks/word/outer_effective.py
python3 checks/word_quartic.py
```
