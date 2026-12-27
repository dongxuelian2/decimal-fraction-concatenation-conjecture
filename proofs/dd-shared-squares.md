# DD. A lower bound for the primes shared by two denominators

<a id="result"></a>

## 1. Result

Assume [the truncated inequality (V)](window-torus.md#scope).
For **all DD lifts**, write $C_0=\gcd(B,b,c)$ and let
$\mathcal P$ consist of the primes away from 2 and 5
dividing two of $B/C_0,b/C_0,c/C_0$. Then
$$
       \boxed{\displaystyle
          m_1+m_2\ll 1+\sum_{p\in\mathcal P}\log_{10}p .}
                                                               \tag{1}
$$
The implied constant is ineffective. This gives finiteness
whenever the shared primes after cancellation come from a
fixed finite set. The common factor, the private primes and
all three decimal depths are unrestricted. In particular
the exceptional depth in [the first share bound](dd-shares.md#result)
is removed. Equation (1) still allows sequences with a
large product of shared primes.

Here is the argument. The
[reciprocal share criterion](word-shares.md#result)
and [the polynomial reduction](dd-shares.md#data) put
a hypothetical countersequence on a single character.
The [two weight calculations](dd-shared-weight.md#result)
leave a strictly negative displacement. We use a second
square relation, now at a **positive** weight. A possible
cancellation there would need two indices in ratio two.
Counting the two signs in the original rational exponent
lattice rules this out.

<a id="setup"></a>

## 2. The remaining polynomial problem

If (1) fails, take a sequence on which the sum on the
right is $o(S)$ for $S=m_1+m_2\to\infty$. It is exactly
$\log_{10}\operatorname{rad}J$ in the share criterion.
We use [the weight calculation](dd-shared-weight.md#normal)
with its notation. In particular after specializing the
small coefficients we work with rational polynomials in $t$:
$$
 \begin{gathered}
 r=r_*t^d,\qquad L=L_*t^m,\qquad M=d+m,\qquad 0<h\le d,\\
 EH=1+\delta r,\quad A=\delta+H,\quad D=E+r,\quad
 E(0)=H(0)=1,\qquad \deg H=\deg f=h,\quad \deg g=M,\\
 C=1+rL f+Zg,\qquad C^2=(Df)^2+(Ag)^2+(AD)^2,\\
 W_\pm=C\pm Ag,\quad W_+W_-=D^2(A^2+f^2),\quad
                   \deg W_\pm=d+h\pm m .
 \end{gathered}                                                \tag{2}
$$
The valuation $v_q$ gives $t$ weight $(q-a)/d$ with
$a=v_2(r_*)$. Thus $v_q(r)=q$, $v_q(rL)=u+Mq/d$, and
$$
                 -1\le u<0,\qquad q_*=-du/M .
$$
We have $v_2(\delta)=v_2(f(0))=0$, $v_2(Z)\ge1$ and
$$
                   v_2(A(0))\ge2,\qquad v_2(g(0))\ge1 .       \tag{3}
$$
In fact the first depth is $v_2(B)-v_2(c)$ by the
normalization. If it were one, only $c$ would have depth
one below the maximum, since $v_2(c)=m_3+v_2(b)$.
This violates [the sphere modulo eight](common.md#c05).
For the second depth use $g=yc/(b_0 z)$ in that normalization,
with $z$ odd, $v_2(b_0)=v_2(b)$ and the constant term of
$y$ integral at 2. Its nonconstant terms have large positive
valuation at the sequence argument.

The strict inequality $u<0$ uses the
[degree descent](dd-shared-weight.md#descent).
At weight $q_*$ we know from
[the crossing calculation](dd-shared-weight.md#crossing)
that $v_{q_*}(f)=v_{q_*}(Ag)=0$ and $f$ reduces to 1.
Here and below reduction at a rational $q$ means substituting
$t=2^{(q-a)/d}\xi$ first. Terms of weight zero have
coefficient 1 in the residue field. In particular
$$
 l:=v_0(f)>-h/M\ge-1,\qquad l\le0,\qquad
       v_0(Ag)=u+l,\qquad v_0(W_\pm)=l .                   \tag{4}
$$
The strict bound uses $q_*\le d/M$ and the absence of any
nonconstant term in the reduction of $f$ at $q_*$.
The weight of $Ag$ follows from (6) there by continuity.
For the signs their product has weight $2l$, using the
distinct constant residues of $f,A$ when $l=0$.
Their difference has weight $1+u+l\ge l$, proving (4).

### A test at positive weights

At a rational $q>0$ suppose $D,f$ reduce to 1 and both
$AD,Ag$ have weight at least 1. Set $Y=(C-Df)/2$. Then
$$
             Y^2+Df\,Y=(AD/2)^2+(Ag/2)^2 .
$$
Thus $Y$ is integral in this weight. Its reduction must solve
$$
               \bar Y^2+\bar Y=\big(\overline{A(D+g)/2}\big)^2 .
                                                               \tag{5}
$$
Contributions of the left side at exponents $2^i b$ for
fixed odd $b>0$ have sum zero in $\mathbb F_2$, since the
square just shifts the indices. In particular a nonzero
polynomial on the right with positive indices and largest
index strictly less than twice the smallest is impossible.

<a id="full"></a>

## 3. When $h=d$

In this case $E=1,\ H=1+\delta r$, so
$$
             A=1+\delta+\delta r,\qquad D=1+r .
$$
For $0<q<2$ we have $v_q(A)=q$ with unique leading
index $d$. At $q_*$ the reduction of $Ag$ is $\xi^M$
by (7) of [the crossing calculation](dd-shared-weight.md#crossing).
Thus $g$ has weight $-q_*$ there and unique leading
index $m$. For $q>q_*$ no leading index of $g$ can exceed
$m$, by comparing the slopes. This already bounds them
strictly below $d$ if $m<d$. Also $D,f$ reduce to 1
for every such $q$.

Write $g_i,f_i$ for coefficient terms including the
powers of $t$, giving absent terms infinite weight.
For $m\ge d$ we check that at $q=1$ every $g_i$ with $i\ge d$
has strictly positive weight, with the possible exception
$i=m=d,\ u=-1$.
At index $i+d$ in
$$
              \delta r g=1+rL f+(Z-1-\delta)g-W_-
$$
the last two terms have weight at least $l$ at zero by
(3), (4). Therefore
$$
 v_1(g_i)\ge
   \min\big(l,\ u+v_0(f_{i-m})\big)+i/d ,
$$
omitting the second entry for $i<m$. The first bound
$l+i/d$ is positive. For $i\ge m$ the second bound is
at least $-1-(i-m)/M+i/d$ by the weight at $q_*$.
This is positive unless $i=m=d$, in which case $u+1$
is positive unless $u=-1$.

If $v_1(g)<0$, take $1<q<2$ where $v_q(Ag)=1$.
Such a rational weight exists by piecewise linearity.
At $q=2$ the weight of $g$ is at least $-q_*>-1$ by
monotonicity, while the weight of $A$ reaches 2.
The contributing indices of $g$ are positive by (3) and
strictly below $d$ by the preceding bounds and monotonicity
of leading indices. Now $AD$ has weight above 1 and the
indices in $\overline{A(D+g)/2}$ are strictly between
$d$ and $2d$, contradicting (5).
If $v_1(g)\ge0$ use $q=1$ itself. The same polynomial has
least index $d$ by (3), and largest below $2d$ unless
$m=d,\ u=-1$. Thus only this last case needs attention.

### The equal degrees

Here $l>-1/2$ by (4). Put $W=W_-$, so $\deg W=d$.
From $W^2-2 C W+D^2(A^2+f^2)=0$, at weight $q=0$ we get
$$
         I^2-r^2 f I+r^2+r^4\equiv0,\qquad I=W-f ,           \tag{6}
$$
where the congruence discards all terms of strictly positive
weight. Indeed $2rL/r^2$ is a constant dyadic unit.
Replacing it by 1 costs weight at least $1+2l>0$ after
multiplication by $fW$. The terms $2W,2ZgW$ have positive
weight by (4), as do the errors in replacing $A^2$ by
$r^2$, $D^2$ by $1+r^2$ and $W^2+f^2$ by $I^2$.
This proves (6) without presupposing that $l=0$.

All off-diagonal products in $I^2$ have weight at least
$1+2l>0$. Comparing indices below $2d$ forces every term
of $I$ below $d$ to have positive weight. Its term at $d$
has **integer** weight since the original coefficients are
rational. It cannot have negative weight by (4).
At index $2d$ of (6) the product $r^2 f I$ uses only the constant of
$I$, of positive weight, and the unit constant of $f$.
Hence the term of $I$ at $d$ has weight zero.
Now $l<0$ would make $r^2 f I$ the unique term of negative
weight in (6). Thus $l=0$, and reducing with $\bar I=\bar r$
gives $\bar f=\bar r$, contradicting the unit constant.
This excludes $h=d$.

<a id="short"></a>

## 4. The first nonconstant term of $H$

Assume $h<d$. Use $q=0$ and write $\bar A=\xi^j P$,
$P(0)=1$. Since $\bar H=1+\bar A$ and
$\bar E\bar H=1+\xi^d$, both $\bar H$ and $\bar E$
have first nonconstant index $j$. In particular
$$
                     j\le\min(h,d-h),\qquad 2j<M .            \tag{7}
$$
Every nonzero coefficient term of $H$ has weight in
$\tfrac12\mathbb Z$ at zero. To see this rescale $t$
by the positive real number $\theta=(\delta r_*)^{-1/d}$.
The polynomial $H(\theta t)$ divides $1+t^d$ and has
constant 1, so all its coefficients lie in a cyclotomic
field. For each nonzero coefficient at index $i$ we thus
have $\theta^i$ in that field, since the original coefficient
is rational. All its conjugates are real, by commutativity
of the Galois group with complex conjugation. Its $d$-th
power is rational, so its conjugates can only be
$\pm\theta^i$. Its square is rational. The dyadic valuation
after this rescaling is exactly the weight at zero, proving
the assertion.

### No negative weight for $f$

Write $\Phi=\overline{2^{-l}f}$ and
$\Gamma=\overline{2^{-u-l}g}$ at weight zero.
Since $u<0$, the terms of weight $u+l$ in (2) give
$$
                    \xi^j P\Gamma=\xi^M\Phi .                 \tag{8}
$$
Indeed $C-Ag$ has weight $l$ and $1,Zg$ have higher
weight than $u+l$. Thus $P\mid\Phi$.

Suppose $l<0$. The term of $f$ at $h$ has integer weight
since the top term of $H$ there has weight zero. As
$-1<l<0$, this term disappears in $\Phi$. Thus $\deg\Phi<h$.
Its first index $i_0$ satisfies $i_0<j$ since
$\deg P=h-j$. The first index of $\Gamma$ is $M-j+i_0$.
Both normalized signs $\overline{2^{-l}W_\pm}$ have
first index $i_0$: their product is $\bar D^2\Phi^2$,
and their difference is zero or starts at $M+i_0$ by
(8).

We compare coefficients in
$$
                  (A-Z)g=1+rL f-W_- .                       \tag{9}
$$
For $0\le i\le i_0$ every term $g_i$ has weight strictly
above $l-1/2$. Indeed at index $i+j<M$ the right hand
side has weight at least $l$. A coefficient of $A-Z$
below $j$ has weight at least $1/2$, and the index of
$g$ paired with it is at most $i_0+j<M-j+i_0$.
That term of $g$ has weight strictly above $u+l\ge l-1$
by the first index of $\Gamma$. Coefficients of $A-Z$
above $j$ use only earlier terms of $g$, so induction
gives the assertion using the unit term at $j$.
But now at index $i_0$ in (9) the left hand side has
weight strictly above $l$, since $i_0<j$. The right
hand side has weight exactly $l$ by the first index of
the normalized sign. This contradiction gives $l=0$.

<a id="even"></a>

## 5. An even index in the rational exponent lattice

Put $b=d/\gcd(a,d)$ and $z_0=\xi^b$ as in the
[lattice argument](dd-shared-weight.md#lattice).
The polynomial $\bar A$ belongs to $\mathbb F_2[z_0]$.
We prove
$$
                              j/b\ \text{is even}.             \tag{10}
$$
For $-1<u<0$ the cited argument already makes $\bar A$
a square in this ring. For $u=-1$ use both signs once more.
We have $b\mid m$ by $u=v_2(L_*)-ma/d$. Write
$\Phi=P V$ using (8), so $P,V\in\mathbb F_2[z_0]$,
$V(0)=1$ and $\deg_\xi V\le j$. At weight zero,
$$
 \begin{gathered}
 \bar W_++\bar W_-=\xi^M P V,\qquad
 \bar W_+\bar W_-=\bar D^2 P^2(V+\xi^j)^2 .
 \end{gathered}                                                \tag{11}
$$
If $\deg_\xi V<j$, the product has degree $2d+2h$.
Both signs must retain full degree by (2). Their degrees
differ, so the sum must have degree $d+h+m$, contradicting
(11). Hence $\deg_\xi V=j$.

Each sign in (11) is divisible by $P$. Indeed at a prime
factor of $P$ an insufficient order for one sign would
require the same order for the other by the sum, contradicting
the product. Put $S_\pm=\bar W_\pm/P$. Then
$$
           \xi^M V S_-= S_-^2+\bar D^2(V+\xi^j)^2
$$
is a square in $\mathbb F_2[z_0]$. We claim every prime
factor of $V$ has even order in $S_-$. Such a prime does
not divide $V+\xi^j$. If it does not divide $\bar D$, both
$S_\pm$ are units there by their product. If it does divide
$\bar D$, it cannot divide $P$ since $\bar D=1+\bar A\bar E$.
Recall from the [lattice argument](dd-shared-weight.md#lattice)
that $D=D_+D_-$ over the original rational polynomials,
with $D_\pm^2\mid W_\pm$. This assignment uses only
$\gcd(Ag,D)=1$ and (2), so applies also at $u=-1$.
Both factors with constant term 1 reduce in
$\mathbb F_2[z_0]$ with no degree loss, and
$\bar D_\pm^2\mid\bar W_\pm$ by Gauss multiplicativity.
The two lower bounds on orders add to the **exact** order
in $S_+S_-$, twice the order in $\bar D$. Thus each is
attained. This proves the claim.

Since $V(0)=1$, the square identity forces every factor
of $V$ itself to have even order. Therefore
$\deg_{z_0} V=j/b$ is even, proving (10).

<a id="finish"></a>

## 6. The last positive weight

Let $k$ be the least index below $j$ of a coefficient
term of $A$ of weight $1/2$ at zero. Use $k=+\infty$
if absent. Put
$$
                    p=\min(j,2k),\qquad q_A=d/p .
$$
The two finite candidates cannot tie. Indeed $j/2$ is a
multiple of $b$ by (10), so a term at this index has
integer weight at zero. By the half-integrality proved
in Section 4, at $q_A$ the polynomial $A$ has weight 1
with a **unique** leading term of positive index.
The constant term has weight at least 2 by (3).

We verify $v_{q_A}(g)>0$. At weight zero all terms of $g$
have weight at least $-1$ by (4). More precisely,
$$
 \begin{array}{ll}
 i<M-j &\Longrightarrow\quad v_0(g_i)\ge-1/2,\\
 i<\min(M-j,M-2j+k)&\Longrightarrow\quad v_0(g_i)\ge0 .
 \end{array}                                                   \tag{12}
$$
When $k$ is infinite the second bound holds throughout
$i<M-j$. For the first line, induct on $i$ at index
$i+j<M$ in (9). The right hand side is integral at zero,
and terms below $j$ in $A-Z$ have weight at least $1/2$.
Those above $j$ use earlier terms of $g$. For the second
line repeat the induction. All terms of weight $1/2$
below $j$ now pair with indices at most $i+j-k<M-j$,
so the first line suffices. All other terms below $j$
have weight at least 1 and the earlier indices again
satisfy the required bound. This proves (12).

On passing to $q_A$ the weight of $g_i$ increases by
$i/p$. Terms with $i\ge M-j$ gain more than 1 by (7).
Any remaining term of negative weight has index at least
$M-2j+k>k\ge p/2$ and gains more than $1/2$.
The constant already has positive weight by (3).
Thus $v_{q_A}(g)>0$ as claimed.

Finally $D,f$ reduce to 1 at $q_A$ by their integral
coefficients at weight zero and unit constants. In (5)
the right hand side at $q_A$ is a single monomial of
positive degree. This is impossible, completing the
proof of (1).
