# A1. Which decimal powers are needed?

<a id="result"></a>

## 1. An equivalence for every choice containing the gap

Assume [the truncated inequality (V)](window-torus.md#scope).
On an unbounded A1 sequence use the
[sequence fields](window-torus.md#scale) at scale
$S=m_1+m_2$. Write $F$ for the small field and put
$$
 T=10^{m_2+m_3},\quad U=10^{m_3},\quad
 P=10^{n_2+n_3},\quad V=10^{n_3},\quad
 L=P/T,\quad N=V/U=10^{-g}.
$$
Let $K_0$ be generated over $F$ by $10^g$ and any finite
list of decimal powers of logarithmic height $O(S)$.
In particular **the gap power alone** is allowed.
Use
$$
 \begin{gathered}
 (B,b,c)=(b_1,b_2,b_3),\qquad (x,y,z)=(a_1,a_2,a_3),\\
 \mathcal B=[TB:Ub:c],\qquad \mathcal A=[Px:Vy:z],\qquad
 w_i=(a_i/b_i)/\mathcal R ,\\
 C_0=\gcd(B,b,c),\qquad
 J=\left(\frac{\gcd(B,b)\gcd(B,c)\gcd(b,c)}{C_0^3}\right)^{(10)} ,
 \end{gathered}
$$
where the superscript removes factors of 2 and 5. Then the
following are equivalent.

1. $J$ is algebraic over $K_0$.
2. $\mathcal B$ is algebraic over $K_0$.
3. $\mathcal A$ is algebraic over $K_0$.
4. $(w_1,w_2,w_3)$ is algebraic over $K_0$.
5. There exists a nonzero Laurent polynomial $P_0$ in the
   chosen powers over $F$, allowing fixed divisions, with
   $$
       \sum_{\substack{p\ne2,5\\v_p(J)>v_p(P_0)}}\log_{10}p=o(S).
                                                               \tag{1}
   $$

These are the projective triples of **terms of the words**.
Omitting the positional weights changes the question when
$10^{m_3}$ is outside the chosen field.

Whenever these conditions hold, $10^S,10^{m_2},L$ are
algebraic over $K_0$, and $g/S$ has positive limit.
All the algebraic data above are rational functions in
fixed divisions of the chosen powers. In particular for
$K_0=F(10^g)$, the three limits
$$
    G=\lim g/S,\qquad s=\lim m_2/S,\qquad k=\lim(s_2+s_3)/S
$$
are rational and a single divided decimal character suffices.
This applies, for example, when
$\log\operatorname{rad} J=o(S)$ by taking $P_0=1$.
There is no requirement that $J$ itself have small height
in the equivalence.

<a id="full"></a>

## 2. First use all the powers

Adjoin $T,U,P,V$ to $K_0$ and call the resulting field $K$.
In any of cases 1, 2, 5 the
[reciprocal share criterion](word-shares.md#result)
gives algebraicity of both unweighted projective triples
over $K$. In cases 3 and 4 use the
[three projections](word-sphere.md#result) for the same
conclusion. Thus after fixed division all projective data
are rational functions on this full torus by the
[finite-cover argument](window-torus.md#covers).

Use the [normalized lengths](word-specialization.md#orders)
$r=1-s,\ m=\lim m_3/S,\ n=\lim n_3/S$ and $G=m-n$.
We first show
$$
       G>0,\qquad k=0\ \Longrightarrow\ r=0,\qquad
       k/G\in\mathbb Q .                                      \tag{2}
$$
Indeed $m\le3G$ by
[specialization at zero](word-parameter.md#a1).
If $G=0$ then $m=0$ and $s>0$ by [C04](common.md#c04),
but this is impossible by
[the A1 specialization](word-specialization.md#zero).
If $k=0$ and $r>0$, then $L$ is small and $TB$ dominates
the denominator word at infinity. Since $N\le1$, the
leading unit sphere point over $F$ satisfies $Lw_1=1$.
This makes $L^2-1$ a sum of two rational squares on
evaluation, impossible modulo 4 as in the
[leading coefficient argument](word-parameter.md#a1).
Finally for $k>0$ the monomials $L,N$ must have opposite
exponent directions. Otherwise one can make both smaller
than 1 by an integral rescaling, violating Cauchy–Schwarz
on the positive ray as in the same argument. This proves
(2), hence $L$ is algebraic over $K_0$.

After fixed division we use torus coordinates
$\mathbf t,\mathbf z$ with the chosen field given up to
division by the $\mathbf t$ alone. Indeed in the character
lattice take the saturation of the subgroup from $K_0$
and extend its basis to a basis of the whole lattice.
The change back to the original choices uses only small
multipliers and fixed divisions of decimal powers.
For a rational function of these coordinates, being
algebraic over $K_0$ is now equivalent to independence
of all $\mathbf z$, by relative algebraic closedness in
a purely transcendental extension. Additional fixed
divisions, when needed, can be made compatibly.

Represent $\mathcal B$ by a primitive Laurent triple
$(A,D,C)$ over $F$ and put
$$
             Q=\gcd(A,D)\gcd(A,C)\gcd(D,C).
$$
Multiplication of the original entries by the positional
monomials changes no nonunit factors. Thus for a monomial
$\chi$ of least weight in $Q$,
$$
                         J\chi/Q\in F^\times                  \tag{3}
$$
by [the outside valuation comparison](word-shares.md#result).
In particular 2 implies 1, by using a triple in $\mathbf t$
alone. Also 1 implies 5 by taking a polynomial equation
for $J$ with nonzero constant coefficient and clearing
denominators, as in that comparison.

### Keeping only the chosen variables in the common factors

Assume 5. Every nonunit irreducible factor $Q_1$ of $Q$
divides $P_0$ in the full Laurent ring after the indicated
divisions. Otherwise the common outside factors of $Q_1$
and $P_0$ have total log weight $o(S)$ by
[Laurent divisibility](window-torus.md#division).
Away from these factors and small coefficient errors,
a prime of $Q_1$ has positive order in $J$ by (3)
and zero order in $P_0$. So all prime support of $Q_1$
outside 2 and 5 has log weight $o(S)$ by (1). By
[independence for small prime support](word-radical.md#torus)
a positive power of $Q_1$ must be a monomial times a
small element, since $Q_1$ is already in the torus field.
This is impossible for a Laurent nonunit. As $P_0$ has
zero width in every extra coordinate, it follows that
$Q$ does too. Width here is highest minus lowest exponent
in that coordinate, additive under products.

<a id="intervals"></a>

## 3. The extra directions of the denominator word

We first prove 5 implies 2. Fix one extra coordinate
$w$ among the $\mathbf z$. Over the field of the remaining
variables the three entries $A,D,C$ are pairwise coprime
in the Laurent ring in $w$, by the preceding result.
Moreover
$$
                        ADC\mid A+D+C .                       \tag{4}
$$
In fact every nonunit factor of one entry gives a pole
of that fraction of the full order of this factor in the
entry. This uses
[coprimality of corresponding entries](word-specialization.md#zero)
in the two primitive triples. The other two fractions
have no pole, so the squared word identity forces the
denominator word to vanish to at least the same order.
Here the numerator and denominator triples may be scaled
independently, since the identity is homogeneous in each.
The positional monomials are units.

For a Laurent polynomial $H$ let $I_H$ be the closed
interval from least to greatest power of $w$ occurring.
Equation (4) gives
$$
     |I_A|+|I_D|+|I_C|
       \le |\operatorname{hull}(I_A\cup I_D\cup I_C)| .       \tag{5}
$$
At the ordered generic point $L>1,\ N<1$. Hold all
coordinates except $w$ fixed. Along the positive ray the
three entries retain a common sign by
[the first-zero argument](word-specialization.md#zero).
The point of the sphere requires
$$
               (LA)^2+(ND)^2+C^2\ge(A+D+C)^2 .
$$
Thus $D/A,C/A$ are bounded above by $(L^2-1)/2$,
independently of $w$. In particular $I_D,I_C\subset I_A$
by considering zero and infinity in $w$.

When $k>0$ take a second generic torus point with
$L<1,\ N>1$, possible since these two characters have
opposite directions. Varying the chosen variables first
and then $w$ preserves the sign comparison, as in
[the two-point argument](word-parameter.md#a1).
Neither $L$ nor $N$ depends on $w$. Now $I_A,I_C\subset I_D$.
Thus $I_A=I_D$ contains $I_C$, and (5) makes the three
intervals a common singleton.

When $k=0$, (2) gives $r=0$, so $B$ is small.
We can take the actual $B,b,c$ as Laurent polynomials:
the last two are rational on the torus since $B$ is
small, and integrality gives Laurent polynomials by
[Laurent divisibility](window-torus.md#division).
In this representative $A=TB$ is already a monomial,
so the first inclusion suffices. We conclude in all
cases that $\mathcal B$ is independent of $w$.
This proves 2.

### Starting instead with the sphere

Case 4 also implies 2. At any nonunit Laurent factor
in $w$ the constants $w_i$ of the unit sphere are units
in the local ring. The identity
$$
                 [x:y:z]=[B w_1:b w_2:c w_3]
$$
shows that a zero of any denominator entry forces the
corresponding numerator entry to vanish, since the two
triples are primitive and the positional weights are units.
This is prohibited by the same coprimality as above.
Thus $A,D,C$ are all monomials in $w$ over the other
coordinates. The first interval inclusion makes their
indices equal.

<a id="return"></a>

## 4. Recovering the numerator without the tail power

Assume 2. The real size exponents of $A/C,D/C$ are
$1,s$. For a rational function in the chosen divided
powers the real exponent belongs to the rational span of
their limiting exponents, by highest weights. Thus $10^S$
and $10^{m_2}$ are algebraic over $K_0$. Indeed after
clearing a fixed denominator of an exponent relation,
a decimal power of weight zero is small.

The [tail rescaling argument](word-radical.md#words)
now works over $K_0$. To make the field dependence explicit
choose an integer $a>0$ with $aG>m$ and replace
$$
 U'=10^{ag},\qquad
 T'=(T/U)U',\qquad P'=LT',\qquad V'=NU',\qquad
        c'=c\,U'/U,\quad z'=z\,U'/U .
$$
All four new powers are in the chosen divided field.
Both words acquire the same factor, and the two projective
points of weighted terms are unchanged. The new unweighted
denominator point is rational over that field.
As verified in the cited argument, the
[conic proof of algebraicity](word-specialization.md#cost)
uses only integrality, the length bounds, the word and
sphere, and the complement condition outside 2 and 5.
These all persist, even though the last new fraction
need not be reduced at 2 and 5. Hence $[x:y:z']$ is
algebraic over the chosen field. This gives 3, and
$w_i$ are recovered from the two words, giving 4.

Finally assume 3 and vary one extra coordinate $w$.
With $u=Px/z,\ v=Vy/z$, the variables $u,v,L,N$ are
independent of $w$. The sphere point satisfies
$$
        \sum w_i^2=1,\qquad
        (u/L)/w_1+(v/N)/w_2+1/w_3=1+u+v .
$$
These equations give a fixed
[smooth curve of genus four](word-dual-differential.md#curve)
over the field of the other coordinates. A rational map
from the projective $w$-line to that curve extends by
properness and is constant by Riemann–Hurwitz.
This proves 4 and completes the equivalence.

<a id="thin"></a>

## 5. Two length inequalities for small shared prime support

If $\log\operatorname{rad}J=o(S)$ then in addition
$$
           \boxed{\quad n\le\min(1,2G),\qquad r\le s+m .\quad} \tag{6}
$$
More precisely, let $\ell_1,\ell_2$ be the orders of
$TB/c,Ub/c$ at the small end of the single character
in Section 1, measured in units of limiting logarithm
divided by $S$. Then
$$
       n\le\ell_2\le\min(1,2G),\qquad
       \ell_2\le\ell_1\le s+m,\qquad r\le\ell_1 .              \tag{7}
$$
These two orders are rational even if $m$ has not been
shown rational.

Indeed $\log J=o(S)$ as in
[the small support argument](dd-shares.md#data), since
$J$ is algebraic and has valuation zero at 2.
Thus the primitive denominator triple is pairwise coprime
in the full Laurent ring by (3) and the positive width
of any nonunit. Consequently both
$$
              \frac{TB+Ub}{c},\qquad \frac{Ub+c}{TB}
$$
are Laurent polynomials by (4), using the full Laurent
ring in the divisibility proof. They involve only the
single divided character of the gap, by Section 1.

To check the orders use the
[normalization of the denominators](word-specialization.md#orders)
with least weights $a,b',e$ of the three entries after
making the minimum zero. In particular $b'\le s,\ e\le m$.
Then
$$
            \ell_1=s+m+a-e,\qquad \ell_2=m+b'-e .
$$
Both are nonnegative and $\ell_1\ge\ell_2$. The leading
terms of both ratios are positive at the small end by
[positive specialization](word-specialization.md#zero).
Thus $1+TB/c+Ub/c$ has order zero. At 2 this gives
$v_2(\beta)=v_2(c)+o(S)$, so $e\ge a,b'$ by
[the dyadic sphere](common.md#c05). Hence $\ell_1\le s+m$.
If $v_2(c)=o(S)$, then $\ell_2\ge m$ by integrality
of $b$. Otherwise $z$ is odd and the correction
$(Px+Vy)/z$ has order at least $n$ by integrality and
the Laurent order rule. The sphere inequality
$$
             |1+(Px+Vy)/z|\ge1+TB/c+Ub/c
$$
therefore forces $\ell_2\ge n$. Also $\ell_2>2G$ is
impossible by Cauchy–Schwarz at the small end as in
[the A1 bound](word-parameter.md#a1).

The two Laurent polynomials above have least weights
$\ell_2,-\ell_1$ respectively and highest weights $1,-r$,
by positivity at both ends. Comparing least and highest
weights gives the two remaining inequalities in (7).
