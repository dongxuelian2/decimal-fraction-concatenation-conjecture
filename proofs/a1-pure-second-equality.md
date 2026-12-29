# A1. A second equality for the pure displacements

<a id="result"></a>

## 1. What remains of the strict case

In the [pure equal-prefix reduction](a1-pure-five.md#setup) take
$\delta\le g$, and use the displacements
$$
    R=L-\ell(e+1),\qquad Z_0=k-\kappa(e+1),\qquad
                 Y=g-\gamma(e+1).
$$
Here $\ell=l/d$, $\kappa=p/d$, $\gamma=f/d$ and
$\lambda_b=-(Y+Z_0)/(1+\gamma+\kappa)$.
We prove
$$
 \boxed{\begin{gathered}
       R=0\quad\Longrightarrow\quad Z_0=0,\\
       R>0,\qquad 2Z_0<\kappa R,\qquad \lambda_b>0
               \quad\Longrightarrow\quad R+2Z_0=0 .
 \end{gathered}}                                               \tag{1}
$$
The second line retains the [conditions at 5](a1-pure-copies.md#result),
including $R$ even, $e$ even and $j\equiv7\bmod8$.
In particular $Z_0$ is then a negative integer.
As in the earlier arguments, the passage from arbitrary sequences
to these polynomial identities requires [(V)](window-torus.md#scope).
We use the same rational coefficient specializations.
On [prescribed polynomial rays](a1-pure-rays.md#conclusion)
in the range of the unconditional reduction no such assumption is needed.

There are two ingredients. A bound on the **lowest** index of
a quotient at the dyadic weight zero prevents a term of high
degree in the word from changing the parity of the small indices.
For the opposite strict sign we use the **highest** index of a
different reduction at a negative weight.

<a id="notation"></a>

## 2. Data common to the two arguments

It suffices to consider
$$
 \begin{array}{ll}
   \text{(i)} & R=0,\quad Z_0<0,\\
   \text{(ii)}& R>0,\quad 2Z_0<\kappa R,\quad\lambda_b>0 .
 \end{array}
$$
Indeed $R\ge0$, $2Z_0\le\kappa R$ by the
[two weights at 5](a1-pure-five.md#result) and
[overlap test](a1-pure-overlap.md#result).
In (i) we have even $e$ and $f<d$ by
[the zero displacement argument](a1-pure-overlap.md#zero).
In (ii) the [copied terms](a1-pure-copies.md#result) give even
$e,R$, $Y<0$, $Z_0<0$ and $f+p+h\le d$. In (i) also $Y<0$
by [the displacement bound](a1-pure-negative.md#result).

Use the following polynomials and Laurent polynomials from the
[normalized system](a1-pure-five.md#setup), with $h$ the degree loss.
$$
 \begin{gathered}
 M=10^a s^d,\quad Q=1+M=jh_0,\quad
 W=10^L,\quad Z=10^k,\quad G=10^g,\quad m=10^\delta,\\
 X=jx,\quad D=jy,\quad V=(H-z)/m,\quad P=z/m,\quad
 C=W h_0,\quad K=WMZ/j,\quad T=W/(Gj),\\
 KX+TD=(1+C)V+CP,\qquad X^2+D^2=V(V+2P),\\
 t=l-d,\quad n=d+l+p,\quad B=l-f-h<d,\quad
 \deg V=l+f+p-h<n,\qquad \deg P=B .
 \end{gathered}                                                \tag{2}
$$
All the decimal powers here are monomials in $s$.
For the dyadic Gauss valuation with $\nu M=\lambda$ put
$v=\nu V$, $b_*=\nu P$, $w=\nu C$ and $q=\nu(MZ/Q)$.
Then $\nu K=w+q$, $\nu T=w-\nu(GQ)$,
and $w=R+2\lambda,\ q=Z_0+\kappa\lambda$ for $\lambda\le0$.
Whenever it contributes, $KX=WMZx$ has initial order at least $n$.

At $\lambda=0$, set $r=\gcd(d,e+1)$, $b=d/r$,
$S=2^{a/d}s$ and $\tau=S^b$.
Use compatible powers of 2 to remove weights in taking residues.
By the [odd factorization](a1-pure-inert.md#factor), $r$ is odd
and
$$
     \bar j=J(\tau),\qquad \bar h_0=H_0(\tau),\qquad
             JH_0=1+\tau^r,\qquad \deg_S J=t .                \tag{3}
$$
Thus both factors are squarefree in $\tau$ and coprime also in $S$.
Neither vanishes at zero.
In these cases $t>0$. This is part of the
[overlap test](a1-pure-overlap.md#result) in (ii).
In (i), $t=0$ would give $L=e+1$ so that $j$ is a single digit.
The [pure filters](a1-balanced-windows.md#pure) require $j>1$,
$(j,10)=1$ and $j\mid10^{e+1}+1$. This leaves only 7
since $10^{e+1}+1\equiv2\bmod9$. But $1+2\cdot7\equiv6\bmod9$
is forbidden.

<a id="parity"></a>

## 3. The negative sign of $R+2Z_0$

Suppose $R+2Z_0<0$. This includes case (i).
The [even length test](a1-pure-negative.md#even) requires $L$ odd.
Since $R$ is even and $(e+1)/r$ is odd, $l/b$ is odd as well.

We first justify, at $\lambda=0$,
$$
       v=b_*+R,\quad \nu(KX)\ge v,\quad
                \nu(TD)>v,\quad \nu X>b_*+R/2 .             \tag{4}
$$
For (ii), [tracking across zero](a1-pure-zero-weight.md#track)
gives the first two assertions and $\nu D\ge b_*+R/2$.
The last follows from $\nu K=R+Z_0<R/2$, and
$\nu T=R-Y>R$. For (i), if $\nu D\le\min(v,b_*)$ with
$\nu D<v$, the sphere gives $\nu X=\nu D$ and the word
is impossible since $\nu K=Z_0<0<\nu T$.
If $b_*<v$, this forces $\nu D>b_*$, so $CP$ must match $KX$.
But its initial order is at most $l+B<n$. If $v<b_*$,
then $\nu D\ge v$ and $(1+C)V$ must match $KX$.
This is impossible since $1+C$ has constant initial coefficient
one and $\deg V<n$. Thus $v=b_*$ and $\nu D\ge v$.
The word now gives (4).

Use stars for initial forms at this weight. Write
$\mathcal A$ for the reduction of $KX$ at $v$, allowing zero.
The word reduces to
$$
     V_*+S^l H_0(P_*+\epsilon V_*)=\mathcal A,\qquad
       \epsilon=\begin{cases}1 & R=0,\\0 & R>0.\end{cases}    \tag{5}
$$
We claim that
$$
                    \operatorname{ord}_0(\mathcal A/V_*)>t/2. \tag{6}
$$
If $R=0$, the sphere gives $D_*=V_*$ so that $J\mid V_*$.
Its least exponent is at most $\deg V-t$, since $J$ has
width $t$. Hence $\operatorname{ord}_0(\mathcal A/V_*)\ge
n-\deg V+t=l-f+h>t$.

For $R>0$, we have $R\ge2$. The polynomial identity
$j^2\mid V(V+2P)$ in the Laurent ring therefore gives
$J^2\mid V_*P_*$. Indeed the product has initial form
proportional to $V_*P_*$, and one can reduce its quotient
by $j^2$ by multiplicativity of the Gauss valuation.
Put $i=\operatorname{ord}_0 P_*$. Since $l+i\le l+B<n$,
(5) gives $\operatorname{ord}_0 V_*=l+i$.
Comparing widths yields
$$
     2t\le (\deg V-l-i)+(B-i)=l+p-2h-2i .
$$
It follows that $\operatorname{ord}_0(\mathcal A/V_*)\ge
n-l-i\ge(l+p)/2+h>t/2$. This proves (6).

Now $E=X+D-V$ satisfies
$$
                       E^2/2=VP+XD-VE .                      \tag{7}
$$
In (i) we have $\nu D=v=b_*$ and $\nu E>v$ from $D_*=V_*$.
In (ii), $\nu D>b_*+R/2$ by (4) and the sphere, since
$\nu(V(V+2P))=2b_*+R+1$. Thus $\nu E>b_*+R/2$ there too.
It follows that only $VP$ leads on the right of (7). Consequently
$$
       \nu(E/V)=(1-R)/2,\qquad
                    P_*/V_*\in\tau\,\mathbb F_2(\tau)^2 .
$$
Indeed $\nu(s)=-a/d$ has even reduced denominator $b$,
and the half-integral weight has odd numerator.
Factoring out a monomial of that weight from $E/V$ leaves
a weight-zero reduction in $\mathbb F_2(\tau)$. The square
of that monomial has exponent an odd multiple of $b$.

Divide (5) by $H_0V_*$ to obtain
$$
     \frac{1+\mathcal A/V_*}{H_0}
                     =S^l(P_*/V_*+\epsilon).
$$
The right side has only even powers of $\tau$ except possibly
the term of degree $l/b$. The left side agrees with
$1/H_0=J/(1+\tau^r)$ through degree $t/(2b)$ by (6).
Thus $J$ has no odd term through half its degree.
But $J$ is reciprocal, since the normalized factor before
reduction has real coefficients, all roots on the unit circle
and both endpoint coefficients one. Its degree $t/b$ is even
since $l/b$ and $d/b$ are odd. It would have no odd term at all,
contrary to (3) and $t>0$. This proves the first line of (1)
and excludes the negative sign in the second.

<a id="positive"></a>

## 4. The positive sign

In (ii) suppose $R+2Z_0>0$ and take
$$
             \lambda_*=-\frac{R/2+Z_0}{1+\kappa}\in(-R/2,0).
$$
At this weight $w/2+q=0$, $w>0$, $\nu(GQ)<0$.
On the open interval from $\lambda_*$ to zero we have
$w/2+q>0$. At irrational weights there, $w\in2\Gamma$
for the value group $\Gamma$, since $w=R+2\lambda$ with
$R$ even. The [location argument](a1-pure-bound.md#location)
therefore gives
$$
       v=b_*+w,\qquad
             \nu X=\nu D=b_*+w/2 .                           \tag{8}
$$
Here one multiplies the coordinates of that comparison by $j$.
By continuity (8) holds at both ends.

At $\lambda_*$, $KX$ has weight exactly $v$ and $TD$ has
higher weight. The initial forms of $C,K$ are monomials
of degrees $2d,2d+p$ since $\lambda_*<0$.
The reduced word is
$$
                  S^{2d+p}X_*=V_*+S^{2d}P_* .
$$
The left side has degree at least $n$ because the initial
form of $j$ has degree $t$ and is monomial. Since $\deg V<n$,
we obtain $\deg X_*\le B-p$. Immediately on the right,
(8) gives $i_X=i_P+d$ by comparing slopes. Thus every least
index of $P$ at weight zero is at most $B-p-d$.

Return to $\lambda=0$. By the strict sign and (8) the word gives
$V_*=S^l H_0 P_*$. Since $R\ge2$, $J^2\mid V_*P_*$
as in Section 3. Coprimality in (3) implies $J\mid P_*$.
The order of $V$ at zero in the polynomial variable is at
least $u$, and $\operatorname{ord}_0 P\ge-u$ by (2) and
[the primitive bounds](a1-pure-five.md#setup). Hence
$\operatorname{ord}_0 P_*\ge\max(-u,u-l)=f-l$.
But this gives
$$
     \operatorname{width} P_*\le B-p-d+l-f
                        =t-(2f-l+h+p)<t ,
$$
contradicting $J\mid P_*$. This proves (1).
