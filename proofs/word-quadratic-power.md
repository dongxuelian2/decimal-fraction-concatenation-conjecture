# A square quadratic in a decimal power with a fixed constant term

<a id="result"></a>

## 1. A uniform effective estimate

Let $M=10^t$, $Z=10^k$ with $t\ge1$, $k\ge0$ integers.
Suppose that $H\ge10^{10}$ is an integer and $P,Q,\delta$ are
integers with
$$
 0<|\delta|\le H,\qquad |P|\le HZ,\qquad |Q|\le HZ^2,\qquad
 N=P^2-\delta Q\ne0 .
$$
If
$$
                  J^2=QM^2+2PM+\delta,\qquad J\in\mathbb Z ,
$$
then
$$
                       \boxed{t<H^{40}(k+1).}                 \tag{1}
$$
In particular $Q=0$ is allowed. The exponent is chosen for
simplicity. This estimate and the
[expansion at infinity](word-square-expansion.md#result)
are used for [the two outer denominators](outer-effective.md#result).
Here and below $\log$ denotes the natural logarithm.

Put
$$
 U=\delta+PM+J\sqrt\delta,\qquad U'=\delta+PM-J\sqrt\delta.
$$
Then
$$
 UU'=NM^2,\qquad U+U'=2(\delta+PM),\qquad
 |U|,|U'|\le6HMZ.                                             \tag{2}
$$
The first identity puts **two** powers of $M$ in a product
in the fixed field $\mathbb Q(\sqrt\delta)$. The trace
determines how to extract both powers. The square case will
use ordinary integers.

<a id="real"></a>

## 2. Approximation at the chosen complex embedding

Put $w=U/M$, $b_\pm=P\pm\sqrt{\delta Q}$. Both $b_\pm$ are
nonzero algebraic integers of absolute value at most $2HZ$
and at least $1/(2HZ)$, since $b_+b_-=N$. We have exactly
$$
                   (w-b_+)(w-b_-)=2\delta w/M\ne0 .
$$
Choose the closer root $b$. Using (2) gives
$$
          0<|w/b-1|\le H^3 Z^2 M^{-1/2}.                     \tag{3}
$$
Indeed the distance before division is at most
$\sqrt{12H^2 Z/M}$. If the upper bound in (3) is at least
$1/2$, (1) follows immediately by taking logs. We may also
suppose $t>\log_2(2H)$.

<a id="generators"></a>

## 3. Small generators in the nonsquare case

Write $h$ for absolute logarithmic height. We use
$h(xy^{\pm1})\le h(x)+h(y)$ and $h(x^j)=|j|h(x)$.
For an algebraic integer, the log of the maximum of 1 and
the absolute values of all its conjugates bounds its height.
We use the ordinary unique ideal factorization in the full
ring of integers of a quadratic field.

Suppose $\delta$ is nonsquare. For each degree-one prime ideal
$\mathfrak p$ above $p=2$ or $5$ there are
$$
 1\le m_p\le H^4,\quad (\pi_p)=\mathfrak p^{m_p},\qquad
                         h(\pi_p)\le H^5 .                   \tag{4}
$$
For $j=0,\ldots,H^4$, consider $a+b\sqrt\delta$ with
$0\le a,b\le\lfloor p^{j/2}\rfloor$. There are more than
$p^j$ such elements, so a nonzero difference $x_j$ belongs to
$\mathfrak p^j$. The integral ideal $(x_j)/\mathfrak p^j$ has
norm at most $1+|\delta|\le2H$. There are fewer than $H^4$
integral ideals of norm at most $4H$. Indeed even among all
sublattices of $\mathbb Z^2$ the count is at most
$\sum_{d\le4H}\sum_{a\mid d}a\le(4H)^3$ by triangular bases.
Two of the ideals coincide, so use $\pi_p=x_j/x_i$ with $j>i$.
Both embeddings of $x_j$ have absolute value at most
$2H p^{j/2}$, proving the height bound on the quotient.

When the field is real, there is a unit $\epsilon$ with
$|\epsilon|>1$ at the chosen embedding and $h(\epsilon)\le H^6$.
To see this take $Y=(4H)^j$, $0\le j\le H^4$. By pigeonholing
the fractional parts of $b\sqrt\delta$ for $0\le b\le Y$,
choose a nonzero $x=a-b\sqrt\delta$ with $|x|\le 1/Y$,
$|b|\le Y$. Its other embedding has absolute value at most
$3HY$, so $|x|\ge1/(3HY)$ by its norm. These intervals
are disjoint for successive $j$. As the principal ideals have
norm at most $3H$, two coincide. The quotient in the order
giving absolute value greater than one is the required unit,
by the same height bound on a quotient. Moreover
$|\epsilon|\ge(1+\sqrt5)/2$ by its integer trace and norm
$\pm1$, so $h(\epsilon)>1/5$.

<a id="factors"></a>

## 4. Removing the large powers at 2 and 5

At each $p=2,5$ put $c_p=v_p(2\delta)<t$. The trace in (2)
has valuation $c_p$. In the nonsquare case the prime must
split. Otherwise the unique prime above $p$ gives equal
valuations to $U,U'$, each at least $t$ when normalized to
give $p$ valuation one, contradicting the trace. In the split
case the two valuations of $U$ are exchanged for $U'$. The
smaller one is $c_p$ and the larger at least $2t-c_p$.
Choose the prime ideal with larger valuation in (4). Put
$$
         l_p=\lfloor(2t-c_p)/m_p\rfloor,\qquad
         U_0=U/(\pi_2^{l_2}\pi_5^{l_5}).
$$
It is integral and
$$
  \log|\operatorname{Norm}(U_0)|
       \le \log(2H^2 Z^2)+\sum_{p=2,5}(c_p+m_p)\log p
       \le H^5+2\log Z .
$$

In the imaginary case take $\eta=U_0$, $j=0$. In the real
case put $\eta=U_0\epsilon^{-j}$ with $1\le|\eta|<|\epsilon|$.
The norm bounds the other absolute value of $\eta$.
Thus in both cases
$$
 \begin{gathered}
 U=\pi_2^{l_2}\pi_5^{l_5}\epsilon^j\eta,\qquad
 0\le l_p\le 2t,\qquad h(\eta)\le H^7(k+1),\\
                      |j|\le H^8(t+k+1).                     \tag{5}
 \end{gathered}
$$
Omit the unit factor when $j=0$. For the last estimate use
$|j|h(\epsilon)\le h(\eta)+h(U_0)$ and
$h(U_0)\le\log(6HMZ)+4tH^5$.

For square $\delta$, $U,U'$ are nonzero integers. For each
$p$ remove $p^{2t-c_p}$ from the member of the pair with the
larger order. This is possible by (2) and the trace as above.
The absolute product left is at most $2H^2 Z^2\prod p^{c_p}$,
so the factor left in $U$ satisfies the same height bound.
This gives (5) with $\pi_p=p$ and $j=0$.

<a id="logarithms"></a>

## 5. The logarithmic lower bound

Use [Matveev, *Izvestiya Mathematics* 64 (2000), Corollary 2.3](https://doi.org/10.1070/IM2000v064n06ABEH000314)
with the weighted parameter (1.3) there. In a field of degree
$D\le4$, for $n\le6$ nonzero logarithms of nonzero algebraic
numbers $\gamma_i$, let $\Lambda=\sum b_i\log\gamma_i\ne0$ with
integer coefficients. Take
$$
 A_i\ge\max(Dh(\gamma_i),|\log\gamma_i|,0.16),\qquad
 B_*=\max(1,\max_i |b_i|A_i/A_n).
$$
The cited estimate gives
$$
       -\log|\Lambda|\le 2^{62}\left(\prod_i A_i\right)
                                           \log(e B_*).
$$
Indeed the constant in (2.6) there is at most $2^{6n+20}$
and $D^2\log(eD)<48$. No independence hypothesis is required.

Apply this to the principal logarithm of
$$
               w/b=\pi_2^{l_2}\pi_5^{l_5}\epsilon^j
                                    10^{-t}(\eta/b).
$$
The field is contained in $\mathbb Q(\sqrt\delta,\sqrt{\delta Q})$.
Take principal logarithms of the factors, with $2\pi i$ for
a factor equal to one. Include an integral multiple of $\log(-1)$
to put the sum in the principal strip. Its coefficient has
absolute value at most $2(1+l_2+l_5+|j|+t+1)$.
Keep $\eta/b$ last with coefficient 1. The logarithm is nonzero
by (3). Admissible parameters in order, including the correction
immediately before the last term, are
$$
             H^6,\ H^6,\ H^7,\ 20,\ 20,\ H^9(k+1).
$$
Indeed $h(b)\le\log(2HZ)$, and a chosen log has absolute value
at most $4h(\gamma_i)+2\pi$ here by the degree bound.
The product is at most $400H^{28}(k+1)$ and
$B_*\le H^{10}(1+t/(k+1))$ by (5).

Now $|\Lambda|\le 2|w/b-1|$. Taking logs in (3) and using
$\log 10>2$, we get, with $x=t/(k+1)$,
$$
 x\le H^{32}\log(eH^{10}(1+x)).
$$
Here $400\cdot 2^{62}<H^3$, and the other terms after
division by $k+1$ are at most $\log 2+3\log H+2\log 10$.
The right side divided by $x$ is decreasing for $x>0$ and
is less than one at $H^{40}$. This proves (1).
