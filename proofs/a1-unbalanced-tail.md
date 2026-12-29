# A1. Equal powers of ten with an arbitrary third denominator

<a id="result"></a>

## 1. The direction of the two decimal orders

Assume [the truncated inequality (V)](window-torus.md#scope).
Take $b_1=b_2=10^e$, $e\ge1$, and let $b_3$ be **arbitrary**.
Define
$$
 \delta_p=v_p(b_3)-e\quad(p=2,5),\qquad
 r=\delta_2-\delta_5,\quad \delta=\delta_2,\quad
 L=m_3-\delta,\qquad j=b_3^{(10)} ,
$$
where the superscript removes all factors of 2 and 5.
Thus $b_3=10^{e+\delta}j/5^r$.

Outside a finite set we have
$$
 \boxed{\quad 0<\delta_5<\delta_2,\qquad
                \delta_2\ne g,\qquad r=o(e) .\quad}           \tag{1}
$$
The last assertion means that for every fixed $\epsilon>0$
there are only finitely many lifts with $|r|\ge\epsilon e$.
Furthermore
$$
 \begin{array}{c|c|c}
        &\text{exact equality}&\text{limiting condition}\\ \hline
  \delta>g& L=2\delta & \delta-g=o(e)\\
  \delta<g& L=g+\delta & 2g-L\gg e .
 \end{array}                                                  \tag{2}
$$
In the second line the
[separate weights at 5](a1-unbalanced-five.md#result) also
give $g/e\le 3\ell/4+o(1)$ on taking a limit $\ell=\lim L/e$.
The [upper-depth proof](a1-unbalanced-high.md#result)
then excludes the first line entirely. In the second,
[both divisor lengths grow](a1-unbalanced-lower.md#result)
and $L-\ell(e+1)\ne0$. These are necessary conditions
and do not exclude all unbounded families.

<a id="parameter"></a>

## 2. One decimal parameter

Suppose we have an unbounded sequence. We may take $e\to\infty$
with all length ratios to $e$ converging by the
[effective bounds](a1-effective-signs.md#result).
Write $S=2(e+1)$ and work over the [small field](window-torus.md#scale)
at this scale. The integer of shared primes in the
[gap field criterion](a1-gap-field.md#result) is one.
Consequently $g/e$ has positive limit and the weighted word
points are rational over a single divided decimal power.
The order of $10^{e+1}$ is positive in that variable, and
$10^k$ also has positive order by
[the leading coefficient test](a1-gap-field.md#full)
since $m_1/S=1/2$.

In particular $10^{m_3}10^e/b_3$, the ratio of the last
two weighted denominator terms, is rational in this
variable. For such a rational function the two decimal
valuations differ by $o(e)$ by lowest powers. Thus
$r=o(e)$. Its factorization is
$$
             \frac{10^L 5^r}{j}.
$$
The limit of $L/e$ is rational since it is the normalized
dyadic order of this function. After further fixed divisions
$10^L$ is therefore a monomial up to a small decimal power.
This makes $j$ rational in the same variable.

At every prime outside 2 and 5 dividing $j$, the sphere gives
$b_3\mathcal R$ a unit since $a_3$ is a unit there.
The word forces $j\mid Q=1+10^{e+1}$, including multiplicities.
Hence $1\le\ell=\lim L/e\le2$ by the size of $b_3$ and $r=o(e)$.
By [Laurent divisibility](window-torus.md#division), $j,Q/j$
are polynomials with nonzero constant terms. Normalize the
parameter $s$ to be evaluated at $10^b$ with $b\asymp e$.
Write
$$
 \begin{gathered}
  M=10^a s^d,\qquad a=e+1-bd,\qquad Q=1+M,\\
  (G,Z,W)=(10^g,10^k,10^L),\qquad
  (\deg G,\deg Z,\deg W)=(f,p,l),\\
  \gamma=f/d,\quad\kappa=p/d,\quad\ell=l/d,\qquad
  \deg j=l-d .
 \end{gathered}
$$
As usual a power of 10 in a polynomial identity denotes
the monomial with the specified degree and evaluation.

<a id="local"></a>

## 3. Exact local comparisons

We have $\delta>0$ by [the dyadic sphere](common.md#c05),
since otherwise the maximum positive order would be attained
by two or three denominators. Put
$$
  m=10^\delta,\qquad j'=5^{-r}j,\qquad H=b_3\mathcal R,\qquad
   (x,y,z)=(a_1,a_2,a_3),\quad B=MGZ .
$$
We use the identities
$$
 \begin{aligned}
     H^2&=(mj')^2(x^2+y^2)+z^2,\\
     H-z&=10^{n_3}(Bx+y)-H W Q/j' .                         \tag{3}
 \end{aligned}
$$
For either prime $p_0=2,5$ with $\delta_{p_0}>0$, both $H,z$
are units and so is $Bx+y$. The two terms on the right in (3)
have orders $n_3=m_3-g$ and $m_3-\delta_{p_0}$.
Both are positive for large indices since $L/e\to\ell\ge1$
and $r=o(e)$.
At 5 this gives $v_5(H-z)\ge2\delta_5$ when $\delta_5>0$
by the sphere. At 2 if $v_2(H-z)\ge2$ then
$v_2(H+z)=1$ and $v_2(x^2+y^2)=1$, hence $v_2(H-z)=2\delta$.

It follows that for large indices
$$
 \begin{array}{c|c}
      \delta>g& L=2\delta\\
      \delta=g& L=n_3<2g\\
      \delta<g& n_3=2\delta\ \text{or}\ n_3=1 .
 \end{array}                                                  \tag{4}
$$
In the middle line the two terms of order $n_3$ must cancel
modulo the next power of two. In the last line $n_3=1$
must be retained at this stage. If it occurs then $\delta_5$
cannot be positive, since $\delta_5<g$ gives $v_5(H-z)=1$
and $\delta_5\ge g$ would give $L=1+g-\delta\le1+o(e)$.
Thus in this case $\delta=o(e)$ and $\gamma=\ell$.

In every row of (4), $\delta/e$ has rational limit, so $m$
and $10^{m_3}$ also become monomials after fixed divisions.
This recovers the unweighted projective points from the weighted
ones, as needed for (3) over the parameter field.

<a id="norm"></a>

## 4. Which arguments use the dyadic order alone

The determinant
$$
       \Delta=1+B^2-G^2 Q^2-2G^2 Qj'/W
$$
is a sum of two squares of rational functions by (3), exactly
as for the [balanced conic](a1-pure-torus.md#statement).
Use the [same normalization](a1-pure-norm.md#norm) with $j'$
in place of $j$. In particular, at rational specializations
of the small coefficients,
$$
  j'=j'_0 J,\qquad J(0)=1,\quad J\mid Q,\quad
  j'_0>0,\quad v_2(j'_0)=0,\quad j'_0\equiv j\bmod4 .
$$
In the congruence $j$ denotes the evaluated integer.
Indeed $5^r\equiv1\bmod4$ also for negative $r$, and the
nonconstant terms at evaluation have large positive valuation.
The leading coefficient of $J$ is $10^{a(l-d)/d}$.
Consequently $R=L-\ell(e+1)$ is integral. The digit condition
on $b_3$ gives
$$
     10^{L-e-1}\le j'<10^{L-e},\qquad
                    j'_0\ge(1-o(1))10^R .                    \tag{5}
$$
No integrality of $j'$ is needed here.

Nonnegativity at the small end gives $2f\ge l$ since otherwise
the last term of $\Delta$ tends to minus infinity.
Write $Y=g-\gamma(e+1)$, $Z_0=k-\kappa(e+1)$,
$\lambda_b=-(Y+Z_0)/(1+\gamma+\kappa)$.
The [balanced comparison](a1-pure-norm.md#comparison)
applies verbatim. It uses positive real values and the unit
at 2 in (5). In particular at $\lambda_b$
$$
    Y+\gamma\lambda_b+\min(0,\lambda_b)<0,\qquad
      w_2(\lambda_b)>0,\quad
    w_2(\lambda)=R+\ell\lambda+(2-\ell)\min(0,\lambda).
$$
For $\delta\le g$ we have $L<2g$ by (4), including $n_3=1$.
Hence $2f=l$ is impossible. If $\lambda_b\ge0$ the two
strict inequalities would give $2g<L$. If $\lambda_b<0$
then $R>0$ and (5) gives $\Delta(0)=1-2j'_0 10^{2g-L}<0$.
Thus $2\gamma>\ell$ in this range.
For $\delta>g$, (4) and $2\gamma\ge\ell$ force
$\gamma=\ell/2$ and $\delta-g=o(e)$.

<a id="direction"></a>

## 5. Strictly smaller depth at 5

We can omit $r=0$ by [balanced finiteness](a1-pure-finite.md#result).
If $\delta>g$ and $\delta_5>\delta$ then
$2\delta_5\le m_3-\delta_5<L=2\delta$, impossible.
The same comparison excludes $\delta_5>\delta$ if $\delta=g$.
In that case $\delta_5<g$ would give
$2\delta_5\le n_3=L$ since $\delta_5=g+o(e)>0$.
This contradicts $2\gamma>\ell$.
For $\delta<g$ and $n_3=2\delta$ we have $g-\delta\gg e$,
so $\delta_5<g$ and $\delta_5>\delta$ would give
$2\delta_5\le n_3=2\delta$. For $n_3=1$ we already have
$\delta_5\le0<\delta$.
This proves $r>0$ in all remaining cases.

We also have $\ell<2$. Otherwise $j'_0=5^{-r}/h$ with $h=Q/j$
an odd positive integer. For each prime $p_0\equiv3\bmod4$
dividing $h$, the [inert prime test](a1-pure-norm.md#cofactor)
makes its exponent even, as $5$ is a unit there.
Thus $j'_0\equiv1\bmod4$. But (5) and $j'_0\le1/5$
give $R<0$, contradicting the [dyadic sign](a1-pure-norm.md#sign).
Here only the first conclusion of the sign test,
$j'_0\equiv3\bmod4$, is used.

The [weight comparison at 5](a1-unbalanced-five.md#result)
excludes $n_3=1$ when $\delta<g$, and gives
$\gamma\le3\ell/4$. Hence $\delta/e\to\ell-\gamma\ge\ell/4$
in that case. When $\delta>g$ we have
$\delta/e\to\ell/2$. Thus $\delta_5>0$ in both cases.
The uniform assertions follow by taking convergent subsequences.
