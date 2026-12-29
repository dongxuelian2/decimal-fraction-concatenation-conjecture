# DD and A1. One line per tuple of local conditions

<a id="result"></a>

## 1. A test using only the denominators and digit lengths

Fix $b_1,b_2,b_3$ and three positive numerator lengths. Assume
$k=s_2+s_3\ge1$. Use the notation of [the spacing lemma](word-spacing.md#spacing)
$$
\begin{gathered}
 M=m_1+m_2+m_3,\quad S=m_1+m_2,\quad R_0=\max(s_2,s_3),\\
 X=(10^{n_2+n_3},10^{n_3},1)^\top,\quad t_i=b_iX_i,\quad
 \beta=b_1 10^{m_2+m_3}+b_2 10^{m_3}+b_3,\\
 Q=\frac{XX^\top}{\beta^2}-\operatorname{diag}(b_i^{-2}),
 \qquad \Delta=\sum_i t_i^2-\beta^2,\qquad
 A=\gcd_{i,j}|(\Delta Q^{-1})_{ij}|.
\end{gathered}
$$
In particular $t_1>5\beta$ and $\Delta>0$.
Write $Q[u]=u^\top Q u$.

**Test.** If
$$
                    A\le 10^{2(M+R_0-6)},                     \tag{1}
$$
one can find all lifts by testing **one rational line** for each
of at most $2\tau(N)$ choices, where
$$
              N=\Delta(\beta b_1b_2b_3)^4
$$
and $\tau$ counts positive divisors. For each choice use a
single reduced basis in dimension three. There is no loop over
the size of the digit boxes. An output line specifies a primitive
positive numerator triple, an interval of integral multipliers and
a coprimality condition on the multiplier. Duplicate lines may be
discarded.

There is a preliminary [filter](#filter) using only the prescribed
data. It never rejects a lift. **All sufficiently large inputs**
passing this filter satisfy (1), including inputs with no lift.
This is an unconditional, ineffective assertion. For a particular
input just test (1). A failure of (1) does not exclude a lift.
One can then use [finite quadratic enumeration](window-arithmetic.md#quadratic).

For fixed denominators with total length $M$, this gives a search
with $10^{o(M)}$ reduced bases after the local data have been
obtained, even summed over all lengths. The count concerns the
number of lattice problems and excludes the cost of factoring $N$.

The [reference implementation](../checks/word/line_search.py)
takes the six arguments $b_1,b_2,b_3,n_1,n_2,n_3$ in that order.
For example run

~~~sh
python checks/word/line_search.py 11 21 43 2 3 2
~~~

Without arguments it tests the local conditions and the two
search methods on synthetic planes with known integral points.
These controls change $\beta$ and are not lifts of the decimal words.

The [separation theorem](word-separation.md#result) bounded the
number of **solutions** in a class. A shortest vector computation
could still return a short vector off the conic. We use a box in
which the quadratic form is small on **every vector**, together
with divisibility on full lattices. This makes any sufficiently
short vector a certificate for the only possible line.

<a id="filter"></a>

## 2. A test at the two decimal primes

Require the [height bound](common.md#c11) $n_i\le6\max_j m_j+4$,
the [tail bound](common.md#c03) $\min(m_3,n_3)\le6S+3$ and
$$
                  -1\le s_1+\min(s_2,s_3)\le2.                \tag{2}
$$
Indeed put $R=\alpha/\beta$ at a lift and $r_i=a_i/b_i$.
Then $r_1<R/5$, so
$$
       10^{R_0-1}<R<20\cdot10^{R_0}.
$$
Compare with $10^{s_1+k-1}<R<10^{s_1+k+1}$ to get (2).

For each $p=2,5$ put
$$
\begin{gathered}
 (a,b,c)=(v_p(b_1),v_p(b_2),v_p(b_3)),\quad f=v_p(\beta),
 \qquad h=\tfrac12 v_p(A),\\
 F_0=\beta^2-b_3^2 .
\end{gathered}
$$
Use the following implication as a filter, rejecting only if it fails.
$$
 \boxed{\quad h>a+b+n_3\quad\Longrightarrow\quad
  f=c,\qquad 2(c-b)=n_3,\qquad v_p(F_0)=2b+2n_3 .\quad}        \tag{3}
$$

To prove it, the $23$ entry of $\Delta Q^{-1}$ gives
$h\le b+c+n_3/2$. Thus the premise implies $c>a+n_3/2$.
At a lift both $a_3$ and $\alpha$ are units. Put $D=\beta^2 Q$,
$u=(a_1,a_2,a_3)^\top$ and $G_i=(Du)_i$. The identity
$$
 G_i^2=\sum_{j,l}(D_{ij}D_{il}-D_{ii}D_{jl})u_ju_l
$$
holds because $Q[u]=0$. Each coefficient is zero or a signed
two-row minor. Since
$\operatorname{adj}(D)=\beta^2\Delta Q^{-1}/(b_1b_2b_3)^2$,
$$
                v_p(G_i)\ge h+f-a-b-c>n_3+f-c .
$$
If $f\ne c$, the third component
$G_3=\alpha-\beta^2 a_3/b_3^2$ has depth
$\min(0,2f-2c)$, a contradiction. Now $f=c$ and
$G_2=10^{n_3}\alpha-\beta^2a_2/b_2^2$ has depth $>n_3$.
Hence $2(c-b)+v_p(a_2)=n_3$. As $c>n_3/2$, we have $b>0$
and $v_p(a_2)=0$. Finally the $11$ entry gives
$2h\le 2a+v_p(F_0-10^{2n_3}b_2^2)$, proving (3).

### Why this works even at inputs without a lift

In fact for some $\epsilon>0$, all sufficiently large surviving
inputs satisfy
$$
                      \sqrt A\le10^{M+R_0-\epsilon M}.          \tag{4}
$$
Here are the details allowing use of [the separation proof](word-separation.md#minors)
without an unknown numerator vector.

Otherwise take a sequence of passing inputs with $M\to\infty$
and $\log_{10}\sqrt A\ge M+R_0-o(M)$. First $M=O(S)$.
If $m_3/S$ were unbounded, pass to a subsequence with
$m_3/S\to\infty$. The tail bound gives $n_3=O(S)$, so
$R_0\ge m_3-O(S)$. At $2,5$ use $h\le b+c+n_3/2$.
Away from $2,5$ use [the common content bound](word-spacing.md#spacing)
to get
$$
 \log_{10}\sqrt A\le 2\log_{10}\gcd(b_1,b_2,b_3)
                       +m_2+m_3+n_3/2\le m_3+O(S),
$$
a contradiction.

Now take limits after dividing by $S$, as in
[Section 2 of the separation proof](word-separation.md#minors).
All lengths are $O(S)$. Condition (2) gives both length comparisons
in [the numerical lemma](word-curve.md#numerical) since the
logarithmic size of any word of the prescribed numerator lengths
is $n_1+n_2+n_3+O(1)$. In particular
$\lim m_1/S\ge\lim(k-R_0)/S$. The outside content bound and the
prefix cancellation estimate (4) in the separation proof use only
denominators. So its inequalities (3) and (4) still give (8) and
(12) of the numerical lemma. The diagonal and mixed bounds there
are identities from $\Delta Q^{-1}$.

The only step in that lemma which uses a numerator vector is
the derivation of its (14) in the strict case
$\lim (h-a-b-n_3)/S>0$. In that case (3) holds with its premise
true on the sequence from some point on. Its conclusion gives
exactly (14). In the weak case the comparison (13) and the
equal-depth alternative use only the denominator valuations.
Thus the two signs and averaging argument of the lemma yield
its (10). As in [the equality case](word-separation.md#equality),
the parts of **all three denominators** outside $2,5$ now have
logarithm $o(S)$. The contradiction there uses the expanded
denominator polynomials $F_0,H_1,H_2$ and their diagonal bounds,
so applies unchanged. This proves (4).

<a id="lattices"></a>

## 3. Divisibility on entire lattices

There are at most $\tau(N)$ full rank sublattices of $\mathbb Z^3$
in a computable list covering all integral zeros of $Q$ such that
**every** vector $v$ in any listed lattice satisfies
$$
           Q[v]\ne0\quad\Longrightarrow\quad
                     |Q[v]|\ge \Delta/(4A).                   \tag{5}
$$
For clarity, this uses the linear conditions in
[the local proof of spacing](word-spacing.md#spacing), without
requiring the vectors in (5) to be zeros.

At $p$ let $a'\le b'\le c'$ be the elementary divisor exponents
of $Q$. We describe choices of submodules on which the quadratic
form has depth at least $c'$, allowing $c'-2$ at $2$.
Use the same local orthogonal splitting as in the spacing proof.
For three scalar blocks of depths $a',b',c'$ proceed as follows.

* If the first two depths have different parity, require each of
  their terms to have depth at least $c'$. These are lower bounds
  on the depths of two coordinates.
* Otherwise extract $p^{(b'-a')/2}$ from the first coordinate.
  Every zero permits this. In the rescaled pair the condition
  on a zero is $x^2-dy^2\equiv0\bmod p^l$ with $d$ a unit
  and $l=c'-b'$. If $d=u^2$ in $\mathbb Z_p$, take the $l+1$
  submodules $p^j\mid x+uy,\ p^{l-j}\mid x-uy$ for $0\le j\le l$.
  If $d$ is nonsquare, impose divisibility on both coordinates
  to depth $\lceil l/2\rceil$ at odd primes and
  $\max(0,\lceil(l-2)/2\rceil)$ at $2$.

If there is an even binary block at $2$ of the higher depth,
just impose the scalar term bound. If its depth is the lower
one, the binary form after extraction is $2q(x,y)$ with odd
cross coefficient in $q$. When $l=c'-b'>0$ require
$2^{l-1}\mid q(x,y)$. Use common divisibility through
$\lceil(l-1)/2\rceil$ in the anisotropic case modulo 2.
In the split case distribute $l-1$ powers between the two
lifted linear factors in all ways. If $l=0$ there is nothing
to impose in this binary block.

These are linear congruences, possibly on coordinates after a
prescribed division. They cover all integral zeros by the local
proof, and the stated lower depth on the quadratic form follows
directly on every submodule. Pull back and intersect the conditions
using [integer row operations](window-arithmetic.md#quadratic).
Only finitely many digits of each local change of basis and root
are needed. One can work with rational pivots and lift roots
through the required modulus. Outside primes dividing the determinant
$N$ of $(\beta b_1b_2b_3)^2 Q$, no conditions are needed.
There are at most $1+c'-b'\le 1+v_p(N)$ choices at $p$.
Since $\prod_p p^{c'}=\Delta/A$, the product over primes
gives (5).

<a id="box"></a>

## 4. Two thin boxes on the real plane

Choose $\ell\in\{2,3\}$ with $s_\ell=R_0$ and let $j$ be the
other index. Set
$$
 \begin{gathered}
 H_0=10^{R_0},\qquad U=10^{s_j}=10^{k-R_0},\qquad
 W=t_1^2+t_\ell^2,\\
 \lambda=\sqrt{W-\beta^2},\qquad \mu=\beta t_j/\lambda .
 \end{gathered}
$$
In particular $W/\lambda^2<2$, $\Delta=\lambda^2+t_j^2$ and
$0<\mu<\sqrt\Delta$. For **any real vector** $u$ write
$$
 r_i=u_i/b_i,\quad R=X^\top u/\beta,\quad
 e=t_1 r_\ell-t_\ell r_1,\qquad D=\lambda R+\mu r_j .
$$
The plane gives $t_1r_1+t_\ell r_\ell=\beta R-t_jr_j$.
Squaring and adding $e^2$ gives
$$
        W Q[u]=D^2-e^2-\frac{W\Delta}{\lambda^2}r_j^2 .          \tag{6}
$$

Take both signs $\sigma=\pm1$. With $L=\sigma e-D$ define
$$
 B=2048\min\left(\frac{\Delta U^2}{\lambda H_0},
                              \sqrt\Delta\,U\right),
 \qquad T_0u=\left(\frac{R}{20H_0},\frac{r_j}{10U},\frac{L}{B}\right)^\top.
$$
The map is invertible by the two equations giving
$t_1r_1+t_\ell r_\ell$ and $e$.

At a lift choose $\sigma e=|e|$. We have $H_0/10<R<20H_0$,
$0<r_j<10U$ and $D>\lambda H_0/10$. By (6),
$$
 |L|=\frac{W\Delta r_j^2}{\lambda^2(D+|e|)}
           <2000\frac{\Delta U^2}{\lambda H_0}.
$$
This gives $|L|\le B$ if $\lambda H_0\ge\sqrt\Delta U$.
Otherwise $|L|\le D<30\sqrt\Delta U$, again sufficient.
Thus every lift has $\|T_0u\|_\infty\le1$ for at least one sign.

Conversely, on the whole box $\|T_0u\|_\infty\le C$ we have
$D^2-e^2=-2DL-L^2$. Use the first bound in $B$ against
$\lambda R$, the second against $\mu r_j$ and for $L^2$.
This gives
$$
 \begin{aligned}
 |W Q[u]| &\le C^2(60\cdot2048+2048^2+200)\Delta U^2\\
          &<2^{23} C^2\Delta U^2 .
 \end{aligned}
$$
As $t_1\ge10^{M+k-1}$ and $W\ge t_1^2$, it follows that
$$
        |Q[u]|< 2^{23} C^2\cdot100\,\Delta\,10^{-2(M+R_0)}.    \tag{7}
$$
This works also when $t_j$ is larger than $t_1$.

<a id="line"></a>

## 5. Extracting the line

Take one lattice from Section 3 and one sign. By (1), (5), (7)
and $4\cdot2^{23}\cdot16^2\cdot100<10^{12}$,
**every lattice vector in the box of radius 16 is a zero.**

Use a rational matrix $T$ with
$\|TT_0^{-1}-I\|_\infty\le1/4$ in maximum row sum norm.
For example take rational interval enclosures of the positive
square roots, doubling the precision until the stated matrix
inequality is certified for a rational approximation. All entries
of $T_0,T_0^{-1}$ are bounded by $10^{O(M)}$ by the displayed
formulas, the height bound and $\lambda^2>0.96W$.
Consequently $O(M)$ bits of precision suffice.
A lift in this lattice and box of radius one has
$\|Tu\|_2\le5\sqrt3/4<3$.

Reduce a basis of the image lattice under $T$ with the usual
LLL parameter $3/4$ after clearing the common denominator.
Undo the scaling and write $Tv$ for the first reduced vector.
If a lift is present then $\|Tv\|_2\le6$. Indeed the squared
lengths of consecutive Gram–Schmidt vectors can decrease by
at most a factor of two by size reduction and the Lovász
inequality. The last nonzero coefficient of a lattice vector
therefore gives norm at least half the first length in dimension
three. The length comparison can be checked by rational arithmetic.

Skip if $\|Tv\|_2>6$. Otherwise $\|T_0v\|_\infty\le8$.
For any lift $u$ in the original box, $v,u,v+u$ are all
lattice vectors of radius at most nine. All three have zero
quadratic form. Hence $u^\top Qv=0$. Since $Q$ has signature
$(1,2)$, two nonzero orthogonal null vectors are proportional.
For example in coordinates with form $x^2-y^2-z^2$, this is
equality in Cauchy–Schwarz on the last two entries.
Thus only the line through $v$ can contribute.

Divide out the coordinate gcd and choose the positive sign,
discarding a line without a strictly positive representative $w$.
Check $Q[w]=0$ and $\gcd(w_i,b_i)=1$ for all $i$. The complete
set of lifts on a surviving line consists of $u=t w$ with
$$
 \max_i\left\lceil\frac{10^{n_i-1}}{w_i}\right\rceil
 \ \le t\le\
 \min_i\left\lfloor\frac{10^{n_i}-1}{w_i}\right\rfloor,\qquad
 \gcd(t,\operatorname{lcm}(b_1,b_2,b_3))=1 .
$$
These tests use the actual digit lengths and positivity, so
squaring has not introduced an extra sign. To decide nonemptiness
one need only test at most $4^{\omega(q)}+1$ successive integers
in the interval, where $q=\operatorname{lcm}(b_i)$ and $\omega(q)$
counts distinct prime factors. Indeed inclusion–exclusion gives
at least $L\prod_{p\mid q}(1-1/p)-2^{\omega(q)}$ coprime
integers in an interval of $L$ integers.

Finally $N=10^{O(M)}$ for passing inputs. Both $\tau(N)$ and
$4^{\omega(q)}$ are $10^{o(M)}$ by the elementary
[divisor estimate](word-spacing.md#result). This proves the
asserted bound on the number of tests. The argument gives no
upper bound for $M$ at a lift.
