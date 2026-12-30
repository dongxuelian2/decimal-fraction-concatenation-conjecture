# DD and A1. A joint finite exclusion by trailing denominator lengths

<a id="result"></a>

## 1. Range

There is no [DD or A1 lift](common.md#c01) with
$$
         m_2+m_3\le 6\quad\text{or}\quad
         (m_2,m_3)\in\{(2,5),(3,4),(4,3)\}.
$$
In particular this covers **all** $1\le b_2,b_3\le999$.
At total length seven the pairs $(1,6),(5,2),(6,1)$ remain
outside the calculation.
There is no input bound on $b_1$ or on any numerator.
The first denominator and all three numerator lengths are bounded
inside the proof. This is an unconditional computer-assisted
exclusion. Neither the height hypothesis (V) nor the ineffective
threshold in the [line test](word-line-search.md#result) is used.

The [scanner](../checks/word/trailing_blocks.cpp) takes two
positive lengths. With no arguments it visits all pairs through
total length seven, including the three outside the table.
To reproduce the reported rows, run the following in Bash from
the repository root with a C++17 compiler and GMP including its
C++ interface.

~~~bash
set -e
g++ -std=c++17 -O3 checks/word/trailing_blocks.cpp -lgmpxx -lgmp -o trailing_blocks
./trailing_blocks --self-test
for s in 2 3 4 5 6; do
    for ((m=1; m<s; ++m)); do ./trailing_blocks "$m" "$((s-m))"; done
done
for m in 2 3 4; do ./trailing_blocks "$m" "$((7-m))"; done
~~~

For parallelism one may add `-fopenmp`. Each trailing pair is
handled independently. An exact lift or failed internal check
stops the computation with an error. The optional `--self-test`
runs two synthetic controls through the same length and lattice
routines. These replace $\beta$ by $462$ for $(3,1,2)$ and $563$
for $(3,3,3)$, giving numerator triples $(1,19,35)$ and $(8,44,5)$.
Neither is a solution for the concatenated denominator.

### Running a row in parts

For a long row the optional
[Python wrapper](../checks/word/trailing_parts.py) checks the partition
and resumes a cancelled run. For instance, with the same binary,

~~~bash
python3 checks/word/trailing_parts.py ./trailing_blocks --self-test
python3 checks/word/trailing_parts.py ./trailing_blocks /tmp/trailing 5 2 128
~~~

Put $N=81\cdot 10^{m_2+m_3-2}$. In lexicographic order on
$(b_2,b_3)$, starting at zero, part $i$ of $P$ covers exactly
$$
        \lfloor Ni/P\rfloor\le j<\lfloor N(i+1)/P\rfloor .
$$
These half-open intervals partition $[0,N)$ without overlap.
The scanner accepts $i,P$ as optional third and fourth arguments.
The wrapper groups saved rows by the SHA-256 of the executable,
the lengths and $P$. It saves a row only after a successful exit
and checks both indices, both endpoints and the counter ranges
on every read. Use a fresh directory for independent reproduction.
The output ends with the sum of the counts and the maximum of
the last column. The wrapper test compares all seven counters
with the ordinary scan for $(1,1)$, recomputes one missing part
and rejects malformed records.

<a id="denominators"></a>

## 2. Denominators

For every ordered pair $b_2,b_3$ in the specified digit intervals,
put $S=m_2+m_3$, $c=b_2 10^{m_3}+b_3$ and enumerate
$$
                b_1\mid L=\operatorname{lcm}(b_2,b_3,c).
$$
This is exhaustive by [C04](common.md#c04). Form
$\beta=b_1 10^S+c$ and $q=\operatorname{lcm}(b_1,b_2,b_3)$.
On the [integer sphere](common.md#c02) put
$$
           d_i=q/b_i,\quad y_i=d_i a_i,\quad
           H^2=\sum_i y_i^2,\quad \beta H=q\alpha .
$$

At each prime of $L$ let $e\ge f\ge g$ be the three sorted
denominator depths, with $v=v_p(\beta)$. Use the following rules.

* For $e>f$ we need $v\ge e$ by the unique maximum argument
  of C04. When $p\nmid10$, three distinct depths are therefore
  impossible since then $v=g$.
* For $e=f>g$ and $p\nmid10$, we have $v=g$ and
  $p^{e-g}\mid H$. The two coordinates at depth $e$ are units,
  so $p\equiv3\bmod4$ is impossible. More generally for odd
  $p$ the same argument excludes $e=f>\max(g,v)$ unless
  $p\equiv1\bmod4$.
* If $p\in\{2,5\}$ divides $b_3$, then $a_3$ and $\alpha$
  are units, hence $v\le e$. Use also the
  [dyadic parity conditions](common.md#c05). For $e>0$ at 2,
  the maximum is unique, $b_3$ is even and for $e\ge2$ the
  number at depth $e-1$ is even.
* Apply [the general modulo 9 test](common.md#c05) after
  dividing the denominators by their common power of three.

Rules depending only on one prime's depths can be applied while
building the divisor list. The first count in Section 5 includes
all divisors before these rules.

<a id="lengths"></a>

## 3. Lengths and a small linear form

Choose $i\in\{2,3\}$ with $s_i$ largest among these two,
choosing 2 in a tie. Write $j$ for the other index.
Since $n_2+n_3>S$, the first term of the word gives $y_1<H/5$.
Thus
$$
 10^{s_i-1}< H/q <20\cdot10^{s_i},\qquad
                         -1\le s_1+s_j\le2
$$
by comparison with the total word lengths.
Use all $1-m_j\le s_j\le m_1+1$, $s_i\ge s_j$ with the
specified tie rule, $s_i+s_j\ge1$ and $1\le n_i\le6\max m_l+4$
by [C11](common.md#c11). Take every positive $n_1$ permitted
by the displayed inequality.

Write $A_l=10^{n_l}$, $Y_l^-=d_l A_l/10$, $Y_l^+=d_l(A_l-1)$.
The interval for $H^2$ from the sphere must meet the one from
the word. Use digit minima and maxima separately on the two
sides, clearing denominators before squaring. Also require
$$
  1\le H-y_i=\frac{y_1^2+y_j^2}{H+y_i}
     \le E:=\left\lfloor
          \frac{(Y_1^+)^2+(Y_j^+)^2}{2Y_i^-}\right\rfloor.    \tag{1}
$$
If this fails even with the largest allowed $n_1$, increasing
$s_i$ with $s_j$ fixed only makes the bound smaller.

Put $P=A_2 A_3$, $U=A_3$ and
$\Delta=(b_1P)^2+(b_2U)^2+b_3^2-\beta^2>0$.
By [the Gaussian identity](common.md#c05) it is a sum of two
rational squares. Test that its odd part is $1\bmod4$ and
that the valuations at primes $3\bmod4$ through 131 are even.
For the first test, remove the common power of 2 in two
integer squares. If exactly one is odd the sum is $1\bmod4$,
and if both are odd the sum is $2\bmod8$. A square denominator
does not affect the test.

<a id="lattice"></a>

## 4. Lattice and projective enumeration

Write $q/\beta=h/D$ in lowest terms.
Use rows $(a_1,a_2,a_3,H)$ with basis
$$
               (1,0,-P,0),\quad(0,1,-U,0),\quad(0,0,D,h).
$$
These are exactly the integral solutions of the word.
For $Q=b_1 10^{m_2}+b_2$ put
$$
         t=\min(v_2(q)+n_3,v_2(Q)+m_3)-v_2(b_3).
$$
If $t>0$, impose $2^t\mid H-y_3$ by the identity
$$
 b_3(H-y_3)=q 10^{n_3}(10^{n_2}a_1+a_2)-10^{m_3}QH .
$$
Then $H+y_3$ is even, so $2^{t+1}\mid y_1^2+y_2^2$.
Impose $2^{\lfloor(t+1)/2\rfloor}\mid y_1,y_2$, and for even
$t$ impose $2^{1+t/2}\mid y_1+y_2$, by the same parity calculation.

The following optional refinements use the sorted depths
of Section 2.

1. At a unique maximum, say at $k$, the other two $y$'s
   are divisible by $p^{e-f}$. Hence
   $p^{2(e-f)}\mid(H-y_k)(H+y_k)$. Take both signs
   $H\equiv\pm y_k$ modulo this power, dropping one exponent
   at 2. Indeed $H,y_k$ are units and the two factors have
   gcd of depth at most $v_p(2)$.
2. For odd $p$ with $e=f>\max(g,v)$ put $a=e-\max(g,v)$.
   Both $H$ and the third coordinate are divisible by $p^a$.
   For the two unit coordinates take
   $y_k\equiv\pm r y_l\bmod p^{2a}$ with
   $r^2\equiv-1\bmod p^{2a}$. The product of the two factors
   vanishes modulo this power and they cannot both vanish
   modulo $p$.

To impose a linear congruence modulo a prime power, evaluate
the form on the current rows. Take a pivot with the least
gcd with the modulus. After dividing out this gcd the pivot
is invertible. Subtract multiples of the pivot from the other
rows to make their residues zero, then multiply the pivot by
the reduced modulus. This gives exactly the required intersection.
If an entire numerator column has a common factor with its
denominator, discard the lattice.

### Bounding the coefficients

Use the box in $a_1,a_2,a_3$ with bounds $A_1,A_2,A_3$,
or the box in $H-y_i,a_2,a_3$ with bounds $E,A_2,A_3$.
Both are nonsingular on the word plane. In the original basis
the absolute determinants are $D$ and $hP$ respectively, so
the second box has smaller relative volume if
$ED<A_1A_2A_3 h$. Divide each form by its bound and clear
the common denominator $s$. Reduce the rows by unimodular
operations, using the same operations on the four original
columns. Write $V_k$ for the latter rows and $T_k$ for the
three scaled images. For a lift written as $\sum z_k V_k$,
$$
     |z_k|\le \left\lfloor
         \frac{s\|T_l\times T_m\|_1}{|\det T|}
                    \right\rfloor,\qquad \{k,l,m\}=\{1,2,3\}.
$$
This follows by taking the dot product with the cross product.
The bound is exact as a floor and needs no reduction quality
estimate. Sort the three bounds as $b\le c\le d$.
When $b(2c+1)>150$ and a refinement remains, use both signs
and recompute the bounds. Otherwise solve directly.

### Testing rational lines

The ternary form is $\mathcal Q=H^2-\sum y_l^2$ on the word plane.
The restriction is nonsingular since $\Delta>0$.
Test the third row alone if null. For the other directions
it is enough to use the pairs $(0,1)$ if $c>0$, and
$1\le u\le b$, $-c\le v\le c$. Indeed simultaneous negation
does not change a direction, and a pair with first entry zero
can be normalized by rational scaling. For each pair solve
$$
                    \mathcal Q(u V_1+v V_2+w V_3)=0
$$
for **rational** $w$. Use integer square root of a nonnegative
square discriminant or solve a linear equation. An identically
zero polynomial would give a totally isotropic plane, impossible
by nonsingularity in dimension three. When stepping through $v$
one can evaluate the discriminant by first and second differences,
since it is quadratic in $v$.

Clear denominators on each line. Divide the first three entries
by their gcd, choose a positive representative if possible,
and test the digit interval and coprimality of its multiples
as in [the line test](word-line-search.md#line).
An accepted point is checked against the original squared equation.

### Arithmetic ranges

Here $S\le7$. Each prime power used to build $L$ is below $10^S$,
and $b_1,q\le L<10^{2S}$, $\beta<10^{3S}$. The divisor loops,
prime powers for the sign choices and $q$ fit unsigned 64-bit
integers. The word $\beta$ can have 21 digits and uses GMP.
In the modulo 9 check reduce each
argument before multiplying. All arithmetic on the numerator
words, quadratic forms, lattice rows, roots and bounds uses GMP integers.
Floating point only suggests row swaps and integer multiples
of rows to subtract. These preserve the lattice for every choice.
The determinant and cross products use the exact resulting rows.
The power table through $2(12S+4)$ includes all indices by C11
and the length loop above.

<a id="counts"></a>

## 5. Reproduction counts

The columns count all choices of $b_1$ from the divisor formula,
denominator triples retained in Section 2, then DD and A1
length rows entering enumeration after the initial dyadic
lattice test. The two last counts precede optional sign splitting.
A completed row has no lift.


| $m_2$ | $m_3$ | Divisors | Retained | DD | A1 |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 994 | 22 | 148 | 87 |
| 1 | 2 | 21364 | 476 | 6357 | 3408 |
| 2 | 1 | 23381 | 279 | 8767 | 785 |
| 1 | 3 | 364128 | 5358 | 218997 | 102389 |
| 2 | 2 | 458422 | 3466 | 204498 | 23280 |
| 3 | 1 | 414629 | 2679 | 175416 | 8936 |
| 1 | 4 | 5575074 | 65306 | 4884440 | 1987872 |
| 2 | 3 | 7425296 | 40976 | 2705283 | 826374 |
| 3 | 2 | 7717492 | 34233 | 3663996 | 273841 |
| 4 | 1 | 6431534 | 27967 | 3270703 | 104660 |
| 1 | 5 | 79391450 | 758772 | 93825185 | 39216597 |
| 2 | 4 | 109684477 | 476343 | 34401156 | 16265611 |
| 3 | 3 | 120982264 | 388691 | 41636504 | 8864520 |
| 4 | 2 | 115931299 | 343918 | 63358685 | 3270520 |
| 5 | 1 | 91955991 | 294793 | 51804963 | 1306390 |
| Through six | | 546377795 | 2443279 | 300165098 | 72255270 |
| 2 | 5 | 1521774895 | 5397178 | 525500162 | 293079188 |
| 3 | 4 | 1744916094 | 4425402 | 495361350 | 167253293 |
| 4 | 3 | 1775899674 | 3879573 | 652958031 | 103804779 |
| All 18 rows | | 5588968458 | 16145432 | 1973984641 | 636392530 |

The scanner also prints three work counters. They count calls
to the projective solver, pairs with positive first coordinate
in its inner loop and the maximum such loop size. These numbers
are unnecessary for the exclusion. At $(1,1)$ the 22 retained
denominator triples here and the 19 in [C09](common.md#c09)
use different preliminary filters.
