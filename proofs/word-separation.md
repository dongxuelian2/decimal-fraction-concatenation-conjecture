# DD and A1. Separation for every denominator triple

<a id="result"></a>

## 1. Statement

This proof is unconditional. Fix the denominators $b=(B,b_2,c)$
and all six lengths. Put
$$
 M=m_1+m_2+m_3,\quad S=m_1+m_2,\quad
 K_0=s_2+s_3\ge1,\quad R_0=\max(s_2,s_3).
$$
The number of distinct projective numerator points
$[a_1:a_2:a_3]$ of lifts is at most
$$
                   \boxed{10^{o(M)}} . \tag{1}
$$
This is uniform in the denominators and the lengths. One
can also sum over numerator lengths by [C11](common.md#c11).
Identifying proportional numerators in (1) is essential to
the argument.

For a search that obtains the possible line from a short lattice
vector, see [the line test](word-line-search.md#result). Its
[decimal filter](word-line-search.md#filter) extends the estimate
below to prescribed inputs without requiring a known lift.
For counts summed over all denominators at a given $M$ see
[the integral gap count](word-gap-count.md#result).

There is a separation statement behind the count. In the
notation of [the inverse form](word-spacing.md#spacing) put
$$
 X=(P,V,1)^{\mathsf T},\quad t_i=b_i X_i,\quad
 Q=XX^{\mathsf T}/\beta^2-\operatorname{diag}(b_i^{-2}),\quad
 \Delta=\sum_i t_i^2-\beta^2,\quad
 \mathcal A=\gcd_{i,j}|(\Delta Q^{-1})_{ij}|.
$$
Here $P=10^{n_2+n_3},V=10^{n_3}$ and $\beta=TB+Ub_2+c$
with $T=10^{m_2+m_3}, U=10^{m_3}$. For some absolute
$\delta>0$, whenever a lift exists and $M$ is sufficiently large,
$$
           \boxed{\sqrt{\mathcal A}\le 10^{M+R_0-\delta M}.}
           \tag{2}
$$
Consequently two different directions must disagree on
local congruence choices of [total weight at least
$\delta M$](#directions). The cutoff is ineffective.

We prove (2) by looking at a **single** integral zero of
the conic. Its gradient is bounded at the decimal primes
by an identity among two-row minors. This lets us use
the numerical part of the [curve proof](word-curve.md#numerical)
even when no curve or height conjecture is given.

<a id="minors"></a>

## 2. From the adjugate to local bounds

If (2) fails, take a sequence with $M\to\infty$ and
$\log_{10}\sqrt{\mathcal A}\ge M+R_0-o(M)$.
We use the [unconditional length bounds](word-conic.md#result)
for DD and A1, so $M\ll S$ and every length is $O(S)$.
Use the normalized lengths and prime orders of
[the numerical lemma](word-curve.md#numerical), passing
to convergent subsequences for the finite list of quantities.
In particular $(l_1,l_2,l_3)=(r,s,m)$ are the limits of
$m_i/S$, $\rho=\lim R_0/S$, $n=\lim n_3/S$,
$k=\lim K_0/S$, $d=n-m$, and
$$
 (a,b_*,c_*)=(\nu_p(B),\nu_p(b_2),\nu_p(c)),
 \qquad \nu_p(u)=\lim v_p(u)/S.
$$
An overline averages over $p=2,5$ with weights $\log_{10}p$,
so $E_i=\overline{\nu_p(b_i)}$. Let $A$ be the limiting
normalized log of the common denominator factor
$\gcd(B,b_2,c)^{(10)}$ outside $2,5$, with the superscript
denoting the part coprime to 10. Put
$$
                h=\tfrac12\nu_p(\mathcal A).
$$
By [the outside content bound](word-spacing.md#spacing)
we have
$$
       2A+\bar h\ge 1+m+\rho .
       \tag{3}
$$
Since $A+E_i\le l_i$, this implies (8) of the numerical
lemma for each pair.

Write $N_q=\beta^2Q$, $u=(a_1,a_2,a_3)^{\mathsf T}$
and $R_i=(N_q u)_i$. If $\mu_p$ is the least valuation
of a two-row minor of $N_q$, then
$$
       \frac{\mu_p}{2S}\longrightarrow h-a-b_*-c_*+\nu_p(\beta).
$$
Indeed $\operatorname{adj}(N_q)=
\beta^2\Delta Q^{-1}/(B b_2 c)^2$.
The diagonal and mixed entries immediately give the first
two bounds of [formula (6)](word-curve.md#cost). For the
third bound needed in the numerical lemma, use
$$
       R_i^2=\sum_{j,\ell}
          ((N_q)_{ij}(N_q)_{i\ell}-(N_q)_{ii}(N_q)_{j\ell})
                      u_j u_\ell .
$$
This is just $u^{\mathsf T}N_q u=0$. Each coefficient is
a signed minor or zero. Since $u$ is integral we have
$2v_p(R_i)\ge\mu_p$, including at 2. This gives exactly
the weaker gradient inequality in that lemma.

### Paying for a cancellation in the prefix

Put $M_2=10^{m_2}$ and
$$
      \epsilon_p=\nu_p(M_2 B+b_2)-\min(s+a,b_*).
$$
We claim
$$
                 \bar\epsilon\le 1-E_1-E_2-2A. \tag{4}
$$
Apply the ordinary [nonarchimedean Subspace Theorem](outer-denominators.md#regular)
to the two integers $M_2 B/C_0,b_2/C_0$, with
$C_0=\gcd(B,b_2,c)^{(10)}$. Use coordinate forms at infinity
and at each decimal prime replace a coordinate of largest
absolute value there by the sum. There are finitely many
such choices. The logarithm of the product of the six absolute
values divided by $S\log 10$ tends to
$1-E_1-E_2-2A-\bar\epsilon$. A negative limit gives a fixed
ratio on a subsequence, since the heights are $O(S)$
logarithmically. A fixed positive ratio gives $\bar\epsilon=0$,
a contradiction.

Combining (3) and (4) yields
$\bar h-E_1-E_2-\bar\epsilon\ge m+\rho$, which is (12)
of the numerical lemma. The length comparison (2) there
holds by the digit intervals. We have now verified every
hypothesis of its **numerical implication**, independently
of (V). It follows that
$$
             E_3=m,\qquad \bar h=m+\rho+E_1+E_2 .
$$
Thus $A=0$ and (3) forces $E_1=r,E_2=s$ as well.

<a id="equality"></a>

## 3. Excluding equality

The prime-to-10 parts of all three integers $b_i$ now have
logarithmic size $o(S)$. We give the elementary Subspace
Theorem consequence used at this point.

Suppose a fixed list of nonzero integers of height $O(S)$
has prime-to-10 parts of logarithmic size $o(S)$. In a sum
of these integers with fixed rational coefficients, group
terms whose ratios have height $o(S)$, deleting groups
whose sum vanishes. Pass to subsequences so the heights of
all ratios divided by $S$ have limits, and all zero decisions
are fixed. At each of $2,5$ a nonempty remaining sum has
the minimum normalized valuation of the remaining terms.

In fact each nonzero group sum differs from one term by
a multiplicative factor of small height. Clear a fixed
common denominator. No two resulting group sums have a
ratio of small height. Such integers admit no fixed linear
dependence on an infinite subsequence. Otherwise choose one
involving the fewest terms. Two terms are impossible. With
at least three, absorb the coefficients and use all but the
last term as a vector. At each place $\infty,2,5$ replace
a largest absolute coordinate by the sum of the coordinates.
The product of the coordinate absolute values before these
replacements is $10^{o(S)}$. The product is multiplied by
$$
              \prod_{v=\infty,2,5}
                    \frac{|u_{\rm last}|_v}{\max_{i\ne{\rm last}}|u_i|_v}.
$$
The numerator product is $10^{o(S)}$, and the denominator
product is exponentially large. Indeed it dominates the
corresponding product of maxima for any pair, which is at
least the multiplicative height of their ratio since all
outside absolute values are at most 1. The Subspace Theorem
gives a shorter dependence. Finally if the full sum has
excess normalized valuation at one place, apply the same
replacement just there to the vector of all group sums.
The resulting dependence is impossible. This proves the
consequence.

Apply it to the expanded expressions
$$
 \begin{aligned}
    F_0&=(TB+Ub_2)(TB+Ub_2+2c),\\
    H_1&=F_0-V^2 b_2^2,\qquad H_2=F_0-P^2 B^2 .
 \end{aligned}
$$
In $H_2$ the term $2Ub_2c$ survives, since the only negative
term has strictly greater real size exponent. If $s+2d\ne0$
it also survives in $H_1$, by comparing $s+2m$ with $2s+2n$.
The first two diagonal bounds of the adjugate therefore give
$$
     \bar h\le \min(r,s)+\tfrac12(m+s+m)
             \le m+3/4 .
$$
If $s+2d=0$ and $s>0$, the term $U^2 b_2^2$ survives in
$H_1$. Hence $\bar h\le r+m+s=1+m$ whereas $\rho\ge s/2$.
Finally if $s=d=0$ the $H_2$ bound alone gives $\bar h\le m$.
All cases contradict (3), proving (2).

<a id="directions"></a>

## 4. Local choices separating any two directions

First we bound the pairing at the real place. Write
$w,w'$ for two positive unit vectors of fractions divided
by their respective radii $\mathcal R,\mathcal R'$.
Put $\zeta=|s_2-s_3|$, let $\ell$ be the index of the
larger of $s_2,s_3$, and let $i$ be the other index.
Then $\mathcal R,\mathcal R'\asymp10^{R_0}$ by the
[carrier estimate](word-conic.md#result), and
$w_i,w'_i\ll10^{-\zeta}$. We have
$$
         \|w-w'\|\ll\frac{\sqrt\Delta}{t_1}10^{-\zeta}. \tag{5}
$$
For bounded $\zeta$ this follows from $\Delta\ge0.96t_1^2$.
For large $\zeta$ we have $w_\ell,w'_\ell>0.9$ and
$w_1,w'_1<1/5$. Also $t_\ell/t_1\le1/10$.
For $\ell=2$ this uses $t_2/t_1=b_2/(10^{n_2}B)$ and
$s_2\ge1$. For $\ell=3$ it uses $c<10^{m_3}$.
Writing $e_j=|w_j-w'_j|$, the sphere and the common plane give
$$
       e_\ell\le \tfrac14 e_1+2e_i,\qquad
       e_1\le\tfrac1{10}e_\ell+(t_i/t_1)e_i.
$$
Since $t_i\ll\sqrt\Delta$, this proves (5), including when
the second word term is larger than the first.

For distinct directions the [chord identity](word-spacing.md#spacing)
and $K_0+\zeta=2R_0$ now give
$$
    0<\frac{u^{\mathsf T}Q u'}{\Delta}
       \ll \frac{10^{2R_0-2\zeta}}{t_1^2}
       \ll 10^{-2(M+R_0)} . \tag{6}
$$
Take at each prime the classes in the
[local spacing proof](word-spacing.md#spacing).
Let $\alpha_p\le\beta_p\le\gamma_p$ be the three elementary
divisor exponents of $Q$ there, possibly negative.
In a common class the pairing has valuation at least
$\gamma_p$, with a loss of at most 2 at the prime 2.
For arbitrary classes it has valuation at least $\beta_p$.
Indeed this last assertion is immediate if
$\alpha_p=\beta_p$. Otherwise the least scalar pivot splits
off, and the remaining block has entries of valuations at
least $\beta_p$. For each integral zero the first scalar
term must have valuation at least $\beta_p$, so the paired
term does too.

If $\mathcal P$ is the set of primes at which the classes
differ, then $\prod p^{\gamma_p}=\Delta/\mathcal A$ gives
$$
     \frac{u^{\mathsf T}Q u'}{\Delta}\ge
           \frac1{4\mathcal A}\prod_{p\in\mathcal P}p^{\beta_p-\gamma_p}.
$$
Combine this with (2) and (6) to obtain
$$
            \sum_{p\in\mathcal P}(\gamma_p-\beta_p)\log_{10}p
                \ge 2\delta M-O(1)\ge\delta M
$$
for large $M$. Thus one tuple of local choices determines at
most one direction. The number of tuples is $10^{o(M)}$ by
the divisor count in the spacing proof, proving (1).
