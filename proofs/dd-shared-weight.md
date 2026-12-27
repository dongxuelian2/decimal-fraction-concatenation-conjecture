# DD. The dyadic weight at a shared decimal depth

<a id="result"></a>

## 1. The remaining depth in the share criterion

This is an intermediate step toward the
[bound for every dyadic depth](dd-shared-squares.md#result).
The latter excludes the sequences considered here.

Assume [(V)](window-torus.md#scope). Consider an unbounded
sequence of DD lifts for which
$\log\operatorname{rad} J=o(S)$ in the
[share criterion](dd-shares.md#result).
Here $S=m_1+m_2$ and $J$ counts the primes shared by just
two denominators after common cancellation, with their
multiplicities, away from 2 and 5.
Put
$$
       k_{12}=s_2+s_3,\qquad b_*=m_2+m_3,
       \qquad \lambda=\lim k_{12}/m_2 .
$$
Use the sequence field, or pass to a subsequence with this
limit. By the [one-character result](word-specialization.md#one)
$\lambda$ is positive and rational. We prove
$$
 \boxed{\quad
    k_{12}=\lceil\lambda b_*\rceil-1,\qquad
    b_*+k_{12}\ \text{odd}.
       \quad}                                                   \tag{1}
$$
If $\lambda b_*$ is not integral then $b_*$ is even and
$k_{12}$ is odd. These conclusions hold along the ultrafilter,
or eventually on the convergent subsequence by contradiction
on any further subsequence of failures. In particular exact
proportionality to $b_*$ is impossible.

The main point is the strict upper inequality in
$-1\le k_{12}-\lambda b_*<0$. At the putative equality we
work in the exponent lattice **before** taking roots of the
variable. The two signs on the sphere force a polynomial
in that lattice to be a square. The next equation then
permits an infinite descent in degrees.

<a id="normal"></a>

## 2. Normalization and weights

Use [the polynomial data](dd-shares.md#data), specializing
the coefficients to rational numbers as there. In particular
$$
 \begin{gathered}
 M_0=10^{m_2},\quad L=10^{k_{12}},\quad
 \gamma=c/10^{m_3},\quad R_*=(M_0 B+b+\gamma)/(Bb),\\
 b_0=b(0),\quad \delta=b_0/\gamma,\quad
 Z=\delta 10^{s_3},\quad r=M_0/(R_*b_0),\\
 EH=1+\delta r,\qquad E(0)=H(0)=1,\qquad
 A=\delta+H=\delta R_*B,\qquad D=E+r=b/b_0 .
 \end{gathered}                                                \tag{2}
$$
We have $v_2(B)>v_2(c)=m_3+v_2(b)$ by
[the positive-depth exclusion](dd-shares.md#weights). Thus
$\delta$ is a dyadic unit and $v_2(Z)\ge1$.
Since $z$ and $x$ are odd, the integer sphere gives
$v_2(\beta)=v_2(B)$: the maximum depth is unique and
$\alpha$ is odd. Hence $v_2(R_*)=-v_2(c)$ and $v_2(R_*b_0)=-m_3$ by (2)
and $v_2(b)=v_2(b_0)$.

In the polynomial variable $t$, evaluated at $10^j$, write
$$
 \begin{gathered}
 r=r_* t^d,\quad L=L_* t^m,\quad h=\deg H,\quad
 M=d+m,\qquad 0<h\le d,\quad \lambda=m/d,\\
 a=v_2(r_*)=b_*-dj,\quad b_L=v_2(L_*)=k_{12}-mj,\qquad
 u=b_L-\lambda a=k_{12}-\lambda b_* .
 \end{gathered}                                                \tag{3}
$$
In particular $d,m$ here are degrees. Dividing the radius
and the fractions by $z/c$ gives the polynomial identities
$$
 \begin{gathered}
 C=1+rLf+Zg,\qquad C^2=(Df)^2+(Ag)^2+(AD)^2,\\
 W_\pm=C\pm Ag,\qquad W_+W_-=D^2(A^2+f^2).                 \tag{4}
 \end{gathered}
$$
Here $f/A=xc/(Bz),\ g/D=yc/(bz)$, $\gcd(A,D)=\gcd(g,D)=1$.
We have $\deg f=h,\ \deg g=M$ by the digit lengths:
$m_3,n_3=o(S)$, and the first numerator and denominator
have the same limiting length on scale $S$. All leading
coefficients of $A,D,f,g,r,L$ are positive. Thus
$\deg W_+=d+h+m$ and
$$
                       \deg W_-=d+h-m .                      \tag{5}
$$
Also $f(0)$ is a dyadic unit, since
$f=x c\delta R_*/z$ has dyadic unit value at the original
argument and its nonconstant terms have large positive
valuation there.

Give $t$ weight $(q-a)/d$ and use the minimum of the term
weights for the Gauss valuation $v_q$. Thus $r,L,rL$ have
weights $q,u+\lambda q,u+Mq/d$. Because of (2) every
coefficient term of index $i$ in $E,H$ has weight at least
$iq/d$, with equality for the top and constant terms.
Indeed the roots of their product have the same valuation.

At irrational $q$ a rational function of weight zero
reduces to 1 and no rational function has weight $1/2$.
In (4) the minimum weight of the three summands before
squaring equals the weight of $C$, and it occurs just once.
To verify this divide by a coordinate of least weight.
Three terms of weight zero would force a fourth, with all
four reducing to 1. Writing each as $1$ plus a term of
positive weight and expanding the squares gives a square
of weight 1, impossible. More explicitly, move all four
squares to one side. For a term of positive weight $v$,
changing the sign of its square costs weight $1+2v>1$,
and all cross products of two such terms in a square have
weight greater than 1. Thus the constant difference 2
would have to be cancelled by the square of the sum of
the errors. The same proof applies to two least terms,
with the other coordinate and $C$ themselves of positive
weight. A single least term forces equality of weights
directly.

<a id="crossing"></a>

## 3. Crossing a zero weight

For negative irrational $q$ near zero, the weights of
$A,D$ are $h q/d,q$. If $u>0$ the three multipliers of
$Df,Ag,AD$ in $C$ have strictly positive weights:
$$
             u+\lambda q,\qquad v_2(Z)-h q/d,\qquad
                       -(1+h/d)q .
$$
This is impossible, so $u\le0$.

For $0<q<d/M$ irrational put $v=v_q$ and $e=u+Mq/d$.
Here $v(D)=0$, $0<v(A)\le hq/d<1$ and $v(f)\le0$.
In particular $v(Zg)>v(Ag)$. Comparing the two expressions
for $C$ gives
$$
 \begin{array}{ll}
 e<0: & v(Ag)=e+v(f),\\
 e>0: & v(f)=0,\quad v(Ag)>0 .
 \end{array}                                                   \tag{6}
$$
Indeed in the first case a weight of $Ag$ smaller than
$e+v(f)$ makes $C$ too small in absolute value, and a
larger one makes $C$ too large. In the second case $Ag$
cannot have weight below $v(f)$, or tie it by the unique
minimum. Then the constant 1 must lead in $C$.

If $u<-1$, use the first case for sufficiently small $q$.
The product of the signs in (4) has weight $2v(f)$, and
their difference has weight $1+e+v(f)<v(f)$. The larger
sign weight is therefore $v(f)-1-e$. On a small interval
its slope is $(i-M)/d<0$, where $i\le h$ is a leading
index of $f$. Neither polynomial sign can have negative
slope. This proves $u\ge-1$.

Suppose $-1\le u<0$. Put $q_*=-du/M$. At $q_*$ the weights
of $f,Ag$ are both zero by (6) and continuity. If $u=-1$,
the second line of (6) still applies just beyond $d/M$
since $h/M<1$. Rescale $t=2^{(q_*-a)/d}\xi$ and reduce
integral coefficients at the maximal ideal in a finite
extension of $\mathbb Q_2$. Use consistent rational powers
of 2 throughout. A rescaled rational coefficient of weight
zero reduces to 1. Now $\bar D=1,\ \bar A=0$ and
$$
                 \overline{Ag}=1+(1+\xi^M)\bar f .           \tag{7}
$$
This follows by reducing (4), with the bar on $Ag$ taken
after multiplication. The right hand side is nonzero
since $\bar f(0)=1$.

Here is the parity rule used twice below. Whenever the
three coordinates $X_1=Df,\ X_2=Ag,\ X_3=AD$ have
nonnegative weight, set $K_0=C-X_1-X_2-X_3$. Then
$$
  K_0^2/2+K_0\sum X_i+\sum_{i<j}X_i X_j=0 .
$$
Thus $K_0$ has weight at least $1/2$ and
$\sum_{i<j}\bar X_i\bar X_j$ is the reduction of $K_0^2/2$.
If the weight of $t$ in lowest terms has denominator $b$,
weight-zero reductions of rational polynomials belong to
$\mathbb F_2[\xi^b]$. The reduction of $K_0^2/2$ is zero
for odd $b$ and otherwise has **only odd powers** of
$\xi^b$. Indeed an index $i$ of weight $1/2$ satisfies
$i\equiv b/2\bmod b$; all cross products disappear in
the reduction.

At $q_*$ the reduced sum is
$$
                     \bar f+(1+\xi^M)\bar f^2 .
$$
Its top term has degree $M+2\deg\bar f$, so $b$ is even
and $M/b$ odd. The even part in $\xi^b$ now forces
$\bar f=1$: if $\bar f$ has positive degree the highest
term of $\bar f^2$ cannot cancel in that part. Since the
weight of $t$ is $-(a+b_L)/M$, we have proved
$$
                  M\ \text{even},\qquad a+b_L\ \text{odd}.
                                                                  \tag{8}
$$

<a id="lattice"></a>

## 4. The lattice at weight zero

Assume $-1<u\le0$ and now take $q=0$, so
$t=2^{-a/d}\xi$. Write
$$
 b=d/\gcd(a,d),\qquad z_0=\xi^b,\qquad d_0=d/b,\quad h_0=h/b .
$$
The last index is an integer by the weight of the top
term of $H$. The reductions of $D,E,H,A$ in
$\mathbb F_2[z_0]$ obey
$$
 \bar E\bar H=1+z_0^{d_0},\quad
 \bar A=1+\bar H,\quad \bar D=\bar E+z_0^{d_0}=1+\bar A\bar E.
                                                               \tag{9}
$$
Their degrees have not dropped. We claim that $\bar D$
is a square **in this ring**.

Put $l=v_0(f)\le0$. By (6) and continuity,
$v_0(Ag)=u+l$ for $u<0$, whereas for $u=0$ we have
$l=0,\ v_0(Ag)\ge0$. Thus $W_+-W_-$ has weight greater
than $l$. Their product has weight $2l$: when $l=0$
the constant terms of $A$ and $f$ have distinct reductions.
Consequently both signs have weight $l$ and after
multiplication by $2^{-l}$ have the same reduction
$$
                    \bar D\,P(\xi),\qquad
            P=\overline{2^{-l}(A+f)},\qquad \deg_\xi P\le h-m .
                                                               \tag{10}
$$
This follows from the product, injectivity of squaring and
(5). The indices in $P$ are all in one residue class modulo
$b$, since they come from terms of the same weight.
Write $P=\xi^j P_0(z_0)$ with $0\le j<b$.
In particular $\deg P_0<h_0$.

Assign the irreducible factors of $D$ **over the original
rational polynomial ring** to the two signs in (4).
No factor occurs in both signs by $\gcd(Ag,D)=1$.
Thus $D=D_+D_-$ with constant terms 1 and
$D_\pm^2\mid W_\pm$. All roots of $D$ have valuation
$-a/d$ since its reduction in $\xi$ has full degree and
nonzero constant. The same holds for each factor. Their
reductions are in $\mathbb F_2[z_0]$, and (10) gives
$$
                   \bar D_\pm^2\mid \bar D P_0
                      \quad\text{in }\mathbb F_2[z_0] .
$$
Indeed the normalized quotient is integral by Gauss
multiplicativity. Remove the power of $\xi$, coprime to
$\bar D$, and use polynomial division in $z_0$. It follows
that the product $O$ of the irreducible factors occurring
to odd multiplicity in $\bar D$ divides $P_0$.

The square $\bar D/O$ divides
$$
    z_0\bar D'+d_0\bar D=z_0\bar E'+d_0\bar E .
$$
Its degree exceeds $d_0-h_0$, the upper bound on the
degree of the right hand side. Hence the latter vanishes.
At zero this forces $d_0$ even, then $\bar D'=0$.
This proves the claim. In particular $a,d$ are even, and
$\bar E,\bar H,\bar A$ are squares as well. If $u<0$,
(8) makes $m$ even and $b_L$ odd. This gives the additional
parity assertion following (1).

<a id="descent"></a>

## 5. Why zero is excluded

It remains to rule out $u=0$. Then $b\mid m$ by (3).
For this section only, omit the bars and use $d,m,h$
for the indices divided by $b$, and $t$ for $z_0$.
All polynomials in the rest of the proof are over
$\mathbb F_2$. By (9) and (10) we have
$$
  EH=1+t^d,\quad D=E+t^d=1+AE,\quad A=1+H,\qquad
  R=A+f,\quad R(0)=1,\quad \deg R\le h-m .
$$
The reduced word and sphere give
$$
                 A g=1+t^{d+m} f+D R,\qquad
                 (1+t^{d+m})R\equiv1\pmod A .                \tag{11}
$$
Apply the parity rule of Section 3 at this weight.
The reduced sum of the three pair products is $D Q$, where
$$
 Q=R+ t^{d+m} f R+D(R^2+A f).
$$
It has zero even part. Since $D$ is a square, $Q$ itself
has zero even part.

If $m$ is odd, write $R=R_e+R_o$ for its even and odd
parts. The even part of $Q$ gives
$$
                D\mid R_e+t^{d+m} A R_o .
$$
But $t^d A=1+D H$ by (9), so $D\mid R_e+t^m R_o$.
This last polynomial has constant 1 and degree at most
$h\le d$. Equality $h=d$ would give $H=1+t^d$, $A=t^d$
and $R=1$ by (11), also impossible. This excludes odd $m$.

For even $m$, the unique inverse of $1+t^{d+m}$ of
degree below $h$ modulo $A$ is a square. Indeed take
an inverse of the square root modulo $\sqrt A$ and square
it. Thus $R$ is a square by (11). All terms of $Q$ are
even polynomials, giving $Q=0$.

### Degree descent

We show there is no identity $Q=0$ with the displayed
data, even dropping the square assumptions and retaining
just $EH=1+t^d$, $A=1+H$, $D=E+t^d$, $f=A+R$,
$0<m\le h=\deg H\le d$, $R(0)=1$, $\deg R\le h-m$
and $\gcd(A,R)=1$. The coprimality follows from (11).

Comparison of highest terms in $Q=0$ forces
$\deg R=h-m=:r_0$, since $D A f$ has degree $d+2h$.
Also $R\mid D$ by reduction modulo $R$. Using $D H=1+t^d A$
we obtain
$$
 \begin{gathered}
 D(R^2+R+A^2)=t^d R(A+t^m f),\\
 R^2+R+A^2=t^d W,\qquad D W=R(A+t^m f),\qquad
                  \deg W=2h-d .                              \tag{12}
 \end{gathered}
$$
Here $W$ is polynomial since $D(0)=1$. As $\deg R<d$,
the first equation on the second line gives $R'=0$ by
comparing odd indices below $d$. If $r_0=0$, then
$R=1,\ m=h$. The identity $Q=0$ gives
$A\mid t^{d+m}$ since $D\equiv1\bmod A$, so $A=t^h$.
Now (12) would give $D t^{2h-d}=t^{2h}$, a contradiction.

We claim $m$ is even. If $r_0>d-h$, the square $R$
divides $tD'+dD=tE'+dE$, of degree at most $d-h$.
As above this forces $d$ even and $D,E,H,A$ squares.
Then $W$ is a square by (12) and $D W=R(A+t^m f)$
forces $m$ even.

Suppose $0<r_0\le d-h$. Then $2r_0<d$ since $r_0<h$.
The coefficient of $t^{2r_0}$ in $R^2+R+A^2$ gives
$[t^{r_0}]A=1$. For any polynomial $P$ with nonzero
leading coefficient put $P^*=t^{\deg P}P(1/t)$.
Reverse both equations on the second line of (12):
$$
 \begin{aligned}
  W^*&=A^{*2}+t^{2m}R^{*2}+t^{2h-r_0}R^*,\\
  D^* W^*&=R^*\big((1+t^m) A^*+t^m R^*\big).
 \end{aligned}
$$
Since $D^*\equiv1\bmod t^h$ and $h>m$, reduction modulo
$t^{m+1}$ gives $A^{*2}\equiv R^* A^*$: the two terms
carrying $t^m$ cancel to this precision because both
reversed polynomials have constant 1. Thus
$A^*\equiv R^*\bmod t^{m+1}$. At index $m$ the left
coefficient is $[t^{r_0}]A=1$, while $R^*$ is a square.
This proves the claim.

Finally $tW'=d W$ by (12). Differentiating its other
identity and multiplying by $t$ gives
$$
            (tE'+d E) W=R(1+t^m)t A' .
$$
The degree on the left is at most $d-h+2h-d=h$.
If $A'\ne0$ the right has degree strictly above $h$.
Thus $A'=0$ and $tE'+dE=0$. In particular $d$ is even
and all of $E,H,A,D,R,f$ are squares. Taking square roots
in the data and $Q=0$ divides the positive degrees $d,m,h$
by two and retains all the assumptions of this descent.
This is impossible, completing the exclusion of $u=0$.

Combining Sections 3–5 gives $-1\le u<0$ and (8).
Since $a+b_L=b_*+k_{12}-Mj$, this proves (1).
