# DD and A1. Keeping only the two amplification factors

<a id="result"></a>

## 1. The two words without positional parameters

Assume [(V)](window-torus.md#scope). Use the
[sequence field](window-torus.md#scale) of an unbounded sequence
of lifts, at scale $S=m_1+m_2$, with small field $F$. Write
$$
 \begin{gathered}
 Y=(T,U,1)=(10^{m_2+m_3},10^{m_3},1),\qquad
 X=(P,V,1)=(10^{n_2+n_3},10^{n_3},1),\\
 (L_1,L_2,L_3)=(P/T,V/U,1)=(L,N,1),\qquad K_0=F(L,N),\\
 A_i=Y_i b_i,\qquad C_i=X_i a_i,\qquad
 \beta=\sum A_i,\qquad\alpha=\sum C_i,\\
 \mathcal B=[A_1:A_2:A_3],\qquad
 \mathcal A=[C_1:C_2:C_3],\qquad
 w_i=\frac{\beta C_i}{\alpha L_i A_i},\qquad
 W=[w_1:w_2:w_3:1].
 \end{gathered}
$$
The sphere and word become
$$
       \sum w_i^2=1,\qquad \sum (L_i w_i-1)A_i=0,
       \qquad \mathcal A=[L_i w_i A_i]_{i=1}^3 .              \tag{1}
$$
In particular $T,U$ have disappeared. The field
$E_0=K_0(\mathcal A,\mathcal B,W)$ is **finite over each** of
$$
 \boxed{\quad K_0(\mathcal B),\quad K_0(\mathcal A),\quad
      K_0(W),\quad K_0(A_i/A_j,C_i/C_j)\quad(i\ne j).\quad}   \tag{2}
$$
Thus the joint transcendence degree over just the amplification
factors is at most two. In degree two, the two coordinates
in every displayed pair are independent. If both amplification
factors have height $o(S)$, all this holds over $F$ itself.

In addition, each of the following is equivalent to
$E_0/K_0$ being algebraic.

* The [shared integer](word-shares.md#result) $J$ is algebraic
  over $K_0$.
* One ratio $w_i/w_j$ with $i\ne j$ is algebraic over $K_0$.
* One ratio $(\beta C_i-\alpha A_i)/(\beta C_j-\alpha A_j)$
  with $i\ne j$ is algebraic over $K_0$.
* There is a relation $\sum e_i A_i=0$ with all three $e_i$
  nonzero and algebraic over $K_0$ in the sequence field.

The first assertion (2) persists on adjoining any further
parameters to all the fields in it. Its content is in **removing**
parameters. For example two ratios can become dependent upon
adjoining $T,U$. A proof over $K=K_0(T,U)$ alone would therefore
not give (2).

### The algebraic case

We record a descent used below. If $\mathcal B$ is algebraic
over $K_0$, then so is $E_0$. In A1 this is the
[gap field theorem](a1-gap-field.md#result). In DD first work
over $K$. By [specialization](word-specialization.md#one),
$m_3,n_3=o(S)$, the full decimal field has transcendence
degree one and $L$ has positive limiting exponent. Thus
$K/K_0$ is algebraic and the assertion follows. In particular
the same DD descent applies whenever both projective points
are algebraic over $K$.

This also proves the equivalences for $J$ and $w_i/w_j$ by
the [shared integer theorem](word-shares.md#result) and
[the fraction ratio criterion](word-fraction-ratio.md#criterion)
over $K$ in DD and their gap field versions in A1. We will
use the following consequence. For a nonzero Laurent
polynomial $P_0$ over $F$ in fixed divisions of the two
amplifications, if
$$
            \sum_{p\ne2,5,\ v_p(J)>v_p(P_0)}\log_{10}p=o(S),
                                                                  \tag{3}
$$
then $E_0$ is algebraic over $K_0$. The same references give
this by first enlarging to $K$ in DD.

<a id="scales"></a>

## 2. An independent choice of scales

We prove the first assertion of (2). Suppose that
$\mathcal B$ has transcendence degree one or two over $K_0$
and $\mathcal A$ is transcendental over $K_0(\mathcal B)$.
The numerator is then generic on the conic given by (1).
It is nonsingular since $L A_1>5\beta$, as in the
[plane calculation](word-conic.md#result).

We use a single auxiliary variable $t$ independent of
**the whole field** $E_0$. Given $\epsilon>0$ take
$$
                t=10^{\lfloor\gamma S\rfloor},
                  \qquad 0<\gamma<\epsilon .
$$
There is a choice transcendental over $E_0$. Indeed any
finite list with rationally independent $\gamma$'s gives
algebraically independent powers over $F$ by highest weights,
and $E_0$ has finite transcendence degree over $F$.
We may take the list longer than that degree.

Write $\nu_p=\lim v_p/S$ at $p=2,5$, and
$r=\lim m_1/S,\ s=\lim m_2/S,\ m=\lim m_3/S$.
Choose fixed nonnegative integers $d_1,d_2$ by rounding
$(s+m)/\gamma,m/\gamma$ down, using the next smaller
integer at a positive integral value. Set
$$
 Y'=(t^{d_1},t^{d_2},1),\qquad X'_i=L_iY'_i,\qquad
 h_i=Y_i/Y'_i,\qquad b'_i=h_i b_i,\quad a'_i=h_i a_i .
$$
Then $h_i$ are integral decimal powers along the ultrafilter,
and
$$
      0\le\delta_i=\nu_2(h_i)=\nu_5(h_i)\le\epsilon.
$$
The new projective points are obtained from $\mathcal B,\mathcal A$
by diagonal changes **over $K_0(t)$**. All their required
transcendence degrees are preserved. The two words and all
three fractions are unchanged. The new coefficients are
torus units, including when some have negative exponents.

The conic differential with the primed coefficients and
entries is therefore available over this torus. At a prime
outside 2 and 5 the four-line calculation and every outside
multiplicity are unchanged. In particular reduction there
suffices. At infinity, after setting aside $(b'_1)^2/a'_1$
as in [the conic estimate](word-conic.md#finish), the
coefficient is **exactly** the original
$$
         \frac{\beta}{b_1 b_2 b_3}\frac{a_2 a_3}{q_{a_1}},
 \qquad q=\alpha^2-\beta^2\sum (a_i/b_i)^2,
$$
since $q'_{a'_1}=q_{a_1}/h_1$. The factor set aside
cancels by the product formula as before. In particular
the left side of the limiting inequalities is still
$1+m+\rho$ with $\rho=\max(k-d,d)$,
$k=\lim(s_2+s_3)/S,\ d=\lim s_3/S$.

<a id="cost"></a>

## 3. Comparison at the decimal primes

For a fixed decimal prime put $e_i=\nu_p(b_i)$ and
$$
 H_i=\beta^2-\sum_{j\ne i}X_j^2 b_j^2,\qquad
 R_i=X_i\alpha-\beta^2 a_i/b_i^2 .
$$
We have $H'_i=H_i,\ R'_i=R_i/h_i$. In the notation of the
[three conic estimates](word-curve.md#cost), let $h'$ be
the best cost at this prime from the two pivots and the
cyclic expressions for the primed residue. The primed
numerators are integral, as required in the pivot argument.
The bounds become
$$
 \begin{aligned}
 h'&\le e_i+\tfrac12\nu_p(H_i)+\delta_i,\\
 h'&\le e_i+e_j+\tfrac12\nu_p(X_i X_j)
                           +(\delta_i+\delta_j)/2\quad(i\ne j),\\
 h'&\le \sum e_i-\nu_p(\beta)+\nu_p(R_i)
                           -\sum_{j\ne i}\nu_p(a_j).
 \end{aligned}                                                \tag{4}
$$
In the last line all scale factors cancel.

**Plane.** In the [mixed derivative](word-conic.md#finite)
use $b'_2/b'_1,b'_3/b'_1$. The gain for $H_i$ is at least
$$
       \tfrac12\big(\nu_p(H_i)-\nu_p(Y'_2 b'_2 b'_3)\big)
       =\tfrac12\big(\nu_p(H_i)-m-e_2-e_3\big).
$$
Hence the [final comparison](word-conic.md#finish) costs
at most $\epsilon$ more in units of $S$, giving
$1+m+\rho\le m+3/4+\epsilon$, impossible.

**Curve with an algebraic pair.** If $A_i/A_j$ is algebraic
over $K_0$, then $b'_i/b'_j$ is algebraic over $K_0(t)$
and $b_i/b_j$ is algebraic over $K$. The outside comparison
(5) of [the curve proof](word-curve.md#cost) applies to
the primed pair. Normalize by $b'_j$ and let the third
entry vary. For each term $D$ of $H_\ell$ grouped by
the power of that third entry the bound (7) there reads
$$
               h'-g'\le e_\ell+\delta_\ell+\tfrac12\nu_p(D).
$$
Indeed the term after normalization is $D/(b'_j)^2$,
and grouping commutes with the diagonal change because
the weighted entries agree. Here $g'$ is the gain by
changing the base differential. All right sides therefore
exceed the original bounds by at most $\epsilon$.
The Laurent orders and degree bounds for the actual
algebraic pair can be computed over $K$, independently
of the auxiliary torus. Consequently on letting $\epsilon$
decrease to zero we have precisely the necessary inequalities
contradicted in [the three pair cases](word-curve.md#pair).

**Curve with all three ratios varying.** The costs of
the three base parameters in (4) of the
[curve proof](word-curve.md#cost) are unchanged, since
only differences of denominator depths outside 2 and 5
occur. For the first two entries we can again change
the logarithmic parameter to
$$
         1+\frac{Y'_1 b'_1}{Y'_2 b'_2}
                  =\frac{10^{m_2}b_1+b_2}{b_2}.
$$
Thus the gain $\nu_p(10^{m_2}b_1+b_2)-\min(s+e_1,e_2)$
is unchanged when positive. In particular (8) and (12)
of [the numerical lemma](word-curve.md#numerical)
hold with $h'$ at the two primes. These two numbers are
bounded above independently of $\epsilon$ by the mixed
bounds (4), and below by the bound on their weighted
average and the two upper bounds. Take a convergent
subsequence as $\epsilon\downarrow0$. Its limits satisfy
all the hypotheses of that lemma by (4). The conclusion
(10) there and (8) force
$$
      \overline{\nu_p(b_i)}=\lim m_i/S\qquad(i=1,2,3),
$$
where the average uses weights $\log_{10}2,\log_{10}5$.
In particular $\log J=o(S)$, so (3) with $P_0=1$ gives
algebraicity, a contradiction.

Each auxiliary torus was fixed before applying (V) and
taking the sequence limits. No uniformity of (V) in the
choice of torus is needed. This proves finiteness over
$K_0(\mathcal B)$.

<a id="dual"></a>

## 4. The other projections

**Numerator.** Here one can dispense with auxiliary powers
even in the estimates. Use
$$
              S_i=C_i/L_i=Y_i a_i,\qquad
              \sum S_i/w_i=\alpha,\qquad
              \alpha=\sum L_i S_i .
$$
If the denominator is free over $K_0(\mathcal A)$,
the numerator point has dimension at most one by Section 3.
Use the [genus-four differential](word-dual-differential.md#outside)
with denominator coordinates $A_i$, numerator coordinates
$S_i$ and coefficient triples $(1,1,1),(L,N,1)$ in that
order. The open condition is the same outside 2 and 5.
In dimension one use any transcendental $S_i/S_j$ for
the base logarithmic parameter. The critical divisor
there involves exactly the $L_i$ in (1).

For evaluation keep the original primitive sphere
$p_i=q a_i/(J_a b_i),\ H=q\mathcal R/J_a$ with
$q=\operatorname{lcm}(b_1,b_2,b_3)$ and
$J_a=\gcd(a_1,a_2,a_3)$. Use $S_i/J_a$ for the numerator
representative. Then
$$
                  q(S_i/J_a)/p_i=Y_i b_i .
$$
Thus the entire [list of velocities](word-dual-differential.md#velocity)
and its real and decimal estimates are unchanged.
The extra $Y_\ell$ in the numerator of the differential
cancels by the product formula. The representative is
primitive outside 2 and 5, so the costs of the two
hyperplanes are still those of $a_i/J_a,a_j/J_a$
outside these primes. We obtain exactly (3) or (4) of
[the reverse calculation](word-dual.md#height), with
the varying indices now those of $S_i/S_j$. Its
[local estimates](word-dual.md#local) use the actual
integer blocks and the actual velocities. Its
[conclusion](word-dual.md#finish) uses only the existence
of a varying pair, considering first $1,3$ and then $2,3$
in the last case. This gives the contradiction.

**Sphere.** Use the [line argument](word-sphere.md#result)
with $G_i=L_i p_i-H$, denominator coordinates $A_i$
and numerator coordinates $C_i/L_i$. The simultaneous
zeros removed from the graph are still avoided outside
2 and 5. The order computations, counting of sections
and constant-coordinate argument use just (1) and the
amplification factors. At the step requiring a common
zero of a $p_i$ with $H$, the three reciprocal shares
are now $\beta/A_i$. If they are regular on the generic
open graph, [clearing vertical poles](word-fibre.md#affine)
gives (3) since their outside common denominator is $J$
away from 2 and 5. This gives the required contradiction
over $K_0$ as well. The constant-coordinate case uses
the finiteness over $K_0(\mathcal B)$ proved above.

**Matched pairs.** In dimension one use the criterion
for $w_i/w_j$ in Section 1. In dimension two the
[matched pair proof](word-pair-surface.md#result)
is already in the coordinates
$$
        \lambda=A_i/A_j,\qquad t=w_i/w_j,\qquad v=A_k/A_j.
$$
The three projections above give nonconstancy of
$\lambda,t,\lambda t$. Both the
[two-pole calculation](word-pair-surface.md#distinct)
and the [double-pole calculation](word-pair-tangent.md#result)
use only $L_i,L_j,L_k$ as parameters. In the
[exceptional graph](word-pair-rotation.md#result)
the functions $x,\lambda,z$ and both forms use just
these same parameters, with the volume of $K_0$.
The integer divisibility and length checks there are
at the actual rational sequence, so the original $X,Y$
are available for them. In particular an integer of
negligible logarithmic size lies in $F$ already.
This proves (2).

### The last two tests

Fixing the signed ratio fixes the projective point
$[(L_i p_i-H)A_i]_{i=1}^3$. The
[three regular functions](word-signed-ratio.md#regular)
are now $H/(L_i p_i-H)$. The curve and surface
obstructions there use only (1), the open condition
and the degree bound two just proved. They apply over
$K_0$ and give the signed ratio criterion.

Finally a linear relation as in Section 1 gives algebraicity
over $K$ by [the line theorem](word-lines.md#result).
In DD this suffices. In A1 represent $\mathcal B$ by a
primitive Laurent triple after fixed division of the
powers of $K$, separating the variables of $K_0$ from
the extra ones as in [the gap field proof](a1-gap-field.md#full).
The three coefficients of the relation depend only on
the former variables, after further fixed division if
needed. In the Laurent ring of the extra variables over
the field of the former, a common factor of any two
entries would divide the third. Thus their pairwise
gcds have zero width in every extra variable. Formula
(3) of that proof makes $J$ algebraic over $K_0$,
as required. The converses follow immediately from (1)
and, for the linear relation, the choice
$(A_3/A_1,A_3/A_2,-2)$.
