# DD and A1. Simple prime factors of the denominator discriminant

<a id="result"></a>

## 1. A lower bound with coefficient one

Assume [(V)](window-torus.md#scope). Use the
[weighted terms](word-amplifications.md#result)
$A_i=Y_i b_i$ and $L_i=X_i/Y_i$, and put
$$
   \Delta=\sum_{i=1}^3 L_i^2 A_i^2-(A_1+A_2+A_3)^2,\qquad
   C_0=\gcd(b_1,b_2,b_3),\qquad \Delta_0=\Delta/C_0^2 .
$$
Suppose that $A_1/A_3,A_2/A_3$ are algebraically independent
over $K_0=F(L_1,L_2)$ on the sequence at scale $S=m_1+m_2$.
Then
$$
     \boxed{\quad
      \sum_{p\ne2,5,\ v_p(\Delta_0)=1}\log_{10}p
                               \ \ge\ S-o(S).\quad}           \tag{1}
$$
All these primes are $1\bmod 4$ by
[the two-square identity](common.md#c05). In particular
the discriminant cannot be a square times a rational
factor of height $o(S)$. By the [surface theorem](word-small-amplifications.md#result),
(1) holds on **every** sequence with $|s_2|+|s_3|=o(S)$.
Indeed any failure by a fixed positive proportion passes
to a sequence field satisfying that theorem.

Here is a stronger form. In all limits use logarithms to
base ten divided by $S$. Put
$$
 r=\lim m_1/S,\quad s=\lim m_2/S,\quad m=\lim m_3/S,
 \quad k=\lim (s_2+s_3)/S,\quad d=\lim s_3/S .
$$
For $p\ne2,5$ subtract $a_p=v_p(C_0)$ from the three
denominator depths. By [the four lines](word-conic.md#outside)
the positive depths that remain consist of one depth
or two equal depths, if any. Write $u_{ip}$ for a single
depth at index $i$, and $t_p$ for the common depth in
the two-index case, using zero otherwise. Let
$$
 \begin{gathered}
   A=\lim S^{-1}\sum_{p\ne2,5}a_p\log_{10}p,\qquad
   U_i=\lim S^{-1}\sum_{p\ne2,5}u_{ip}\log_{10}p,\qquad
   J_*=\lim S^{-1}\sum_{p\ne2,5}t_p\log_{10}p,\\
   \nu_p(f)=\lim v_p(f)/S,\qquad
   E_i=\sum_{p=2,5}\nu_p(b_i)\log_{10}p .
 \end{gathered}
$$
Thus $J_*$ is the limiting size of the
[shared integer](word-shares.md#result). The digit lengths give
$$
           1+m=\sum E_i+3A+\sum U_i+2J_* .                  \tag{2}
$$
In (1) the lower bound after division by $S$ and passage
to the limit is in fact
$$
                  1+2\max(k,d-r)+E_1+A+\sum U_i .            \tag{3}
$$

<a id="test"></a>

## 2. Using the differential at all places

Let $\theta$ be the logarithmic volume of the decimal torus
of $L_1,L_2$ over $F$. By independence we can use the top form
$$
              \eta=\theta\wedge d\log(A_1/A_3)
                               \wedge d\log(A_2/A_3)
$$
on the product of the torus and the denominator plane.
For a fixed finite list of expressions
$\eta=g\,d\log z_1\wedge\cdots\wedge d\log z_h$
include the displayed one, so the maximum order of $g$
is always nonnegative. We use the following consequence
of the [top differential proof](window-torus.md#volume).

* At infinity and at 2 and 5 we can count the largest of
  $-\log_{10}|g|_v$ in this list.
* At $p\ne2,5$ we can count
  $(\max_g v_p(g)-1)\log_{10}p$. When all three $A_i$
  have the same order we can replace this by its maximum
  with zero.

The sum of these contributions is at most $o(S)$.
Indeed take the enlarged boundary $D'$ in that proof for
the whole finite list, including the torus and coordinate
boundaries. The local height of the divisor of the
absolute top form plus $D'$ bounds every one of the
displayed coefficient heights from below. Outside the
three places the truncated count costs at most one copy
of $\log_{10}p$. When the three orders agree the point
reduces to the open torus in the plane, where the form
is regular before enlarging the boundary. There the
local height of $D'$ already pays the count. These
comparisons hold up to the same errors from models and
the small base as in that proof, of total size $o(S)$.
In particular no choice of a new variety for each prime
is involved.

### At the decimal primes

Use the chart $A_1=1$ with coordinates
$x=A_2/A_1,\ y=A_3/A_1$, and let $D_x,D_y$ denote
the logarithmic partial derivatives. For
$f=\Delta/A_1^2$,
$$
                         D_y D_x f=-2xy .
$$
Changing one logarithmic differential using $f$ or
$D_x f$ gives gains $v_p(f)-v_p(D_x f)$ or
$v_p(D_x f)-v_p(D_yD_x f)$, respectively, as in
[the mixed derivative argument](word-conic.md#finite).
Their maximum is at least the average. Consequently
at $p=2,5$ the limiting contribution before multiplying
by $\log_{10}p$ is at least
$$
                \tfrac12(\nu_p(\Delta)-m-\nu_p(b_2)
                                               -\nu_p(b_3)). \tag{4}
$$
Use just zero at the real place.

<a id="outside"></a>

## 3. A prime outside 2 and 5

Fix $p\ne2,5$ and put $b=v_p(\Delta_0)$. Normalize the
three $A_i$ by one of minimum order, say $A_j$. In the
following calculation write $Z_i=A_i/A_j,\ B=\sum Z_i$,
$f=\Delta/A_j^2$, so $v_p(f)=b$. For $i\ne j$ we can
replace $d\log Z_i$ by $d\log f$, giving coefficient
$f/D_i f$ up to sign, where
$$
                   D_i f=2Z_i(L_i^2 Z_i-B).
$$
We show that the contribution in units of $\log_{10}p$
is at least
$$
                   \frac{b-\mathbf 1_{b=1}}2-t_p             \tag{5}
$$
up to errors of total logarithmic weight $o(S)$.

* **Two positive depths.** For either vanishing entry
  $v_p(D_i f)=t_p$, since $B$ is a unit. The available
  bound is $\max(0,b-t_p)-1$, at least (5) since
  $t_p\ge1$ and $b$ is an integer.
* **One positive depth.** Now $v_p(B)$ is at least that
  depth by [complement divisibility](common.md#c04).
  For the other unit $Z_i$ the derivative $D_i f$ is
  a unit. Moreover changing to $d\log B$ gives a gain
  at least one. Thus we get $\max(1,b)-1$, as required.
* **Three units.** We can take $j=3$. Put $a$ equal to
  the minimum valuation of $f$, its two logarithmic
  derivatives in $Z_1,Z_2$, and all its logarithmic
  derivatives in the torus characters. Nonzero derivatives
  suffice. The bound is $\max(0,b-a-1)$, since we may
  replace any one logarithmic differential in the product
  by $d\log f$. It suffices to show that the sum of
  $a\log_{10}p$ here is $o(S)$.

For the last point suppose $a>0$. Modulo $p^a$ the two
derivatives give $L_i^2 Z_i=B$ for $i=1,2$. Substituting
in $f=0$ gives $B=1$ since $Z_3=L_3=1$.
Hence $Z_1+Z_2=0$ modulo $p^a$. If the exponent
vectors of $L_1,L_2$ differ, pick a torus coordinate
in which they have distinct integral exponents $h_1,h_2$.
The derivative there gives
$$
        0\equiv 2(h_1 L_1^2 Z_1^2+h_2 L_2^2 Z_2^2)
          \equiv 2(h_1-h_2)Z_1\pmod{p^a}.
$$
These errors are bounded in total by a fixed integer.
If the vectors agree, $L_1/L_2\in F$ and the congruences
give $a\le v_p(1+(L_1/L_2)^2)$. This nonzero rational
has height $o(S)$, giving the asserted error also in
this case. The torus derivatives here are formal
derivatives over $F$ with the normalized plane coordinates
held fixed.

## 4. Summation

Since $L_1 A_1>5\beta$, the exponent of $\Delta$ at
infinity in absolute size is $2(1+m+\max(k,d-r))$.
Use (5) summed over the outside primes. The limiting
sum of the $b\log_{10}p/S$ there is
$$
  2(1+m+\max(k,d-r))-2A-\sum_{p=2,5}\nu_p(\Delta)\log_{10}p .
$$
Adding (4) cancels the two orders of $\Delta$.
The bound of Section 2 therefore forces the limiting
left side of (1), divided by $S$, to be at least
$$
            2(1+m+\max(k,d-r))-2A-2J_*-m-E_2-E_3 .
$$
By (2) this is (3).
