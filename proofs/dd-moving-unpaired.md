# DD. A common factor required at the unpaired crossing

<a id="result"></a>

## 1. The remaining binomial must have overlap

Assume $h=1$, $q_I>q_A$ in the
[polynomial DD system](dd-moving-crossings.md#data), and suppose
the second crossing is [unpaired](dd-moving-list.md#unpaired).
Write
$$
 \begin{gathered}
      J=2n,\qquad k_0=n-m,\qquad d=3n+k_0,\qquad
      \deg X=2n\epsilon,\quad \epsilon=0,1,\\
      L_*=(5+2\epsilon)n+k_0,\qquad
      Y_*=P_0(P_0+x^n),\qquad \deg P_0=k_0,\qquad P_0(0)=1 .
 \end{gathered}
$$
The preceding result requires $Y_*\mid1+x^{L_*}$ over
$\mathbb F_2$. We prove the further restriction
$$
        \boxed{\quad
        \gcd\left(Y_*,\frac{1+x^{L_*}}{Y_*}\right)\ne1,
                      \qquad\theta_\sigma\notin\mathbb Z .
        \quad}                                                 \tag{1}
$$
In particular **$m$ must be even** because $L_*=(6+2\epsilon)n-m$.
The coprimality test also works after removing any common
Frobenius power from the two factors. It excludes, for example,
the whole pattern $\epsilon=1$, $n=2k_0$,
$P_0=1+x^{k_0}$, including arbitrary multiples of the degrees.
There $Y_*=1+x^{3k_0}$ and $L_*=15k_0$.
In addition the denominator of $\theta_\sigma$ is a divisor
greater than one of $\gcd(n,k_0)$.

To exclude cases with a common factor in (1), use
[the first crossing and power sums](dd-moving-half-degree.md#result).
The result concerns identities. For arbitrary lifts the
[height and algebraicity hypotheses](dd-moving-crossings.md#result)
remain in force.

The [endpoint proof](dd-moving-endpoint.md#result) deals with
$k_0=0$, so take $0<k_0<n$. We use two additional ingredients.
The two signs now take different factors of $Y$. A comparison
at the first depth reached by the roots of $D$ will control
a coefficient of the reciprocal of $Y_*$.

<a id="two"></a>

## 2. Splitting the two signs

Use $x=2^{-\theta_\sigma}s$ and $v=\nu_\sigma$, so $x$ has
weight $1/(2n)$ at $\alpha$. Both $n\theta_\sigma$ and
$k_0\theta_\sigma$ are integers by the
[unpaired calculation](dd-moving-list.md#data).
Continue to use $B=2\delta D$, $C=(1+TA)/Y$,
$X_0=2^\epsilon X$, $U_0=2^{1-\epsilon}(1+\delta I)/X$ and
$t=T/(2^{1+\epsilon}\delta)$ from
[the endpoint notation](dd-moving-endpoint.md#setup).
The unpaired row of that calculation now reads
$$
 \begin{gathered}
  X_0 U_0=2+B Y,\qquad C Y=1+t B X_0,\quad v(t)=0,\qquad
  \bar B=x^{2n},\quad\bar Y=Y_*,\\
  \bar X_0=x^{2n\epsilon},\qquad
  \bar U_0=x^{2n(1-\epsilon)}Y_*,\qquad
  \bar C=(1+x^{L_*})/Y_* .
 \end{gathered}                                                \tag{2}
$$
All of $B,X_0,U_0,Y,C$ are integral for $v$, and $t$ has degree
$d>2n$. The top coefficient $a=B_{2n}$ is a rational dyadic
unit. All roots of $D$ lie strictly inside the first crossing,
all roots of $X$ are at that crossing, and all roots of $Y$
are at $\sigma$. In particular $\deg Y=n+k_0$.

As in [the bounded sign calculation](dd-moving-endpoint.md#signs),
take the sign with $N/G\to1$ at infinity, changing the sign
of $Z$ as well if needed. The same argument gives $v(F)\ge4$
and $\deg F\le0$, since $G,L$ still have slope $m$ below
$\sigma$. Put
$$
       R=Y(N-G),\qquad R'=Y(N+G).
$$
At $\sigma$ the two reductions have sum $x^{2n}$ and product
$Y_*^2$. Their degrees are $2k_0,2n$ respectively, by the
slopes on the left, now $\deg Y-m,\deg Y+m$. Consequently
$$
                 \bar R=P_0^2,\qquad
                 \bar R'=(P_0+x^n)^2 .                        \tag{3}
$$

There is a factorization $Y=P Q$ over $\mathbb Q$ in the
original variable, with constant terms 1, such that
$$
 \begin{gathered}
   \bar P=P_0,\qquad\bar Q=P_0+x^n,\qquad
   \deg P=k_0,\quad\deg Q=n,\\
   R=P^2(c+\rho),\qquad R'=Q^2(1+F^2)/(c+\rho).
 \end{gathered}                                                \tag{4}
$$
Indeed $R,R'$ are regular at the roots of $Y$ and their
difference $2g/D$ is nonzero there. At every point with
$v_2(x)=0$ the value of $F$ has positive valuation because
$D,X$ have monomial initial forms. Thus each root of $Y$
goes with double multiplicity to just one sign and these
are all zeros of the two signs on this circle. Taking gcds
before rescaling gives the rational assignments. Equation (3)
gives their reductions and degrees by counting roots.

The function $R/P^2$ has degree zero. Put $c=(R/P^2)(\infty)$,
a rational dyadic unit by (3) and the monomial reductions of
the denominators for $R$. Its remaining part $\rho$ is a sum of
two proper fractions $\rho_D,\rho_X$ with poles in $D,X$
respectively. Both have weight strictly greater than one at
$\alpha$. Indeed the [monic division argument](dd-moving-endpoint.md#inner)
applies unchanged, since $P$ reduces to 1 there. In particular
$$
             \rho=\sum_{i>0} r_i x^{-i},\qquad
                    v_2(r_i)>1+i/(2n)                         \tag{5}
$$
in the expansion at infinity. Each bound at a fixed weight
uses a discrete value group.

<a id="precision"></a>

## 3. The first correction to the common divisor

Suppose, contrary to (1), that the two factors are coprime
or that $\theta_\sigma$ is integral.
Let $W=Q-P$, so $W(0)=0$ and $\bar W=x^n$. We claim that,
modulo terms of weight at least one,
$$
           B\equiv x^{2n},\quad P\equiv P_0,\quad
           Q\equiv P_0+x^n,\quad W\equiv x^n .                \tag{6}
$$
When lifting a residue polynomial here, use coefficients 0
and 1. The congruences are stronger than the reductions because
the value group need not be integral. If $\theta_\sigma$ is
integral they follow at once from the rational coefficients,
so for the proof of (6) we may assume coprimality.

Take $p=\min(1,v(B-a x^{2n}))>0$. Modulo terms of weight at
least $p$, (2) gives $X_0\equiv x^{2n\epsilon}$ by its degree
and the unit constant term of $U_0$ for $\epsilon=1$.
Thus $CY\equiv1+x^{L_*}$. By the coprimality assumption,
$Y\equiv Y_*$ to this precision. To see this, divide the
binomial by the lift of $Y_*$, with remainder of weight
at least one. The quotient is invertible modulo $Y$ with
integral inverse, since the leading coefficient of $Y$ is
a unit and the reductions are coprime. It follows that the
remainder of the lift of $Y_*$ modulo $Y$ has weight at least
$p$. The constant terms are 1 and the degrees agree.
The same argument with $P_0,P_0+x^n$, which are coprime,
gives the two factor congruences to precision $p$.

Recall [the word](dd-moving-endpoint.md#lift)
$$
          4(1+TL f)=(B+2C)(R+R')-ZB(R'-R) .                  \tag{7}
$$
If $p<1$, then modulo weights **strictly greater** than $p$
we have $c(R+R')\equiv P^2+Q^2\equiv x^{2n}$ by (4), (5)
and squaring. Multiply (7) by $c$ and use that $TL f$ starts
at degree $4n$. Comparing below $4n$ gives
$v(B-a x^{2n})>p$, a contradiction. This proves (6).

We now compute modulo terms of weight strictly greater than
one. In (7) use $c(R+R')\equiv W^2+2Y$. The square $W^2$
agrees with its top term to this precision by (6).
The term with $Z$ can contribute only at degree $4n$ by (3).
Comparing degrees $2n+i$ for $0\le i<2n$ gives
$$
    \boxed{\quad
       \overline{B_i/2}=[x^i]\big(Y_*+1/Y_*\big) .
    \quad}                                                     \tag{8}
$$
Indeed the other two contributions after division by 2
are $[x^i]Y_*$ from $B Y$ and $[x^i]\bar C$ from $C W^2$.
The latter is the coefficient of $1/Y_*$ at zero by (2).

<a id="radius"></a>

## 4. The first root and one more coefficient comparison

Give $x$ ordinary weight $\eta>1/(2n)$, writing $v_\eta$
for this valuation. By the [depth sum](dd-moving-cubic.md#sum)
the mean weight of the $2n$ roots of $D$ in $x$ is $1/n$.
Let $\eta_0$ be the smallest such weight. Up to and including
$\eta_0$ the highest term of $B$ is least. By
[the sphere at these weights](dd-moving-depths.md#counts),
$$
 \begin{gathered}
     E=N-1-G,\qquad E^2=2(N-1)(1+E)-F^2,\qquad
     v_\eta(E)=n\eta,\\
     v_\eta(N-1)=v_\eta(B)-1=2n\eta-1.
 \end{gathered}                                                \tag{9}
$$
In fact the normalized initial form of $E^2$ is proportional
to that of $B$, since $N-1$ leads at $-\delta I$, $Y$
reduces to 1 and $F$ has weight at least two.

At $\eta_0$ the normalized reduction of $E$ is therefore
polynomial. But
$$
               E=-W/Q+(c-1)P/Q+(\rho_D+\rho_X)P/Q.            \tag{10}
$$
Here $n\eta_0\le1$. The first term leads only at degree $n$
by (6) and $W(0)=0$. The second has weight at least one
and the part from $\rho_X$ has weight greater than one.
For the latter, its poles are outside this disc, so the
denominator stays at its constant weight from $\alpha$.
If $\rho_D$ contributes, its normalized reduction is a
nonzero proper fraction, since its denominator still has
full degree in reduction at $\eta_0$. This is impossible.
Thus $v_{\eta_0}(\rho_D)>n\eta_0$.

If $\eta_0<1/n$, only the first term contributes, making
the initial form of $B$ a monomial despite a root of weight
$\eta_0$. Consequently
$$
       \eta_0=1/n,\qquad v_{1/n}(\rho_D)>1,\qquad
              \overline{B/4}=1+z^{2n},\qquad x=2^{1/n}z .      \tag{11}
$$
Indeed now all roots have the mean weight, (10) gives only
degrees $0,n$ for $E$ in reduction, and the constant and
leading coefficients of $B/4$ in $z$ are odd units.

Put $b=\operatorname{ord}_0(P_0+1)$ and
$l=\operatorname{ord}_0(Y_*+1)$. Then $l>n/2$.
Otherwise $Y_*+1/Y_*=(Y_*+1)^2/Y_*$ starts in degree
$2l\le n$. Formula (8) makes the term of $B$ there have
weight $1+2l/n\le2$ at (11), impossible.
Since $Y_*=P_0^2+x^nP_0$, this also gives $b>n/4$.

We need the stronger conclusion
$$
                              b>n/3 .                         \tag{12}
$$
At $x=2^{1/n}z$, discard terms of weight strictly greater than
$1/2$. Equation (9) gives
$$
                          (E/2)^2\equiv -B/4 .                \tag{13}
$$
Indeed $Y-1$ has weight greater than $1/2$ by (6) and the bound
on $l$. In the word $P_{\rm word}(N-1)=TL f+\delta Zg-TA-\delta I$
the terms other than $-\delta I$ have weight at least two.
Here $P_{\rm word}=1+TA+\delta I$, $v_{1/n}(TLf)=2$,
$G$ has positive weight, and $TA$ has already gained at
least $d/n$ from its weight zero at $\sigma$. Also
$v_{1/n}(F)\ge2$ and $v_{1/n}(E)=1$.

For the left side of (13) first compute $E/2$ modulo terms
of weight strictly greater than $1/4$. Then $P,Q$ can both
be replaced by 1 **in the quotients** of (10), keeping
$W$ unchanged. This follows from (6), $b>n/4$ and the
integrality of each term after division by 2. Besides the
term in $z^n$ the result has just the following contributions.

* The constant and the lower terms from $W/2$ have degree
  at most $n/4$ by (6).
* The Taylor series of $\rho_X/2$ about zero has coefficients
  at $z^i$ of weight greater than $i/(2n)$, using its strict
  bound at $\alpha$ and the unit constant term of a normalized
  denominator there. Only terms of degree less than $n/2$ remain.
* The part $\rho_D/2$ is proper with a denominator of full
  degree in reduction by (11). Its expansion at infinity
  has only negative powers.

Squaring to the precision of (13) kills all mixed terms.
Thus in degrees strictly between $n$ and $2n$ the coefficients
of $B/4$ have weight greater than $1/2$. The comparison at
infinity is legitimate after truncating the Taylor series
in the second item, since its discarded tail has Gauss weight
greater than $1/4$ and all remaining denominators can be made
monic integral with full degree in reduction.

If $n/4<b\le n/3$, then $l=2b<n$ and (8) gives $v_2(B_{4b})=1$.
The coefficient of $z^{4b}$ in $B/4$ has weight
$4b/n-1\le1/3$, in the forbidden interval of indices.
This proves (12).

<a id="reciprocal"></a>

## 5. Closing the comparison at degree $2n$

In characteristic two expand $1/Y_*$ at zero to obtain
$$
  [x^{2n}]\,Y_*^{-1}
    =1+[x^n]\,(P_0^{-1}+P_0^{-3})
    =1+[x^n]\,(P_0+1)^2
    =[x^n]Y_* .                                               \tag{14}
$$
For the first equality use $Y_*=P_0^2(1+x^n/P_0)$ and
squaring. For the second use
$P_0^{-1}+P_0^{-3}=(P_0+1)^2/P_0^3$ and $3b>n$.

Multiply (7) by $c$ and compare degree $2n$ modulo terms
of weight strictly greater than two. The contribution of
$\rho$ disappears by (5). Indeed its linear multiplier is
$(B+2C)(cP^2-Q^2/c)$ up to a term with $Z$. This multiplier
agrees with $x^{4n}$ modulo weights at least one by (6),
and $v_2(r_{2n})>2$. The quadratic errors and terms with
$F^2$ also disappear. Thus we want the coefficient of
$$
            (B+2C)(W^2+2Y)-ZB(Q^2-P^2).                      \tag{15}
$$
The last term contributes nothing. In $Q^2-P^2=W^2+2PW$
the constant is zero and coefficients below $2n$ have
weight at least one, while $v_2(B_0)=2$.
The square $W^2$ has zero constant and all coefficients
below $2n$ have weight at least two by (6). Hence the first
product in (15) contributes
$$
                   2\delta+2+2[x^{2n}]\,(B Y),
$$
using $CY=1+TA$, $d>2n$, and $Q_n^2\equiv1\bmod8$.
Here $Q_n$ is rational by the integrality of $n\theta_\sigma$.

Finally $[x^{2n}]\,(B Y)\equiv a$ modulo terms of weight
strictly greater than one. Indeed, after subtracting $a$
and dividing by 2, its reduction by (8) is
$$
  [x^{2n}]\big((Y_*+1/Y_*)Y_*\big)-[x^{2n}]\,Y_*^{-1}
       =[x^n]Y_*-[x^{2n}]\,Y_*^{-1}=0
$$
by (14) and $\deg Y_*<2n$. Since the left side of (7) has
no term of degree $2n$, we obtain $a+1+\delta\equiv0\bmod4$.
This is exactly the [conflicting residue](dd-moving-endpoint.md#finish)
for $h=1$. The contradiction proves (1).

The [finite tests](../checks/dd/unpaired_overlap.py) include
(8), (12), the reciprocal identity, and examples in which the
binomial divisibility alone holds.
