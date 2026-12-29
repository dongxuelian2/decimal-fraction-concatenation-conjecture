# Counting DD and A1 lifts by distances on the sphere

<a id="result"></a>

## 1. Result

Fix all six lengths in the [original problem](common.md#c01). Write

$$
 M=m_1+m_2+m_3,\qquad k=n_2+n_3-m_2-m_3,\qquad K=10^k .
$$

Assume only $k\ge1$, so this covers **all DD and A1**. The number of
ordered sextuples of blocks giving an exact lift is at most

$$
 \boxed{10^{(33/35)M+o(M)}} . \tag{1}
$$

Count the denominators as before, but identify proportional triples
of numerators at the same denominators. The resulting number is at most

$$
 \boxed{10^{(5/8)M+o(M)}} . \tag{2}
$$

Both bounds are unconditional and uniform in the lengths. They hold
also after summing over all length profiles with the same $M$, since
[the elementary height bound](common.md#c11) gives $n_i\le6M+4$.
These are counting bounds. They leave open whether any lift exists.
For a uniform bound **before summing over the denominators** see
[separation at a fixed denominator triple](word-separation.md#result).
The [integral gap count](word-gap-count.md#result) gives $7/8$
and $3/5$. [Combining the gap and quotient arguments](word-integral-count.md#result)
gives $17/20$ and $4/7$.

The starting point is a comparison of **two** possible lifts. Their
distance on the unit sphere is measured by a rational bilinear form.
The denominators of its inverse give a lower bound on that distance
after a choice of local factors. This treats the three numerators
together, including primes shared by several denominators.

All logarithms below are to base 10. A positive integer of size
$10^{O(M)}$ has $10^{o(M)}$ divisors, uniformly. Indeed, for any
$\epsilon>0$, each prime power $p^e$ contributes $e+1\le p^{\epsilon e}$
except at finitely many small primes, which together cost only a
polynomial in $M$. We absorb these factors and polynomially many
choices of integer logarithmic intervals into $10^{o(M)}$ throughout.

<a id="spacing"></a>

## 2. A distance bound from the inverse form

Use column vectors and put

$$
 \begin{gathered}
 X=(10^{n_2+n_3},10^{n_3},1)^\top,\qquad
 Y=(10^{m_2+m_3},10^{m_3},1)^\top,\qquad \beta=Y^\top b,\\
 t_i=b_i X_i,\quad z_i=b_i^2 X_i,\quad
 \Delta=\sum_i t_i^2-\beta^2,\qquad
 Q=\frac{XX^\top}{\beta^2}-\operatorname{diag}(b_i^{-2}).
 \end{gathered}
$$

Since $\beta<(b_1+1)Y_1\le2t_1/K$, we have
$\Delta\ge0.96t_1^2$. Direct multiplication gives

$$
 Q^{-1}=-\operatorname{diag}(b_i^2)+\frac{zz^\top}{\Delta},
 \qquad A=\gcd_{i,j}|(\Delta Q^{-1})_{ij}| . \tag{3}
$$

For a lift $a$, let $R=X^\top a/\beta$, $r_i=a_i/b_i$ and
$P=(r_1,r_2,r_3)^\top/R$. Thus $P$ has norm 1 and $t^\top P=\beta$.
For two lifts at the same denominators we get

$$
 a^\top Q a'=RR'(1-P^\top P')=\tfrac12 RR'\|P-P'\|^2 . \tag{4}
$$

The same identities hold after scaling each numerator vector
independently, with $X,Y$ kept fixed.

**Spacing lemma.** For fixed denominators, all integral zeros of
$a^\top Qa$ can be partitioned into $10^{o(M)}$ classes such that for
two vectors in the same class

$$
 a^\top Qa'\ne0\quad\Longrightarrow\quad
 |a^\top Qa'|\ge \frac{\Delta}{4A}. \tag{5}
$$

**Proof.** At a prime $p$ let $a_0\le b_0\le c_0$ be the exponents
of the elementary divisors of $Q$ over $\mathbb Z_p$, allowing
negative exponents. The least valuation among entries of $Q^{-1}$
is $-c_0$, so by (3)

$$
 \prod_p p^{c_0}=\Delta/A .
$$

We show that at most $1+c_0-b_0$ choices suffice locally to give
$v_p(a^\top Qa')\ge c_0$ within each class, allowing $c_0-2$ at 2.
The integral nonsingular matrix $(\beta b_1b_2b_3)^2Q$ has determinant
of absolute value $10^{O(M)}$. At each prime the valuation of this
determinant is at least $c_0-b_0$, since multiplying by a scalar
shifts all exponents equally. Thus the product of the numbers of
choices is $10^{o(M)}$ by the divisor bound.

Use a change of basis over $\mathbb Z_p$. At odd $p$ the form
diagonalizes with coefficients of depths $a_0,b_0,c_0$. Indeed a
vector attaining the minimum depth can be split off by orthogonal
projection. If only a cross entry attains it, the sum of two basis
vectors works. At 2, if no diagonal entry attains the minimum,
split off the corresponding two by two block instead. After removal
of the minimum power of 2, this block has even diagonal and odd
off-diagonal, so its inverse is integral and the projection is
again integral. Iteration gives scalar blocks and possibly one such
binary block. Each block contributes its depth with multiplicity
its size to the elementary divisors.

First suppose all blocks are scalar. If $a_0,b_0$ differ in parity,
the first two terms in a zero must both have depth at least $c_0$,
since they cannot cancel at a smaller depth. The same bound holds
in the pairing of any two zeros. Otherwise the first coordinate
is divisible by $p^{(b_0-a_0)/2}$. Extract it and remove $p^{b_0}$
from the equation. The first two variables now satisfy

$$
 x^2-dy^2\equiv0\bmod p^f,\qquad d\in\mathbb Z_p^\times,\quad f=c_0-b_0,
$$

after multiplication by a unit. If $d$ has a square root $u$ in
$\mathbb Z_p$, classify by $j=\min(f,v_p(x+uy))$. The other
factor has depth at least $f-j$. Pairing two vectors of the
same class using the two cross products of these factors gives
depth at least $f-v_p(2)$ for $xx'-dyy'$.
If $d$ is nonsquare and $p$ is odd, both coordinates have depth
at least $\lceil f/2\rceil$ by reduction modulo $p$ after removing
common content. At 2 a nonsquare unit differs from 1 modulo 8,
so the depth of $x^2-dy^2$ is at most $2+2\min(v_2(x),v_2(y))$
for a nonzero pair. This gives the asserted loss of at most 2.
The unit square tests used here follow by lifting a root one digit
at a time, starting modulo $p$ for odd $p$ and modulo 8 for 2.

It remains to handle a binary block at 2. If it has the larger
depth $c_0$, the scalar term of a zero already has depth at least
$c_0$, which suffices. Otherwise the block has depth $a_0=b_0$.
After extraction of $2^{b_0}$ its quadratic form is $2q(x,y)$
where $q$ has odd cross coefficient. We need
$q(x,y)\equiv0\bmod 2^{f-1}$ for $f=c_0-b_0\ge1$.
If $q$ has no nonzero zero modulo 2, extract common content as
above. Otherwise it factors over $\mathbb Z_2$ into two integral
linear forms times a unit. Indeed its two lines modulo 2 are
distinct because the cross coefficient is odd, and each simple
projective root lifts in a chart with a unit coordinate.
Use the same allocation of depths, now with total $f-1$.
The pairing for $2q$ is the sum of cross products times a unit,
so depth $f-1$ suffices. This proves the local claim in every
case. The nonzero rational number $4A(a^\top Qa')/\Delta$ is therefore
integral, proving (5). $\square$

### How much content can the inverse have?

Write $B_i$ for the part of $b_i$ supported on $2,5$ and $C$ for
the part of $\gcd(b_1,b_2,b_3)$ coprime to 10. Then

$$
 A\mid (CB_3)^4\mid b_3^4 . \tag{6}
$$

Indeed, at any prime put $e_i=v_p(b_i)$. If $v_p(A)>4e_3$,
the $(3,3)$ entry in (3) forces $v_p(\Delta)=2e_3$.
The entries in column 3 then give $v_p(z_i)>2e_3$ for $i=1,2$,
and the other diagonal entries give $e_1,e_2>e_3$.
But then $\beta$ has depth $e_3$, and $t_1,t_2$ have larger
depth. The $(3,3)$ entry $b_3^2(\beta^2-t_1^2-t_2^2)$ has
depth exactly $4e_3$, a contradiction.

For $p\nmid10$ divide the denominators by their common $p$-part.
The matrix $\Delta Q^{-1}$ is homogeneous of degree 4 in the
denominators. After division, if two denominators are units their
cross entry is a unit. If only $b_i$ is a unit then $\beta$ is
a unit and the $i$-th diagonal entry is a unit. This proves (6).

<a id="arc"></a>

## 3. Counting directions at fixed denominators

Let $g=m_3-n_3$ in A1 and $d=n_3-m_3$ in DD. Set

$$
 D=\begin{cases}-g&\text{in A1},\\ |d-k|&\text{in DD}.\end{cases}
$$

For two lifts in the given digit boxes,

$$
 \sqrt{RR'}\,\|P-P'\|\ll 10^D . \tag{7}
$$

Here $R/R'$ lies between $1/10$ and 10 because the concatenated
numerators have the same length. Also $P_1\le\beta/t_1<2/K$.
For any chosen axis, the distance of a positive unit vector to
that axis's positive unit vector is at most $\sqrt2$ times the
length of its orthogonal projection onto the remaining coordinates.
In DD we have $r_2<10^{k-d+1}$, $r_3<10^{d+1}$ and
$R\ll r_2+r_3$. Hence $r_1\ll 10^{|d-k|}$ and the third axis
gives (7). In A1 with $g=0$, $r_3<10$, $R\ll K$ and $r_1\ll1$,
so use the second axis.

In A1 with $g\ge1$, write $P=(x,y,z)^\top$. We have
$z\le r_3/r_2<10^{2-k-2g}\le1/10$, $x\le1/5$ and $y>0.95$.
Also $t_2/t_1,t_3/t_1\le1/10$. Subtraction of the plane and
sphere equations for two points gives

$$
 |x-x'|\le (|y-y'|+|z-z'|)/10,\qquad
 0.95|y-y'|\le0.2|x-x'|+0.1|z-z'|.
$$

Thus $\|P-P'\|\ll |z-z'|$, and $r_3<10^{1-g}$ gives (7).

Write $\sigma_i=\log B_i$, $\sigma=\sum_i\sigma_i$ and $c=\log C$.
Group the lifts
by $10^j\le J<10^{j+1}$ where $J=\gcd(a_1,a_2,a_3)$.
Apply (5) to the primitive vectors $a/J$. Their radii in (4)
are $R/J$. Distinct directions in one class therefore have
distance $\gg 10^j\sqrt{\Delta/A}/R_{\max}$, with $R_{\max}$
the largest original radius in the group. By (7) the diameter
of the set is $O(10^D/R_{\max})$. All points are on one circle,
the intersection of the sphere with the plane. If all chord lengths
in the set are at most $L$, the set lies in an arc of length at
most $\pi L$. Indeed each shorter arc from a fixed point in the
set has length at most $\pi L/2$.
Consequently (6) and $\sqrt\Delta\gg10^{M+k}$ give at most

$$
 10^{o(M)}(1+10^{F-j})\quad\text{directions},\qquad
 F=2c+2\sigma_3-M-k+D . \tag{8}
$$

Each direction has one primitive positive integral vector and
at most $10^{j+1}$ possible multiples in this group.

### A second count by fixing one numerator

For the same denominators, fixing any one numerator gives at
most $10^{o(M)}$ pairs of remaining numerators. To see this,
every principal binary restriction of $Q$ is nonsingular. For
a pair containing index 1 this follows from $t_1>\beta$.
For the other pair we need $t_2^2+t_3^2\ne\beta^2$. In A1,
$t_2<\beta-b_3$. In DD equality of the sum of squares with $\beta^2$ would imply
$0<\beta-t_2<b_3$ although $\beta-t_2\equiv b_3\bmod 10^{m_3}$.

After fixing a nonzero coordinate, translate the other two by
the rational centre of their quadratic. The constant on the
other side is nonzero since the full matrix is nonsingular
(use the Schur complement). Completing a square and clearing
denominators now gives an injective map of the integral points to

$$
 U^2-eV^2=N,\qquad eN\ne0 ,
$$

with all entries of size $10^{O(M)}$. One may first choose a
nonzero diagonal term using one of the two coordinate vectors
or their sum. These operations use boundedly many rational
operations. Absorb the square part of $e$ into $V$.
If $e=1$ use divisors of $N$. Otherwise the principal ideal
of $U+\sqrt e V$ divides $(N)$ in the quadratic ring of integers.
By unique factorization of ideals there are at most $\tau(|N|)^2$
such ideals, where $\tau$ counts positive divisors. In the
imaginary case there are at most six unit multiples per ideal.
In the real case both embeddings are bounded above by $10^{O(M)}$
and below in absolute value by $10^{-O(M)}$ by the norm.
Successive distinct absolute values in one embedding differ by
a factor at least $(1+\sqrt5)/2$, since their ratio is the
absolute value of a unit with integral trace and norm $\pm1$.
This gives $O(M+1)$ multiples. The second count follows.

In particular the number of actual lifts in a group at fixed
denominators is bounded by

$$
 10^{o(M)}\big(10^j+10^{\min(F,\min_i n_i)}\big). \tag{9}
$$

For the number of directions replace $10^j$ in (9) by 1.

<a id="denominators"></a>

## 4. Factoring the denominators

For $p\nmid10$ remove the common part $C$ and sort the remaining
depths as $E\ge E'\ge0$, the third being 0. If $E>E'>0$, then
exactly one term of $\beta/C$ is a unit. But
$CR=(X^\top a)/(\beta/C)$ must have depth $-E$ by the sphere equation
and coprimality at the unique deepest block. This is impossible.
Thus each such prime remaining after division is either unique
to one index or tied at two. Write

$$
 b_i=C B_i u_i v_j v_l,\qquad \{i,j,l\}=\{1,2,3\}.
$$

The six factors $u_i,v_i$ are pairwise coprime and prime to 10.
The factors $u_i$ contain the unique primes and $v_i$ the ones
missing at index $i$. The same unique-depth argument gives

$$
 \rho u_1u_2u_3=\beta/C=\sum_i L_i u_i,\qquad
 L_i=Y_i B_i v_j v_l,\qquad \rho\in\mathbb Z_{>0}. \tag{10}
$$

Put $u=\sum\log u_i$, $v=\sum\log v_i$. Then
$M=3c+\sigma+u+2v+O(1)$. Group all factors by unit logarithmic
intervals, so expressions in their logarithms used in exponents
vary by $O(1)$ in each group. The $B_i$ have polynomially many
possibilities. Choosing $C,v_i$ costs $10^{c+v+O(1)}$.
Choose the two smallest $u_i$ and recover the last as a divisor
of the other two terms in (10) added together. Alternatively,
choose the smallest $u_i$ and $\rho$, then use

$$
 (\rho u_i u_j-L_l)(\rho u_i u_l-L_j)
   =\rho L_i u_i^2+L_jL_l .
$$

The right side is positive and the divisor bound applies.
Thus the exponent for the number of denominators, up to $o(M)$,
is at most

$$
 c+v+\min(2u/3,M-c-2u/3)
 \le \frac58(M-c)-\frac{\sigma}{2}+O(1). \tag{11}
$$

For the inequality substitute $2v=M-3c-\sigma-u+O(1)$ and maximize
the smaller of the increasing and decreasing affine expressions.

To finish (2), it suffices by (9) and (11) to check

$$
 \min(F,\min_i n_i)\le(c+\sigma)/2+O(1). \tag{12}
$$

In A1, $R\ll10^{k+g}$ and $r_1\le2R/K$, so
$n_1\le m_1+g+O(1)$. Average this with $F$ to get at most
$c+\sigma_3-(m_2+m_3)/2+O(1)$. In DD with $d<k$,
$R\ll10^k$, so $n_1\le m_1+O(1)$ and we obtain the same bound.
For DD with $d\ge k$ average $F$ with $n_2=m_2+k-d$ to get
at most $c+\sigma_3-(m_1+m_3)/2$. In either case $m_3\ge c+\sigma_3$
and the other subtracted length is at least $c$, proving (12).
This also handles the second term of (9) for actual lifts.

<a id="multiples"></a>

## 5. Counting the multiples

We still have to bound the first term $10^j$ in (9), summed
over denominators that actually occur in the group. Choose
$l\in\{2,3\}$ maximizing $n_l-m_l$ among these two, and let
$i$ be the other index in $\{2,3\}$. Since $r_1\le2R/K$,
we have $R\ll10^{n_l-m_l}$ and hence
$n_1+n_i\le m_1+m_i+O(1)$ by the lengths of the full words.
Set

$$
 \begin{gathered}
 p=\log u_1,\quad t=\log u_i,\quad z=\log u_l,\quad
 r=\log v_l,\quad h=v-r,\quad w=(p+t)/2,\quad B=|p-t|/2,\\
 H=c+(\sigma+\sigma_l)/2+h/2,\qquad \eta=(m_1+m_i)/2-j .
 \end{gathered}
$$

Thus $\eta\ge-O(1)$, and the two primitive numerators
$a_1/J,a_i/J$ together have at most $10^{2\eta+O(1)}$ choices.
We give four bounds on the logarithm of the number of denominators
in this group, ignoring $o(M)$.

1. In (10) choose $u_l$ and the smaller of $u_1,u_i$. This gives
   $D_0=c+r+h+z+\min(p,t)$.
2. Fix $C,B_i,v_i$ for all indices and choose the positive integer
   $q=(L_2u_2+L_3u_3)/u_1$. It is divisible by $v_1$ because
   $u_1$ is coprime to $v_1$. We have $q<10^{m_2+m_3-c-p}$ and
   $u_2u_3\mid L_1+q$. The divisors determine $u_2,u_3$, then
   the formula for $q$ determines $u_1$. This gives
   $D_q=c+v+m_2+m_3-c-p-\log v_1=M-c-\sigma_1-2p+O(1)$.
3. Write $a'_j=a_j/J$. At primes of $v_l$ the denominator
   $\beta/C$ is a unit, since just the term at $l$ is a unit.
   Thus $CR/J$ and $Cr_l/J$ are integral there. Clearing the
   other two terms of the sphere gives

   $$
   v_l^2\mid (a'_1 B_i v_1 u_i)^2+(a'_i B_1 v_i u_1)^2 . \tag{13}
   $$

   Fix $C,B_j,v_j$ for all indices and the two primitive
   numerators in (13). Every factor inside the squares is a unit
   modulo $v_l$, by the factorization and blockwise coprimality.
   For each square root of $-1$ modulo $v_l^2$ the ratio $u_1/u_i$
   is fixed modulo $v_l^2$. There are $10^{o(M)}$ such roots
   by the Chinese remainder theorem since $v_l$ is odd. This
   includes the trivial modulus. Distinct coprime pairs have
   distinct real ratios, spaced by at least $v_l^2/10^{2t+O(1)}$
   by cross multiplication, inside an interval of length
   $10^{p-t+O(1)}$. Recover $u_l$ as a divisor from (10).
   This gives $D_s=c+r+h+2\eta+2\max(w-r,0)$.
4. Instead choose $C,B_j$, the two $v_j$ other than $v_l$,
   the two primitive numerators and both $u_1,u_i$. The positive
   right side of (13) determines $v_l$ up to divisor choices,
   and again (10) gives $u_l$. This gives $D_v=c+h+2\eta+2w$.

Let $\lambda=M-j-\min(D_0,D_q,D_s,D_v)$. In the following
linear comparisons we omit additive $O(1)$ from logarithmic
intervals. Substitute

$$
 M=3c+\sigma+2r+2h+2w+z,\qquad
 j=c+(\sigma-\sigma_l)/2+w+r+h/2-\eta .
$$

In the order of the four counts this gives

$$
 \begin{aligned}
 \lambda&\ge H+B+\eta,\\
 \lambda&\ge \eta+w-r-H-2B,\\
 \lambda&\ge H+z+w-\eta-2\max(w-r,0),\\
 \lambda&\ge H+z+r-w-\eta .
 \end{aligned} \tag{14}
$$

For the second inequality use $p-t\ge-2B$ and
$(\sigma_1-\sigma_i)/2-h/2\ge-H$. Since $3c+\sigma+2h\le4H$, if $w\ge r$
the first two bounds give $w-r\le3\lambda-H-3\eta$.
The third then gives

$$
 M\le4H+4w-2(w-r)+z
 \le4\lambda+4\eta+6(w-r)-3z
 \le22\lambda+O(1).
$$

If $r\ge w$, the last two bounds give

$$
 M\le4H+4w+2(r-w)+z
 \le6\lambda+6\eta+O(1)\le12\lambda+O(1).
$$

There is a further saving because the same factor $v_l$ that
appears in (13) divides the **gap** on the primitive sphere.
Put $q_*=\operatorname{lcm}(b_1,b_2,b_3)$,
$Y_s=q_*a'_s/b_s$ and $H'=q_*R/J$. These are integers, for
$H'$ by the sphere. At each prime of $v_l$ the quotient
$\beta/C$ is a unit, so $CR/J$ is integral locally by the word.
It follows that $v_l$ divides both $H'$ and $Y_l$. In particular
$$
 \frac{2}{b_l}\le\frac{2a'_l}{b_l}
 <\frac{q_*}{v_l}\left((a'_1/b_1)^2+(a'_i/b_i)^2\right)
$$
by factoring $H'^2-Y_l^2$. Both primitive numerators on the
right are at most $10^{2\eta+O(1)}$. Also
$$
 \log(q_*/v_l)\le c+\sigma+2w+z+h,\quad
 m_l=c+\sigma_l+z+h+O(1),\quad
 \min(m_1,m_i)\ge c+r+w-B .
$$
Taking logs gives
$$
 r\le(\sigma+\sigma_l)/2+z+h+B+2\eta+O(1)
     \le H+z+\lambda+\eta+O(1),
$$
where the last inequality uses $B\le\lambda-H-\eta+O(1)$.
When $w\ge r$ this gives
$$
 M\le4H+4r+2(w-r)+z
     \le10\lambda+6H-2\eta+5z+O(1).
$$
The earlier bound in this case, retaining the negative terms,
was $M\le22\lambda-6H-14\eta-3z+O(1)$.
Adding three copies of the new bound and five of the earlier
one gives $8M\le140\lambda+O(1)$. This holds also for $r\ge w$
by the bound $M\le12\lambda+O(1)$.

Thus the contribution from $10^j$ in (9) is at most
$10^{(33/35)M+o(M)}$. The other term was bounded by (2)'s
exponent in (12). Summing over the polynomially many groups
proves (1).
