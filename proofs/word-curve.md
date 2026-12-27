# DD and A1. Algebraicity over the denominator point

<a id="result"></a>

## 1. The result

Assume [the truncated inequality (V)](window-torus.md#scope).
In the [sequence field](window-torus.md#scale) of any unbounded
sequence of DD or A1 lifts use $S=m_1+m_2$ and let $K$ be the
decimal torus field containing
$$
 T=10^{m_2+m_3},\quad U=10^{m_3},\quad
 P=10^{n_2+n_3},\quad V=10^{n_3}.
$$
One may include additional decimal powers of height $O(S)$.
Write $(B,b,c)=(b_1,b_2,b_3)$ and $(x,y,z)=(a_1,a_2,a_3)$.
Then
$$
 \boxed{[x:y:z]\text{ is algebraic over }K(B/c,b/c).} \tag{1}
$$
This holds for **all** denominator points. Equivalently the
projection of the joint locus of the two projective points
to the denominator locus over $K$ is generically finite.

The cases of two and zero independent ratios are proved in
[the plane argument](word-conic.md#result) and
[the specialization argument](word-specialization.md#result).
We treat the case of a curve here. The key is to use the same
fibre differential with three possible parameters on the curve.
Changing the parameter changes which denominator factors can
contribute poles. At a decimal prime the worst loss for the
conic requires a particular sign in a congruence for the last
block. The two signs have different consequences for the
parameter.

Use [normalized lengths](word-specialization.md#orders)
$$
 r=\lim m_1/S,\quad s=\lim m_2/S,\quad m=\lim m_3/S,
 \quad n=\lim n_3/S,\quad d=n-m,\quad
 k=\lim (n_2+n_3-m_2-m_3)/S .
$$
Put $\rho=\max(k-d,d)$ and $\xi=2\rho-k=|k-2d|$.
Thus $r+s=1$, $k\ge0$, $\rho\ge0$ and
$$
 \lim\frac{\log_{10}\alpha}{S}=1+m+\rho,\qquad r\ge k-\rho,
 \qquad \alpha=Px+Vy+z,\quad \beta=TB+Ub+c.
 \tag{2}
$$
Indeed the first limit is the real size of the word, and
$\alpha\ge P$ gives the inequality. All limits below are
along the chosen ultrafilter.

<a id="cost"></a>

## 2. One differential with three choices of parameter

Suppose the denominator point has transcendence degree one
over $K$ and (1) fails. The numerator point is then generic
on the nonsingular conic
$$
 q=\alpha^2-\beta^2(x^2/B^2+y^2/b^2+z^2/c^2)=0.
$$
Take the [differential of the conic](word-conic.md#outside)
with base wedge $\eta=\theta\wedge d\log t$, where $\theta$
is the logarithmic volume on the torus and $t=b_i/b_j$ is
any ratio transcendental over $K$. Explicitly it is
$$
 \Omega_t=\eta\wedge
       \frac{B^2\beta}{Bbc}\frac{y\,dz-z\,dy}{xq_x}.
$$
For $p=2,5$ put $\nu_p(L)=\lim v_p(L)/S$ with value
$+\infty$ for zero, and use the notation
$$
 (a,b_*,c_*)=(\nu_p(B),\nu_p(b),\nu_p(c)).
$$
An overline averages over these two primes with weights
$\log_{10}p$. Write $(E_1,E_2,E_3)=(\bar a,\overline{b_*},\overline{c_*})$
and $(l_1,l_2,l_3)=(r,s,m)$.
At a prime $p\ne2,5$ subtract the common minimum of the
three denominator depths. The remaining positive depths
are either a single depth or two equal depths by the
[four-line calculation](word-conic.md#outside). Use $A$
for the limiting logarithm divided by $S$ of the common
factor outside $2,5$ and $D_{ij}$ for that of the product
of the powers shared by exactly $i,j$ after subtraction.
In particular
$$
                 A+D_{ij}+E_i\le l_i . \tag{3}
$$

### The cost of the parameter

At each decimal prime use a finite list of expressions
for the fibre differential in logarithmic coordinates,
removing $B^2/x$ from the coefficient as in
[the two-pivot argument](word-conic.md#finite).
Let $h$ be the minimum of the negatives of the normalized
valuations of these coefficients. We use the same list for
every $t$. A change of base wedge from $d\log t$ to
$d\log F$ adds the gain
$\nu_p(F)-\nu_p(t\,\partial F/\partial t)$
when the derivative is nonzero. The derivation here is over
$K$ on the function field of the curve. We may take the
largest gain $g_t$ in any finite list including zero,
separately at each prime. Then
$$
  1+m+\rho\le
     l_i+l_j-E_i-E_j-2D_{ij}+\overline{h-g_t}. \tag{4}
$$
Indeed the pullback of $\eta$ to a resolution of the graph
over the four-line model has poles bounded by the zeros and
poles of $t$, with their multiplicities. The proof of the
[divisor inequality and outside estimate](word-conic.md#outside)
works with this pole divisor in place of the three exceptional
curves. After it is cleared the base form is regular, as required
in the conic charts. Its outside cost before normalization is
at most
$$
        \sum_{p\ne2,5}|v_p(b_i)-v_p(b_j)|\log_{10}p .
$$
Add twice the common factor as in that estimate and use
the [real estimate](word-conic.md#finish), which uses the
original base wedge. This gives (4).

There is a useful improvement. If $b_i/b_j$ is **algebraic**
over $K$, choose $t$ to compare either of these two entries
with the third. Then
$$
         1+m+\rho\le 2A+D_{ij}+\overline{h-g_t}. \tag{5}
$$
To see this, work on the resolved graph over the torus with
the maps to the blown-up plane and to the ratio lines.
On a divisor not dominating the torus, $\theta$ restricts
to zero, killing the possible residue of $d\log t$. On a
divisor dominating it the algebraic ratio is a unit. Thus
either $b_i,b_j$ both vanish in local projective coordinates,
or both are units. In the second case vanishing of the third
entry would force $\beta=0$ by the removed strict transforms.
This would identify $b_i/b_j$ with a negative decimal monomial
in the field, since the valuation is trivial on the algebraic
extension of $K$. That is impossible by positivity. In the
first case the pole is covered by the exceptional divisor
over $b_i=b_j=0$. The base form after clearing that divisor
is regular by smoothness. This proves (5), using the same
outside multiplicities.

### The cost of the fibre

With $P_i=(P,V,1)_i$ set
$$
 H_i=\beta^2-\sum_{j\ne i} P_j^2 b_j^2,\qquad
 R_i=P_i\alpha-\beta^2 a_i/b_i^2,\qquad f=\nu_p(\beta).
$$
Use the [two pivots](word-conic.md#finite), and also the
three cyclic expressions for the residue. We have
$$
 \begin{aligned}
 h &\le \nu_p(b_i)+\tfrac12\nu_p(H_i),\\
 h &\le \nu_p(b_i b_j)+\tfrac12\nu_p(P_iP_j)\qquad (i\ne j),\\
 h &\le a+b_*+c_*-f+\nu_p(R_i)-\sum_{j\ne i}\nu_p(a_j).
 \end{aligned} \tag{6}
$$
The first two lines use the diagonal and mixed
[adjugate entries](word-specialization.md#cost). The last
uses the factor $\beta a_j a_\ell/(2BbcR_i)$ in the residue,
where $j,\ell$ are the other indices.

When one ratio is algebraic we will use (5) with the
following coefficient rule. Normalize by a denominator
$b_j$ in the algebraic pair, taking $t$ to be the third
denominator divided by $b_j$. For **each** nonzero term
$C_e t^e$ of the polynomial $H_i/b_j^2$ we can use
$$
             h-g_t\le \nu_p(b_i b_j)+\tfrac12\nu_p(C_e t^e).
             \tag{7}
$$
Indeed put $D=t\partial/\partial t$ and $F=H_i/b_j^2$.
For $D F,D^2 F$ nonzero use the changes of base wedge with
$F,D F$. The maximum gain is at least half the drop in
valuation from $F$ to $D^2 F$, and at least the full drop
to $D F$. The terms are linear combinations of $F,D F,D^2 F$
over $\mathbb Q$ since the degree is at most two. The first
line of (6) proves (7). A constant polynomial needs no
change of wedge.

<a id="pair"></a>

## 3. When some ratio is algebraic

For the two entries in an algebraic pair write
$(b_i,b_j)=w(B_i,B_j)$ with the Laurent normalization of
[the specialization proof](word-specialization.md#orders)
after division of the decimal powers. Write $\delta$ for the
limiting size exponent of their numerical gcd. The degrees
are $l_i-\delta,l_j-\delta$, both orders are nonnegative,
and the minimum order is zero. Orders of Laurent expressions
in this normalization give the normalized valuations at both
decimal primes. Also
$$
        A+D_{ij}+\overline{\nu_p(w)}=\delta,
        \qquad \nu_p(w)\ge0 .
$$
In particular the difference of the two depths is the same
at both primes.

**The pair $B,b$.** Use (7) with free variable $c/B$.
The common linear term in $H_1,H_2$ gives, with $Q=10^{m_2}B+b$,
$$
 \overline{h-g_t}\le
 \min(E_1,E_2)+\tfrac12(m+\overline{\nu_p(Q)}+E_3).
$$
If $\overline{\nu_p(Q)}\le E_2$, adding $2A+D_{12}$
gives at most $m+3/4$ by
[the denominator comparison](word-conic.md#finish).
Otherwise cancellation requires
$E_2=s+E_1$, so $E_2=s$, $E_1=A=D_{12}=0$.
Since $Q<10^S$, the resulting bound is at most $m+1/2$.
Both contradict (5).

**The pair $B,c$.** Vary $b/B$. The quadratic term of
$H_2$ and the linear term of $H_1$ give
$$
 \overline{h-g_t}\le m+2E_2,\qquad
 \overline{h-g_t}\le E_1+\tfrac12(m+E_2+\overline{\nu_p(TB+c)}).
$$
If $s>0$ the last averaged order is $E_3$, since
$E_3-E_1\le m<s+m$. Adding $2A+D_{13}$ gives at most
$m+r+s/2$ by (3), a contradiction. For $s=0$ the first
bound forces $D_{13}=1$, $A=E_2=0$. Thus $E_1=0$ and
$E_3\le m-1$. The last averaged order is again $E_3$,
giving strict inequality.

**The pair $b,c$.** Vary $B/b$. The constant terms of
$H_1,H_2$ are
$$
           C_1=(U^2-V^2)b^2+2Ubc,\qquad
           C_2=U^2 b^2+2Ubc .
$$
Here $C_1\ne0$ since for $V>U$ we have $V\ge10U$ and
$c<U$. If $s=0$, (7) for $C_2$ gives at most $m$ in
(5), using $A=D_{23}=E_2=0$ and the degree bound on $C_2/w^2$.
Suppose $s>0$. If $\overline{\nu_p(C_1)}\le m+E_2+E_3$,
then $2A+D_{23}+\overline{h-g_t}\le m+r+s/2$, again
impossible.

In the remaining case put $b'=\mu(B_2)$, $e=\mu(B_3)$,
the two lowest Laurent weights. Cancellation of $2Ubc$
in $C_1$ requires
$$
           e=m+2\min(d,0)+b'\le m-\delta .
$$
Here $U^2-V^2$ cannot vanish, and its order is
$2\min(m,n)$ even for distinct powers of equal weight.
If $d\ge0$ we obtain $e=m$, $b'=\delta=0$. Now
$C_2/w^2=U B_2(U B_2+2 B_3)$ has order at most $2m+s$,
so (7) gives at most $m+s/2$ in (5).
If $d<0$, the term $2Ubc$ leads in $C_2$, giving
$\overline{h-g_t}\le 2E_2+n$. Since $A+E_2\le b'+\delta\le-2d$,
we obtain
$$
    2A+D_{23}+\overline{h-g_t}
      \le s-2d+n=m+s-d\le1+m+\rho .
$$
Equality needs $s=1$, hence $A=E_1=0$. But $C_1/w^2$ has
degree at most $2m+2s-2\delta$, so (7) for $C_1$ gives
at most $m+s$ in (5), strictly too small since $\rho>0$.

<a id="three"></a>

## 4. When all three ratios vary

By (4), for any permutation $i,j,\ell$ we need
$$
       \bar h\ge l_\ell+\rho+E_i+E_j. \tag{8}
$$
Using the mixed entries $13,23$ of (6) gives
$$
                     s\le m-\xi,\qquad r\le n/2-\rho . \tag{9}
$$
Also we cannot have both
$$
            E_3=m,\qquad \bar h=m+\rho+E_1+E_2 . \tag{10}
$$
Indeed (8) for $13,23$ would give $E_2=s,E_1=r$.
All denominator primes outside $2,5$ would have total
log weight $o(S)$, even with multiplicities. This is impossible
in DD by the [segment argument](word-radical.md#line).
In A1 the [one-variable result](word-radical.md#words)
would make the ratios algebraic over $K$, again impossible.

If $n=2\rho$ we have $r=E_1=0$, and (8) for $12$
together with $h\le b_*+c_*+n/2$ forces (10).
Consequently
$$
                  n>2\rho,\qquad 2m/3<n<2m . \tag{11}
$$
The latter inequalities follow from $\rho\ge |d|$.

### The two signs

Use $t=B/b$ and set
$$
 Q=10^{m_2}B+b,\quad w_0=\nu_p(Q),\quad
 \epsilon=w_0-\min(s+a,b_*),\quad
 J=h-a-b_*-\epsilon .
$$
The gain $\epsilon$ is available by changing $d\log t$
to $d\log(Q/b)$, since a positive $\epsilon$ requires
$s+a=b_*$. Thus (4) gives
$$
                        \bar J\ge m+\rho. \tag{12}
$$

<a id="numerical"></a>

**Numerical lemma.** For later use, (2), (8), (12), the
first two lines of (6) and the weaker gradient bound
$$
           h\le a+b_*+c_*-f+\nu_p(R_i)
$$
already imply (10) for an arbitrary sequence of lifts.
Here $h$ can be any two real numbers indexed by $2,5$,
and we retain the length notation and $E_i\le l_i$.
The implication uses no height conjecture. Indeed (9)
still holds and $n=2\rho$ still gives (10), so we can
assume (11). In the proof below only this weaker gradient
bound is needed for (14).

We compare $J$ with $(m+c_*)/2+\rho$. Write
$$
 F_0=UQ(UQ+2c),\qquad H_1=F_0-V^2b^2 .
$$

First suppose $h\le a+b_*+n$.
If $m+w_0\ne c_*$, (6) implies
$$
     J\le \tfrac12\nu_p(F_0)-b_*-\epsilon
       \le \tfrac12(m+c_*-b_*-\epsilon).
       \tag{13}
$$
Indeed when the two terms of $H_1$ have equal order we
use the bound in the supposition. If $m+w_0=c_*$ then
$c_*\ge m$ and $J\le n-\epsilon\le(m+c_*)/2+\rho-\epsilon$.

Now suppose $h>a+b_*+n$. We claim
$$
                c_*=b_*+n/2,\quad f=c_*,\quad
                \nu_p(F_0)=2n+2b_* . \tag{14}
$$
The mixed entry $23$ gives $c_*>a+n/2$, so $z$ is
a unit by reducedness. The word $\alpha$ is a unit as
well since $n>0$. If $f\ne c_*$ then
$\nu_p(R_3)=\min(0,2f-2c_*)$, contradicting the last
line of (6). With $f=c_*$ the same line requires
$\nu_p(R_2)>n$, hence $2(c_*-b_*)+\nu_p(y)=n$.
This forces $b_*>0$ and thus $\nu_p(y)=0$.
Finally the first line of (6) forces cancellation in
$H_1$. This proves (14).

Since $f=c_*$ we have $m+w_0\ge c_*$. There are just
two possibilities.

* If $m+w_0>c_*$, (14) gives $w_0=b_*+3n/2-m>b_*$.
  Thus $b_*=s+a$, $\epsilon=3n/2-m$.
  Here $\beta$ agrees with $c$ to higher order.
  The mixed entry $12$ gives
  $$
    J-\frac{m+c_*}{2}-\rho
         \le m-\frac{5n}{4}-\frac{\xi+a}{2}<0. \tag{15}
  $$
  For strictness use $\xi\ge2(m-n)$.
  If $d>0$ we even have $J\le(m+c_*)/2$.
  Indeed $5n/4-m=d+n/4$ and
  $\rho-d\le\xi$, $\rho<n/2$, so
  $2(\rho-d)\le\xi+n/2$.
* If $m+w_0=c_*$, (14) gives
  $w_0=b_*+n/2-m<b_*$. Thus
  $$
     w_0=s+a,\qquad b_*=s+a+m-n/2,\qquad c_*=s+a+m.
     \tag{16}
  $$
  Now $\nu_p(\beta+c)=c_*+n$ by (14).
  The mixed entry $12$ gives
  $$
        J-\frac{m+c_*}{2}-\rho\le \frac{d-\xi-a}{2}. \tag{17}
  $$

### Averaging at 2 and 5

If (16) never occurs, (12), (13), (15) and $E_3\le m$
force equality in the comparison at each prime.
In particular $E_3=m$ and $\epsilon=0$ at both primes.
This gives (10).

Suppose (16) occurs at $p$. Here $s>0$ by $E_2\le s$
and $m-n/2>0$. Thus $c_*>m$ and at the other prime
the corresponding depth is strictly less than $m$.
If $d-\xi\le0$ the same equality argument gives (10)
since (16) also has $\epsilon=0$. Otherwise $d>0$
and at the other prime we have $J\le(m+c_*)/2$ by
(13) or (15). Put $\lambda=\log(10/p)/\log p$.
Averaging (17) and using (12) gives
$$
              2\lambda\rho\le d-\xi\le k-\rho\le r . \tag{18}
$$
The middle inequality follows from $\rho=\max(k-d,d)$.
Since $0<d\le\rho$, this excludes $p=2$. For $p=5$
we have $\lambda<1/2$. By (16) and $E_2\le s,E_3\le m$,
$$
                 m-n/2\le\lambda s,\qquad s\le\lambda m .
$$
But (9) gives $r\le n/2-\rho\le m-n/2\le\lambda s$
and
$$
      \rho\ge d=m-2(m-n/2)\ge(1/\lambda-2\lambda)s.
$$
Hence (18) forces $r\ge(2-4\lambda^2)s>\lambda s$,
a contradiction. This proves (1).
