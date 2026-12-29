# DD. Excluding the unpaired crossing at height one

<a id="result"></a>

## 1. Statement

In the [polynomial system](dd-moving-crossings.md#data)
assume $q_I>q_A$ and $h=1$. Then **the second crossing must
be paired**. By [the list](dd-moving-list.md#result) and
[the endpoint exclusion](dd-moving-endpoint.md#result),
$
          \boxed{\qquad s_3=3,\qquad
                       \kappa\in\{1/20,1/44\} .\qquad}
$
For sequences this retains the
[height and algebraicity hypotheses](dd-moving-crossings.md#result).
We work directly with polynomial identities.
The [intermediate weight](dd-moving-intermediate.md#result) and
[final comparison](dd-moving-final-pair.md#result) exclude
the two paired possibilities as well.

Suppose to the contrary that we are in the
[unpaired case](dd-moving-unpaired.md#result). Keep the notation
$$
 J=2n,\quad d=3n+k_0,\quad m=n-k_0,\quad 0<k_0<n,\qquad
 t=2n\theta_\alpha,\quad 2n\theta_\sigma=t-1 .
$$
Here $t$ is odd. Let $P,Q$ be the
[two factors of the second quotient](dd-moving-unpaired.md#two)
and $P_0,P_0+x^n$ their reductions at $\sigma$, with $P_0(0)=1$
and $\deg P_0=k_0$. We prove
$$
 \boxed{\begin{gathered}
      t\equiv3\bmod4,\qquad n\ \text{even},\qquad
      \operatorname{ord}_0(P_0+1)>n/2,\\
      v_2([x^{n/2}]\, (Q-P))=1/2,\qquad
      x=2^{-\theta_\sigma}s .
 \end{gathered}}                                                 \tag{1}
$$
In particular $\kappa=m/d<1/7$. The strict gap in $P_0$
applies also when the binomial and its quotient have
[the required overlap](dd-moving-unpaired.md#result).
[Section 5](#power) will use the gap to contradict the
period and squaring rules for the power sums of the roots.

Put $b=2^{v_2(n)}$. All indices in $P_0$ are multiples of $b$
because their products with $\theta_\sigma=(t-1)/(2n)$
are integral. Thus $b\mid k_0$, and in fact $k_0/b$ is odd.
Otherwise after removing the common $b$-th power, the exponent
$((5+2\epsilon)n+k_0)/b$ in the
[binomial condition](dd-moving-list.md#unpaired) would be odd.
The binomial would be squarefree, contrary to overlap, which
is preserved under taking common square roots.
Here $\epsilon=0,1$ according as $\deg X=0,2n$.
In particular $2b\mid m$.

<a id="sign"></a>

## 2. The word to one extra digit at the first crossing

Use the variable $z=2^{-\theta_\alpha}s$, so
$x=2^{1/(2n)}z$, and use the Gauss valuation $v=\nu_\alpha$
in $z$. Write
$$
 \begin{gathered}
 A_*=\delta D,\qquad C=(1+TA)/Y,\quad Y=P Q,\qquad
 W=Q-P,\quad U=W/\sqrt2,\\
 a=[z^J] A_*,\qquad u=[z^n]U .
 \end{gathered}
$$
Both $a,u$ are rational dyadic units by the
[reductions at $\sigma$](dd-moving-unpaired.md#two),
since $J\theta_\sigma,n\theta_\sigma$ are integral.
Also $a\equiv-1\bmod4$ by
[the norm of $D$](dd-moving-endpoint.md#finish). Indeed
$a=2\delta\,[s^J]D\cdot 2^{J\theta_\sigma}$, and the odd part
of the leading coefficient of $D$ is 1 modulo 4.
The [bound at zero](dd-moving-cubic.md#sum)
gives $\delta/2\equiv-1\bmod4$.

We have $\bar A_*=z^J$, $\bar Y=\bar P=\bar Q=1$.
By [the sign formula](dd-moving-unpaired.md#two)
$$
 R=Y(N-G)=P^2(c+\rho),\qquad R'=Y(N+G)=Q^2(1+F^2)/(c+\rho),
 \qquad v(\rho)>1
$$
with $c$ an odd rational unit. Now $N-1-G$ has weight $1/2$
and its square divided by 2 reduces to $z^J$ by the
[first indices](dd-moving-indices.md#result) and
[the sphere](dd-moving-crossings.md#degree). Since
$$
          N-1-G=-W/Q+(c-1+\rho)P/Q ,
$$
we obtain $\bar U=z^n$. The bound on $\rho$ for this use
is at $\alpha$, before the expansion at infinity at $\sigma$.

Use [the word in the two signs](dd-moving-unpaired.md#precision),
multiplying by $c/4$. We need
$$
 \begin{aligned}
       c(R+R')/2&\equiv Y+U^2,\\
       c(R'-R)/2&\equiv U^2+P W
 \end{aligned}                                                  \tag{2}
$$
modulo terms of weight **strictly greater** than one.
Indeed $v(F)=\ell+1\ge3$, $c^2\equiv1\bmod8$, and
$Q^2-P^2=W^2+2PW$ has weight 1. In each sum or difference
the multiplier of $\rho$ before division by 2 has weight
at least one, since $cP^2\pm Q^2/c$ does. All higher powers
of $\rho$ have weight greater than two. This proves (2).

At $\alpha$, the weight of $TA$ is
$(d+J+2n\epsilon)/(2n)>1$, by its zero weight at $\sigma$
and the root locations in [the unpaired case](dd-moving-list.md#unpaired).
Thus $C$ can be replaced by $1/Y$ to this precision.
In the resulting equation every term is regular at zero
with integral series coefficients. Indeed $Y(0)=1$,
$A_*,U,P,Q$ are integral and $TL f$ is integral here.
For the term $Z A_* (U^2+P W)$ only degree $2J$ can matter
as $v_2(Z)\ge1$. The polynomial $TL f$ starts at $2J$.
We obtain
$$
                (A_*+1/Y)(Y+U^2)\equiv c                      \tag{3}
$$
in degrees **below** $2J$, still discarding weights greater
than one. The regular expression after (2) allows coefficient
comparison even though the proper fractions in $\rho$ may
have poles in the disc.

<a id="degree"></a>

## 3. The degree comparison

Set
$$
 A_*=a z^J+D_1,\qquad U^2=u^2 z^J+S,\qquad
          Y=1+y,\qquad T_1=D_1+S .
$$
Here $D_1,S$ have degrees less than $J$ and all deviations
have positive weight. Also $y(0)=S(0)=0$. Expanding (3) gives
$$
 (1+z^J+y+S)T_1\equiv
       (c-1)-(a+u^2)z^J+S^2-U^2 y^2/Y .                       \tag{4}
$$
For detail, use $1/Y=1-y+y^2/Y$ and $D_1 S=T_1 S-S^2$.
In terms multiplied by a deviation, $a,u^2$ can be replaced
by 1 and signs interchanged, since every such change gains
at least one extra unit of weight.

Put $r=\min(1/2,v(S),v(y))$. For a polynomial of weight
at least $q$ denote by a subscript $[q]$ its reduction after
division by $2^q$. Since the multiplier of $T_1$ in (4)
has constant term 1, $v(T_1)\ge2r$ by formal division.
The following support facts hold for $0<r\le1/2$.

* The terms of $S_{[r]}$ come only from squares of the
  terms of $U$ of degree less than $n$. All mixed terms have
  weight greater than one. Its degree is less than $J$.
* In $y=P^2-1+P W$, the mixed terms of the square have
  weight greater than one. The product $P W$ contributes
  only for $r=1/2$ and then only $z^n$. The remaining terms
  of $y_{[r]}$ are squares from $P-1$. A term of degree $i$
  in $P$ has weight at least $i/(2n)$ since $P$ is integral at
  $\sigma$. Thus $\deg y_{[r]}\le n$, with strict inequality
  for $r<1/2$.
* No two terms of the same weight in $S,y$ arising from
  those squares can have degrees differing by $n$.
  In fact a coefficient at degree $j$ has valuation in
  $j\theta_\alpha+\mathbb Z$ in either polynomial, and
  $n\theta_\alpha=t/2$ is not integral. Nor can two squares,
  one from $S$ and one from $y$, have the same weight at
  the **same** degree $2i$. After subtracting
  $2i\theta_\alpha$ their valuations are odd and even
  respectively, since $U^2=W^2/2$ and $P,W$ have rational
  coefficients in the original variable $s$.

If $r<1/2$, division of (4) by $2^{2r}$ and reduction give
the polynomial identity
$$
        (1+z^J)(T_1)_{[2r]}=S_{[r]}^2+z^J y_{[r]}^2 .          \tag{5}
$$
Both sides have degree strictly below $2J$, so no truncation
is needed here. It follows that $1+z^n$ divides
$S_{[r]}+z^n y_{[r]}$. By the last support fact the nonzero
terms of $S_{[r]}$ and $y_{[r]}$ have distinct exponents
modulo $n$, across both polynomials. This is impossible as
at least one term occurs. Thus $r=1/2$.

<a id="half"></a>

## 4. The term at degree $n$

Divide (4) by 2 and reduce. Here $(a+u^2)/2$ reduces to
zero. The constant term of $T_1/2$ is $\delta/2$, reducing
to 1. Comparing degree $J$, using $\deg T_1<J$, gives
$$
                       [z^n]S_{[1/2]}=1 .                     \tag{6}
$$
Consequently $n$ is even and the coefficient at $n/2$
in $W$ has weight $3/4$ at $\alpha$. Subtracting
$(n/2)\theta_\alpha=t/4$ gives an integer, so
$t\equiv3\bmod4$. Going to $\sigma$ subtracts $1/4$
and gives weight $1/2$ there.

In $y_{[1/2]}$, the term $z^n$ from $P W$ cannot be
cancelled by a square, since $t/4$ is not $1/4$ modulo 1.
The constant coefficient in (4) gives $(c-1)/2$ reducing
to 1. With $S'=S_{[1/2]}+z^n$, $y'=y_{[1/2]}+z^n$, the
remaining terms of (4) now give
$$
       (1+z^J)((T_1)_{[1]}+1)=(S')^2+z^J(y')^2 .
$$
The omitted term $z^{2J}$ from $z^J y_{[1/2]}^2$ is precisely
the one outside the comparison. The same support argument as
in (5) gives $S'=y'=0$. In particular $v(P-1)>1/4$, since
no nonconstant square term of $P$ survives through weight
$1/2$. An index $i>0$ in $P_0$ contributes at weight
$i/(2n)$ in $P$. Therefore $i>n/2$, proving (1).

<a id="power"></a>

## 5. The incompatible power sums

Remove the common $b$-th power in the binomial divisibility.
Write $N=n/b$, $K=k_0/b$, $m'=N-K$, $P_0=p^b$. Then $N,K$
are odd, $0<m'<N/2$ is even, and
$$
  B=p(p+x^N)\mid1+x^L,\qquad
  L=(6+2\epsilon)N-m',\qquad
  p(0)=1,\quad\operatorname{ord}_0(p+1)>N/2 .                 \tag{7}
$$
Work in the algebraic closure of $\mathbb F_2$ and write
$B=\prod_i(1-\gamma_i x)$, keeping multiplicities.
Each $\gamma_i^{L/2}=1$, since $L$ is even. Thus
$$
       s_j=\sum_i\gamma_i^j,\qquad
       s_{j+L/2}=s_j,\qquad s_{2j}=s_j^2 .
$$
The logarithmic derivative gives
$$
 \sum_{j\ge1}s_j x^j
     =\frac{xB'}B=\frac{x^N(p+xp')}{p^2+x^N p}
                  \equiv x^N\pmod{x^{N+\lfloor N/2\rfloor+1}} .
$$
Indeed $N$ is odd and $p$ has no terms of degrees 1 through
$\lfloor N/2\rfloor$. So $s_N=s_{4N}=1$.
But for $\epsilon=0,1$ respectively we have
$$
         4N-L/2=N+m'/2\quad\text{or}\quad m'/2 .
$$
Both are in the displayed range and different from $N$, with
strictly positive indices. Thus $s_{4N}=0$, a contradiction.
This excludes the unpaired crossing in every degree.

The [finite checks](../checks/dd/half_degree.py) include the
word expansion, the support restrictions and the power sum
contradiction, with controls for the gap hypothesis.
