# A1 and DD with fixed outer denominators

<a id="result"></a>

## 1. Statement

Fix $b_1,b_3$. There are only finitely many lifts in **A1**.
In **DD** there are only finitely many lifts for each upper bound
on $s_3=n_3-m_3$. Both assertions are unconditional and ineffective.
In particular, together with the [first two denominators](a1-two-denominators.md#theorem)
and [last two denominators](common.md#c11) bounds, this gives
finiteness for A1 on fixing any two denominators.
For explicit bounds in both cases see
[the effective argument](outer-effective.md#result). In A1
it suffices to fix any two denominator **lengths** to have
computable bounds for the other four lengths.

We use the gap between the radius and the **middle** fraction.
The other two terms of the denominator word supply a multiplier
which gives this gap a bounded denominator. Its real upper bound
then gains a factor $10^{-(s_2+s_3)}$.

<a id="gap"></a>

## 2. The middle gap

Suppose there are infinitely many distinct lifts as in the statement.
By [C11](common.md#c11) we can take $t=m_2\to\infty$. Write
$$
 B=b_1,\quad c=b_3,\quad T=10^{m_3},\quad \gamma=c/T,\quad
 M=10^t,\quad u=10^{s_3},\quad Z=10^k,\quad k=s_2+s_3\ge1.
$$
Pass to fixed $s_3,a_3$ since $1-m_3\le s_3$ and $s_3$ is bounded
above. Put
$$
 L=BM+\gamma,\qquad \lambda=L/b_2,\qquad F=\lambda+1.
$$
By [C04](common.md#c04), $b_2$ divides
$\operatorname{lcm}(B,c,BMT+c)$. Thus the reduced denominator of
$\lambda$ divides $T\operatorname{lcm}(B,c)$. Since
$B<\lambda\le10B+1$, we may fix $\lambda$ as well.

The word gives
$$
 (L+b_2)\mathcal R=BMZr_1+b_2u r_2+\gamma r_3 .
$$
Here $b_2+\gamma<M$, so $\mathcal R>Zr_1/2\ge5r_1$.
The digit inequalities give $Z/(10u)<r_2<10Z/u$.
Consequently $24\mathcal R^2/25<r_2^2+r_3^2=O(Z^2)$ and
$r_1=O(1)$. We can fix $a_1$.

Set
$$
 \begin{gathered}
 S=r_1^2+r_3^2,\qquad X=L r_2=\lambda a_2,\qquad Y=L\mathcal R,\\
 V=Y-X,\qquad W=Y+X,\qquad C=F-u,\quad D=F+u,\\
 a=\lambda B r_1,\qquad b=\lambda\gamma r_3,\qquad
 e=\gamma/B,\qquad d=CD S B^2 .
 \end{gathered}
$$
The word and sphere become
$$
 FY-uX=aMZ+b,\qquad VW=SL^2,\qquad CW+DV=2(aMZ+b).
 \tag{1}
$$
All of $X,Y,V,W$ have bounded denominators by the first identity
and $X=\lambda a_2$. Moreover
$$
 0<V=\frac{L S}{\mathcal R+r_2}\ll M/Z .
 \tag{2}
$$
Thus $Z\ll M$. The signed square root $J=FX-uY=aMZ+b-DV$
satisfies
$$
 J^2=(aMZ+b)^2-d(M+e)^2
     =\Delta+2(abZ-de)M+(a^2Z^2-d)M^2,\qquad
 \Delta=b^2-de^2 . \tag{3}
$$
In A1, $F^2-u^2>\lambda^2$, so
$\Delta=\gamma^2(\lambda^2r_3^2-(F^2-u^2)S)<0$.

<a id="regular"></a>

## 3. Nonzero constant term

Suppose $\Delta\ne0$. We use the ordinary
[$p$-adic Subspace Theorem](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf)
(Section 1), as in the [fixed-form case here](a1-two-denominators.md#subspace).
For rational vectors of bounded common denominator and height
$O(M^A)$, a product of absolute values of fixed independent
algebraic linear forms at $\infty,2,5$ bounded by $O(M^{-\epsilon})$
puts the vectors in finitely many proper rational subspaces.
Here $A,\epsilon>0$ are fixed and one takes a basis at each place.
One can clear a common denominator and divide out the common
integer content, which can only decrease the product in the latter step.

At $p=2,5$ choose a square root $\rho_p$ of $\Delta$ in
$\overline{\mathbb Q}_p$ with $v_p(J-\rho_p)\ge t-O(1)$,
passing to a subsequence to fix both choices. Indeed
$(J-\rho_p)(J+\rho_p)$ has valuation at least $t-O(1)$ by (3),
and the factors have nonzero constant difference. Squaring the
linear approximation or expanding $(J-\rho_p)^2$ now gives
$$
 v_p\left(J-\rho_p-\frac{abZ-de}{\rho_p}M\right)\ge2t-O(1).
 \tag{4}
$$

Pass to $Z$ constant or $Z\to\infty$. In the latter case use
the vector $(1,M,MZ,V)$, with coordinate forms at infinity.
At each finite place replace the last coordinate form by
the expression in (4), using $J=aMZ+b-DV$. This is a basis
since $D>0$. The products for $M,MZ$ are 1, so by (2) and (4)
the total product is $O(1/(MZ))$. The height is $O(M^2)$.
For constant $Z$ omit $MZ$ throughout and absorb $Z$ into the
coefficients, with the same estimate.

Hence along an infinite subsequence $V$ is a rational linear
combination of the preceding coordinates. Indeed these coordinates
alone admit no fixed nonzero rational relation, by $M\to\infty$
and, when present, $Z\to\infty$.

* If $Z\to\infty$, (2) forces $V$ to be constant. Then (1) gives
  $C\ne0$ and
  $$
   Z=\frac{CSB^2}{2aV}M+\frac{CSB\gamma}{aV}+O(M^{-1}).
  $$
  The ratio $Z/M$ is a power of 10 tending to a nonzero limit,
  so it is eventually constant. The nonzero second term
  contradicts this.
* If $Z$ is fixed, $V$ is affine in $M$ and grows proportionally
  to $M$ by (2) and the digit bounds. Then $W=SL^2/V$ is also
  affine. In fact polynomial division leaves a constant remainder
  divided by $V$, tending to zero and of bounded denominator
  since $W$ and the affine quotient have bounded denominators.
  Thus the two affine factors of $SL^2$ are both proportional to
  $L$. This fixes $r_2=(W-V)/(2L)$, impossible for a reduced
  fraction with $m_2\to\infty$.

<a id="zero"></a>

## 4. Zero constant term

Here $d=(b/e)^2>0$. First take $Z$ fixed. If $aZ=b/e$, (3)
gives $J=0$, and $V=(aMZ+b)/D$ is proportional to $L$,
again fixing $r_2$. Otherwise both $A=a^2 Z^2-d$ and
$P=2(abZ-de)$ are nonzero. Fix $\epsilon=t\bmod 2$ and put
$J_0=J/10^{(t-\epsilon)/2}$. Then
$$
 J_0^2=10^\epsilon(AM+P).
$$
This gives bounded denominator for $J_0$ and $|J_0|\ll M^{1/2}$.
At each of 2 and 5 the same factorization as above gives
$v_p(J_0-\rho_p)\ge t-O(1)$ for a fixed choice, along a
subsequence, of a square root of $10^\epsilon P$. The Subspace
Theorem on $(1,J_0)$, with coordinate forms at infinity and
$(1,J_0-\rho_p)$ at the two finite places, has product
$O(M^{-1/2})$. It makes $J_0$ constant on an infinite subsequence,
contrary to $A\ne0$.

It remains to exclude $Z\to\infty$. From $\Delta=0$,
$$
 \left(\frac{r_1}{r_3}\right)^2
 =\frac{u^2-1-2\lambda}{F^2-u^2}. \tag{5}
$$
For every prime $p\equiv3\bmod4$ we claim $v_p(B)=v_p(c)$.
If unequal, at most two of $B,b_2,c$ attain the maximum depth.
With $q=\operatorname{lcm}(B,b_2,c)$ the integer sphere
[$H^2=\sum_i(qr_i)^2$](common.md#c02) then has one or two
unit coordinates at $p$. Since $-1$ is a nonsquare, $H$ is
a unit. Hence $q\alpha=H\beta$ gives $v_p(\beta)\ge v_p(q)$.
But $BMT+c$ has depth $\min(v_p(B),v_p(c))$, forcing $b_2$
to have this same depth in $\beta=BMT+c+Tb_2$.
Thus $F=\beta/(Tb_2)$ is divisible by $p$. In (5) the numerator
reduces to $u^2+1$ and the denominator to $-u^2$, both units.
This is impossible since the fraction with deeper denominator
among $r_1,r_3$ has strictly smaller valuation by reducedness.

Write $c/B=2^x5^y j$ with $j$ a positive rational unit at 2 and 5.
By the claim all primes in $j$ are $1\bmod4$, so $j\equiv1\bmod4$.
As $t,k\to\infty$, (3) gives
$$
 \frac{J^2}{-2deM}
 =1-\frac{abZ}{de}-\frac{(a^2Z^2-d)M}{2de}\longrightarrow1
 \qquad\text{at both }2,5.
$$
Since $d$ is a square, $-2eM$ must have even 5-adic valuation,
so $y+t-m_3$ is even. Its odd part at 2 must be $1\bmod4$.
Yet this part is $-5^{y+t-m_3}j\equiv-1\bmod4$. This last
contradiction proves the theorem.
