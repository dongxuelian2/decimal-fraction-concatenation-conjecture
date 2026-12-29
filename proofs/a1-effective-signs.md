# A1. An effective bound for arbitrary third denominators

<a id="result"></a>

## 1. Statement

Put $S=m_1+m_2$. Every A1 lift satisfies
$$
 \boxed{\quad g<10^8 S,\qquad m_3\le g+6S+3,\qquad
                          k<2g+10S.\quad}                      \tag{1}
$$
Here $g=m_3-n_3\ge0$ and $k=s_2+s_3\ge1$.
This makes the [two-denominator theorem](a1-two-denominators.md#theorem)
effective for **both orders of the opposite local signs** as well as
the equal signs. The constant is large. With $b_1,b_2$ fixed we now
have a finite search with prescribed endpoints for $b_3$ and all
three numerators. The two prefix lengths can still grow without
an absolute bound.

The earlier [balanced and local estimates](a1-balanced-windows.md#balanced)
are much smaller in their ranges. Here the new step is an auxiliary
linear form in the first two numerators. At 5 we cancel its low
coefficients. At 2 we keep one term of known valuation, so the
form cannot vanish. At infinity a square root expansion cancels
the high coefficients. The middle range uses a finite certificate
of rational linear algebra, verified by
[effective_signs.py](../checks/a1/effective_signs.py) with the
Python standard library. No height conjecture or Subspace Theorem
enters the proof.

<a id="variables"></a>

## 2. Coordinates and size estimates

The bound for $m_3$ follows from [C03](common.md#c03).
For $g>0$, or $g=0$ and $10^k\ge1000$, the
[second-coordinate gap](a1-balanced-windows.md#balanced) gives
$10^k<525q10^g$, where $q=\operatorname{lcm}(b_1,b_2,b_3)<10^{S+m_3}$.
This gives (1) for $k$, including the remaining $k\le2$.

Suppose from here on that $g\ge10^8S$. Write
$$
\begin{gathered}
 B=10^S,\quad G=10^g,\quad Z=10^k,\quad n=n_3,\quad
 u=b_3/10^{m_3},\quad c=a_3/10^n,\quad \omega=c/u,\\
 P=b_1 10^{m_2}+b_2+u,\qquad D=P\omega,\qquad
 R=PG/b_2,\qquad z=b_1 10^{m_2} Z/P .
\end{gathered}
$$
With a simultaneous choice of sign $\epsilon\in\{1,-1\}$ set
$$
 X=\epsilon\,\frac{b_2 a_1}{b_1 D},\quad
 Y=\epsilon\,\frac{a_2}{D},\quad C=\epsilon\,\frac uP,\qquad
 W=\epsilon\,\frac{\mathcal R}{r_3}.
$$
The word and sphere are exactly
$$
       W=Y+C+Rz X,\qquad W^2=1+R^2(X^2+Y^2).                  \tag{2}
$$
In particular $W,X,Y$ have the same real sign. Write $r=1-C$.
We will use $G<R<BG$, $Z/2<z<Z$ and $|C|<1/10$.

For a reduced rational $x$ let $h(x)$ be the larger of its
absolute numerator and positive denominator. The numerator of
$u$ divides $b_1 b_2(P-u)$ by [C04](common.md#c04), since
$b_3\mid b_1 b_2(P-u)10^{m_3}$. Its denominator is at most ten
times its numerator. Thus $h(u)\le B^3$, $h(P)\le B^4$,
$h(c)\le B^8$ and $h(D)\le B^{15}$. In particular
$$
\begin{array}{c|ccccc}
 x&R/G& z/Z& C& X/a_1& Y/a_2\\ \hline
 h(x)\text{ at most}&B^5&B^5&B^7&B^{17}&B^{15}.
\end{array}                                                    \tag{3}
$$
Using $1/10<\omega<10$ and the
[four layers](a1.md) for $a_1$ gives
$$
 B^{-5}<|X/R|<B^5,\qquad B^{-5}<|Y/(GZ)|<B^5,\qquad
 B^{-10}<|W/(G^2 Z)|<B^{10}.
$$
For instance $X/R=\epsilon(b_2/P)^2 a_1/(b_1 G\omega)$.
Set $V=W-RY$. Since $V(W+RY)=1+R^2 X^2$, the equal real
signs give
$$
                 B^{-40}G^2/Z<|V|<B^{40}G^2/Z .                \tag{4}
$$

### Reading the local estimates

Write $D_p(x)=p^{v_p(x)}$, with $D_p(0)=+\infty$. We use this
notation so that lower bounds on $D_p$ measure divisibility.
For a nonzero rational $x$ with denominator at most $B^h$,
$$
                   |x|\ge B^{-h}D_2(x)D_5(x).                \tag{5}
$$
This follows on multiplying by the denominator. In sums the
minimum of the local bounds is valid, with equality for a unique
term of least valuation.

By (2), (3) we have $D_p(W^2-1)\ge p^{2g} B^{-44}$ for
$p=2,5$. Of $W-1,W+1$ the smaller depth is at most $v_p(2)$.
Choose $\epsilon$ to give
$$
 D_5(W-1)\ge5^{2g}B^{-50},\qquad
 D_2(W-\sigma)\ge2^{2g}B^{-50},\quad \sigma\in\{1,-1\}.          \tag{6}
$$
Where the chosen sign is $+1$,
$$
 Y-r=(W-1)-Rz X,\qquad
 D_p(Y-r)\ge p^{\min(2g,g+k)} B^{-50},\qquad
 D_p(V-1+Rr)\ge p^{2g}B^{-60}.                                 \tag{7}
$$

<a id="ends"></a>

## 3. Equal signs and the two ends of the opposite signs

### Small $k$

Let $k\le g/25$. Consider
$$
           L=(Y-r)^2-2z^2(W-1)+R^2 z^2 r^2.
$$
By (2),
$$
 L=(1+z^2)(W-1)^2-2Rz X(W-1)+R^2 z^2(r^2-Y^2).
$$
At any plus sign this gives $D_p(L)\ge p^{3g+k}B^{-150}$.
At infinity $|L|\le B^{40}10^{2g+3k}$ from the first expression.
The denominator is at most $B^{200}$ by (2), (3).

With opposite signs, $L$ differs from $4(1+z^2)$ at 2 by a
quantity of $D_2$ at least $2^g B^{-150}$. Indeed
$W=-1+(W+1)$ and $Y-r=-2+(W+1)-RzX$.
The positive rational $4(1+z^2)$ has height at most $B^{12}10^{2k}$,
strictly smaller than this local bound. Hence $L\ne0$.
With equal signs and $\epsilon=-1$, all three terms in the first
expression for $L$ are nonnegative and the middle one is positive.
With equal signs and $\epsilon=1$, (6) gives
$20\mid H-y_3$ in the [integer sphere](common.md#c02) since
$H-y_3=y_3(W-1)$. This contradicts
[the local bound](a1-balanced-windows.md#local).

For every remaining case, (5) gives
$$
               5^{3g+k}\le B^{600}10^{2g+3k}.
$$
This is impossible since $\log_{10}5>0.69897$ and
$0.69897(3g+k)-(2g+3k)>0.004g$ in this range.

### Equal signs at larger $k$

Let $\sigma=1$ and $k>g/25$. By (4) and (7) the quantity
$V-1+Rr$ is zero. Indeed its denominator is at most $B^{100}$
and (5) would give a lower bound $G^2 B^{-220}$, whereas its
real absolute value is at most $B^{50}(G^2/Z+G)$.
Now $|V|=|1-Rr|$ is between $G/2$ and $2BG$. By (4),
$|k-g|\le 45 S$. Hence $h(z/R)\le B^{55}$.

The word gives $Rz X=(R-1)(Y-r)$. Put
$$
              l=\frac X{R-1}=\frac{Y-r}{Rz},\qquad T=z/R .
$$
We have $h(l)\le B^{100}$. Indeed $|l|\le 2B^5$.
At 2 and 5, $R-1$ is a unit, so the first expression bounds
the decimal part of the denominator by that of $X/a_1$.
At the other primes use the second expression and
$Rz=(b_1/b_2)10^{m_2+g+k}$.
Thus $X=(R-1)l$, $Y=r+T R^2 l$, $W=1+T R^3 l$.
Substitution into (2) gives
$$
                (R-1)^2 l^2+r^2+2rT R^2 l-2T R l=0 .
$$
The constant term $l^2+r^2$ is positive. Clearing denominators
by the product of the squared denominators of $l,r,T$ gives
integer coefficients of absolute value below $B^{1000}$.
The rational root theorem contradicts $R>G$.

### Opposite signs at large $k$

Suppose $\sigma=-1$. For $k>13g/20$ use $V-1+Rr$ again.
It differs from $-2$ at 2 by a quantity of $D_2$ at least
$2^g B^{-100}$. Thus it is nonzero. The lower bound
$5^{2g}B^{-160}$ from (5), (7) contradicts the upper bound
$B^{50}(G^2/Z+G)$.

For $g/2\le k\le13g/20$ use
$$
                    L=z^2(V-1)-R(Y-r)/2 .
$$
At 5, $V-1=(W-1)-R Y$ has depth equal to that of $R Y$,
since $Y$ is close to $r\ne0$ by (7) and $h(r)\le B^8$.
The first term has $D_5$ between $5^{g+2k}B^{-50}$ and
$5^{g+2k}B^{50}$. The second has $D_5$ at least
$5^{2g+k}B^{-60}$, so $L\ne0$. Also
$D_2(L)\ge 2^g B^{-100}$ and its denominator is at most $B^{200}$.

To see the real gain, multiply $2z^2V-RY$ by $W+RY$. From
(2) the product equals
$$
       2z^2+V(2W+RY)-4W(Y+C)+2(Y+C)^2.
$$
Dividing back and using (4) gives
$|L|\le B^{100}(G^2/Z+GZ+Z^2)\le B^{101} GZ$.
But (5) gives $|L|\ge B^{-350}10^{g+1.39794k}$, a contradiction.

<a id="certificate"></a>

## 4. Rational linear systems for the middle range

It remains to handle $\sigma=-1$ and $2\le t=g/k\le25$.
We give the certificate in full. Its variables are coefficients
of polynomials in $z$. The square root and the infinite series
below are only used in **linear** conditions on the coefficients.

Let
$$
 \lambda=\sqrt{z^2-1},\qquad w=z/\lambda,\qquad
 \mu=\lambda+1/(2\lambda).
$$
Use the expansion at positive infinity. The degree of a series
is its largest power of $z$, with the zero series of degree
$-\infty$. Brackets $[\,]_{\ge i}$ retain powers of degree at
least $i$.

### Certificate statement

The [integer table](../checks/a1/effective_signs.py) consists of
53 rows $(1000t_+,a,b,f)$. Each row covers $[t_-,t_+]$ where
$t_-$ is the previous right endpoint, starting with 2.
For the whole interval define
$$
\begin{aligned}
 h_2(t)&=\min(t,f),\qquad
 h_5(t)=\min(3t,2t+a,t+b),\\
 U(t)&=(30103 h_2(t)+69897 h_5(t))/100000,\\
 d_i&=\left\lfloor\min_{t=t_-,t_+}
                       (U(t)-it)-1/1000\right\rfloor
                       \quad(0\le i\le3),\qquad m=d_0-1.
\end{aligned}                                                   \tag{8}
$$
The table covers through 25 and satisfies $1\le a\le f$,
$b\ge1$, $0\le m\le60$, $d_3\ge-20$, $d_2\ge-1$, $d_1\ge0$.
The whole interval has distance at least $1/1000$ from $f$.
Since $U$ is concave, $it+d_i\le U(t)-1/1000$ everywhere in
the interval.

For every row there are even polynomials $F,H,E$ of degree at
most $m$ and odd polynomials $J,K$ of degree at most $m+1$ over
$\mathbb Q$ with the following properties.

1. At zero,
   $$
            z^f\mid F,\qquad z^a\mid K-zH,\qquad
            z^b\mid J-zF.                                     \tag{9}
   $$
   For $f<t_-$ the coefficient of $z^f$ in $F$ is 1.
   For $f>t_+$ the constant coefficient of $H$ is 1.
2. At infinity,
   $$
   \begin{array}{rcl}
    \deg(\lambda E+K)&\le&d_3,\\
    \deg(\lambda H+zE+J)&\le&d_2,\\
    \deg(\lambda F+zH+\mu E)&\le&d_1 .
   \end{array}                                                  \tag{10}
   $$
3. The coefficients of $E$ vanish for $d_2<j<a$.
   Those of both $H$ and $w E$ vanish for $d_1<j<b$.
4. One positive common denominator and the absolute values of
   all coefficients after multiplying by it are below $10^{60}$.

Here $H$ is a polynomial local to this construction.

### Verification

Run from the repository root

~~~sh
python checks/a1/effective_signs.py
~~~

For each row take one unknown per allowed monomial, omitting
the coefficients of $F$ below $f$. Form (9), (10) and condition
3 by setting the indicated coefficients to zero. In (10) take
all degrees from $d_i+1$ through $m+1$. To do this with only
rational numbers, put $w_j=\binom{2j}j/4^j$ and $w_{-1}=0$.
The coefficients at $z^{-2j}$ in $w,\lambda/z,\mu/z$ are
$$
              w_j,\qquad \frac{w_j}{1-2j},\qquad
              \frac{w_j}{1-2j}+\frac{w_{j-1}}2 .
$$
Using $0\le j<100$ suffices by the degree bounds.
Add the normalization in condition 1 and use rational elimination,
setting free coefficients to zero. The script substitutes back
into every equation and checks the common denominator bound.
The 53 systems have 3572 columns and 3544 homogeneous rows in
total. The largest cleared coefficient or denominator has 54
decimal digits. The table and these checks concern the auxiliary
forms alone. They involve no truncation of $g,k$ or $S$.

<a id="local"></a>

## 5. The test at 2 and 5

Choose a row containing the given $t$. Put
$$
 L_2=[r E]_{\ge a},\qquad L_1=[r H-CwE]_{\ge b}
$$
and use the rational number
$$
 \mathcal A=(F+RH+R^2E)(Y-r)+(RJ+R^2K)X+R L_1+R^2 L_2.          \tag{11}
$$
The two truncated series are polynomials. In particular no
quadratic irrational occurs in (11). Its denominator is at
most $B^{500}$. Indeed use the five denominators in (3) raised
respectively to $2,61,1,1,1$, the common denominator from the
certificate and $2^{120}$ for the coefficients of $w$ used in
$L_1$. The last factor suffices even for all $0\le j\le60$.

At 5 use $Y-r=W-1-RzX$. The terms with $X$ have factors
$R(J-zF)$ and $R^2(K-zH)$, together with $-R^3 z E$.
The term with $W-1$ has factor $F+RH+R^2 E$. By (6), (9),
and $a\le f$, we obtain
$$
                   D_5(\mathcal A)\ge 5^{k h_5(t)}B^{-600}.    \tag{12}
$$
For clarity, each power $R^i z^j$ costs at most $B^{5(i+j)}$
from (3) in addition to $p^{ig+jk}$, where $i\le3$, $j\le61$.
An $X$ or $W-1$ loses at most another $B^{50}$ beyond the
indicated powers. The rational coefficients from the certificate,
$C,r$ and the truncations cost less than $B^{150}$ by (3) and
condition 4. These bounds apply term by term at either prime.

At 2 we have
$$
                 Y-r=-2+(W+1)-RzX .
$$
The leading term of (11) is $-2z^f$ if $f<t_-$, and $-2R$
if $f>t_+$. Indeed the other terms have formal weights
$i t+j$ from $R^i z^j$, counting $W+1$ with weight $2t$.
They exceed $h_2(t)$ by at least $1/1000$. Here we use
$J(0)=0$, $b\ge1$ and the separation from $f$.
The leading term has $D_2$ between
$2^{k h_2(t)} B^{-600}$ and $2^{k h_2(t)} B^{600}$.
The loss bound in (12) applies to each remaining term and
$$
             2^{k/1000}> B^{1200}
$$
by $k\ge g/25\ge4\cdot10^6 S$. This proves nonvanishing
and gives $D_2(\mathcal A)\ge2^{k h_2(t)} B^{-600}$.
Since $h_5(t)\ge h_2(t)$ and $5^{100000}>10^{69897}$,
(5) now implies
$$
                     |\mathcal A|\ge B^{-1700}10^{k U(t)}.     \tag{13}
$$

<a id="real"></a>

## 6. The test at infinity

For the same $t$ we claim
$$
 Y= X\left(\lambda+\frac zR+\frac{\mu}{R^2}\right)
                 +\frac{Cw}{R}+\rho,\qquad
                   |\rho|\le B^{50}z/R^2.                     \tag{14}
$$
To see this, put $v=1/R$, $l=X/R$ and $y=Y/R$.
Then (2) gives
$$
        (z l+v y+C v^2)^2=v^4+l^2+y^2 .
$$
As $l$ and $y$ have the same sign, the quadratic formula gives
$$
 y=\frac{v(zl+C v^2)+l\lambda\sqrt{1+\theta}}{1-v^2},
 \qquad
 \theta=\frac{v^2(l^2+2Czl)+v^4(C^2-1)+v^6}{l^2\lambda^2}.
$$
Indeed the term with the square root dominates the first term
of the numerator. We have $z\ge5$, $\lambda>0.9z$,
$B^{-5}<|l|<B^5$ and $|\theta|<B^{20}v^2<1/2$.
Using $|\sqrt{1+\theta}-1-\theta/2|\le\theta^2$ and
$|(1-v^2)^{-1}-1-v^2|\le2v^4$ gives
$$
   |y-l\lambda-vzl-v^2(l\mu+Cw)|\le B^{50}z v^3 .
$$
For example the quadratic remainder in the square root costs
at most $B^{45}z v^4$ before division by $1-v^2$, and the
$v^4,v^6$ terms in $\theta$ together cost at most $B^{16}zv^4$.
This proves (14).

Substitute (14) into (11). The terms with $X$ at powers
$R^2,R,1$ have respective coefficients
$$
            \lambda E+K,\quad \lambda H+zE+J,\quad
                       \lambda F+zH+\mu E .
$$
The other terms at powers $R^2,R$ have coefficients
$$
                   L_2-r E,\qquad L_1-r H+CwE .
$$
By condition 3 the latter two have degrees at most $d_2,d_1$.
All five series of degree at most $d_i$ just displayed have
absolute value at most $B^{150}z^{d_i}$. Indeed their individual
Laurent coefficients are bounded by $B^{100}$ by the binomial
formulas and condition 4, and $1/z\le1/5$.

The terms left over are
$$
\begin{gathered}
 X\left((zF+\mu H)/R+\mu F/R^2\right)
         -r F+Cw(H+F/R)\\
               {}+\rho(F+RH+R^2E).
\end{gathered}
$$
Their sum has absolute value below $B^{200}z^{m+1}$ by (14)
and the bounds on $X/R$ and the coefficients. Since
$G<R<BG$, $Z/2<z<Z$ and $-20\le d_i\le61$, this proves
$$
 |\mathcal A|\le B^{600}\max_{0\le i\le3}G^i Z^{d_i}
           \le B^{600}10^{k(U(t)-1/1000)}.                    \tag{15}
$$
Comparing (13) and (15) forces $k/1000\le2300 S$.
But $k\ge4\cdot10^6 S$, the final contradiction.

Thus (1) holds with no restriction on the factorizations of
the denominators. In particular DD and A1 now both admit
effective bounds in terms of the first two denominator lengths.
For DD use [C03](common.md#c03) and [C11](common.md#c11).
