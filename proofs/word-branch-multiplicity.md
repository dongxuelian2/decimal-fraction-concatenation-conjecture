# DD and A1. When a high multiplicity on the torus does not suffice

<a id="result"></a>

## 1. An edge of the branch polygon

Keep the [double-cover hypotheses](word-branch-triangles.md#result).
In particular this is a conditional result under (V) for
$|s_2|+|s_3|=o(m_1+m_2)$ and joint degree two over the
denominator plane. Use the [prime counts](word-square-values.md#test)
and write
$$
  (a,b,c)=(J_1,J_2,J_3),\qquad
  (u,v,w)=(U_1,U_2,U_3),\qquad
  T=a+c,\quad J=T+b .
$$
Here $a,c$ count the outside primes shared by positions $2,3$
and $1,2$, respectively, with their depths after removing common
content. $E_i$ counts the decimal depths of $b_i$ at scale
$m_1+m_2$. Let $\mu$ be the largest geometric multiplicity
of the branch equation $f$ on the plane torus. Assume

* $a,c>0$ and $E_1=E_2$,
* at each [point $P_i$](word-square-values.md#test) with $U_i>0$
  the multiplicity of $f$ is at most one.

Then some edge polynomial of the Newton polygon of $f$ has a
**nonzero root of multiplicity at least $\max(3,\mu)$**.
In particular arbitrary singularities on the torus alone
cannot account for the [triple point alternative](word-branch-triangles.md#result).
The result includes $b=0$.
The [actual direction](word-branch-direction.md#result)
sharpens this conclusion for $E_1=E_2$. The ratio
$XZ/Y^2$ must be exponentially close to a nonzero element
of $F$ at one of the three distinguished places.

Here is a version allowing unequal decimal depths. Write
$b/T=j-1+\epsilon$ with $j\ge1$ integral and $0\le\epsilon<1$.
When $\epsilon>0$ one may replace $E_1=E_2$ by
$$
          -c<E_1-E_2<a,\qquad |E_1-E_2|<(1-\epsilon)T .      \tag{1}
$$
The case $\epsilon=0$ uses a separate
[equality argument](word-branch-multiplicity-equality.md#result).

<a id="point"></a>

## 2. A unique rational point

Suppose the asserted edge is absent. Then $\mu\ge3$ by the
triple point alternative. All edge multiplicities are strictly
less than $\mu$. Apply the
[square-value test](word-square-values.md#sharper) with
tensor power $\mu$. At each $P_i$ the multiplicity is bounded
by the contact on its side, since there is no coordinate factor.
All single-depth costs vanish by our hypothesis and the
odd saving there. For $P$ the polygon of $f$ in $(x,z)=(X/Y,Z/Y)$
and $Q,Q_0$ the [polygons of orders](word-newton-area.md#normals),
write $P\cdot Q$ for mixed area, in the convention
$P^2=$ double area. We obtain
$$
         P\cdot Q_0\le P\cdot Q\le\mu J,\qquad P^2\le\mu^2 .  \tag{2}
$$
The last bound uses $Q^2\ge J^2$. A segment for $P$ is
impossible here since a reduced polynomial in one primitive
monomial has no multiple point on the torus.

There is a unique torus point of multiplicity $\mu$.
Intersect $f$ with a general linear combination of its two
logarithmic derivatives. The latter has support in $P$
and no common torus component with $f$ by reducedness and
characteristic zero. Its multiplicity at each such point
is at least $\mu-1$. The [intersection bound](word-branch-auxiliary.md#intersection)
would give $P^2\ge2\mu(\mu-1)>\mu^2$ for two points.
Uniqueness gives a point $p$ rational over $F$.

<a id="support"></a>

## 3. Mixed area for one factor

Use [inverted exponents](word-branch-auxiliary.md#result).
For a geometric factor write $R$ for its normalized polygon
in $U=1/x,V=1/z$, and $M$ for the multiplicity of this
factor at $p$. Write $I,K,h,h_0$ for its maxima in the two
coordinates, maximum sum and minimum sum as there.
Define $C_R=(-R)\cdot Q_0$. Mixed area is additive under
products of polynomials and unaffected by translations.
We will show
$$
                         C_R\ge M J .                         \tag{3}
$$
Thus (2) will force equality for **each** irreducible factor.
In particular each must pass through $p$, since a nonconstant
factor has positive mixed area against $Q_0$ of positive area.

With $G$ the common outside weight, set
$$
 \begin{aligned}
       s&=T+E_2+G+v,& t&=T+E_1+G+v,\\
       r&=b+c+E_1+G+u,& l&=a+b+E_2+G+w .
 \end{aligned}
$$
Applying the eight [normals of $Q_0$](word-newton-area.md#normals)
directly to $-R$ gives
$$
       C_R= b h+u I+w K-v h_0+H_R(-r,s)+H_R(t,-l).            \tag{4}
$$
For the possible factor $U-U(p)$ this is $b+u+t\ge J$.
For every other factor we have $I,K\ge M$ by the
[width argument](word-branch-auxiliary.md#auxiliary).
Let $d=h-M\ge0$.

Take $(i_1,k_1)$ and $(i_2,k_2)$ maximizing $k-ji$ and
$i-jk$, respectively. We have
$$
        i_1,k_2\le d,\quad k_1,i_2\ge h_0,\quad
                          k_1\ge i_1,\quad i_2\ge k_2 .       \tag{5}
$$
For the first inequality a point with $k=K$ has $i\le h-K\le d$,
so no point with larger $i$ can beat it. Use $i=I$
for the other maximum. For the rest use the points on $i=0$
and $k=0$ and $j\ge1$.

<a id="cost"></a>

## 4. The gain from the auxiliary curve

In (4) evaluate at the points in (5) and use
[the intersection inequality](word-branch-auxiliary.md#result)
$$
                (j-1)h+k_1-ji_1+i_2-jk_2\ge jM .
$$
This gives
$$
 \begin{aligned}
 C_R-MJ\ \ge{}&
  \epsilon T d+(a-\epsilon T)i_1+(c-\epsilon T)k_2\\
 &+u(I-i_1)+w(K-k_2)+v(k_1+i_2-h_0)\\
 &+G(k_1-i_1+i_2-k_2)+E_1(i_2-i_1)+E_2(k_1-k_2).             \tag{6}
 \end{aligned}
$$
In particular the $G$ term and the terms on the second line
are nonnegative. Put $\Delta=E_1-E_2$, and write $y_+=\max(y,0)$.
Combining the common part of $E_1,E_2$ with $G$, the last
two terms cost at most $\Delta_+i_1+(-\Delta)_+k_2$.
Consequently the right side of (6) is at least
$$
   d\left(\epsilon T-(\epsilon T-a+\Delta_+)_+
                         -(\epsilon T-c+(-\Delta)_+)_+\right).             \tag{7}
$$
For $E_1=E_2$ this is nonnegative. When $\epsilon>0$ the
parenthesis is strictly positive under (1), by taking zero,
one or two of the positive parts. This proves (3).

If $M>0$ and $d=0$, then $I=K=h=M$ and $R$ contains
$(M,0),(0,M)$. In (4) the two maxima are at least $sM,tM$,
so $C_R>MJ$ since $T>0$ and $h_0\le M$. Thus no factor
except possibly $U-U(p)$ can give equality for $\epsilon>0$.
That single line cannot give multiplicity $\mu\ge3$ since
$f$ is reduced. This proves the result for $\epsilon>0$.

For $\epsilon=0$ all inequalities in (6) must be equalities
on each factor with $I,K\ge M$. The
[consecutive indices](word-branch-multiplicity-equality.md#result)
then determine a containing polygon and give the contradiction.
