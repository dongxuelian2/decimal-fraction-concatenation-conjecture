# DD and A1. The incidence surface has to be singular

<a id="result"></a>

## 1. A restriction on every two-dimensional image

Assume [(V)](window-torus.md#scope). Work with the
[weighted words](word-amplifications.md#result) over the field
$K_0=F(L,N)$ of the two amplification factors. Put
$$
 \begin{gathered}
 (L_1,L_2,L_3)=(L,N,1),\qquad
 \mathcal B=[A_1:A_2:A_3],\qquad W=[p_1:p_2:p_3:H],\\
 Q=\left\{\sum p_i^2=H^2\right\},\qquad G_i=L_i p_i-H,\\
 Y=\left\{\sum A_i G_i=0\right\}\subset\mathbb P^2\times Q .
 \end{gathered}
$$
Suppose $\mathcal B$ has transcendence degree two over $K_0$.
Make a fixed division of the powers as in the
[generic fibre construction](word-fibre.md#models), so the
locus $Z$ of $(\mathcal B,W)$ is geometrically integral.
Then
$$
                 \boxed{\quad Z\ \text{is singular}.\quad}    \tag{1}
$$
In particular this is necessary on **every** unbounded sequence
with $|s_2|+|s_3|=o(m_1+m_2)$, by the
[small amplification theorem](word-small-amplifications.md#result).
Here singularity is a condition on the closed image in $Y$.
Resolving that image and taking a smooth source does not
remove the condition.

The argument uses both projections. On the denominator plane
one has three coordinate lines. On the sphere the possible
contacts with those lines on the open graph lie over a finite
set. We will use this to add a fraction of the three lines
to the canonical divisor.

### The two degrees

Write $D,R$ for the hyperplane classes from the plane and
the quadric respectively. The three $G_i$ have no common
zero on $Q$, since $L^{-2}+N^{-2}\ne0$. Thus $Y$ is a
smooth projective line bundle over $Q$. By the projective
bundle formula the geometric divisor class of $Z$ is
$$
                           aD+bR .
$$
Indeed the two ruling coefficients are equal. Over the
real closure of the ordered parameter field the two rulings
are interchanged by conjugation, as one sees at a real point
of $Q$ where neither line can be real. The divided powers
are still in the ordered sequence field.

By the [projection theorem](word-amplifications.md#result)
both maps of $Z$ are dominant and generically finite.
Their degrees onto $Q$ and the plane are $a$ and $2b$,
respectively, by restriction to a line and a plane conic.
In particular $a,b\ge1$. Adjunction gives
$$
              K_Y=-2D-R,\qquad
              K_Z=(a-2)D+(b-1)R .                           \tag{2}
$$
Both $D,R$ are big and nef on $Z$.

<a id="open"></a>

## 2. Twelve points

Retain the numerator coordinate
$\mathcal A=[L_i p_i A_i]_{i=1}^3$ in the projective graph
and remove the simultaneous zeros $A_i=C_i=0$, where
$\mathcal A=[C_1:C_2:C_3]$. These removals have negligible
outside cost by reducedness. Take a smooth projective model
$X$ resolving the graph, proper over the open part, with
reduced normal crossings boundary $B$ and morphism
$\pi:X\to Z$. We are on the geometric generic fibre.
By the [fibre bound](word-fibre.md#models), $K_X+B$
cannot be big.

For a divisor over the open part, normalize projective orders
to minimum zero. If $t=\max_i v(A_i)>0$, the
[open order rule](word-sphere.md#contacts) in the weighted
coordinates gives exactly the following possibilities, with
$\{i,j,k\}=\{1,2,3\}$.

* Only $A_i$ vanishes. Then $p_j,p_k,\sum A_\ell$ have
  order at least $t$. The image is one of the two points
  $A_i=\sum A_\ell=0,\ p_j=p_k=0$.
* Both $A_j,A_k$ vanish, to equal order $t$. Then
  $H,p_i$ have order at least $t$. The image is one
  of the two points $A_j=A_k=0,\ p_i=H=0$.

In each case the displayed equations define reduced points
in the product, so every function in the maximal ideal of
the image has order at least $t$. Write $D_i$ for the
divisor of $A_i$ and $D_0=\sum D_i$ on $Z$.

Suppose from now on that $Z$ is smooth. Write $c_Z(v)$
for one plus the coefficient of $K_{X/Z}$ at a divisor
of $X$, and use the same notation on higher models.
For any regular parameters $x,y$ on $Z$ at the centre,
$$
                c_Z(v)\ge v(x)+v(y) .                       \tag{3}
$$
Indeed the order of $dx\wedge dy$ is at least the right
side minus one, by writing the differentials at the generic
point of the divisor. This also works on a chart containing
the generic centre of a curve. Thus on the open part
$$
                c_Z(v)-1\ge 2t-1\ge v(D_0)/2
                         \qquad(t>0).                        \tag{4}
$$
At all other divisors $K_{X/Z}$ is effective as well.
It follows that
$$
       K_X+B\ \ge\ \pi^*(K_Z+\epsilon D_0)                   \tag{5}
$$
for small enough rational $\epsilon>0$, since the finitely
many boundary components have $c_Z(v)\ge1$. Here and below
we take compatible canonical divisors. If $a\ge2$, (2)
already makes the right side big. It remains to treat $a=1$.
For this we will increase $\epsilon$ by proving bounds for
**all** boundary valuations.

<a id="linear"></a>

## 3. A second equation linear in the denominator

When $a=1$, $Z$ is cut out on $Y$ by
$$
                         \sum A_i H_i=0
$$
with $H_i$ sections of $\mathcal O_Q(b)$. Indeed restriction
from the product is surjective since the kernel sheaf
$\mathcal O(0,b-1)$ has vanishing first cohomology.
These sections can be chosen over the divided parameter
field, by descent of the equation or by solving the linear
equations for vanishing on the image.

The map $Z\to Q$ is the blowup of finitely many distinct
simple points. Locally on the line bundle the equation has
the form $u f+v g=0$ in fibre coordinates $[u:v]$. At a
common zero of $f,g$, smoothness at every point of the
fibre forces $df,dg$ independent. Thus these are parameters
and the local equation is that of the blowup. Each exceptional
curve maps isomorphically onto the line $\sum G_i A_i=0$
at the corresponding sphere point. With $E$ the sum of
these exceptional curves,
$$
     (F_1,F_2,F_3)=G\times H_\bullet,\qquad
     D=(b+1)R-E,\qquad D_i=\operatorname{div}_0(F_i)-E       \tag{6}
$$
where the last divisor of zeros is pulled back from $Q$.
Here $H_\bullet=(H_1,H_2,H_3)$. The minors generate the
same local ideal as $f,g$ because one $G_i$ is a unit.

We use a local consequence of (3). If $x,y$ are parameters,
$f$ is regular and the restriction of $f$ to $x=0$ has
order $n<\infty$ at the point, then
$$
                 v(f)\le n\big(c_Z(v)-v(x)\big).             \tag{7}
$$
In fact $dx\wedge df=f_y\,dx\wedge dy$ gives
$v(f)\le v(f_y)+c_Z(v)-v(x)$. Iterate in local étale
coordinates until the derivative is a unit. We can use a
closed point on the centre for these local calculations,
since a neighbourhood then also contains its generic point.

<a id="large"></a>

## 4. The bound from the two rulings

For $b\ge2$ we claim
$$
                         v(D_0)\le (b+2)c_Z(v).              \tag{8}
$$
Off $E$ use affine ruling coordinates $x,y$ centred at
the point of $Q$. A section $F_i$ has bidegree at most
$(b+1,b+1)$ in this chart. Remove $x^k$ so its restriction
to $x=0$ is nonzero, of order $n$ at the point.
Both $k,n\le b+1$. By (7),
$$
      v(F_i)\le k v(x)+n(c_Z(v)-v(x))\le(b+1)c_Z(v).
$$
If two coordinates $A_i,A_j$ vanish, $A_k$ is a unit and
the incidence equation gives
$\min(v(A_i),v(A_j))\le v(G_k)$. A plane section $G_k=0$
of the smooth quadric is smooth or two transverse lines.
Thus $v(G_k)\le c_Z(v)$ by (3). This proves (8) off $E$.

On a component of $E$ take $x$ to be its local equation.
If no coordinate vanishes identically there, the restriction
of $D_0$ has order at most two at the point, since the
exceptional curve maps isomorphically to a line in the plane.
Use (7). Otherwise that line is $A_i=0$ and the point $P$
blown up satisfies $G_j=G_k=0$.

The two sphere points satisfying these last equations are
conjugate over the divided parameter field. In the chart $H=1$
the remaining coordinate has square $1-L_j^{-2}-L_k^{-2}$.
If either amplification is at most one this is negative.
Otherwise, at rational evaluation the two amplifications
are $10^u,10^v$ with $u\ge v>0$ after ordering. Multiplying
the proposed square by $10^{2u}$ gives an integer congruent
to $3$ or $2$ modulo four. This is impossible for a rational
square. In particular the two points are distinct.

Consequently the multiplicity $h$ of $F_i$ at $P$ is the
same at its conjugate. A general plane section through the
two points has no component in common with $F_i=0$ because
the joining line is not on $Q$. Intersection gives
$$
                         2h\le 2(b+1).
$$
Along the exceptional curve $D_i$ now contains $h-1$
copies of it, and the residual divisor restricts to a
divisor of degree $h$. The other two coordinates restrict
to linear forms without a common zero. Removing $x^{h-1}$
from a local equation for $D_0$, the restriction has order
at most $h+1$. Hence by (7)
$$
      v(D_0)\le (h-1)v(x)+(h+1)(c_Z(v)-v(x))
                                      \le (b+2)c_Z(v).
$$
This proves (8). Equations (4) and (8) give (5) with
$\epsilon=1/(b+2)$. By (2) and (6) we obtain
$$
            K_Z+\frac{D_0}{b+2}\ \sim_{\mathbb Q}\
                        \frac{b-1}{b+2}(R+E),
$$
a big divisor.

<a id="double"></a>

## 5. Two planes on the sphere

It remains to treat $(a,b)=(1,1)$. We instead use the
projection to the denominator plane. We claim
$$
                      c_Z(v)\ge \tfrac25 v(D_0).             \tag{9}
$$
At a point of the plane on the coordinate triangle, choose
affine linear parameters $x,y$ so the axes through the
point are among $x=0,y=0$. It suffices to bound $v(xy)$,
using the same letters for pullbacks.

The scheme fibre is cut out on $Q$ by two planes, the
first always nonzero. Independent equations cut a line,
giving length two or a whole ruling line. Dependent
equations give a smooth conic or two transverse lines.

**An isolated point.** Its length is at most two, so at
least one of $x,y$ has nonzero differential upstairs.
Otherwise the fibre ring surjects onto the quotient by
the square of the maximal ideal, of length three.
Take that parameter to be $x$. The restriction of $y$
to $x=0$ has order at most two. By (7),
$c_Z(v)\ge v(x)+v(y)/2$.

**A curve fibre.** Write $C$ for the full reduced fibre.
The ideal $(x,y)$ is exactly its invertible ideal, by
the scheme description above. The two generators after
division by the local equation of $C$ thus define a
base point free pencil on $C$ of degree $-C\cdot C_i$
on each component $C_i$. Indeed it is the restriction
of the pencil of lines through the base point after
subtracting the fibre. By $K_Z=-D$ and adjunction each
smooth rational component has self-intersection $-2$.
Thus the degree is two on a single component, or one
on each of two components in the reducible case.

After switching $x,y$ we can write $y=x\phi$ locally
with $x$ generating the fibre ideal. At smooth points
of $C$, $\phi$ restricts with order at most two,
so $v(xy)=2v(x)+v(\phi)\le 2c_Z(v)$ by (7).
At a crossing write $x=uw$ in regular parameters.
If $\phi$ is a unit, (3) suffices. Otherwise $\phi$
vanishes simply along each of the two branches upon
restriction. Each of $(u,w),(u,\phi),(w,\phi)$ is
then a parameter pair. Average (3) for the three
pairs with weights $3/5,1/5,1/5$. This gives
$$
             c_Z(v)\ge \tfrac25(2v(u)+2v(w)+v(\phi)),
$$
proving (9).

Now (4) and (9) give (5) with $\epsilon=2/5$.
The divisor on the right comes from $-D+6D/5=D/5$,
again big. This final contradiction proves (1).
