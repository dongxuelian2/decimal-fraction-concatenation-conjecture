# A1. Testing the residue conic by linear equations

<a id="result"></a>

## 1. A lower bound on the reduced degree

Consider the [zero-displacement conic](a1-pure-residue.md#result)
at 5. Use $d_*,l_*,p_*$ for the degrees of $M,W,Z$ in the
original polynomial parameter. Let $J_*$ denote the normalized
reduction of the divisor in that note and put
$$
       g_0=\gcd\big(d_*,l_*,p_*,\{i:[S^i]J_*\ne0\}\big),
                     \qquad r=d_*/g_0 .
$$
The [finite calculation](#run) gives
$$
       \boxed{ r>48,\qquad r\mid\gcd(d_*,e+1) . }             \tag{1}
$$
For the divisibility, $d_*/\gcd(d_*,e+1)$ divides every index
of $J_*$ by equality of valuations with the constant term,
and divides $l_*,p_*$ by the [exact lengths](a1-pure-exact.md#result).

For example, (1) excludes the entire pattern
$$
 \ell=\kappa=5/3,\qquad
       j=j_0(1-M^{1/3}+M^{2/3})
$$
in the polynomial reduction, irrespective of $\gamma$ or the
degree of $M$. Here $3\mid d_*$ and $r=3$. More generally if
$M=T^n$ with $n\le48$ and $W,Z,j$ are polynomials in the
same monomial $T$, the reduced degree is at most $n$.
The assertion on identities is unconditional. To use this on
arbitrary sequences of lifts one needs
[the reduction hypotheses](a1-pure-five.md#result), including
[(V)](window-torus.md#scope). The lower bound (1) gives no upper
bound on $r$ and no cutoff on the original lengths.

<a id="divisors"></a>

## 2. Which divisors must be tested

Write $t=S^{g_0}$. The normalized divisor $J_*=J(t)$ is a monic
factor of $1+t^r$ with constant term one. Its nonzero roots of
any one order occur with **equal multiplicity**.

To see this, use the characteristic-zero polynomial $j(s)/j(0)$
in $S$ before the reduction. All its roots are $2d_*$-th roots
of unity. Its coefficients are algebraic integers, each of the
form of a rational number times a rational power of 10.
By the [cyclotomic coefficient argument](a1-pure-negative.md#real)
each is an integer or an integer times $\sqrt{10}$. In the latter
case the integrality of the multiplier follows by squaring,
since 10 is squarefree. Every cyclotomic conjugation therefore
preserves the reduced polynomial modulo the fixed place over 5.
For each $k$ coprime to $2d_*$ it takes the characteristic-zero
roots to their $k$-th powers. Hence the multiplicity of any root
of $J_*$ equals that of its $k$-th power. On passing to $t$,
individual multiplicities are divided by $5^{v_5(g_0)}$,
preserving equality. All roots of the same order are reached
since the units modulo $2d_*$ map onto the units modulo each
divisor of $2d_*$.

Write $r=2^v 5^w n$ with $n$ prime to 10. Therefore it suffices
to take products of
$$
            \Phi_{2^{v+1}b}(t)^{j_b}\pmod5,
               \qquad b\mid n,\qquad 0\le j_b\le5^w .
$$
Indeed all orders present in $1+t^r$ are of this form, each
root having multiplicity $5^w$. Omit the constant and full
divisors by $1<\ell<2$. The [input generator](../checks/a1/pure_residue_inputs.py)
also supplies the doubled rows $J(t^2)$ for degree $2r$ from
the [power reduction](a1-pure-residue.md#powers).
In a doubled row $p$ is even. When an ordinary row has the
same divisor and degree, the full range of $p$ covers both.

<a id="system"></a>

## 3. A finite set of linear equations

In the reduced variable, now called $t$ in both cases, write
$d=r$ or $2r$, $l=d+\deg J$, $p=\kappa d$ and $H=(1+t^d)/J$.
We need only $1\le p\le3l$. Indeed in the original primitive
point $H_1-mj y$ is nonzero by the sphere over the reals.
Its degree is $l_*+u+f-p_*-h$ by dividing
$m^2 j^2 x^2+z^2$ by $H_1+mj y$ at infinity using
[the primitive degrees](a1-pure-reflection.md#primitive).
Thus $p_*\le l_*+u+f\le3l_*$.

Use $a,z,x,y$ for the normalized Laurent polynomials in (4)
of [the conic calculation](a1-pure-residue.md#reduction).
For $c=1,2,3,4$ the exact equations are
$$
 \begin{aligned}
     t^{d+p}x&=(c+t^l H)a+H z,\\
     (Jx)^2+(Jy)^2&=t^l a(t^l a+2z),\\
          a(0)&=1,\qquad z(0)\ne0 .
 \end{aligned}                                                \tag{2}
$$
Put $s=\min(\operatorname{ord}_0 x,\operatorname{ord}_0 y)$ and
$A=\deg a$. The two orders of $y\pm2x$ sum to $l$.
By (5) of that calculation, after dividing degrees by the
substitution exponent and removing common factors,
$$
 \begin{gathered}
   -\lfloor(l-1)/2\rfloor\le s\le\lfloor l/2\rfloor,\\
   \max(0,s+p-d)\le A\le l+p+s,\qquad
   \deg z\le B=\min(l-1,\lfloor(l-1)/2\rfloor+s,l+p+2s-A).
 \end{gathered}                                                \tag{3}
$$
In detail, before removing factors take $m_0$ equal to the
substitution exponent, $g_0$ or $g_0/2$. Then $s\ge-i/m_0$,
$A\le f/m_0+p+s$ and $\deg z\le l-f/m_0+s$, with
$l/2<f/m_0\le l$. This gives the upper bounds even after
removing factors. The word gives $\deg x=d+A-p$, and
$\deg y=d+A$ by the sphere. This proves the lower bound on $A$.

For every such $s,A$ with $B\ge0$ and each $\epsilon=\pm2$,
use the following linear constraints. The word determines $x$.

* Coefficients of $x$ below $s$ vanish.
* The support of $y$ is contained in $[s,d+A]$,
  and $y+\epsilon x$ has order at least $l-s$.
* With $R_0,R_1$ as in the [expansion at infinity](a1-pure-residue.md#ends),
  the series $Jy-R_0t^l a-R_1 z$ has degree at most $2B-l-A$.

Eliminate over $\mathbb F_5$ with $a(0)=1$. On the resulting
affine solution space check (2), the endpoint conditions and
the minimum order. There are two optional shortcuts.

### The polynomial minors

The corresponding homogeneous space before setting $a(0)=1$
has rank at most two over $\mathbb F_5(t)$ by
[the determinant bound](a1-pure-residue.md#ends).
The proof uses only the indicated linear conditions.
Test the minors of $(a,z,y)$ between a particular solution and
each free direction. If they all vanish, a nonzero sphere
difference on that solution rules out the space. Otherwise
restrict the quadratic to the particular solution and the first
independent direction. Compute its discriminant, after multiplying
the quadratic by $t^{-2s}$. A nonsquare rules out the space.
The square test for a polynomial starts at its highest coefficient
and recovers all coefficients of a possible square root in
descending order. A rational square root would already be
polynomial. All remaining spaces are enumerated.

### Testing an interval of degrees at once

On a rectangle $s_0\le s\le s_1$, $A_0\le A\le A_1$ use (3) with
$s_1,A_0$ to bound $B$ above by $b$. Allow $\deg a\le A_1$ and
$\deg z\le b$. Check the coefficients of $x$ below $s_0$ and
$$
    \left[\frac{R_0 t^l a+R_1 z}{J}+\epsilon x\right]_i=0
          \qquad(2b-2l+d-A_0<i<l-s_1).
$$
Indeed in this interval the series from infinity gives the
coefficient of $y$, since division by $J$ subtracts $l-d$
from the degree of the error. These tests can discard a rectangle
only upon inconsistency. Otherwise subdivide or apply the
individual equations. All series coefficients are computed
in $\mathbb F_5$ by the equations
$R_0^2=1-F^2$, $R_0R_1=1-FT_0$ and division by reversed $J$.
The length $6l+3p+10$ suffices, since the largest required
index is bounded by $2(l+A)\le5l+2p$.

<a id="run"></a>

## 4. Reproduction

From the repository root, with Python, SymPy and a C++17 compiler,

~~~sh
g++ -O3 -std=c++17 checks/a1/pure_residue.cpp -o residue
./residue --self-test
python checks/a1/pure_residue_inputs.py 7 | ./residue --direct
python checks/a1/pure_residue_inputs.py 7 | ./residue
python checks/a1/pure_residue_inputs.py 32 | ./residue
python checks/a1/pure_residue_inputs.py 48 | ./residue
~~~

The [solver](../checks/a1/pure_residue.cpp) prints cumulative
counts. The degree-one controls in the two modes each
recover the same three positive cases with $l=d$, outside the
strict range. The direct mode omits both shortcuts.

| Bound on $r$ | Mode | Rows | Individual systems | Consistent | Maximum free dimension | Rank one exclusions | Rank two exclusions | Enumerated | Hits |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | direct | 18 | 1099648 | 409 | 5 | 0 | 0 | 47889 | 0 |
| 7 | both shortcuts | 18 | 409 | 409 | 5 | 26 | 76 | 739 | 0 |
| 32 | both shortcuts | 290 | 183167 | 183167 | 29 | 25746 | 90719 | 177350 | 0 |
| 48 | both shortcuts | 892 | 1294940 | 1294940 | 45 | 158653 | 741719 | 1040780 | 0 |

The last two rows cover 118656 and 593928 conics, with
3219314 and 18304442 rectangle tests, respectively. We reused
the rows common to the two runs. The 48 calculation retains 256
of the 290 old rows and adds 636. In the other 34 old rows a
test of even powers is subsumed by a test of all powers.
The last two columns of the solver output count points checked
individually and surviving points. Every row finished with zero
survivors. This proves (1).
