# A1. A necessary common root at 5 for pure equal prefixes

<a id="result"></a>

## 1. The strict negative-weight comparison

Keep the [polynomial data and displacements](a1-pure-five.md#setup)
for $b_1=b_2=10^e$ and $\delta\le g$. First, the limit
$\ell=l/d$ has **odd reduced denominator**, for either parity of $e$.
In particular $R=0$ with $Z_0<0$ requires even $e$, since
[even $L$ would give $R+2Z_0\ge0$](a1-pure-negative.md#even).

For $R>0$ we have $2Z_0\le\kappa R$. In the strict case we obtain
$$
 \boxed{\begin{gathered}
     R>0,\quad 2Z_0<\kappa R
       \quad\Longrightarrow\quad
          5\mid\gcd(d,e+1),\quad l>d,\quad f+p+h\le d .
 \end{gathered}}                                               \tag{1}
$$
In particular this excludes the strict case if $\ell=1$, including
any bounded $j$, and if $5\nmid e+1$. More precisely, in the strict case we must have
$$
 \begin{aligned}
  \lambda_b>0 &\ \Longrightarrow\
         0<2f-l+h\le\min(l-d,(2d-l)/2),\\
  \lambda_b\le0 &\ \Longrightarrow\
        R=1,\quad 10\mid\gcd(d,e+1),\quad 0.3<\kappa<0.5 .
 \end{aligned}
$$
At $R=0$ we obtain $Z_0\le0$ and
$Z_0<0\Rightarrow 4f+2h\le 3l$. The equality case
$2Z_0=\kappa R$ is separate.

For the first line of the display with $\lambda_b>0$,
[two copies of the low part](a1-pure-copies.md#result)
also force even $e,R$, $j\equiv7\bmod8$ and
$R<8v_5(\gcd(d,e+1))/\ell$.
The [displacement equality](a1-pure-displacement-equality.md#result)
uses these intermediate restrictions to rule out all strict cases.
The [constant coefficient](a1-pure-zero-pair.md#result)
then leaves only two pairs $(R,Z_0)$, of which the
[positive pair is impossible](a1-pure-exact.md#result).

As before, the one-variable reduction on arbitrary unbounded
families uses [(V)](window-torus.md#scope) and convergent length
ratios. We work on the resulting coefficient specializations.
The proof also applies to the [fixed polynomial rays](a1-pure-rays.md#conclusion)
in the unconditional range there.

<a id="factor"></a>

## 2. Two consequences of local degrees

Write
$$
 M=10^a s^d,\qquad Q=1+M=jh_0,\qquad a=e+1-bd,\quad
 q_*=\gcd(a,d),\qquad D_0=d/q_* .
$$
Thus $q_*=\gcd(e+1,d)$. Write $2^v$ for the exact power of 2
in $q_*$. For any root $\xi$ of $Q$ the number
$10^{a/q_*}\xi^{D_0}$ raised to $q_*$ equals $-1$.
Its order has exact 2-part $2^{v+1}$. Hence $\mathbb Q(\xi)$
contains the field $F$ of the $2^{v+1}$-st roots of unity,
of degree $2^v$ and unramified at 5. For example, locally
these roots lift from a finite residue field by the simple
root test.

At every place over 5 we have $v_5(\xi)=-a/d$ in lowest
terms with denominator $D_0$. Thus every local degree above
a fixed place of $F$ over 5 is a multiple of $D_0$ by
ramification. Summing gives $D_0\mid[\mathbb Q(\xi):F]$.
Consequently every rational factor of $Q$ has degree divisible
by $2^v D_0$ and hence by the full 2-part of $d$. Apply this
to $\deg j=l-d$ to obtain the first claim of Section 1.

We will also use the following consequence when $5\nmid q_*$.
Give $s$ weight $-a/d$ at 5, so $M$ has weight zero. The
reductions of $j$ and $h_0$ are then **coprime**. Indeed the
$q_*$-th roots of $-1$ lie in a finite unramified extension
and have distinct residues. Over that extension each
$10^{a/q_*}s^{D_0}-\zeta$ for such a root $\zeta$ is
irreducible by the same denominator $D_0$ in the root valuation.
Each binomial therefore belongs entirely to one of the two
factors, and their reductions after scaling the variable
have disjoint root sets.

<a id="weights"></a>

## 3. Comparisons at the zero of $w$

Use [equations (3) and (4)](a1-pure-five.md#setup), in particular
$$
 \begin{aligned}
   KX+TD&=(1+C)V+CP,\qquad X^2+D^2=V(V+2P),\\
   X&=jx,\quad D=jy,\quad P=z/m,\quad V=(H-z)/m,\\
   C&=W h_0,\quad K=WMZ/j,\quad T=W/(Gj).
 \end{aligned}                                                 \tag{2}
$$
Give $M$ Gauss weight $\lambda$ at 5, writing $\nu$ for the
valuation. The functions $w=\nu C$ and $q=\nu(MZ/Q)$ are
the same at 2. For $\lambda\le0$ they are $R+2\lambda$
and $Z_0+\kappa\lambda$. Also
$$
 \nu K=w+q,\qquad \nu T=w-\nu(GQ),\qquad
 \nu(GQ)=Y+(1+\gamma)\lambda\quad(\lambda\le0).       \tag{3}
$$

Suppose $R>0$, so $\lambda_0=-R/2<0$ is the zero of $w$.
Recall that $\lambda_b$ is the zero of $\nu(MGZ)$, with
$w>0$, $q>0$ and $\nu(GQ)<0$ there. Thus $\lambda_0<\lambda_b$.
At $\lambda_0$ we must have $q\le0$. Otherwise, at weights
just below it $\nu(GQ)<\min(0,\nu(MGZ))$, contrary to
[the dyadic comparison](a1-pure-norm.md#comparison) requiring
$w>0$. This proves $2Z_0\le\kappa R$.

For the rest of Section 3 and for Sections 4 and 5 assume $\lambda_b>0$. In particular
$\nu(GQ)<0$ and $\nu K<\nu T$ throughout $\lambda\le0$.
Suppose $q(\lambda_0)<0$.
Then $f+p+h\le d$ by the [two weights at 5](a1-pure-five.md#result).
Abbreviate
$$
      t=l-d,\qquad A=t+p,\qquad n=2d+A,\qquad B=l-f-h .
$$
In particular
$$
 \begin{gathered}
  0<A\le B\le u<d,\qquad u\in\{f,l-f\},\qquad
  \deg V=l+f+p-h<n,\\
  \operatorname{ord}_0 V\ge u,\qquad
  \operatorname{supp}P\subseteq[-u,B] .
 \end{gathered}                                                 \tag{4}
$$
In taking reductions, $KX=WMZx$ has order at least $n$
whenever it contributes.

Put $v=\nu V$ and $b_*=\nu P$. At $\lambda_0$ we have
$b_*\le v$. Otherwise $\nu D\ge v$, since $\nu D<v$
would force $\nu X=\nu D$ by the sphere and make $KX$
strictly lowest in the word as $\nu K<0<\nu T$.
Now $(1+C)V$ leads on the right with smallest degree
at most $\deg V<n$, which $KX$ cannot match.

### A degree bound whenever the two weights agree

At any $\lambda\le\lambda_0$ with $v=b_*$, we have
$\nu D\ge v$ and $\nu X>v$. Indeed here $q<0$,
$\nu K<\nu T$ and the right side of the word has weight
at least $v+w$. If $\nu D<v$ the sphere forces
$\nu X=\nu D$, impossible. Then $\nu X\le v$ would again
make $KX$ strictly lowest. Reducing the sphere at $2v$ gives
$$
                      D_*^2=V_*(V_*+2P_*) .                    \tag{5}
$$
The star means reduction at $v$, allowing $D_*=0$.
We will use
$$
                  \deg V_*\le 2B-\operatorname{ord}_0 P_* .   \tag{6}
$$
If $\deg V_*\le B$ this is immediate. Otherwise in
$$
       (V_*+P_*-D_*)(V_*+P_*+D_*)=P_*^2
$$
both factors have order at least $\operatorname{ord}_0 P_*$
by (4) and (5). At least one has degree $\deg V_*$ since
their sum has that degree. This proves (6).

<a id="early"></a>

## 4. Equality cannot occur earlier

Suppose $b_*<v$ at $\lambda_0$. Since $\deg V>\deg P$,
there is a weight $\lambda'<\lambda_0$ with $v=b_*$.
Then $w<0$ and the reduced word at weight $w+v$ requires
$V_*+P_*$ to have no exponents below $n-2d=A$.
Indeed $C$ has monomial initial form of degree $2d$ and
$\nu T>w$, $\nu D\ge v$. By (4) we have
$\operatorname{ord}_0 P_*\ge A$. Consequently (6) gives
$$
             \deg V_*\le 2B-A=l+d-2f-2h-p<d .                \tag{7}
$$
All initial forms of $V$ at larger weights have degree
strictly less than $d$ by monotonicity of the indices.

Track $E=b_*+w-v$ from its negative value at $\lambda_0$.
For $\lambda_0\le\lambda\le0$ with $E\le0$
we have $\nu(TD)>b_*+w$. In fact a failure would imply
$\nu D\le b_*+\nu(GQ)<b_*\le v$, so $\nu X=\nu D$
by the sphere and $KX$ would be strictly lowest.
At a first zero of $E$ strictly before $0$,
we have $w>0$, and $V$ has initial degree less than $d$.
The initial order of $CP$ is at least $2d-u>d$ and $KX$
has order at least $n$. This is impossible.

At $\lambda=0$ we must have $E=0$. Indeed $E\le0$ by continuity
and $E<0$ would require $CP$ to match $KX$. Its least exponent
at zero weight is at most $l+B<n$ since $h_0$ has unit constant
term. Here and below $j,h_0$ retain their full degrees and unit
constant terms at zero weight by the root valuations of $Q$.

Use bars for initial forms at zero weight. Since $w>0$, reducing
the word at $v$ and multiplying by $\bar j/\bar W$ gives
$$
        \bar j\bar V/\bar W+(1+\bar M)\bar P
                        =\bar j\,\overline{MZ}\,x_* ,
$$
where $x_*$ is taken at the required weight, possibly zero.
The first term has strictly negative degree by (7). The right
side has order at least $d+p$, while $\bar P$ is supported
strictly between $-d$ and $d$. Thus its negative part $P_-$
equals $-\bar j\bar V/\bar W$, and its nonnegative part equals
$-\bar M P_-$ by the coefficients in $[0,d)$. Hence $P_-$
is nonzero and
$$
       \operatorname{ord}_0 P_-\ge\max(-u,u-l)=f-l,\qquad
                         \deg P_-\le B-d .
$$
Its width is at most $t-(2f-l+h)<t$, impossible since it is
a Laurent multiple of $\bar j$, which has width $t$. This proves
$b_*=v$ at $\lambda_0$.

<a id="overlap"></a>

## 5. The missing degree and the common root

At $\lambda_0$ the initial form of $C$ is $cS^{2d}$ with $c\ne0$.
By Section 3, the coefficients of
$$
                 V_*+cS^{2d}(V_*+P_*)
$$
below $n$ vanish. Since $\deg V_*<n$ and $V_*\ne0$, comparison
of lowest exponents forces
$$
               \operatorname{ord}_0 V_*=2d-r,\qquad
                         -r=\operatorname{ord}_0 P_* .
$$
By (6), $2d-r\le 2B+r$, so $r\ge d-B=f-t+h>0$.
At every larger weight all leading indices of $P$ are at most
$-r$. Also at $\lambda_0$, $\nu X,\nu D\ge b_*$.
Since $X,D$ are polynomials and $b_*$ now decreases strictly,
both weights are strictly above $b_*$ for $\lambda>\lambda_0$.

At $\lambda=0$ we have $\nu(TD)>w+b_*$ by $\nu(GQ)<0$.
The initial degrees of both $V$ and $CP$ are less than $n$
by (4) and $\deg C=2d$. As $w>0$, they must have equal
weight and opposite initial forms in the word. Thus
$$
           v=w+b_*,\qquad
            \bar V=-\bar W\bar h_0\bar P,\qquad
       \operatorname{supp}\bar P\subseteq[f-l,-r] .           \tag{8}
$$
The lower endpoint uses both (4) and $\operatorname{ord}_0 V\ge u$.
In particular $0\le\operatorname{width}\bar P\le t-(2f-l+h)$.

The sphere now has right side with initial form $2\bar V\bar P$
since $v>b_*$ and the characteristic is 5. Its left side is
divisible by $j^2$ before reduction, including when $X^2$ and $D^2$
cancel at lower weight. Therefore
$$
                     \bar j^2\mid \bar h_0\bar P^2
$$
in the Laurent ring. It follows that
$$
 \deg\gcd(\bar j^2,\bar h_0)
       \ge 2t-2\operatorname{width}\bar P
       \ge 2(2f-l+h)>0 .
$$
Indeed $\bar j$ has no zero root, so $\bar P^2$ can cover at most
twice its width with multiplicity. This proves the first bound
after (1) since $\deg h_0=2d-l$. By Section 2, $5\mid q_*$.

<a id="real"></a>

## 6. The nonpositive balanced weight

Continue to assume $R>0$ and $2Z_0<\kappa R$, but now take
$\lambda_b=-T_0\le0$. Again $f+p+h\le d$, so $\kappa<1/2$.
The real comparison at $MGZ=1$ gives
$$
   Z_0>(1+\kappa)T_0+\log_{10}(1+10^{-T_0})-\log_{10}\sqrt2
             \ge(1/2+\kappa)T_0+\log_{10}\sqrt2 .             \tag{9}
$$
We have $R\in\{1,2\}$. For $T_0>0$ use the
[negative balanced weight theorem](a1-pure-negative.md#odd).
For $T_0=0$ we have $Y<0$ and $Z_0>0$. If $R\ge3$ then
$e$ is even by the [parity test](a1-pure-norm.md#result),
and [the simple root test](a1-pure-inert.md#result)
would give $R=1$.

Suppose first $R=2$. Then $Z_0<\kappa<1/2$, so (9) gives
$T_0<0.35$ using $(\kappa-0.15)/(1/2+\kappa)<0.35$.
In particular
$$
       w=2-2T_0>1,\qquad
       -2\nu(GQ)=2(Z_0-\kappa T_0)>2T_0
$$
at the balanced weight, since $1+10^{-0.35}>\sqrt2$.
The [first sign test](a1-pure-norm.md#sign) forces
$j_0\equiv3\bmod4$, so $e$ is even. Indeed $j_0\equiv j\bmod4$
and for odd $e$ every prime divisor of $10^{e+1}+1$ is $1\bmod4$.

We record a real lower bound valid whenever $q_*$ is odd
or $5\nmid q_*$. It also holds when $\deg j=0$.
In all these cases the normalized $J=j/j_0$ has
$J(10^{-a/d})\ge1$. For odd $q_*$ use the
[odd factorization](a1-pure-inert.md#factor). When $5\nmid q_*$
the proof in Section 2 makes $J$ a polynomial in
$10^{a/q_*}s^{D_*}$ with rational coefficients, and its
normalized roots in that variable are roots of unity.
Hence the coefficients are integers and its value at 1
in that variable is a positive integer. For $\deg j=0$
the normalized polynomial is 1.

Evaluate at $s=10^{-(a+T_0)/d}$, where $M=10^{-T_0}$.
Then $J(s)\ge10^{-(\ell-1)T_0/2}$ by multiplying
$|1-z\zeta|^2\ge z|1-\zeta|^2$ for $|\zeta|=1$ and
$z=10^{-T_0/d}$. Also $j_0\ge(1-o(1))10^R$ by the digit
lower bound and [the leading coefficient](a1-pure-norm.md#norm).
Writing $A_0=1+10^{-T_0}$, the
[nonnegative determinant](a1-pure-torus.md#statement) gives
$$
  2\ge 10^{2(1+\kappa)T_0-2Z_0}
       \big(A_0^2+2(1-o(1))A_0\,10^{(\ell+1)T_0/2}\big).
                                                                  \tag{10}
$$
In particular $2\ge(8-o(1))10^{-2Z_0}$ by $10^{T_0} A_0\ge2$.
Thus $Z_0>0.30$ for sufficiently large specializations.
Explicitly, in this and the following comparison it suffices
to use $j_0/10^R\ge0.999$.

For $R=2$ this bound applies since $e$ is even. It gives
$\kappa>0.30$ and $\gamma<0.70$. Keeping just the last term of
(10) gives
$$
   1\ge 0.999 A_0\,10^{2Y-(2\gamma-(\ell+1)/2)T_0} .
$$
As $0.999(1+10^{-0.35})10^{-0.14}>1$, this forces $Y<0$.
But the [simple root test](a1-pure-inert.md#result) with
$Y<0$ and $Z_0>0$ requires $R=1$. Thus $R=2$ is impossible.

For $R=1$ we have $0.15<Z_0<\kappa/2<0.25$ by (9).
This forces $\kappa>0.30$ and is incompatible with (10).
Consequently $q_*$ is even and divisible by 5, and
$\deg j>0$. This proves all the claims in (1).

<a id="zero"></a>

## 7. At zero displacement with $Z_0<0$

Suppose $R=0$. We have $Z_0\le0$ by the same argument as in
Section 3 at $\lambda_0=0$, since $\lambda_b>0$ by $w(\lambda_b)>0$.
For $Z_0<0$ we have even $e$ by Section 1. Then $f<d$ by
[reflection and the odd-degree obstruction](a1-pure-five.md#result).

At $\lambda=0$ we have $\nu K<0<\nu T$. The value $b_*<v$
is impossible. Otherwise $\nu D>b_*$ by the sphere and word,
and the initial form of $CP$ would have to start at degree
at least $n$, whereas it starts at most at $l+B<n$.
If $b_*>v$, the argument of Section 3 for $\nu D\ge v$
would again require $(1+C)V$ to start at degree $n$ or higher.
This is impossible since $\deg V<n$ and the initial form
of $1+C$ has constant term 1.

Thus $v=b_*$ and (5) and (6) hold by the same weight comparison.
Here $B=l-f-h\le u$ still holds, as needed in (6), even if
$B<t+p$. The initial form of $C$ has order $l$, so cancellation
below $n$ gives $\operatorname{ord}_0 V_*=l-r$ with
$-r=\operatorname{ord}_0 P_*$. Consequently
$$
      r\le\min(u,l-u)=l-f,\qquad l-r\le2(l-f-h)+r .
$$
This proves $4f+2h\le3l$.

The [finite checks](../checks/a1/pure_five.py) include the Laurent
widths, the degree of the common divisor in reduction and the
numerical margins in (9)–(10).
