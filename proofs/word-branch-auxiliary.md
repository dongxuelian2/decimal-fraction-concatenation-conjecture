# DD and A1. Auxiliary curves through a point of the denominator torus

<a id="result"></a>

## 1. A lower bound at one point

Use the hypotheses of the [double-cover test](word-branch-triangles.md#result).
In particular the reduced polynomial $f$ is the branch equation,
the field of coefficients $F$ is ordered, and
$x=X/Y,\ z=Z/Y$. Use the variables
$$
                           U=1/x,\qquad V=1/z .
$$
For a Laurent polynomial remove a monomial to make the two
minimum exponents zero. For its polygon $R$ in these variables put
$$
 \begin{gathered}
      H_R(u,v)=\max_{(i,k)\in R}(ui+vk),\\
      I=\max i,\quad K=\max k,\quad h=\max(i+k),\quad
                               h_0=\min(i+k).
 \end{gathered}
$$
Fix an $F$-rational torus point $p$. For any geometric factor of
$f$, or product of such factors, write $q$ for the corresponding
polynomial in $U,V$ and $\mu$ for its multiplicity at $p$.

For **every integer $j\ge1$** we have
$$
    \boxed{\quad (j-1)h+H_R(-j,1)+H_R(1,-j)\ge j\mu .\quad}     \tag{1}
$$
In addition $I\ge\mu$, and $K\ge\mu$ unless $q$ contains
the line $U=U(p)$. The [mixed area comparison](word-branch-multiplicity.md#result)
uses (1) at two consecutive integers.

<a id="intersection"></a>

## 2. Polygon intersection numbers

Here are the intersection facts we use, including the case
of a polynomial supported in only part of the stated polygon.
For a lattice polygon $R$ of positive area let $R^2$ denote
its double area and $b(R)$ the sum of its lattice side lengths.
Its linear system on a smooth toric surface has
$$
         D_R^2=R^2,\qquad K_{\rm surf}\cdot D_R=-b(R).
$$
The intersection $D_R\cdot D_T$ is the sum of $H_R$ on the
outward primitive normals of $T$ with the side lengths as
weights. For a primitive segment $T$ the sum uses the two
opposite primitive normals with weights one.

To see these facts take a common smooth refinement of the
normal fans and the fan of the two projective lines in product.
One can insert each required ray by point blowups. In a smooth
cone, inserting the sum of the two generators and retaining
the cone containing the ray subtracts the smaller coordinate
of the ray from the larger until the primitive ray appears.
For each primitive outward normal $n$ in the refinement,
a monomial of exponent $u$ has order $-n\cdot u$ on the
corresponding boundary curve $B_n$. Thus
$D_R=\sum H_R(n)B_n$ allows the monomials in $R$.
At a corner the maximizing vertex is a local trivialization.
Along $B_n$ the two adjacent trivializations differ by the
character of the difference of the endpoints of the maximizing
face. Its degree is the lattice length of that face, zero
for a point. This gives the intersection formula.
The area identity follows by summing the signed areas from
the origin to the sides. The logarithmic volume has divisor
$-\sum B_n$, giving the canonical intersection.

An equation with exact polygon $R$ has no boundary component
in this system. For a curve with full
polygon $R$ of torus multiplicity $\mu$, every section of
$D_T$ of multiplicity $\nu$ at that point and without the
curve as a component must satisfy $D_R\cdot D_T\ge\mu\nu$.
This follows by blowing up the point and using nonnegative
intersection for distinct curves.

<a id="auxiliary"></a>

## 3. The auxiliary equation

First translate $p$ to $(1,1)$ by multiplying the variables
by constants in $F^\times$. Set
$$
 \begin{aligned}
       B_j(U,V)&=1-UV\sum_{a+b<j}(1-U)^a(1-V)^b,\\
       T_j&=\operatorname{conv}\{(0,0),(j,1),(1,j)\}.
 \end{aligned}                                                \tag{2}
$$
The sum has $a,b\ge0$. It is the expansion of $1/(UV)$
through degree $j-1$ at $(1,1)$, so $B_j$ has multiplicity
$j$ there. The three displayed exponents give its exact
polygon, with the last two coinciding for $j=1$.

This polynomial is geometrically irreducible. For $j=1$
this follows directly. For $j>1$ a decomposition would
express the triangle as a Minkowski sum, since the maximizing
forms of two factors multiply. Every side direction of a
summand must occur in the sum. A segment summand would
give two parallel sides, so any two nontrivial summands
would have to be triangles with the same three side normals.
Their positive integral side lengths cannot add to one on
the side from $(0,0)$ to $(1,j)$.

The branch curve cannot contain this auxiliary curve.
The primitive side from $(0,0)$ to $(1,j)$ has outer
normal $(-j,1)$. Hence its boundary intersection on the
smooth surface of Section 2 is a single $F$-rational point,
away from the corners, and the curve is smooth there by
intersection multiplicity one. There $U$ goes to zero and
$V$ to infinity, giving the vertex $V_1$ of the original
plane. Translations over $F$ do not change these orders.

If the curve were a component of $f$, the quadratic extension
would ramify generically along it with unchanged residue field.
Specialize the sphere point projectively to that field and
then to the $F$-rational boundary point just found.
The equations are homogeneous in the projective coordinates
and still hold. Over $F$ the sphere coordinate $H$ cannot
vanish by the ordering. At $V_1$ the word requires $L_1 w_1=1$,
contrary to the [first vertex test](word-quadratic-cover.md#vertices).
The same argument excludes the line $V=V(p)$, on which
$U\to0$ also gives $V_1$.

Now intersect $q$ with the auxiliary curve. The normals
in Section 2 for $T_j$ with their lengths included are
$(-j,1),(1,-j),(j-1,j-1)$, omitting the zero vector.
This proves (1) and completes the width assertions by
restricting to the two coordinate lines through $p$.
