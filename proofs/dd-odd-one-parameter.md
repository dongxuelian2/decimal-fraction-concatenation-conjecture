# DD. One decimal parameter for algebraic odd prefixes

<a id="result"></a>

## 1. A rational slope for the last two numerator lengths

Use [the odd one-digit problem](dd-moving-divisor.md#result)
with $t=m_2\to\infty$, $n=n_3\ge2$, and write
$$
 \begin{gathered}
  T=10^{t+1},\qquad L=10^k,\qquad
  k=n_2+n-t-1>0,\qquad Z=10^n,\\
  B=b_1=DX,\quad b=b_2=DY,\quad D=\gcd(B,b),\quad c=b_3,\\
  \beta=TB+10b+c=RXY .
 \end{gathered}
$$
Fix $c$ and take convergent length ratios. Use the field
$F$ of rational sequences of small height at scale $t$
and the field $K$ of the decimal torus of $T,L,Z$.

Suppose [(V)](window-torus.md#scope) and suppose that
$D$ is algebraic over $K$. Then
$$
 \boxed{\quad n=o(t),\qquad
         \lim k/t\in\mathbb Q_{>0},\qquad
         \text{the decimal torus has rank one.}\quad}         \tag{1}
$$
This allows $D$ to be exponentially large. In fact
$\delta=\lim(\log_{10}D)/t>0$ is necessary by the
[small-divisor exclusion](dd-dyadic-gap.md#result).
Here and below we may pass to convergent subsequences or
work in the chosen ultrafilter. The conclusion concerns
algebraicity over the decimal torus and does not assert that
every common divisor has this property.

By [the surface argument](dd-moving-surface.md#result)
both denominators are algebraic over $K$.
The [Laurent description](dd-moving-divisor.md#laurent)
already gives $n=o(t)$, $\lambda=\lim k/t>0$ and
Laurent polynomials $D,X,Y,R,B,b$ with nonzero constant
terms. Also $Z\in F$. All exponents have nonnegative
limiting size, with strict positivity for nonconstant
monomials. The same properties hold for
$$
                     U=RY-DT=(10b+c)/X .
$$
For the constant term use $RY$ and the strictly positive
size of $T$. In the rest of the proof we need only these
data and the rational point of the conic.

<a id="direction"></a>

## 2. A leading coefficient obstruction

Suppose $T,L$ are independent. We may take fixed roots
of them as coordinates on a divided torus. Record its
characters as rational powers $T^i L^j$, absorbing the small
constant from each fixed division into the coefficient. For real $a,b'$
put
$$
 h_P(a,b')=\max\{ai+b'j:[T^i L^j]P\ne0\}
$$
for any nonzero Laurent polynomial $P$. The functions $h$ are continuous,
add under multiplication and are nonnegative for polynomials
with a nonzero constant term. At $(1,\lambda)$ they give
the limiting size exponents.

The conic point makes
$$
          \Delta=(TBL)^2+(bZ)^2+c^2-(TB+10b+c)^2             \tag{2}
$$
a sum of two squares in the rational function field.
Indeed reflect the unit vector of the three fractions divided
by their norm to the first coordinate vector as in the
[one-variable reflection](dd-power-test.md#shift).
The scalar product with $(TBL,bZ,c)$ equals $\beta$.
The other two coordinates after reflection give the squares.

There is **no** direction with
$$
       b'<0,\qquad h_b>0,\qquad a+h_X<h_Y .                   \tag{3}
$$
Otherwise perturb it within the strict inequalities so that
$a,b'$ are rationally independent. Each polynomial has a unique
leading monomial, also giving a leading monomial for each
quotient by division. Now $a+h_B<h_b$, so in (2) the
leading term is the leading monomial of $b$ squared times
$$
                       Z^2-100 .
$$
Since $F$ is ordered, a sum of squares has no cancellation at
its highest weight. This would make $Z^2-100$ a sum of two
squares in $F$. Rational specialization and division by 100
contradict $10^{2(n-1)}-1\equiv3\bmod4$. Indeed clearing
denominators in a rational representation of such an integer
would require both numerators and the common denominator to be
even in lowest terms.

<a id="quadrant"></a>

## 3. From one direction to the entire negative quadrant

At $(-1,-\lambda)$ we have $h_b=0$, and every nonconstant
term of $b$ has strictly negative weight. Throughout the open
negative quadrant $a,b'<0$ we must have
$$
                              h_b=0 .                         \tag{4}
$$
In fact $10b+c=XU$ gives $h_X\le h_b$ since $h_U\ge0$.
If $h_b$ became positive on a segment from $(-1,-\lambda)$
inside this quadrant, take a point on the segment with
$0<h_b<-a$ by continuity. Then $a+h_X<0\le h_Y$,
contradicting (3).

It follows that every exponent of $b$ is nonnegative in
**both** coordinates. Otherwise it would have positive
weight somewhere in the negative quadrant. As $b=DY$
and both factors have a nonzero constant term, the same is
true of $D,Y$. Now $h_Y(1,\lambda)=1-\delta$ by the digit
length of $b$ and the size of $D$. Hence
$$
                  h_Y(1,-1)\le1-\delta<1\le1+h_X(1,-1) .
$$
At $(1,-1)$ the term $(TB)^2$ has strictly larger weight
than every other term in (2), since $1+h_B>h_b$ and
$1+h_B>0$. Its coefficient has negative sign, impossible
for a sum of two squares. This proves dependence of $T,L$,
hence (1).

The conclusion is a single **polynomial** parameter.
After possible fixed divisions and extraction of small
coefficients we can use $s$ evaluated at a power of 10
of logarithm comparable to $t$, with
$$
  T=10^{a_0}s^d,\quad L=10^{b_0}s^m,\quad d,m>0,\qquad
              b_0-a_0 m/d=o(t).
$$
Indeed take a sufficiently divided power of $T$ after fixing
the decimal exponent modulo the division index. All occurring
nonnegative size exponents give nonnegative powers of $s$.
The conclusions include the numerators $x,y$ and the quotient
$\alpha/R$ by the [Laurent description](dd-moving-divisor.md#laurent).
In particular the proof gives rationality of $\lambda$ without
an a priori bound for $k-\lambda(t+1)$. The
[dyadic crossings](dd-moving-crossings.md#result) subsequently
give $k\le\lambda(t+1)$ and a one-third slope bound for
one order of the terms.

<a id="constant"></a>

## 4. A moving pair with constant norm parameter

The rational slope conclusion also holds on a class of
[relative curves](dd-common-moving.md#result). Still assuming
(V), suppose $\operatorname{trdeg}_K K(D,X,Y)=1$.
The two ends split over a quadratic extension $F'/F$.
Suppose that in the
[Laurent description on this curve](dd-common-moving.md#dyadic)
we have
$$
                \bar u=M_0/u,\qquad M_0\in F^\times
$$
for the coordinate $u$ with zero and pole at the two ends.
The coordinate choice here must have Laurent coefficients
on the base and the mode estimates of that description.
Then (1) holds, and $w=o(t)$ for the depth
$w=v_2(5(10^t B+b)+c)$ by the
[strict depth argument](dd-common-moving.md#depth).
This additional hypothesis on $M_0$ is not known in general.

To prove the extension, take as coefficient field
$$
                      E=F'(u)^{\mathrm{conj}},
$$
the subfield fixed by the involution on the constants and
on $u$. It embeds in the rational sequence field. Indeed the
split coordinate is defined in the compositum with $F'$
of the function field selected by the sequence, with divided
base coordinates as needed. Taking fixed elements descends
to that sequence field. The base characters remain independent
over $E$ by transcendence of $u$ over the extended base.
In particular the leading coefficient obstruction in Section 2
still applies to $Z\in F$ over $E$, by rational specialization
of **all** the coefficients. Their height in $E$ need not
be small.

The denominator polynomials now have coefficients in $E$.
All their base exponents have nonnegative limiting size by
(5) of the [dyadic analysis](dd-common-moving.md#dyadic).
The term of size exponent zero occurs in each of $D,X,Y,R$,
since they are odd. Collecting terms of a fixed base exponent
does not annihilate any nonempty sum of modes, since $u$ is
transcendental over $F'$.
For $Y$ every base exponent is at most $1-\delta$.
Indeed write $Y=\sum_j c_j u^j$ with
$c_{-j}=\bar c_j M_0^j$. The upper limiting exponents of
$c_j,c_{-j}$ coincide since conjugation preserves their
supports and $M_0$ is small. They give the actual logarithmic
sizes of these coefficients divided by $t$ up to $o(1)$,
by the distinct monomial sizes and the small heights over
the quadratic extension. The product of the two modes has
size at most $Y^2 10^{o(t)}$ by the mode estimates. This
proves the claimed bound also for real conjugate ends, where
a single power of $u$ may be large. For $j=0$ use the
single mode estimate.

First $n=o(t)$. Otherwise $Z$ tends to zero along the
integral direction towards zero used in the
[positive component argument](dd-common-moving.md#depth).
For clarity, over an ordered real closure keep the real point
of the constant norm curve fixed, using the embedding of $E$
into the rational sequence field. The base torus is independent
of this field. At the original evaluation $D,X,Y$ are all
positive, and (2) is nonnegative on the positive base torus
by the rational reflection and continuity.
At a first zero of $X$ or $Y$ with $D>0$ the word for
$\beta$ gives a contradiction. At $D=0$ the other factors
are nonzero and the linear term $-2cD(TX+10Y)$ in (2)
is strictly negative on approach and dominates the quadratic
terms. Thus the signs persist. Towards zero take an integral
direction sending all the positive exponents in the finite
supports to zero. Now $B,b$ tend to positive elements,
$T,Z$ tend to zero and $L$ stays bounded. This contradicts
(2) at the limit.

If $k=o(t)$ as well, $L\in F$ and the sole base direction
is $T$. At its upper end $1+h_X>h_Y$ by the bound
$h_Y\le1-\delta$. Thus the leading coefficient in (2)
is a square times $L^2-1$, again impossible over $E$ by
rational specialization. This proves $\lambda>0$.
The proof in Sections 2 and 3 now works over $E$ with
$h_Y(1,\lambda)\le1-\delta$ in place of equality.
It gives (1) for this class of curves.
