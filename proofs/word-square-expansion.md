# A finite expansion at the middle power

<a id="result"></a>

## 1. A second bound for the square equation

Let $M=10^t$, $Z=10^k$ with $t,k\ge1$ integers. Take an integer
$H\ge10^{10}$ and integers $A,B>0$, $D,R,S$ with $DR\ne0$.
Suppose
$$
 \begin{gathered}
 Z\le HM,\qquad \max(A^2,B^2,|D|,|R|,|S|)\le H,\\
 J^2=(A^2 Z^2-D)M^2+2(AB Z-R)M+B^2-S,\qquad J\in\mathbb Z .
 \end{gathered}                                               \tag{1}
$$
Then, putting $j=\lfloor(t+k)/(2k)\rfloor$,
$$
                      \boxed{k\le40(j+2)\log_{10}H .}         \tag{2}
$$
The proof keeps the first term after the last integral power
of ten. That term may cancel the term of order $1/Z$. In this
case the coefficient of $1/Z^2$ is nonzero.

For the [application to DD and A1](outer-effective.md#result)
we combine (2) with the [estimate using the two primes](word-quadratic-power.md#result).
Here no hypothesis on $B^2-S$ is needed.

<a id="series"></a>

## 2. The terms of the expansion

Let $P=H^{4(j+2)}$ and suppose $Z>P^{10}$. We may take
$J\ge0$. Write
$$
 q=A^2Z^2-D,\quad p=ABZ-R,\quad
 L=\frac{Z^{2j+1}}{M}.
$$
Here $1<L\le Z^2$ and $L$ is an integral power of ten.
If $j=0$ we also have $L=Z/M\le H$.
Use
$$
 c_\nu=A\binom{1/2}{\nu}(-D/A^2)^\nu,\qquad
 u_1=R/A,\qquad u_2=BD/(2A^2).
$$
Define the rational number
$$
 T=J-AMZ-B-\sum_{\nu=1}^j c_\nu M/Z^{2\nu-1}.
$$
The denominator of $T$ divides $(4A^2)^j$. Indeed $M/Z^{2\nu-1}$
is an integer for $\nu\le j$, and
$4^\nu\binom{1/2}{\nu}$ is an integer by the formula with
twice the signed Catalan number of index $\nu-1$.
Thus $T$ has denominator at most $P$. Each of $c=c_{j+1}$,
$u_1,u_2$ is nonzero with absolute numerator and positive
denominator at most $P$. For $c$ this follows from the same
denominator formula and $|c_\nu|\le H^{\nu+1}$.

We have
$$
 \begin{aligned}
  T &= c/L-u_1/Z+u_2/Z^2+E,\\
  |E|&\le P\big(Z^{-3}+(MZ)^{-1}+(LZ^2)^{-1}\big).            \tag{3}
 \end{aligned}
$$
For details, $q\ge Z^2/2$, $|p|\le 2HZ$ and
$M\sqrt q+p/\sqrt q\ge MZ/3$. Subtracting squares using (1)
shows that
$$
 \left|J-M\sqrt q-p/\sqrt q\right|
 \le 3(|B^2-S|+p^2/q)/(MZ)\le 40H^2/(MZ).
$$
Expand $M\sqrt q$ through $\nu=j+1$. The omitted terms have
sum in absolute value at most $2H^{j+3}/(LZ^2)$ by the bound
on $c_\nu$. Also
$$
       \frac{p}{\sqrt q}=(B-u_1/Z)
                   \left(1-\frac{D}{A^2 Z^2}\right)^{-1/2}.
$$
The constant and linear terms of the last binomial series
give $B-u_1/Z+u_2/Z^2$ up to a term of magnitude at most
$H^2/Z^3$. Since the binomial coefficients have absolute
value at most one and $H/Z^2<1/2$, the remaining tail has
magnitude at most $4H^3/Z^4$. These estimates give (3).

<a id="cancel"></a>

## 3. The possible cancellation

From $Z\le HM$ it follows that $|E|\le3P^2/Z^2$.

* If $L\le P^3$, the number $T-c/L$ has denominator at most
  $P^5$. By (3) it is nonzero, since $|u_1|\ge1/P$ and
  $4P^2/Z^2<1/(PZ)$. But its absolute value is at most
  $2P/Z<P^{-5}$, impossible.
* If $L>P^3$, (3) gives $|T|<1/P$ and hence $T=0$.
  We obtain $|cZ/L-u_1|\le4P^2/Z$. In particular
  $1/(2P^2)\le Z/L\le 2P^2$. The ratio is a power of ten,
  so its reduced numerator and denominator are at most $2P^2$.
  Thus $cZ/L-u_1$ has denominator at most $2P^4$ and must
  vanish. Here $j\ge1$ by the bound on $L$ at $j=0$.
  Consequently $M=Z^{2j+1}/L\ge Z^2/(2P^2)$. Returning to
  (3) gives $|E|\le5P^3/Z^3<1/(PZ^2)$. This contradicts
  $|u_2|\ge1/P$ after the cancellation.

Both alternatives are impossible, proving (2).
