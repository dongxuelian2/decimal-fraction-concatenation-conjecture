# DD and A1. Counting denominators at a fixed numerator direction

<a id="result"></a>

## 1. An unconditional bound from a sextic

Fix all six lengths in [the original problem](common.md#c01)
with $k=s_2+s_3>0$, and a primitive numerator direction
$a'=(a_1',a_2',a_3')$. Write
$$
 M=\sum m_i,\qquad
 C=\gcd(b_1,b_2,b_3),\qquad
 c\le\log_{10} C<c+1 .
$$
Count the projective denominator directions admitting a lift in
this interval. Uniformly in the data their number is at most
$$
        \boxed{\quad 10^{\max(0,M+m_1-k-6c)/18+o(M)} .\quad}     \tag{1}
$$
In particular a fixed numerator direction admits only
$10^{o(M)}$ denominator directions if $k+6c\ge M+m_1$.
One can restore the common factor $C$ at a cost of at most
$10^{c+1}$. We use this estimate in the
[joint count including all numerator multiples](word-gap-count.md#result).
The proof does not use a height conjecture.
With further data fixed one can also
[impose a congruence before the determinant](word-integral-count.md#shear).

The key point is that the equation itself has a large coefficient
after rescaling the variables by the side lengths of the box.
Using all complementary minors allows us to save its full
contribution even when many coefficients have the same size.

<a id="equation"></a>

## 2. The size of the equation

Let $J$ be the multiplier in $a=Ja'$ and take
$j\le\log_{10}J<j+1$. There are $O(M)$ choices for this
integer interval by [C11](common.md#c11). Write
$$
 \begin{gathered}
    R=\max(s_2,s_3),\quad \ell\in\{2,3\},\quad s_\ell=R,\qquad
              \{i,\ell\}=\{2,3\},\\
    X=(10^{n_2+n_3},10^{n_3},1),\qquad
    Y=(10^{m_2+m_3},10^{m_3},1),\qquad \alpha'=X\cdot a' .
 \end{gathered}
$$
By [the length comparison](word-line-search.md#filter),
$n_1=m_1+R-k+O(1)$.

Use projective coordinates $b/C$ in the box with side lengths
$T_h=10^{m_h-c}$, $1\le h\le3$. With indeterminates $x_h$,
divide the following polynomial by its integer content to get $F$:
$$
   (\alpha' x_1x_2x_3)^2
       -(Y\cdot x)^2\sum_h (a'_h)^2\prod_{s\ne h}x_s^2 .       \tag{2}
$$
If a lift exists, this is a geometrically irreducible sextic,
smooth at every lift. Indeed, on the open set where all $x_h$
and $Y\cdot x$ are nonzero, setting
$w_h=a'_h(Y\cdot x)/(\alpha' x_h)$ identifies the equation with
[the smooth cubic section of the sphere](word-dual-differential.md#curve).
The second equation there is $\sum Y_h a'_h/w_h=\alpha'$
and the inverse is $[a'_h/w_h]_h$. These are inverse regular
maps on the open sets, with the sphere equation equal to (2)
up to a unit. No coordinate line or line $Y\cdot x=0$ is a
component of (2).

Write $\|F(Tx)\|$ for the largest absolute coefficient after
the diagonal substitution $x_h\mapsto T_h x_h$. The content
divides $(a'_1)^2$ by the coefficient of $x_2^2 x_3^4$.
The coefficient of $x_1^4 x_i^2$ before removing content is
$-Y_1^2(a'_\ell)^2$. Hence with base-ten logs
$$
 \begin{aligned}
 \log\|F(Tx)\|
 &\ge 2\big(2M+R-j-3c-(n_1-j)\big)-O(1)\\
 &=2(2M-m_1+k-3c)-O(1).
 \end{aligned}                                                 \tag{3}
$$
All coefficient heights in (2) and the sizes of the input
coordinates have logarithms $O(M)$ by C11.

<a id="minors"></a>

## 3. A bound for the common multiplier of the minors

Let $N_t=\binom{t+2}{2}$. Fix an auxiliary degree $t\ge6$,
put $d_*=N_{t-6}$ and $h=N_t-d_*=6t-9$. Evaluate all the
degree $t$ monomials at $h$ integral representatives $b/C$
from the box, obtaining an $h$ by $N_t$ matrix $E$.
Let $A$ be the $d_*$ by $N_t$ matrix of coefficients
of all degree $t-6$ monomials times $F$, in the same column order.
Then $EA^\top=0$.

Suppose $E$ has rank $h$. Its maximal minors are the complementary
maximal minors of $A$ times signs and **one nonzero integer** $z$.
Indeed over the rationals this follows by putting the independent
rows of $A$ in the form $(I\ B)$ by a column permutation and row
operations. A basis for the orthogonal space is $(-B^\top\ I)$,
which gives the complementary minors by expansion along the
identity columns. The multiplier is integral because the maximal
minors of $A$ have gcd one. At every prime its rows remain
independent by injectivity of multiplication by the nonzero
reduction of the primitive polynomial $F$. In particular $|z|$
is the gcd of the maximal minors of $E$.

Give a column with monomial $x^a$ weight $T^a=\prod_h T_h^{a_h}$.
In the matrix of multiplication by $F(Tx)$, a maximal minor on
columns $I$ equals the corresponding minor of $A$ times
$$
               \prod_{a\in I} T^a\ \bigg/\!
                    \prod_{|b|=t-6} T^b .
$$
Some such minor has absolute value at least
$c_t\|F(Tx)\|^{d_*}$ with $c_t>0$ depending only on $t$.
To see this, normalize the coefficient maximum to 1.
On that compact set the maximum of the absolute minors is
continuous and never zero by injectivity over the reals.
On the complementary columns the minor of $E$ has absolute
value at most $h!\prod_{a\notin I} T^a$. Comparing gives
$$
 \begin{aligned}
 \log |z|
 &\le
 \frac{tN_t-(t-6)N_{t-6}}{3}(M-3c)
             -N_{t-6}\log\|F(Tx)\|+O_t(1)\\
 &\le t^2(M+m_1-k-6c)+O(tM)+O_t(1) .                         \tag{4}
 \end{aligned}
$$
For the first line use symmetry of the three exponents of
all monomials of a fixed degree. The second uses (3).

<a id="classes"></a>

## 4. One residue class at a time

Fix $\epsilon>0$ and write $B=\max(0,M+m_1-k-6c)$.
Use primes with
$$
                   \log p=B/18+\epsilon M+O_\epsilon(1).
$$
A bounded list depending on $\epsilon$ suffices so that
each point has smooth reduction at some prime on the list.
Indeed one partial derivative is a nonzero integer of size
$10^{O(M)}$ at this point, so at most $O(1/\epsilon)$ primes
of this size can divide it. Take more than this many distinct
primes by successive applications of Bertrand's postulate.
The representative is primitive. Assign each point to one
such prime and its projective residue class. There are $O(p)$
classes at each prime, by the degree bound for a nonzero
polynomial over a finite field applied on the affine charts.

For $h$ points in one such class every maximal minor of $E$
is divisible by $p^{h(h-1)/2}$. In fact dehomogenize at a
coordinate which is a unit and remove unit row factors.
An affine partial derivative is a unit by smoothness and
Euler's identity. Use one of the points as origin for the
other coordinate $u$. The implicit coordinate has a power
series in $u$ over $\mathbb Z_p$, obtained recursively since
the derivative is a unit. It converges for $u\in p\mathbb Z_p$
and gives the unique solution in this residue class for the
given $u$, by the unit derivative. Every column is therefore
evaluation of an integral series on $h$ arguments divisible by
$p$. Expanding by multilinearity, only distinct exponents
can contribute to a nonzero determinant. Their sum is at
least $h(h-1)/2$, proving the divisibility.

Under full rank this lower bound applies to $z$. Since
$h(h-1)/2=18t^2+O(t)$ and $B=O(M)$, it contradicts (4)
on first choosing $t$ sufficiently large in terms of $\epsilon$
and then $M$ sufficiently large. Thus all the rows in the
class together have rank less than $h$. There is a homogeneous
form of degree $t$ vanishing on the class outside the space
of multiples of $F$. By Bézout there are at most $6t$ points.
Summing over the classes and taking arbitrary $\epsilon>0$
proves (1).

The [finite checks](../checks/word/gap_count.py) include the two
coefficients of (2), the leading coefficient of (4) and the
complementary minors on small matrices.
