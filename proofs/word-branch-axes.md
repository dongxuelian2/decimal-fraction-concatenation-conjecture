# DD and A1. Widths after projecting through the edge root

<a id="result"></a>

## 1. The comparison to prove

This completes [the pencil argument](word-branch-pencil.md#result).
Keep all its hypotheses for contradiction, including (V).
We use the selected actual edge, of multiplicity $h$ at the
given root, to show the upper and lower bounds on mixed area
are incompatible. All exponent lengths of $P$ are divided by $h$, the largest
actual multiplicity. All orders for $Q$ are divided by the
original $J_1+J_3+2U_2$. We use $P^2,Q^2$ for double area.

<a id="shape"></a>

## 2. The normalized polygons

Use the coordinates and symbols of
[the selected edge](word-branch-pencil.md#coordinates). Recall
$$
     (0,0),(\ell,\ell)\in P,\quad 1\le\ell\le3/2,\quad
     0\le k-i\le d,\quad \max k=1+X_*,\quad \min i=-Y_* .
$$
Here $d$ is attained. Both $X_*,Y_*$ are nonnegative.
We may exchange the two variables as in the pencil argument,
exchanging $(a,c)=(J_1,J_3)$ and $(u,w)=(U_1,U_3)$ accordingly.
Keep $b=J_2$, $v=U_2$. With $g$ the normalized common outside
weight plus the equal first two decimal weights (one copy),
the combined normals for $Q_0$ are
$$
 \begin{gathered}
 (a,0),(v,v),(0,c),(-s,l),(-u,0),(-b,-b),(0,-w),(r,-s),\\
 r=b+c+u+g,\qquad s=a+c+v+g,\qquad l=a+b+w+g .
 \end{gathered}                                                \tag{1}
$$
In this notation the interchange also exchanges $r,l$. These
are the [combined normals](word-branch-direction.md#width).
The polygon $Q$ keeps the two decimal normals separate.
In particular
$$
 a+c+2v=1,\quad a,c>0,\quad
 J=a+b+c=1+B,\qquad B=b-2v,\qquad
                  0\le B\le 1-4v .                           \tag{2}
$$
The inequalities follow from $2v\le b$ and
$b+u+w\le a+c$ in the direction theorem. Put
$$
 A=(r-s)_+,\qquad O=l-s,\qquad C=P\cdot Q .
$$
Before any refinement, the [mixed area estimate](word-branch-direction.md#local)
and [area comparison](word-newton-area.md#area) give
$$
             C\le J,\qquad \ell d\le P^2\le1 .               \tag{3}
$$
In fact $d<1$. Equality would give $\ell=1$ and $P$ a triangle
by its area and the given segment. Equality in mixed area for
$Q_0$ would make $P$ homothetic to $Q_0$, which has at least
four distinct edge normals since $a,c,s,r,l>0$.

Write $q=p_0$ from [the multiplicity bounds](word-branch-pencil.md#other).
Then
$$
              \tfrac12\le q<1,\qquad q\ge d .
$$
Indeed if $\delta_T=\epsilon$ then $\ell\ge1+2\epsilon$ by
the two conjugate components, so $d\le1-\epsilon$ by integrality.
In fact in that case the opposite edge has length at least
$2\epsilon$ in normalized units as well. Thus
$(1+4\epsilon)d\le1$, and $d+\epsilon<1$ since $h\ge3$.
Whenever $q>1/2$ and $q>d$,
$$
            q=d+\epsilon,\qquad \ell\ge1+\epsilon .          \tag{4}
$$
The only possibility here besides $\delta_T=\epsilon$ is
$h=3$, $hd=1$. In that case $h\ell$ is even by the
[edge parity test](word-branch-direction.md#width), proving (4).

<a id="support"></a>

## 3. Lower bounds on mixed area

Let $\lambda_+,\lambda_-$ be the weights in
[the refined comparison](word-branch-pencil.md#mixed).
We will use
$$
 \lambda_+\le s+A,\qquad
 \lambda_->0,\ O<0\quad\Longrightarrow\quad r=s,\ A=0 .        \tag{5}
$$
In the original order, no decimal normal can have strictly
positive first component and strictly negative second
component simultaneously. By the [decimal formula](word-newton-area.md#normals)
this would give, before scaling,
$$
    \nu_p(b_3)>m+\nu_p(b_2)>m+s+\nu_p(b_1).
$$
The third denominator would be uniquely deepest while the
word had the strictly smaller order of its first term,
contrary to [C04](common.md#c04). Consequently in the original
order the selected positive orientation requires $r=s$ at
infinity. In the interchanged order the opposite orientation
could only come from infinity with $l=s$. Also in that order
the two decimal normals add to $(r,-s)$. If the total weight
on $(1,-1)$ exceeds $s$, the other decimal normal has positive
second component and hence nonnegative first component.
So that weight is at most $r$. This proves (5).

Set $D=sd$ and $R=d\lambda_-$. Summing the support maxima gives
$$
 \begin{aligned}
 C &\ge \ell+A+O_++R,\\
 C &\ge 1+A+cX_*+(1+r-s)Y_*,\\
 C &\ge 1+A+cX_*+R .                                         \tag{6}
 \end{aligned}
$$
Indeed the normals $(a,0),(v,v),(0,c)$ contribute at least
$\ell$ together, and also at least $1+cX_*$. The last normal
in (1) gives at least $A$. Removing from $(-s,l)$ the normals
counted by $\lambda_-$ leaves the sum of its components
unchanged, so the rest contributes at least $O_+$ by the two
endpoints. The removed normals contribute $R$. At the point
$i=-Y_*$ we have $k\ge-Y_*$. Use this same point for
$(-s,l),(-u,0),(-b,-b),(0,-w)$. The contribution is at least
$$
 (s+u+b)Y_*+(l-b-w)k\ \ge\ (s+u+2b+w-l)Y_*=(1+r-s)Y_* ,
$$
since $l-b-w=a+g>0$. In particular $1+r-s=c+v+b+u\ge c$.

The point with $k-i=d$ gives two further estimates.
$$
  \begin{array}{ll}
    C\ge \ell+A+D, & O\ge0,\\
    C\ge 1+A+D+O, & O<0 .
  \end{array}                                                 \tag{7}
$$
At that point $(-s,l)$ contributes $D+Ok$. For $O<0$ use
$k\le1+X_*$ and $c+O=b+w-v\ge0$. For $O\ge0$ there is nothing
more to check if $k\ge0$. If $k<0$ include the contributions
from $(-b,-b)$ and $(0,-w)$. The extra terms are at least
$$
                   b d+(O-2b-w)k\ge0
$$
because $O-2b-w=-b-c-v$.

<a id="opposite"></a>

## 4. Excluding an expensive opposite edge

By [the first local bound](word-branch-pencil.md#mixed) and
(5),
$$
               C\le q(1+B)+(1-q)(D+dA+R).                   \tag{8}
$$

**Suppose $O\ge0$.** If $\lambda_-=0$, (7) and (8) give
$$
          \ell\le q(1+B-sd)\le q(2-d).
$$
Here $s\ge1-v$ and $B\le1-4v$. For $q=1/2$ the last bound
is strictly below one. For $q>1/2$ it is strictly below
$1+q-d$ since $q<1$ and $d\le q$. This contradicts (4)
or $\ell\ge1$.

If $\lambda_->0$, the opposite edge has normalized length at
least $q+\epsilon$. The trapezoid inside $P$ gives
$$
                     d(\ell+q+\epsilon)\le1 .                 \tag{9}
$$
Adding the first of (6) and the first of (7), then using
(8), gives
$$
 (2q-1)C\le q(1+B)-(1-q)(2\ell+(2-d)A+O).
$$
Since $C\ge1$ and $1+A+O\ge2b+u+w$ by (1),
$$
             qB\ge(1-q)(2B+2(\ell-1)).
$$
If $B=0$, the previous inequality with $2\ell\ge2$ is
already impossible. Otherwise $q\ge2/3$, strictly if
$\ell>1$. For $q=d$ this contradicts (9). For $q>d$,
(4) forces $q>2/3$ and
$(q-\epsilon)(1+q+2\epsilon)\le1$. For $h\ge6$ the left side
is strictly greater than
$(2/3-\epsilon)(5/3+2\epsilon)\ge1$. For $h=3$ no $q$ is
available, and for $h=4,5$ the least allowed $q$ is $3/4,4/5$
respectively, again giving a product greater than one.

**Now let $O<0$ and $\lambda_->0$.** By (5) we have $r=s$.
Thus $1+O=2b+u+w<1$ and $B<1/2$. Equations (3) and (7)
give
$$
           D\le1-B-4v-u-w,\qquad c\ge d .
$$
For the latter use $c=1-b-u-v$ and $D\ge(1-v)d$.
Put $\Delta=C-1$. By (6),
$$
 \Delta\ge cX_*+Y_*,\qquad R\le\Delta-cX_*,
 \qquad \Delta\ge\ell-1 .
$$
Insert these bounds in (8) to obtain
$$
          q\Delta+(1-q)cX_*
            \le(2q-1)B-(1-q)(4v+u+w).                        \tag{10}
$$
The left side is positive since $R>0$, so $q>1/2$.
Also $X_*+Y_*\ge d+q+\epsilon-1\ge2q-1$ by the opposite
edge length and (4). The left side of (10) is at least
$d(X_*+Y_*)$, impossible for $d\ge1/2$. For $d<1/2$ we
must have $q=d+\epsilon$ and $2q-1=\epsilon$ by integrality.
Then $q\Delta\ge q\epsilon>\epsilon B$, again impossible.

<a id="one"></a>

## 5. The remaining orientation

We have $O<0$ and $\lambda_-=0$. Use $p$ from
[(13) of the pencil calculation](word-branch-pencil.md#mixed),
and set
$$
       L=s+A,\qquad B'=B-A,\qquad \psi=1+O+A(1-d).
$$
We have
$$
     \begin{aligned}
     C&\le pJ+(1-p)ML+(d-p)_+\rho,\\
     C&\ge dL+\psi,\qquad C\ge1+A+c(X_*+Y_*) .
     \end{aligned}                                    \tag{11}
$$
By $1+O=a+b+v+w$ and $a\ge B'+v+u$,
$$
 \begin{aligned}
   \psi&\ge2B'+4v+u+w+(2-d)A,\\
   c&\ge d s+v+w+A\ge d,\\
   B'&\le1-d-(4-d)v-u-w-A .
 \end{aligned}                                                 \tag{12}
$$
The last two lines follow by writing
$d s+1+O+A\le1+B$ first with $a=1-2v-c$ and then with
$a\ge B'+v+u$. In particular $\psi>0$.

Put $\Delta=C-1-A$. From (11),
$$
 p\Delta+(1-p)(L(d-M)+\psi)\le pB'+(d-p)_+\rho .
$$
We show that the last term can always be absorbed, with
strict saving when $\rho>0$.

* In the original order $r=s$, $A=0$. The horizontal
  normal $(0,\rho)$ must come from the decimal places.
  It contributes at least $\rho$, and the remaining
  decimal normal contributes at least zero. Hence
  $\rho\le\Delta\le B'=B\le a+g$, using (3), (12) and the
  bound for $a$ just above (12). Repeat the second estimate
  in (6) with $(-s,l-\rho)$ in place of $(-s,l)$. Since
  $l-\rho-b-w\ge0$, we get
  $\Delta\ge c(X_*+Y_*)+\rho$. Now $(d-p)_+<p$ since
  $p\ge1/2$ and $d<1$.
* In the interchanged order with $\rho>0$, one decimal place
  gives $(0,\rho)$ and the other must give $(1,-1)$ with
  positive weight. Their sum $(r,-s)$ forces $A=\rho$.
  Thus $(d-p)_+\rho<(1-p)(2-d)A$.

We have $B'\ge0$ by $1+A\le C\le1+B$. Even after the
second absorption $\psi-(2-d)A=a+B'+3v+w>0$, so $B'>0$.
With $Z_*=X_*+Y_*$ we conclude
$$
 p c Z_*+(1-p)L(d-M)\le (3p-2)B' .                            \tag{13}
$$
Equality requires $\rho=0$, $\Delta=cZ_*$ and
$v=u=w=A=0$. In particular $p\ge2/3$.

In fact the vertical multiplicity $\alpha$ in the definition
of $p$ is **strictly less than $p$**. Suppose $\alpha\ge p$.
Both a vertical and a horizontal normal would require the
two decimal places. In the original order this would give
$\rho=l=a+b+w+g>a+g$, impossible since $b\ge B'>0$.
In the other order the selected contact already requires
a third decimal place in that event. Thus $\rho=0$.
At $i=-Y_*$ we can take $k\ge -Y_*+\alpha$, by the length
of this edge. The second bound in (6) improves to
$\Delta\ge cZ_*+(a+g)\alpha$. Keeping this gain in (13)
would give
$$
       p^2 B'\le p(a+g)\alpha\le(3p-2)B',
$$
impossible because $(1-p)(2-p)>0$.

We record that $C=1+A$ implies $\ell=1$, $X_*=Y_*=0$
and $\delta=0$ in [the pencil degree](word-branch-pencil.md#coordinates).
Indeed $H_P(-s,l)=0$ is then necessary by the other normals.
If a fibre (3) of that note were a factor, it would have
$\xi\ne0$ and its polygon would have a vertical segment of
positive length at minimum $i$. This persists under Minkowski
addition. Since $i_{\min}=0$ and all $k\ge i$, it would give
$H_P(-s,l)>0$.

If $p=2/3$, equality in (13) forces $C=1+A$, $M=d$.
Thus $h$ is even by $\ell=1$, so $h\ge4$. Since $q\ge2/3$
and $\ell=1$, we have $d=q\ge2/3$. Now $N=1-d$ and
$N/(1-M+N)=1/2$. All entries in the maximum defining $p$
are strictly less than $2/3$, a contradiction.

<a id="last"></a>

## 6. Comparison with the pencil degree

We have $p>2/3$. Then $d>1/2$. Indeed this is clear for
$q=d$, and otherwise $q=d+\epsilon>2/3$ requires $h\ge4$.
For $h=4$, $d=1/2$ would require $\delta_T=\epsilon$ and
$\ell\ge3/2$. This is impossible because $C\ge\ell+A$ and
$B'<1/2$ by $1+O+A\ge2b$ and $O<0$. For $h=5$ use
$q\ge4/5$ and for $h\ge6$ use $q>2/3$.
In particular $pc>1-p$. Recall
$N=1+Z_*-M+\delta$ with $0\le\delta\le\epsilon$.

If $p>N$, definition (13) in the pencil calculation requires
$p\le N/(1-M+N)$. In particular $M>p$. Therefore
$$
 Z_*\ge\frac{2p-1}{1-p}(1-M)-\epsilon
      \ge\frac{3p-2}{1-p}(1-M),
$$
since $1-M\ge1-d\ge\epsilon$. Then $pc Z_*>(3p-2)B'$
by (12), contradicting (13).

Suppose finally $p\le N$. We have
$$
             Z_*+d-M\ge p+d-1-\epsilon .                     \tag{14}
$$
For $p\le d$ this is at least $3p-2$ since $d\le1-\epsilon$.
The left side of (13) is at least
$(1-p)(1-v)(3p-2)$, whereas $B'\le(1-p)(1-v)$ by (12).
Equality would require $Z_*=0$, $p=d=1-\epsilon$ and
$\delta=\epsilon$ by (14). It also requires $C=1+A$ since
the lower estimate of $C-1-A$ in (13) must be sharp. This
contradicts the vanishing of $\delta$ just proved.

For $p>d$, since $p\le N$ it equals $\min(q,N)$, a multiple
of $\epsilon$. Hence $p=q=d+\epsilon$, $\delta_T=\epsilon$
and $Z_*\ge2\epsilon$. In this case $d\le1-3\epsilon$ by
$(1+4\epsilon)d\le1$ and $h>4$. Thus (14) is again at
least $3p-2$. Now
$$
  B'\le (1-p)(1-v)+\epsilon,\qquad
  pc-(1-p)(1-v)\ge pd-(1-p)>(3p-2)/2
$$
since $d>1/2$. Applying the latter surplus on
$Z_*\ge2\epsilon$ shows that the left side of (13) exceeds
$(3p-2)B'$, the final contradiction. This proves (1) of
[the pencil argument](word-branch-pencil.md#result).

The [exact checks](../checks/word/branch_pencil.py) test the
substitution, local bounds and supports. They also check the
last degree comparisons through $h=40$. For the single
orientation, use $B'\le(1-d)(1-v)$ and divide (13) by $1-v$
to get $pd Z_*+(1-p)(d-M)\le(3p-2)(1-d)$ as a necessary test.
