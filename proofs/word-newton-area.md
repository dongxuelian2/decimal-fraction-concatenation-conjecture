# DD and A1. A degree-independent area bound

<a id="result"></a>

## 1. The bound

Assume [(V)](window-torus.md#scope) and use the hypotheses of the
[square-value inequality](word-square-values.md#test), including its
[smaller powers](word-square-values.md#sharper). Write $X,Y,Z$ for the
weighted denominator entries. Suppose the test polynomial has no
coordinate factor. Let $P$ be the convex hull of the pairs $(i,k)$
for its terms $X^iY^{n-i-k}Z^k$. Use $P^2$ for **twice** its area.

Write $d_i$ for the cost at $U_i$ in the inequality, usually the
multiplicity $u_i$ at $P_i$, with the allowed saving of one when
$u_i<h$ is odd. Let $J=J_1+J_2+J_3>0$. We will use
$$
 \boxed{\begin{aligned}
  d_1=d_2=d_3=0 &\quad\Longrightarrow\quad P^2\le h^2,\\
  d_j=0\ (j\ne i),\quad i=1,3
                &\quad\Longrightarrow\quad P^2\le h^2+d_i^2 .
 \end{aligned}}                                               \tag{1}
$$
These bounds also apply to a residual factor whenever the same
local estimates with the stated costs hold. The following
information about equality will be important.

* With no costs, equality forces all $U_i=0$.
* With one cost $0<d_i\le h$, equality forces $d_i=h$,
  $U_i=J$, and the width of $P$ in the exponent of the $i$-th
  variable is $h$.
* In either equality case $P$ is a translate of $(h/J)Q_0$
  for the polygon $Q_0$ described below.

<a id="normals"></a>

## 2. The polygon of orders

Abbreviate the [prime counts](word-simple-primes.md#result) by
$$
 (a,b,c)=(J_1,J_2,J_3),\quad (u,v,w)=(U_1,U_2,U_3),\quad
 e=E_1,\quad f_2=E_2,\quad G=A .
$$
Then $r=e+G+u+b+c$, $s=f_2+G+v+a+c$,
$m-E_3=G+w+a+b$. Use $H_P(\xi)=\max_{p\in P}\xi\cdot p$.
Consider the following vectors in counterclockwise order,
ignoring zeros and combining parallel vectors with the same direction.
$$
 \begin{gathered}
 (a,0),\quad(v,v),\quad(0,c),\quad
 (-s-e+f_2,m+f_2-E_3),\\
 (-u,0),\quad(-b,-b),\quad(0,-w),\quad(r,-s).
 \end{gathered}                                               \tag{2}
$$
They sum to zero. Rotate each a quarter turn counterclockwise
to get the successive edges of $Q_0$. Thus each original vector
is an outward unit normal times edge length.

At $p=2,5$ write $\epsilon_{ip}=\nu_p(b_i)\log_{10}p$,
$s_p=s\log_{10}p$, $m_p=m\log_{10}p$, with orders normalized
by $S$. Replace the fourth vector by the two vectors
$$
         D_p=(-s_p-\epsilon_{1p}+\epsilon_{2p},
                         m_p+\epsilon_{2p}-\epsilon_{3p}).
$$
Sort again and construct $Q$ by the same rotation. Then
$$
                  \sum_{\xi\text{ for }Q} H_P(\xi)
                          \le hJ+\sum_i d_i U_i .             \tag{3}
$$

Indeed the last vector of (2) selects the term at infinity.
The fourth selects the term at the decimal primes. In the
[comparison of orders](word-square-values.md#open) one may
choose a term separately at each of those primes, giving $D_p$.
In the chart $Y=1$ the other maxima in (2) sum to
$$
      a(n-v_1)+vn+c(n-v_3)-b v_2 ,
$$
since $\min i=\min k=0$, $\max(i+k)=n$, and $v_i$ are the
vertex multiplicities. Substitution into the comparison gives
(3). Combining the two decimal vectors is always allowed by
subadditivity. We keep them separate to control a possible large
decimal depth in the second or third denominator.

<a id="decimal"></a>

## 3. The two decimal vectors

Put $\ell_1=\sum_p (-(D_p)_2)_+$ and
$\ell_3=\sum_p ((D_p)_1)_+$ with $t_+=\max(t,0)$.
Then the horizontal and vertical widths of $Q$ are respectively
$$
 W_1=J+G+f_2+v+w+\ell_1,\qquad
 W_3=J+G+e+u+v+\ell_3 .
$$
This follows by summing positive edge components. We have
$$
                        u\le W_1,\qquad w\le W_3 .            \tag{4}
$$
In fact the reduced sum of the two entries of $Y:Z$ is divisible
by the single outside depths at 1, by
[complement divisibility](common.md#c04). Its normalized log
size is $s+m-G-a-E_3+\ell_1$, since the outside common part
has size $G+a$ and the decimal common part has size
$E_3-\ell_1$. This is $W_1$. For $X:Y$ first cancel the common
positional power, then use $r+s-G-c-f_2+\ell_3=W_3$.

We claim
$$
                      Q^2\ge Q_0^2+u\ell_1+w\ell_3 .         \tag{5}
$$
The signed double area of a closed list is the sum of the
determinants of all ordered pairs of vectors, earlier one first.
Angular sorting maximizes this sum. To see this, take a maximizing
order. Moving an edge past any block that follows it cannot
increase the sum. Hence every vertex lies on the left of each
oriented edge or on its line, using cyclic invariance. In the
noncollinear case the path goes around its convex hull a whole
number $t$ of times. Sorting gives a dilate by $t$, with area
at least that of all the traversals together. The collinear
case has zero area throughout.

Write the fourth vector as $(-B,C)$ with
$B=s+e-f_2\ge0$ and $C=m+f_2-E_3\ge w$.
For a part $D=(x,z)$ the gain from putting it just before
the other part is $Cx+Bz$.

* If $x>0,z\ge0$ the gain is at least $wx$. If $x\le0,z<0$,
  put it after the other part and after $(-u,0)$, gaining
  $-Cx-Bz-2uz\ge u(-z)$.
* If both excesses occur on different parts, put the part
  with positive first coordinate first, and move the part
  with negative second coordinate past $(-u,0)$. The two
  gains $w\ell_3$ and $2u\ell_1$ are then both available.
* If both occur on one part $(\ell_3,-\ell_1)$, compare
  putting this part first with putting it after $(0,-w)$.
  The determinants between the two parts cancel in the
  average. The average gain is
  $u\ell_1+b(\ell_1+\ell_3)+w\ell_3$.

Without any excess take the better order of the two parts.
This proves (5). In particular the gain is always at least
$|\det(D_2,D_5)|$ by comparing the two adjacent orders
when only nonnegativity of the gain is needed.

<a id="area"></a>

## 4. The area comparison

Expanding (2) gives
$$
 \begin{aligned}
 Q_0^2={}&J^2+a(f_2+G)+b(e+f_2+2G)+c(e+G)\\
        &+v(e+f_2+2G+3J-b)+v^2\\
        &+u(J+b+f_2+G+v)+w(J+b+e+G+v)+2uw .
 \end{aligned}                                                \tag{6}
$$
In particular $Q^2\ge J^2$, strictly if any $U_i>0$. Combining
(4) through (6) gives both
$$
                  Q^2\ge J^2+u^2,\qquad Q^2\ge J^2+w^2 .
$$
For example, keep $uW_1$ on the right for the first inequality.
Equality there with $u>0$ requires $v=w=b=0$ and $u=W_1\ge J$.
For the second, equality with $w>0$ requires $u=v=b=0$ and
$w=W_3\ge J$.

For completeness, the planar mixed area inequality here is
$$
                   \sqrt{P^2Q^2}\le\sum_{\xi\text{ for }Q}H_P(\xi).
$$
The sum on the right is the derivative of ordinary area of
$Q+tP$ at zero, by displacement of its edges. The same edge
description, merging the ordered lists, gives a quadratic
polynomial with leading coefficient the area of $P$.
For polygons of area one take horizontal slices at the
heights enclosing fraction $y$ of the area from below.
If their lengths are $l_1,l_2$, the heights have derivatives
$1/l_1,1/l_2$. At the sum of the first height and $t$ times
the second, the sum polygon contains an interval of length
$l_1+t l_2$. Integrating gives area at least $(1+t)^2$ by
$(l_1+t l_2)(1/l_1+t/l_2)\ge(1+t)^2$. Rescaling proves the
inequality. Equality for polygons of positive area forces the
lengths to coincide almost everywhere after normalization.
The heights then differ by a constant. The slopes of the left
endpoints as functions of height must agree wherever both
are linear, since opposite shifts of the two heights preserving
their weighted sum would otherwise extend the interval on the
left on a whole open range. Thus equality means homothety.

Use (3) and Cauchy–Schwarz to obtain (1). In the one-cost
equality case $U_i/J=d_i/h$, so $U_i\ge J$ forces
$d_i=h$ and $U_i=J$. The width assertion follows by scaling.
In both equality cases $Q^2=Q_0^2$ and
$\det(D_2,D_5)=0$. The parts have the same direction when
nonzero. Indeed opposite parts would add a nontrivial segment
to $Q_0$ and increase its positive area. Thus we can use
$Q_0$ itself in the homothety.
