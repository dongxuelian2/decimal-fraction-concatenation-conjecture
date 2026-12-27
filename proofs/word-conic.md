# DD and A1. The conic over two independent denominator ratios

<a id="result"></a>

## 1. Statement

Assume [the truncated inequality (V)](window-torus.md#scope).
Take any sequence of [DD or A1 lifts](common.md#c01) with
$S=m_1+m_2\to\infty$. Use the [sequence fields](window-torus.md#scale)
at scale $S$ and let $K$ be the decimal torus field over the
small field $F$, including the powers
$$
 T=10^{m_2+m_3},\quad U=10^{m_3},\qquad
 P=10^{n_2+n_3},\quad V=10^{n_3}.
$$
Extra decimal powers of logarithmic height $O(S)$ are permitted.
Write
$$
 \begin{gathered}
 (B,b,c)=(b_1,b_2,b_3),\qquad (x,y,z)=(a_1,a_2,a_3),\\
 \beta=TB+Ub+c,\qquad \alpha=Px+Vy+z .
 \end{gathered}
$$
If $B/c,b/c$ are algebraically independent over $K$, then
$$
 \boxed{[x:y:z]\ \text{is algebraic over }K(B/c,b/c).} \tag{1}
$$
All three denominators may move. There are no restrictions on
their common factors or on the depths at the decimal primes.

The hypothesis common to both branches is $P/T\ge10$. In
particular $PB>5\beta$ since $Ub+c<T$.
The proof uses a projective plane for the denominators. The
six intersections of four lines on it account for the primes
outside $2,5$. At each decimal prime a mixed derivative of a
quadratic on this same plane bounds the loss from the conic.

### Scale

All digit lengths are $O(S)$. For A1 use the
[relative length bound](a1-two-denominators.md#theorem).
For DD, $m_3=O(S)$ by [the tail certificate](common.md#c03).
Here is a direct way to bound the remaining lengths.
Throughout, $r_1/\mathcal R<\beta/(PB)<1/5$ by the word, so
$\mathcal R\asymp\max(r_2,r_3)$. This already controls $n_1$
once $n_2,n_3$ are controlled. In DD put $d=s_3>0$,
$k=s_2+d>0$ and $M=\max(s_2,d)$. The digit estimates give
$\mathcal R\asymp10^M$ and $r_1\ll10^{M-k}$.
Also $\alpha/\beta>10^{s_1+k-1}$ gives
$\min(s_2,d)\le m_1+O(1)$. Thus both $r_1$ and the coordinate
of smaller excess among $r_2,r_3$ are at most $10^{O(S)}$.
For the remaining coordinate $r_j$, use the
[integer sphere](common.md#c02) with $q_*=\operatorname{lcm}(B,b,c)$.
Then
$$
 1\le q_*(\mathcal R-r_j)
   =q_*\frac{\sum_{i\ne j}r_i^2}{\mathcal R+r_j}
   \le 10^{O(S)-M},
$$
which proves the bound.

## 2. The differential

Suppose (1) fails. The numerator point is generic over
$K(B/c,b/c)$ on the conic
$$
 q=\alpha^2-\beta^2(x^2/B^2+y^2/b^2+z^2/c^2)=0 .
$$
Indeed the matrix is nonsingular by the rank-one determinant
formula and $PB>\beta$. Thus this conic is geometrically
integral. Let $\theta$ be the wedge of the logarithmic
differentials of a basis of torus characters. Set
$$
 \eta=\theta\wedge d\log(b/B)\wedge d\log(c/B),\qquad
 \Omega=\eta\wedge
 \frac{B^2\beta}{Bbc}\frac{y\,dz-z\,dy}{xq_x}. \tag{2}
$$
Here $q_x$ is the partial derivative in homogeneous coordinates.
Both scalings cancel in (2). The form is nonzero and of top
degree by genericity. We can cyclically permute the variables in
the conic residue while retaining the extra pole factor $1/x$,
by Euler's identity and $dq=0$ modulo the base differentials.

<a id="outside"></a>

## 3. The four lines on the denominator plane

Over the torus blow up the six pairwise intersections of the
lines
$$
                   B=0,\quad b=0,\quad c=0,\quad \beta=0
$$
in the denominator plane. They are in general position, also
over the integers away from $2,5$ since $T,U$ are decimal units
there. Remove the strict transforms of the first three lines.
Write $E$ for the sum of the three exceptional divisors above
intersections of two coordinate lines. Write $H_B$ for the
**total pullback** of $B=0$ and $H_x$ for the hyperplane
$x=0$ on the numerator plane.

On a smooth model of the conic projective over this open base,
keeping the original projective numerator point, we have
$$
           \operatorname{div}(\Omega)+H_x+E-2H_B\ge0 . \tag{3}
$$
We use local homogeneous lifts of the denominators with one
entry equal to 1. In proving (3) we set aside the factor $B^2$
from (2), which supplies the indicated zero. The base form
$\eta$ has at most a simple pole along $E$ and is otherwise
regular here. Indeed the coordinate lines are simple poles
before blowing up. The Jacobian contributes one zero on each
exceptional curve. The same calculation applies with the torus
coordinates varying, since $\theta$ already occurs in $\eta$.

* At an intersection of two coordinate lines the corresponding
  denominators are $l u,l v$ with $u,v$ units and $l=0$ the
  exceptional curve. The remaining denominator and $\beta$ are
  units. Replace $q$ by $l^2q$. Its reduction at $l=0$ has two
  independent diagonal squares with unit coefficients. The
  resulting factor $l^2$ in the residue cancels the pole of
  $\beta/(Bbc)$.
* Elsewhere at most one denominator can vanish. If it is $b_i$,
  put $l=b_i$, and otherwise put $l=1$. Write $\beta=l h$,
  with $h$ regular by the blowup at $b_i=\beta=0$ when needed.
  Replace a numerator coordinate with denominator a unit by
  $a=\alpha/h$, solving for that coordinate using its invertible
  decimal coefficient. In these variables use
  $$
           q' = q/h^2=a^2-\sum_j(l a_j/b_j)^2 .
  $$
  At $l=0$ this is $a^2-a_i^2$. At $h=0$ with $l$ a unit
  the diagonal ternary form is restricted to the plane
  $\alpha=0$, where its rank is at least one, and $a^2$ is
  independent. The map back to the old plane has no base point
  on $q'=0$, since vanishing of all old coordinates would
  force $a=0$. The determinant of the change from new to old
  coordinates is $h$ times a unit, whereas the old quadratic
  becomes $h^2q'$. Thus the old residue acquires a factor
  $1/h$ up to a unit, cancelled by $\beta/(Bbc)$.

In both cases away from the degenerations just discussed the
rank is at least two by the diagonal form and a rank-one update.
The [conic residue lemma](window-torus.md#conic) now applies
with the regular base form obtained by clearing $E$. One may
resolve the graph with each of these projective models locally.
Properness gives centres for every divisorial valuation over
the indicated base charts. The numerator hyperplane is pulled
back by the regular projective map just described. This proves
(3), including over the singular fibres.

### Evaluation outside the decimal primes

Use base-ten logarithms and $\mathcal S=\{\infty,2,5\}$.
For $p\notin\mathcal S$ let $a_p=\min_i v_p(b_i)$ and
subtract it from all three denominator depths. If just one
remaining depth is positive, the normalized $\beta$ has at
least that depth by [complement divisibility](common.md#c04).
The lift to the blowup therefore avoids the strict transform
of that coordinate line. If two are positive, they are equal,
since otherwise the same divisibility contradicts the fact that
the normalized $\beta$ is a unit. Again the strict transforms
are avoided. Put $d_p$ equal to this common positive depth in
the two-coordinate case and zero otherwise. These calculations
give the local multiplicities
$$
       E:\ d_p,\qquad H_B:\ v_p(B)-a_p,\qquad
       H_x:\ v_p(x)-\min_i v_p(a_i)\le v_p(x).
$$
Indeed the multiplicity of a blowup exceptional divisor is the
minimum of the orders of the two defining functions of its centre.

Write $\Omega=f_v$ times a wedge of logarithmic differentials
at each $v\in\mathcal S$, allowing different choices of functions.
By (3) and [the top differential test](window-torus.md#volume),
$$
 \sum_{v\in\mathcal S}-\log_{10}|f_v|_v
 \le \sum_{p\notin\mathcal S}
  \big(v_p(x)-2v_p(B)+2a_p+d_p\big)\log_{10}p+o(S). \tag{4}
$$
For clarity, the divisor comparison in that test applies here
with $H_x+E-2H_B$ in place of the hyperplane. In the absolute
construction over the small coefficient base, the additional
boundary errors can be covered by fixed multiples of the
pullbacks of the removed strict transforms, the torus boundary
and a divisor on the small base. The first two have total local
height $O(1)$ outside $\mathcal S$ by the blowup calculation
and the decimal units. The last has height $o(S)$. Thus the
ordinary divisor inequality (3) pays for the truncated count
after enlarging the boundary, exactly as in that test, and the
negative term $-2H_B$ is retained.

<a id="finite"></a>

## 4. Two pivots and a mixed derivative

Write $f_v=(B^2/x)g_v$ using the actual integer representatives.
For $p=2,5$ abbreviate $e_i=v_p(b_i)$ and $f=v_p(\beta)$.
We prove the following bound for a suitable logarithmic wedge,
$$
         -v_p(g_p)\le
         \min(e_1,e_2)+\tfrac12(m_3+e_2+e_3)+O(1). \tag{5}
$$

### Diagonalization

Let $M$ be the symmetric matrix of $q$. Put $\mu$ equal to
the minimum valuation of its $2$ by $2$ minors. Diagonalize the
matrix by completing squares, using changes of determinant
$\pm1$ with entries and inverse entries of valuation bounded
below by an absolute constant. The first two diagonal pivots
$\lambda_1,\lambda_2$ can be taken to satisfy
$$
                  v_p(\lambda_1\lambda_2)\le\mu+O(1).
$$
Here and below choices among finitely many permutations and
pivot types are fixed along the ultrafilter. To check the
assertion, take a first pivot among the coordinate vectors and
sums of two distinct coordinate vectors. The least valuation
of their quadratic values is at most the least matrix entry
valuation plus $v_p(2)$ by polarization. Extend the chosen
vector to a unimodular basis using coordinate vectors and
clear its cross terms. The quotients in this step have
valuation at least $-v_p(2)$. Repeat on the remaining block.
Each pivot is therefore at most a bounded additive amount in
valuation above any later pivot. The minimum valuation of the
minors changes by at most $O(1)$ by applying the minors
formula to the two inverse changes. This proves the assertion.

Write $u,v,w$ for the new coordinates, using the first two
pivots for $u,v$. They are rational linear combinations of
$x,y,z$ with coefficients in the base field $K(B/c,b/c)$ and
have valuations bounded below by $-O(1)$. They do not vanish
by genericity. Using $d\log(w/v)$ or $d\log(w/u)$ in the
residue gives the two coefficients, up to sign and after
removing $B^2/x$,
$$
           \frac{\beta}{Bbc}\frac{v w}{2\lambda_1 u},
       \qquad
           \frac{\beta}{Bbc}\frac{u w}{2\lambda_2 v}.
$$
The coordinate change has determinant $\pm1$, and its
coefficient differentials drop out against $\eta$.
Taking the larger valuation, at least the average, shows
that with the original base wedge we may achieve
$$
              -v_p(g_p)\le\frac{\mu}{2}+\sum_i e_i-f+O(1).
              \tag{6}
$$

### The principal minors

Set $(P_1,P_2,P_3)=(P,V,1)$ and
$$
              H_i=\beta^2-\sum_{j\ne i}(P_j b_j)^2 .
$$
The principal minor omitting $i$ equals
$\beta^2 H_i/\prod_{j\ne i} b_j^2$ by direct expansion.
Consequently the right side of (6) is at most
$e_i+\tfrac12v_p(H_i)+O(1)$ for each $i$. Choose $i=1$
or $2$ with $e_i=\min(e_1,e_2)$.

Put $r=b/B$, $s=c/B$ and write
$D_r=r\,\partial/\partial r$, $D_s=s\,\partial/\partial s$
over $K$. The quadratic $A=H_i/B^2$ satisfies
$$
                        D_sD_r A=2Urs . \tag{7}
$$
Indeed the mixed term comes exclusively from $\beta^2$.
Both $A$ and $D_r A$ are nonzero in the function field
by (7) and independence. In $\eta$ one can replace
$d\log r$ by $d\log A$, or $d\log s$ by $d\log(D_r A)$.
In expressing the **original** wedge in the new one,
these replacements respectively add to $v_p(g_p)$
$$
        v_p(A)-v_p(D_r A),\qquad
        v_p(D_r A)-v_p(D_sD_r A).
$$
Their maximum is at least half their sum. By (7) this
gains at least
$$
        \tfrac12\big(v_p(H_i)-m_3-e_2-e_3-v_p(2)\big).
$$
This proves (5). Only one replacement is used at a time.

<a id="finish"></a>

## 5. Comparing the word and the denominator factors

At infinity use $d\log(z/y)$ in (2). Since
$\beta/(PB)<1/5$ and $r_1<\mathcal R$,
$$
       q_x=2P\alpha\left(1-
             \frac{\beta}{PB}\frac{r_1}{\mathcal R}\right)
                   \gg P\alpha .
$$
As $yz<P$ and $\beta/(Bbc)$ is bounded by an absolute
constant by the digit lengths, this yields
$|g_\infty|\ll1/\alpha$.

The product formula for $B^2/x$ cancels the corresponding
terms in (4). Put
$$
 E_i=\sum_{p=2,5}v_p(b_i)\log_{10}p,\qquad
 a=\sum_{p\notin\mathcal S}a_p\log_{10}p,\qquad
 d=\sum_{p\notin\mathcal S}d_p\log_{10}p .
$$
The real estimate and (5) give
$$
 \log_{10}\alpha
 \le 2a+d+\min(E_1,E_2)+
            \tfrac12(m_3+E_2+E_3)+o(S). \tag{8}
$$
The three denominators together contain $3a+2d$ in
logarithmic size away from the decimal primes. Thus
$$
          3a+2d\le\sum_i(m_i-E_i),\qquad
          a+E_i\le m_i .
$$
Substitution into (8) gives
$$
 \begin{aligned}
 \log_{10}\alpha
 &\le m_3+\tfrac12 S+\tfrac12 a
              +\min(E_1,E_2)-\tfrac12 E_1+o(S)\\
 &\le m_3+\tfrac12 S+\tfrac12\min(m_1,m_2)+o(S)
 \le m_3+\tfrac34 S+o(S).
 \end{aligned}
$$
But $\max(s_2,s_3)\ge1$ since $s_2+s_3>0$, so
$\mathcal R>1$ and $\alpha>\beta\ge10^{S+m_3-1}$.
The contradiction proves (1).
