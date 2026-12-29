# DD and A1. Equality at consecutive auxiliary degrees

<a id="result"></a>

## 1. The polygon forced on each component

Continue [the multiplicity argument](word-branch-multiplicity.md#cost)
in the remaining case
$$
                E_1=E_2,\qquad b=(j-1)T,\qquad j\ge1 .
$$
We have assumed there is no edge root of multiplicity at
least $\mu$. The largest torus multiplicity is $\mu\ge3$ at
a unique $F$-rational point $p$. Every geometric component
passes through $p$. For each component other than a possible
line $U=U(p)$, keep $M,I,K,h$ and $d=h-M>0$ from that proof.
Put $A=a/T$, $B=c/T$, so $A+B=1$ and $A,B>0$.

We prove that $M=jd$, $I=K=M$ and that the polygon $R$ is
contained in the polygon $R_*$ with vertices in cyclic order
$$
        (0,0),\quad (Bd,0),\quad(M,d),\quad(d,M),
                         \quad (0,Ad) .                       \tag{1}
$$
The two middle points coincide when $j=1$. All four points
other than the origin belong to $R$. The origin may be absent.

For the moment remove $u,v,w,G,E_1,E_2$ from the comparison,
that is, keep only the function
$$
        Z=(j-1)h+H_R(-(j-A),1)+H_R(1,-(j-B)) .
$$
We justify using $Z=jM$ below when the additional normal
vectors may be present. At index $j$ equality in
[(6)](word-branch-multiplicity.md#cost) gives $i_1=k_2=0$
since $a,c>0$. In particular, writing $k_1=\gamma$ and
$i_2=\zeta$,
$$
          (j-1)h+\gamma+\zeta=jM .                            \tag{2}
$$
The other terms in that comparison must vanish. In particular
$u=w=0$, and
$$
       (G+E_1)(\gamma+\zeta)=0,\qquad
                         v(\gamma+\zeta-h_0)=0 .              \tag{3}
$$

<a id="two"></a>

## 2. Both supporting lines

Suppose $j\ge2$. Apply the same comparison at index $j-1$,
writing $b/T=(j-2)+1$. The calculation (6) is valid also
at this endpoint. Use tildes for the two new maximizing
points. Now the first line there is
$$
                T d-c\widetilde i_1-a\widetilde k_2\ge0 .
$$
Thus $\widetilde i_1=\widetilde k_2=d$. In (5) of the
previous argument this forces $I=K=M$ and gives precisely
the points $(d,M),(M,d)$. For example, the point with
$k=K$ has $i\le h-K\le d$, and a maximizer of $k-(j-1)i$
with $i=d$ can only tie it if $K=M$ and $k=M$.

We have $M\ge d$ since $h\le I+K$. If $M=d$, both new
maximizing points are $(M,M)$. Their contributions to
the two support functions in the auxiliary intersection
would sum to $2(2-j)M$. Adding $(j-2)h$ gives zero, below
the required $(j-1)M$. Thus $M>d$.

At the two new points the last two lines of (6) must again
vanish. Since $\widetilde k_1+\widetilde i_2=2M$ and
$h_0\le M$, this gives $v=G=E_1=E_2=0$. Thus $Z=jM$,
and both sets of maximizing points must give the very same
two support values in $Z$. We find
$$
              \gamma=M-(j-A)d,\qquad \zeta=M-(j-B)d .
$$
Equation (2) gives $M=jd$, hence $\gamma=Ad,\ \zeta=Bd$.
The two supporting lines, $i+k\le h$ and the coordinate
axes now give exactly (1).

For $j=1$ we have $\gamma+\zeta=M>0$, so (3) gives
$G=E_1=E_2=v=0$ using $h_0\le\min(\gamma,\zeta)$.
The support bounds give
$$
             \gamma\ge K-BI,\qquad \zeta\ge I-AK .
$$
Adding yields $M\ge AI+BK\ge M$, forcing $I=K=M$ and
both inequalities to be equalities. Since $A,B>0$ the
point $(M,M)$ must occur. This gives $d=M$ and (1)
in this case as well.

<a id="squares"></a>

## 3. Squares on the two sides of (1)

We first explain why at $V_1,V_3$ the initial homogeneous
forms of the original branch equation are negative squares.
We have equality in
[the mixed bound](word-branch-multiplicity.md#point)
at tensor power $\mu$. If at either vertex the ordinary
exceptional valuation had no extension of ramification
index one centred on the open graph, we could strictly
decrease the cost there. This is the
[exceptional valuation saving](word-square-values.md#sharper)
with the following detail when the vertex multiplicity
$v_i$ itself is large.

The original cost at a double depth $t$ is $(v_i+\mu)t$.
After removing the term of order $v_i t$, the exceptional
direction has a leading polynomial of nonzero root
multiplicities at most $\mu-1$ by hypothesis. Thus the
logarithmic derivative estimate there is
$\nu(f_{\rm chart})\le v_i t+(\mu-1)k$ at the ordinary
direction, with $k=1+\operatorname{ord}\eta$ in the notation
of the square-value proof. Indeed differentiate in the
unit ratio at fixed transverse coordinate up to $\mu-1$
times. At $t=1$ we have $k\ge1$ under the stated failure of
extension, so the cost drops by at least one. At $t\ge2$
even the old bound $v_i t+\mu$ saves at least one per
unit of depth. Since $a,c>0$ this contradicts equality.
The residue condition in that proof therefore gives the two
negative squares, including even $v_1,v_3$.

It follows that the maxima in the $x,z$ exponents of the
whole polynomial are even, since the original degree is even.
The inversion does not change widths. Each component in (1)
contributes the same width $M$ to both. A single factor
$U-U(p)$ would add one to only the first width, impossible.
No second copy is allowed by reducedness. Thus every
component is of the type (1).

On each coordinate axis in the $U,V$ chart every nonzero
root of the full normalized polynomial has even order.
Indeed these are the top $x$ and top $z$ faces before
inversion, with only monomial changes to their restrictions.

<a id="genus"></a>

## 4. A parity contradiction from the genus

Put $\alpha=Ad,\ \beta=Bd$ for the two positive integer
intercepts of one component and $g=\gcd(\alpha,\beta)$.
For the containing polygon $R_*$,
$$
      R_*^2=M^2,\qquad b(R_*)=M+2g .                          \tag{4}
$$
The first follows from $\alpha+\beta=d$ by summing the
determinants. For the second the two oblique sides next to
the axes have lattice length $g$ since $M=jd$. The remaining
lengths are $\alpha,\beta,M-d$.

Use a smooth common toric refinement as in the
[intersection calculation](word-branch-auxiliary.md#intersection),
keeping the affine chart at the origin. The irreducible
component defines a divisor of class $D_{R_*}$, with no
boundary component. Indeed its support contains every
vertex except possibly the origin, so on every side it
has a maximizing term. The cone at the origin is already
smooth, and a common refinement need not subdivide it,
since all polygons (1) are proportional. Thus omission
of the constant term merely allows the curve to pass
through that corner.

Blowing up $p$ and using adjunction, the arithmetic genus
of the strict transform equals
$$
         1+\frac{M^2-(M+2g)-M(M-1)}2=1-g .
$$
An integral projective curve has nonnegative arithmetic
genus, hence $g=1$. For two components the containing
polygons are proportional, so their intersection number
is $M_1M_2$ by (4). Blowing up $p$ consumes this entire
intersection number. In particular the components cannot
meet on the two axes, including the origin.

At most one component can pass through the origin. For a
component avoiding the origin, the two axis restrictions
have degrees $\alpha,\beta$ and nonzero constants. All their
roots are even in multiplicity by Section 3 and disjointness
from the other components. Thus both degrees are even,
contrary to $g=1$.

Only a single component through the origin could remain.
Its width $M$ is even by Section 3. On the top $x$ face the
term corresponding to $(0,\alpha)$ has $z$ exponent
$M-\alpha$. The negative square there forces this exponent
to be even. Likewise $M-\beta$ is even on the top $z$ face.
Again both intercepts are even. This proves the contradiction
and completes the [edge theorem](word-branch-multiplicity.md#result).

The [checks](../checks/word/branch_multiplicity.py) include
the auxiliary polynomials, the two support comparisons,
and the area and genus computations.
