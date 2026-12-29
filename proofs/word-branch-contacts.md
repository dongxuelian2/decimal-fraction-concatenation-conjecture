# DD and A1. Double contacts on the three sides

<a id="result"></a>

## 1. The length of a coordinate restriction

Under the hypotheses and the two negations in the
[triple point test](word-branch-triangles.md#result) we prove
$$
                            u_1,u_2,u_3\le1 .
$$
We use only [the sphere consequences](word-branch-triangles.md#specialize)
of that proof. All powers in the [height test](word-square-values.md#test)
are $h=2$. Use costs $d_i=0$ for $u_i\le1$, $d_i=2$ for $u_i=2$.
Write $a,b,c,u,v,w,e,f_2,G,J$ as in the
[area calculation](word-newton-area.md#normals).
Put $x=X/Y$, $z=Z/Y$, and represent a term by its $(x,z)$
exponents. Two terms in the height test always list the real
choice first.

A double point at $P_i$ requires a segment of lattice length
at least two on the corresponding coordinate side.
For $i=2$ this is a segment in direction $(1,-1)$ on $i+k=n$.
Using just the segment in the support sum of (3) of the area
calculation gives at least
$$
              2(1+a+w)=2(2J-b+e+f_2+2G+u+v+w).
$$
Indeed sum the positive scalar products of the unsplit normals
with $(1,-1)$. The normal $(-b,-b)$ gives a further gain
$b(n-v_2)$ on using the full polygon. This exceeds the upper
bound $2(J+u+v+w)$ since $J>0$ and $v_2<n$. Thus $u_2\le1$.

Let $K$ be the greatest $x$ exponent at $z$ exponent zero,
and $T$ the greatest $z$ exponent at $x$ exponent zero.
If $u_1=u_3=2$, then $K,T\ge v_2+2$. Use $(K,0),(0,T)$.
The shared coefficients in the test are
$$
              n+T-v_1-2,\qquad K+T-v_2-2,\qquad K+n-v_3-2 .
$$
All are positive, using $n-v_1\ge K$ and $n-v_3\ge T$.
Every other coefficient is nonnegative. This excludes the
simultaneous case.

<a id="width"></a>

## 2. Width at a single double contact

If just $u_1=2$ or just $u_3=2$, the
[area bound](word-newton-area.md#result) gives $P^2\le8$.
The width in the corresponding exponent is at most four
by the side segment. Four would imply equality and hence
width two. The $x$ width is positive and even by exposure
at the first vertex. A $z$ width of three requires a top
edge of length at least one by the odd tangent condition
at $V_3$. With the bottom segment that gives double area
at least nine.

Suppose the $z$ width is one and $u_3=2$. The pure term
$X^n$ occurs by exposure just below equal weights, since
$(n-1,1)$ cannot be the exposed vertex. Both coefficients
of the linear polynomial in $z$ are divisible by $x+1$.
Remove the simple factor $X+Y$ and apply the test to the
residual polynomial of degree $n-1$. Its torus and face
multiplicities are at most two, since initial forms multiply.
One may charge one at $U_3$ and zero at the other singles.
Indeed at a smooth torus zero shared with the omitted line
the centre is a fixed point, so the logarithmic order $k$
is at least two, as in the
[residual test](word-quartic-vertices.md#first). At the other
two single contacts the line is a unit and parity still holds.

The residual double area is strictly less than five by
[the one-cost bound](word-newton-area.md#result) with $d_3=1$.
If the constant term occurs it is at least $n-1$, by the
bottom segment and the term of $z$ degree one. Otherwise
$(0,1)$ occurs since there is no coordinate factor.
Use $(n-1,0),(0,1)$ in the residual test. All shared
coefficients are positive, with no negative coefficient.
Thus only width two remains in either direction.

<a id="first"></a>

## 3. A double contact at the first side

Here the $x$ width is two. The even maximum $K$ on the
bottom side cannot be two, by the test $(K,0),(0,T)$
of Section 1. Hence $K=0$ and $(0,0)$ occurs. Write $l,l+d$
for the least and greatest $z$ exponents at $x$ exponent
two. We have
$$
                  T\ge2,\qquad T+d\le4,\qquad l\ge T .
$$
The middle assertion is the trapezoid area. If $l<T$
use $(2,l),(0,T)$ in the test. The shared coefficients
are $T-l,T,n-v_3-l$, all positive. The nonshared ones
are nonnegative. Exposure toward $V_1$ gives $l$ even.
No point with $x$ exponent one can be above the upper
segment joining the two extreme columns, by the even
first exponent for weights $(-\epsilon,1)$ and more
generally $(-\lambda,1)$ with $\lambda>0$. None can
be below the lower segment by exposure toward $V_1$.
Hence $n=2+l+d$, so $d$ too is even. Put $l=2p$.

If $d=2$, necessarily $T=2$, and the parallelogram has
double area eight. The normal of the right side in
[the equality case](word-newton-area.md#area) gives $a=J$.
This case is excluded in the
[first parallelogram calculation](word-branch-parallelograms.md#first).

Take $d=0$. We have $p\ge2$. If $T=2$ the double contact
forces
$$
        f=A(1+z)^2+B(1+z)x z^p+C x^2 z^{2p}
$$
with constant coefficients. Indeed the middle column
runs only from $p$ to $p+1$ and vanishes at $-1$.
Over the field of $xz^p/(1+z)$ and the root after dividing
by $1+z$, the parameter $z$ is free. Sending it to zero
gives $V_1$, impossible.

If $T=3$, using $(2,2p)$ at both places gives $pb\le a+c$.
Using $(0,0),(0,3)$ gives
$$
     0\ge 3f_2+3G-2u+nv+3w+3a+b+(2p-2)c+3\ell_1 .
$$
The last gain is available by taking $(0,0)$ at any
decimal place where the second component of $D_p$ is
negative. Insert $u\le J+G+f_2+v+w+\ell_1$ from
[the complement estimate](word-newton-area.md#decimal).
This forces $b\ge a+(2p-4)c$, impossible for $p\ge3$.

If $T=4$ the double area is eight. Equality gives $u=J$,
$v=w=b=G=f_2=0$. The left side has length four, hence
the fourth normal of (2) in the area calculation contributes
to that side, so $a=0$ and $e=0$. Thus $c=J$ and the top
edge is horizontal, giving $2p=4$. The two remaining
cases $T=3,4$, $p=2$ are settled by the
[first short triangle](word-branch-conic.md#first).

<a id="third"></a>

## 4. A double contact at the third side

Here the $z$ width is two, $K$ is even and $K\ge2$.
Let $l,l+d$ be the extreme $x$ exponents at $z$ exponent
two. Then $l\ge K$. Otherwise use $(K,0),(l,2)$.
The shared coefficients $n-v_1-l,K-v_2,K-l$ are positive
since $K\ge v_2+2$, and the remaining coefficients are
nonnegative. The maximum $x$ exponent is $l+d$ since
an extreme at $z$ exponent one beyond that would violate
exposure toward $V_1$. Hence $n=l+d+2$, and $d$ is even
by the negative-square condition at $V_3$.

If $(0,0)$ is absent, $(0,1)$ occurs. With $j$ the least
$x$ exponent on the bottom row, $1\le j\le K-2$.
The hull of $(j,0),(K,0),(l+d,2),(0,1)$ has double area
$2K+l+d-j\ge K+2+l+d>8$ since $K$ is even and at least
four. Therefore $(0,0)$ occurs and $K+d\le4$.
The middle row is confined to the interval between the
two side segments by the same exposure tests, toward
$V_3$ on the left and $V_1$ on the right.

For $K=2,d=0$ the polynomial is binary in $1+x,zx^{l/2}$,
as in Section 3. Holding their ratio fixed while sending
$x$ to infinity gives $V_1$, a contradiction. If $K=d=2$
the top edge gives $c=J$ by area equality, and the
[third parallelogram calculation](word-branch-parallelograms.md#third)
applies.

Finally $K=4,d=0$ implies $w=J$ by equality.
The bottom length four requires the normal $(r,-s)$ to
contribute there as well, hence $r=0$, $c=0$, $s=J$,
$a=J$. The right edge is then vertical, so $l=4$.
The [third short triangle](word-branch-conic.md#third)
excludes it.
