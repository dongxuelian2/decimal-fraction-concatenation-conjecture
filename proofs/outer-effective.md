# DD and A1. An effective bound from the two outer blocks

<a id="result"></a>

## 1. Bounds on the middle denominator length

Put $t=m_2$. Every lift in the indicated branch satisfies
$$
 \boxed{\begin{array}{ll}
    \mathrm{A1}:& t<10^{2000(m_1+m_3)},\\
    \mathrm{DD}:& t<10^{5000(m_1+n_3)} .
 \end{array}}                                                  \tag{1}
$$
The bounds are unconditional. They are very large. Together
with [C11](common.md#c11) and the
[effective prefix bound](a1-effective-signs.md#result) they give
**explicit bounds for all six lengths in A1 upon specifying
any two denominator lengths**. For DD with fixed first and last
denominator lengths, the second bound still requires control
of $n_3$. It gives, for example, $n_3>(\log_{10}t)/5000-m_1$.

The [previous argument](outer-denominators.md#result) used the
Subspace Theorem for fixed $s_3$. We use the same square equation,
together with two estimates in opposite directions. The
[quadratic estimate](word-quadratic-power.md#result) bounds $t$
in terms of $k=s_2+s_3$ by factoring in a field independent of
$10^k$. A [finite expansion](word-square-expansion.md#result)
bounds $k$ in terms of $1+t/k$. The case of zero constant term
has a separate reduction. The [checks](../checks/word/outer_effective.py)
cover the algebra and the finite comparisons.

<a id="square"></a>

## 2. Coefficients and denominators

Use $B=b_1$, $c=b_3$, $x=a_1$, $y=a_2$, $z=a_3$ and write
$$
 \begin{gathered}
 X=10^{m_1+\max(m_3,n_3)}\ge100,\quad
 T=10^{m_3},\quad M=10^t,\quad Z=10^k,\quad u=10^{s_3},\\
 \gamma=c/T,\quad L=BM+\gamma,\quad
 \lambda=L/b_2=p/q,\quad (p,q)=1,\quad F=\lambda+1,\\
 S=r_1^2+r_3^2,\qquad
 a=\lambda x,\quad b=\lambda z/T,\quad e=\gamma/B,\quad
 d=(F^2-u^2)SB^2 .
 \end{gathered}
$$
Here $q$ denotes only the denominator of $\lambda$.
For a rational number let $\mathcal H$ be the maximum of its
absolute numerator and positive denominator in lowest terms.
By [C04](common.md#c04),
$b_2\mid\operatorname{lcm}(B,c,BMT+c)$, so
$q\mid T\operatorname{lcm}(B,c)$.
Also $B<\lambda<10B+1$. It follows that
$$
 q\le X^2,\quad p\le X^3,\quad F<12X,\quad
 \mathcal H(u),\mathcal H(r_3)\le X,\quad \mathcal H(e)\le X^2 .
$$
Indeed $T Bc\le X^2$ and $(10B+1)T Bc\le 11X^2$.

As in [the middle gap](outer-denominators.md#gap),
$\mathcal R>Zr_1/2\ge5r_1$ and $Z/(10u)<r_2<10Z/u$.
Hence $\mathcal R<2(r_2+r_3)$ and
$r_1<40(1/u+u/Z)\le80X$. Thus $x<X^3$, $S<X^7$ and
$\mathcal H(S)\le X^9$ by adding the two squares.
In particular $\mathcal H(a)\le X^6$, $\mathcal H(b)\le X^4$.

Set $Y=L\mathcal R$, $Y_2=Lr_2=\lambda y$,
$V=Y-Y_2$, $W=Y+Y_2$. The word and sphere give
$$
 FY-uY_2=aMZ+b,\qquad VW=SL^2,\qquad
 (FY_2-uY)^2=(aMZ+b)^2-d(M+e)^2 .                            \tag{2}
$$
Let $w$ be the reduced denominator of $u$. The denominators of
$V,W$ divide $qTw(p+q)\le X^8$ by the first equation. In particular
$$
 X^{-8}\le V=\frac{SL}{\mathcal R+r_2}<X^{10}M/Z,
               \qquad Z<X^{18}M .                            \tag{3}
$$

Use the integer multiplier $\Theta=qwBcT\le X^5$ and set
$$
 \begin{gathered}
 A=\Theta a,\quad C=\Theta b,\quad D=\Theta^2 d,\quad
 R=De,\quad S_0=De^2,\quad \delta=C^2-S_0,\\
 P=ACZ-R,\quad Q=A^2 Z^2-D,\quad J=\Theta(FY_2-uY).
 \end{gathered}
$$
Here $A,C$ are positive integers. The number $D/(BT)^2$
is integral since $q^2w^2(F^2-u^2)$ and $B^2c^2 S$ are
integral. Hence also $D,R,S_0$ are integral. By (2),
$$
 J^2=Q M^2+2P M+\delta,\qquad
              P^2-\delta Q=D(AeZ-C)^2 .                      \tag{4}
$$
This proves that $J$ is integral as well.

Throughout take $H=X^{24}$. We have
$$
 \max(A^2,C^2,|D|,|R|,|S_0|)\le H/2,\qquad
 |\delta|\le H,\quad |P|\le HZ,\quad |Q|\le HZ^2 .            \tag{5}
$$
Indeed $A\le X^{11}$, $C\le X^9$, $|D|\le145X^{21}$ and
$0<e<1$. By (3), $Z\le HM$.

<a id="degenerate"></a>

## 3. Vanishing of the product in (4)

If $AeZ=C$ then $(aMZ+b)/L=b/\gamma$. Dividing the first
equation of (2) by $L$ gives
$$
           F^2(S+r_2^2)=(u r_2+b/\gamma)^2 .
$$
This is a nonzero polynomial in $r_2$, since its linear
coefficient is nonzero. The heights of the three coefficients
are each below $X^{30}$. Indeed $\mathcal H(F)\le X^4$,
$\mathcal H(b/\gamma)\le X^5$, and for two rationals of
heights $h_1,h_2$ their sum has height at most $2h_1h_2$.
Clearing the denominators gives a leading coefficient below
$X^{90}$ in absolute value. By reducedness $b_2<X^{90}$.

If $D=0$ and $AeZ\ne C$ then $F=u$ and
$FV=aMZ+b$. Since $a\ge1$, (3) gives $Z^2<X^{14}$.
Put $G=AZ\le X^{18}$ and $K=\Theta FSB^2$.
Using $W=SL^2/V$ and polynomial division,
$$
 G^2 W=K\left(GM+2Ge-C+\frac{(Ge-C)^2}{GM+C}\right).
$$
Here $\mathcal H(K)\le X^{20}$. The left side has denominator
at most $X^8$ and the polynomial part on the right has
denominator at most $X^{22}$. The positive remainder is
therefore at least $X^{-30}$ and is less than $X^{58}/M$.
Thus $M<X^{88}$. Both cases suffice for (1).

<a id="nonzero"></a>

## 4. Nonzero constant term

Now $D(AeZ-C)^2\ne0$. If $\delta\ne0$, (4) and (5) allow
the [quadratic estimate](word-quadratic-power.md#result), so
$$
                  t<H^{40}(k+1).
$$
The [expansion](word-square-expansion.md#result) applies with
$B$ there replaced by $C$ here, since $DR\ne0$. It gives
$$
 k\le40(j+2)\log_{10}H,\qquad j=\lfloor(t+k)/(2k)\rfloor .
$$
As $k\ge1$, $j+2\le H^{40}+3$, so $k<H^{41}$. This proves
$t<H^{82}=X^{1968}$.

For **all A1** the constant term is negative. In fact
$$
 \delta=\Theta^2\gamma^2
         \big(\lambda^2 r_3^2-(F^2-u^2)S\big)<0
$$
since $u\le1$ and $F^2-u^2>\lambda^2$. Thus the A1 bound in
(1) is proved.

<a id="zero"></a>

## 5. Zero constant term in DD

Here $D=(C/e)^2$ is a nonzero square and $AeZ\ne C$ implies
both $P,Q\ne0$. We first justify the finite form of the
[dyadic sign argument](outer-denominators.md#zero).

In this case
$$
       (r_1/r_3)^2=\frac{u^2-1-2\lambda}{F^2-u^2} .            \tag{6}
$$
For any prime $\pi\equiv3\bmod4$ the depths of $B,c$ must
agree. If they differed, the maximum depth in the denominator
triple would occur at just one or two indices. On the
[integer sphere](common.md#c02) the radius would then be a
unit at $\pi$, since $-1$ is nonsquare. Thus the denominator
word would have at least the maximum depth. But $BMT+c$
would have the smaller depth of $B,c$, forcing $Tb_2$ to have
that same depth and $F=(BMT+c+Tb_2)/(Tb_2)$ to vanish modulo
$\pi$. The right side of (6) would be a unit, since numerator
and denominator reduce to $u^2+1$ and $-u^2$, respectively.
The left side cannot be a unit by reducedness at the deeper
outer denominator.

Consequently the odd part of $c/B$ is $1\bmod4$, since all
its odd primes are $1\bmod4$. The odd part of $-2eM$ is
$-1\bmod4$. If $t,k\ge\log_2 H+4$, then
$$
         \frac{J^2}{-2 R M}
           = 1-\frac{ACZ}{R}-\frac{Q M}{2R}
                     \equiv 1 \pmod 8
$$
in the dyadic integers, by $|R|\le H$. This would make the
odd part of $J^2$ equal to $-1\bmod4$ since $R=De$ and
$D$ is a square. Thus either $t$ is already bounded by
$\log_2 H+4$, or $k<4\log_{10}H$.

In the latter case $Z<H^4$. Write $t=2i+\epsilon$ with
$\epsilon=0,1$. From $M\mid J^2$ we have $10^i\mid J$.
Use the square
$$
             (2J/10^i)^2=8\cdot10^\epsilon P+
                                      4\cdot10^\epsilon Q M .
$$
The [quadratic estimate](word-quadratic-power.md#result) now
applies with height parameter $H^5$, power $Z^2$, constant
term $8\cdot10^\epsilon P$, middle coefficient
$2\cdot10^\epsilon Q$ and leading coefficient zero.
For the constant term note more precisely that
$k<\log_2 H+4<3.5\log_{10} H$ since $H\ge10^{48}$.
Thus $8\cdot10^\epsilon |P|<80H^{4.5}<H^5$.
The required product is nonzero because $Q\ne0$.
We get $t<H^{200}(2k+1)<H^{201}=X^{4824}$, proving (1).
