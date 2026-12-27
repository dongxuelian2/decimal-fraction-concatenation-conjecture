# DD and A1. The directions at the shared primes

<a id="result"></a>

## 1. Directions which cannot all be prescribed

Assume [(V)](window-torus.md#scope) and consider an unbounded
sequence with $S=m_1+m_2$ and $|s_2|+|s_3|=o(S)$.
Use [the weighted denominator terms](word-amplifications.md#result)
$A_i=Y_i b_i$ and put $b'_i=b_i/\gcd(b_1,b_2,b_3)$.

For each pair $j<k$ prescribe a nonzero polynomial
$P_{jk}\in F[T]$, with $F$ the small field. For every prime
$p\ne2,5$ dividing $b'_j,b'_k$ the two depths agree, so
$A_j/A_k$ has a reduction in $\mathbb F_p^\times$. Count
the prime if this reduction **is not a root** of $P_{jk}$
modulo $p$. Primes with bad reduction of the coefficients
can be omitted. Then
$$
                   \boxed{\quad \sum_{\text{counted }p}
                                    \log_{10}p\gg S .\quad}    \tag{1}
$$
The statement uses limits along the
[sequence field](window-torus.md#scale). Equivalently, for
polynomials of bounded degrees and coefficient heights
$o(S)$, the ratio of the left side to $S$ cannot tend
to zero, even on a subsequence. For example the direction
may be required to avoid any bounded list of rational
numbers of small height and their negatives. A prime
counts only once, with no power in (1).

We also obtain a geometric conclusion independent of the
choice of the polynomials. Write $E=F(\mathcal B,W)$ for
the joint field, where $\mathcal B=[A_1:A_2:A_3]$.
For some $\{i,j,k\}=\{1,2,3\}$ the ordinary exceptional
valuation of the denominator plane at its $i$-th vertex
has an extension to $E$ with
$$
 \begin{gathered}
     v(A_j/A_i)=v(A_k/A_i)>0,\qquad
       \overline{A_j/A_k}\ \text{transcendental over }F,\\
     W=[p_1:p_2:p_3:H],\qquad \bar p_i=\bar H=0 .
 \end{gathered}                                               \tag{2}
$$
Bars are residues after local projective normalization.
In particular the residue field upstairs contains a square
root of $-1$. The extension in (2) has centre on the open
graph where simultaneous zeros of corresponding numerator
and denominator coordinates have been removed.

<a id="edges"></a>

## 2. Poles and integral residues

The denominator point is generic in the plane, and $E$ is
finite over its field by the
[small amplification theorem](word-small-amplifications.md#result).
Take a smooth projective resolution $X$ over $F$ of the joint
graph, keeping both words and $W$, all maps $A_j/A_k$ to
projective lines, and the same open condition as in (2).
Resolve the union of the coordinate divisors and the removed
loci to normal crossings. By [geometric rationality](word-rational-surface.md#result)
$X_{\bar F}$ is rational.

On $X$ use the nonzero form
$$
           \eta=d\log x\wedge d\log y,\qquad
                    x=A_1/A_3,\quad y=A_2/A_3 .
$$
Let $D$ be its reduced polar divisor. We use just the poles,
including any poles on the open graph. All are simple.
Work geometrically for the moment. Label a component $C$
by $n_C=(\operatorname{ord}_C x,\operatorname{ord}_C y)$.
At an intersection of two components $C,C'$ the iterated
residue in that order is
$$
                             \det(n_C,n_{C'}).               \tag{3}
$$
Indeed locally both functions are monomials in the two
parameters times units. Call an edge of the dual graph
active if (3) is nonzero, and let $\Gamma$ be the graph
with all the vertices but only the active edges.

There are active edges. A component dominating the line
$A_3=0$ exists by properness and dominance. At such a
component the residue of $\eta$ is, up to sign, the
nonzero order of $A_3$ in a unit chart times
$d\log(A_1/A_2)$ on the component. The ratio there is
nonconstant. Each of its poles gives an active edge at a
point mapping to $[1:0:0]$. Indeed a residue can have a
pole only where another polar component meets the first.
At every vertex the sum of the outgoing signed residues
(3) is zero by the residue theorem on the smooth curve.
Thus every vertex incident to an active edge is incident
to at least two such edges.

### Poles on the open graph

At the generic point of such a pole some denominator entry
vanishes. A single zero cannot give a pole. If only $A_i$
vanishes, the ratio of the other two restricts to $-1$ by
[the contact rule](word-incidence.md#open), and its logarithmic
differential in the residue is zero. Thus two entries $A_j,A_k$
vanish to equal order, $A_i$ is a unit and the restriction
of $A_j/A_k$ must be nonconstant by the same residue
calculation. The contact rule gives exactly the sphere
condition in (2). Such a valuation restricts to a positive
multiple of the ordinary exceptional order, since in the two
vanishing coordinates a nonzero homogeneous leading part
cannot cancel at transcendental ratio.

At any point of $D$ on the open graph, the pole components
therefore all map to the same vertex. If two meet, their
order vectors are proportional, so their edge is inactive.
For a single such component the inverse image on it of
the roots of the prescribed polynomial in its varying
ratio is a finite set.

<a id="cost"></a>

## 3. Paying for the marked points

Suppose the sum in (1) is $o(S)$. Let $\mathcal V$ be the
space of sections of $K_X+D$ whose iterated residues vanish
at all inactive edges. This is a linear condition over $F$,
since the set of such geometric nodes is Galois invariant.
We claim
$$
                         \dim\mathcal V=1 .                   \tag{4}
$$

Blow up the inactive nodes and the finitely many marked
smooth points of $D$ from Section 2, taking full Galois
orbits. Write $D'$ for the full reduced inverse image of
$D$. Every form in $\mathcal V$ pulls back to a log form
whose log divisor has coefficient at least one along each
new exceptional divisor. Indeed at a smooth point the
Jacobian zero cancels the one possible pole, so the pulled
back form is regular at the generic exceptional point.
At a node write the form as
$f\,du/u\wedge dv/v$. The iterated residue condition says
$f$ vanishes at the point, giving the same conclusion.

At good primes outside 2 and 5 meeting $D$, the sequence
reduces in the open graph by reducedness. If the prime is
not counted in (1), its centre on $X$ is one of the points
just blown up. In fact the two corresponding denominator
orders are positive after removing the common minimum,
and their ratio is a unit. The maps to the ratio lines
give exactly its reduction. At a node we use inactivity,
and elsewhere the polynomial condition. These assertions
spread out after shrinking the small coefficient base,
since they involve finitely many closed loci, maps and
inclusions. The primes lost have total log weight $o(S)$
as in the [open graph argument](word-fibre.md#models).

Thus for every nonzero section under consideration the
exceptional zeros of its log divisor pay the truncated
outside count of $D'$, up to $o(S)$. More explicitly,
subtract from the log divisor the sum of the new exceptional
divisors. The resulting divisor is effective. The height
of the sum subtracted is at least the truncated count
minus $o(S)$, by the preceding paragraph. Apply (V) on
the blown-up model with $D'$, using the
[small-base argument](window-torus.md#volume). The
normalized height of the log canonical system after this
fixed subtraction is zero. Two independent sections would
give a nonconstant ratio of height $o(S)$ by the height
inequality for a linear system. This is impossible over
$F$. Since $\eta\in\mathcal V$, this proves (4).

We will also need the local conclusion. At each of the
three distinguished places the log divisor of $\eta$ on
the original $X$ has negligible local height. Indeed the
same outside estimate leaves the **full** local contributions
there, including those of the exceptional divisors. Under
the blowups just used the new log divisor is the pullback
of the old one plus an effective divisor, by the two local
calculations. The [local test for the centre](word-rational-surface.md#valuation)
therefore still applies. For an additional component in a
local test, the truncated cost away from $D'$ is paid by
the added component itself. At primes meeting $D'$ the
count still costs only one. In particular a nontrivial
valuation among the three must have centre either the
generic point of a pole or an active node. A closed
point on just one pole is excluded by blowing it up as
in the local test. An inactive node is excluded by the
vanishing of its log coefficient.

The same argument applies without any hypothesis on (1)
if there is **no** pole on the open graph. In that case
the truncated outside count of $D$ is already negligible.

<a id="cycle"></a>

## 4. The cycle and its field of definition

We spell out what (4) implies geometrically. Since the
surface is geometrically rational, the residue map from
$H^0(K_X+D)$ to the sections of the dualizing sheaf of
$D$ is an isomorphism after base change, as in the
[boundary calculation](word-rational-surface.md#boundary).
On the normalization these sections are differentials
with at most simple poles at the branches of nodes, with
opposite residues at the two branches. Prescribing residues
with sum zero on each component is possible by Riemann–Roch
on that component. Inactive edges must have residue zero.
Consequently
$$
            \dim\mathcal V=\sum_{C\subset D_{\bar F}}g(C)
                                                   +b_1(\Gamma).
$$
Here $b_1$ is the number of independent cycles. Since
the active edges are nonempty and have no vertices of
valence one, (4) forces a single cycle of active edges,
with all components rational. There are no isolated pole
components either. Their residue would be a regular
differential on a rational curve and hence zero.

The Galois action on this cycle preserves its orientation.
Indeed orient each edge so that (3) is positive. The
sum-zero rule gives one incoming and one outgoing edge
at every vertex. The vectors in (3) come from functions
over $F$, so the signs are preserved. This also handles
a cycle consisting of two vertices with two distinct edges.
An automorphism fixing one vertex or one edge thus fixes
the entire cycle, **including its nodes**.

Let $\nu$ be any nontrivial one of our three valuations
and $\kappa(\nu)$ its residue field. The centre gives
a $\kappa(\nu)$-point of $X$ on the generic part of a
polar component or at an active node, by Section 3.
After embedding $\bar F$ into an algebraic closure of
$\kappa(\nu)$, every automorphism over $\kappa(\nu)$
therefore fixes one vertex or edge of the cycle. It
fixes them all. In particular the active node over
$[1:0:0]$ from Section 2 is defined over $\kappa(\nu)$.
Its image supplies a point of the sphere over that field
satisfying $L_1p_1=H$.

<a id="dyadic"></a>

## 5. The dyadic place

The valuation $\nu_2$ on $E$ is nontrivial. Otherwise the
orders of the first and third entries of each triple are
equal, giving
$$
        \nu_2(b_3)\ge s+m,\qquad \nu_2(a_3)\ge s+m,
        \qquad s=\lim m_2/S,\quad m=\lim m_3/S .
$$
Indeed the first positional powers in the two words have
the same normalized order $s+m$. We have $s+m>0$ by
[the complement bound](common.md#c04) for $b_1$, since
$m_2+m_3=o(S)$ would imply $m_1=o(S)$. This contradicts
reducedness of the last fraction.

In $\kappa(\nu_2)$, $L_1^2-1$ cannot be a sum of two
squares. If it were, lifting the two summands before
squaring would approximate this integer by two rational
squares with error of strictly positive normalized dyadic
order. But for rational $u,v$ an odd dyadic unit $u^2+v^2$
requires $\min(v_2(u),v_2(v))=0$ with exactly one unit,
by factoring out the smaller power of 2. Such a sum is
$1\bmod4$, whereas $L_1^2-1$ is $3\bmod4$ at every
evaluation. The same argument excludes a square root
of $-1$ in the residue field.

Thus the sphere point from Section 4 cannot exist.
If $H=0$ then $p_1=0$ and the other two coordinates
give a square root of $-1$. If $H\ne0$ then division
by $p_1^2$ expresses $L_1^2-1$ as a sum of two squares.
This proves (1). It also excludes the absence of poles
on the open graph by the last paragraph of Section 3.
Any such pole gives (2), as required.
