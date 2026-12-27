# DD and A1. Finiteness in both directions over the decimal powers

<a id="result"></a>

## 1. Statement

Assume [the truncated inequality (V)](window-torus.md#scope).
In the [sequence field](word-curve.md#result) of any unbounded
sequence of lifts in either branch, let $K$ be the decimal
torus field there. One can include extra decimal powers of
logarithmic height $O(S)$, where $S=m_1+m_2$. Write
$$
     A=[x:y:z]=[a_1:a_2:a_3],\qquad
     B=[b_1:b_2:b_3],\qquad E=K(A,B).
$$
Then
$$
               \boxed{[E:K(A)]<\infty,\qquad [E:K(B)]<\infty.}
               \tag{1}
$$
Thus the two projections of the joint locus are generically
finite onto their images. This statement concerns the two
**projective** points over the powers. It does not assert a
bound on the number of numerical lifts.

The [conic argument](word-curve.md#result) proves the second
assertion. The reverse projection has a different geometry.
Fixing the numerators gives a [curve of genus four](word-dual-differential.md#curve)
on the unit sphere. We will use the first two terms of the
denominator word to bound the possible cancellation in its
differential. An extra cancellation would determine the
length deficit of the third block.

In particular, by [the reciprocal share criterion](word-shares.md#result),
the following are equivalent under (V).

* The two numerator ratios are algebraic over $K$.
* The two denominator ratios are algebraic over $K$.
* The product of the three pairwise denominator gcds, divided
  by the cube of the common gcd and stripped of 2 and 5,
  is algebraic over $K$.

<a id="height"></a>

## 2. What a free denominator point would cost

Suppose the first assertion fails. The transcendence degree of
$E$ over $K$ is at most two by the known second assertion, so
$K(A)$ has transcendence degree zero or one. We use the
[differential on the cubic section](word-dual-differential.md#velocity),
including the [divisor estimate (6)](word-dual-differential.md#outside).

Use base-ten logarithms divided by $S$ for limiting sizes.
Put
$$
 \begin{gathered}
 r=\lim m_1/S,\quad s=\lim m_2/S,\quad m=\lim m_3/S,\quad
 n=\lim n_3/S,\quad d=n-m,\quad k=\lim(s_2+s_3)/S,\\
 r+s=1,\qquad \rho=\max(k-d,d),\qquad
 N_i=\lim n_i/S,\qquad M=1+m .
 \end{gathered}
$$
Thus $N_3=n,\ N_2=s+k-d,\ N_1=r+\rho-k$ and
$\sum N_i=M+\rho$ by the [length comparison](word-curve.md#cost)
and the digit intervals. In particular $k,\rho\ge0$.
Use primitive numerators and integral sphere coordinates
$$
 \begin{gathered}
 J=\gcd(a_1,a_2,a_3),\qquad a'_i=a_i/J,\qquad
 q=\operatorname{lcm}(b_1,b_2,b_3),\\
 p_i=q a'_i/b_i,\qquad H=q\mathcal R/J,\qquad
 j_0=\lim\log J/S,\quad Q=\lim\log q/S\ge\max(r,s,m).
 \end{gathered}
$$
The $p_i$ have gcd one by reduction, and $H$ is integral by
the sphere. The limiting size exponent of $H$ is $Q+\rho-j_0$.
Here $J$ denotes numerator content only in this proof.

At each of $2,5$ write $\nu=\lim v_p/S$ and use an overline
for the average with weights $\log_{10}2,\log_{10}5$. Put
$$
 \begin{gathered}
 e_i=\nu(b_i),\quad e=\nu(q),\quad h=\nu(H),\quad
 x_i=e-e_i,\quad a_i^*=\nu(a'_i),\quad f_i=\nu(p_i)=x_i+a_i^*,\\
 T_i=Y_i b_i,\quad W_i=T_jp_k^2-T_kp_j^2,\qquad
 C=\min_{W\in\mathcal W}\nu(W)-e .
 \end{gathered}                                               \tag{2}
$$
Here $\mathcal W$ is [the list (4)](word-dual-differential.md#velocity)
with $c_0=q$, using the primitive numerators, and
$Y=(10^{m_2+m_3},10^{m_3},1)$. All nonzero quantities used
have logarithmic heights $O(S)$ by the
[length bounds](word-conic.md#result). We have
$\min f_i=0$, and $h=0$ at 2 by the primitive sphere modulo 4.

We claim that in dimension zero
$$
                   M+\rho-j_0\le\overline{C-h}.              \tag{3}
$$
In dimension one, for each $a_i/a_j$ transcendental over $K$
and remaining index $\ell$,
$$
 \begin{aligned}
 N_\ell+j_0+\overline{a_i^*+a_j^*}
       &\le\overline{C-h},\\
 Q+\rho+N_\ell+\overline{a_i^*+a_j^*}
       &\le\bar C .                                          \tag{4}
 \end{aligned}
$$

Indeed apply the [top differential test](window-torus.md#volume)
to $\Omega$ of the companion proof. At the real place at least
one of $|\widetilde W_i|$ is $\gg\alpha/J$ in the primitive
representative. Choose a largest $w_j$ among indices 2 and 3.
Its square is at least $(1-1/25)/2$. In
$T_1 w_j^2-T_j w_1^2$ we have $T_j<T_1$ and $w_1<1/5$,
so the absolute value is $\gg\beta$. Multiply by $H/q$.
At each decimal prime the chosen coefficient of the
logarithmic wedge has valuation
$\nu(a'_\ell)+h-C$ by (2).

Away from these places the open condition of the
[divisor estimate](word-dual-differential.md#outside) holds
by reduction. In the top differential test the positive
hyperplane $A_\ell$ contributes the negative of the outside
logarithm of $a'_\ell$ to the upper bound, cancelling that
factor from the three chosen coefficients by the product
formula. In dimension one the two pole hyperplanes cost at most
$N_i+N_j-2j_0-\overline{a_i^*+a_j^*}$, and the zero $H_0$
saves $Q+\rho-j_0-\bar h\ge0$. These are ordinary projective
hyperplane heights at the outside primes because both tuples
are primitive. The divisor comparison uses the graph exactly
as in the [conic estimate](word-conic.md#outside), with the
removed simultaneous zeros in place of the removed strict
transforms. Their outside count is zero up to the small
model errors. This gives (3) and both lines of (4), the
first by discarding the saving from $H_0$.

<a id="local"></a>

## 3. Local estimates

We perform the comparison at one decimal prime. Write
$$
  t_1=m+s-x_1,\quad t_2=m-x_2,\quad t_3=-x_3,
  \qquad u_i=\nu(W_i)-e,\qquad
  \delta_i=\nu(W_i-W_3)-e\quad(i=1,2).
$$
Thus $t_i=\nu(T_i)-e$. When $f_3=0$, the second row of
[the velocity list](word-dual-differential.md#velocity),
used with $\lambda_i/\lambda_3-1$, gives
$$
           C\le t_1+\delta_1-u_2,\qquad
           C\le t_2+\delta_2-u_1 .                           \tag{5}
$$
In fact $\lambda_i/(\lambda_i-\lambda_3)$ equals
$\pm T_i p_3^2/W_{3-i}$. Multiply the two
velocities in the product identity just after (4) of the
companion proof. Their orders are each at least $e+C$.
We get
$$
        \boxed{\quad 2(C-h)\le t_1+t_2 \quad(f_3=0).\quad}    \tag{6}
$$

### A tail of positive limiting length

Suppose $m>0$. In the case $C>0$ necessarily
$$
           f_3=x_3=0,\qquad f_1,f_2,t_1,t_2>0,\qquad h=0 .
$$
Indeed if $f_i=0$ for $i=1$ or 2, then $x_i=0$ and the
mixed expression with the third index has normalized order
after subtracting $e$ at most zero, since $t_i>0$ and
$t_3\le0$. Thus $f_3=0$. A nonpositive $t_i$ for $i=1,2$
would give the same contradiction since now $f_i>0$.
The claim for $h$ follows from the sphere.

We obtain the following alternative at each prime.
$$
 \begin{array}{ll}
 C\le m,&\text{or}\\
 d=-G<0,\quad C-a_1^*<\max(m,s)+G .&
 \end{array}                                                  \tag{7}
$$
To prove it, take $C>m$, so $C>t_2$. By (6) we have
$2C\le t_1+t_2$ and $t_1>t_2$. Since $u_1>t_2$ we have
$2f_2=t_2$ and $R_2=p_2^2/p_3^2$ agrees with $T_2/T_3$ to higher order.
Also $2f_1>t_2$ by $u_2>t_2$. The word now gives the
deficit exactly. Indeed
$$
 \frac{\alpha/J}{a'_3}
       =\frac H{p_3}\left(1+\frac{T_1}{T_3}
                            +\frac{T_2}{T_3}\right).          \tag{8}
$$
If $n=0$ we have $G=m$ and the estimate
$C\le m+s/2<\max(m,s)+G$ already suffices. Otherwise
the left side differs from 1 to positive order, as $a_3^*=0$.
So does $H/p_3$, and $H/p_3+1$ has normalized order zero
also at 2. Factoring the difference of its square and 1 gives
$$
        H/p_3-1=R_2/2+\text{terms of order greater than }t_2 .
$$
Thus the right side of (8) minus 1 has order $t_2$,
with leading term $3R_2/2$. In the numerator word the
first term has order at least $s+m+k>t_2$ since $t_1>t_2$.
It follows that
$$
         n+a_2^*=t_2=m-x_2,\qquad G=m-n=f_2=t_2/2>0 .
$$
In particular $x_1+2a_1^*\ge f_1>G$.
By (6) we obtain $2(C-a_1^*)<m+s+G$,
which proves (7).

### A tail of limiting length zero

Let $m=0$, so $s>0$ by [C04](common.md#c04), which gives
$r\le2(s+m)$. At each prime we have
$$
          C-h\le s/2,\qquad
          C>s\ \Longrightarrow\
             n=0,\quad C\le s/2+\tfrac13\nu(\alpha/J).       \tag{9}
$$
In fact if $C>0$ then $e_3=0$ implies $e=0$.
Otherwise some $f_i=0$ at $i=1$ or 2, and
$t_3=-e$ is strictly below that $t_i$. This contradicts
$C>0$ by their mixed expression. With $e=0$,
$t_1=s,t_2=t_3=0$. Positivity of $C$ forces $f_1>0$ and
$f_2=f_3=0$. Thus (6) gives the first assertion.

If $C>s$, then $h>0$ and $n=0$, since otherwise
$a'_3$ has order zero and $\nu(\alpha/J)=0$ would
contradict $q\alpha/J=H\beta$. Also $u_2>s$ forces
$2f_1=s$, and $\delta_2\ge u_1+C\ge2C$ by (5).
Hence $W_2-W_3=\beta p_1^2-T_1H^2$ gives
$$
       \nu(\beta)\ge\min(\delta_2-s,2h)\ge2C-s .
$$
Now $\nu(\alpha/J)=h+\nu(\beta)\ge3(C-s/2)$, proving (9).

<a id="finish"></a>

## 4. Contradiction in each dimension

In dimension zero the left side of (3) is at least
$N_2+N_3=s+m+k$, since $j_0\le N_1$.
For $m=0$ this is impossible by (9).
For $m>0$ we have $C\le m+s/2$ by the proof of (7).
Equality with (3) requires $s=k=0$ and $j_0=N_1$.
As $s=k=0$, we have $N_2=-d\ge0$ and
$N_1=1+\rho=1-d>N_2$, contrary to $j_0\le N_2$.

In dimension one and $m>0$ use the second line of (4),
moving the valuations to the right. Its left side is at
least $Q+\rho$ even after subtracting $\overline{a_\ell^*}$
from $N_\ell$. Thus
$$
         Q+\rho\le\overline{C-\sum_i a_i^*}.                 \tag{10}
$$
At a prime with $C>m$, (7) gives strict inequality in the
opposite direction, since $\rho\ge G$ and $Q\ge\max(s,m)$.
At every other prime we have $C\le m\le Q+\rho$.
Equality throughout would require $C=m$ and all $a_i^*=0$.
But $C>0$ implies $f_3=0$ and $f_2>0$, hence $x_2>0$ and
$t_2<m$. Applying (6) gives $C\le(t_1+t_2)/2$,
and $u_1>t_2$ forces $2f_2=t_2$. The same proof as for
(7) now has $t_1>t_2$ and gives either $n=0$ or $d<0$,
both contradicting $\rho=0$. This excludes equality.

Let $m=0$ in dimension one. Since $h=0$ at 2,
(9) gives $C\le s/2$ there. By (10) and $Q\ge s$
we need $C>s$ at 5. Hence $n=0$ and
$$
          \bar C\le s/2+(1+\rho)/3<1+\rho ,
$$
using (9) and the size of $\alpha$. Now $N_2=s+k$ and
$N_1=r$. If $a_1/a_3$ is transcendental, take $\ell=2$
in the first line of (4), contradicting (9).
Otherwise $a_2/a_3$ must be transcendental. Take $\ell=1$
in the second line of (4) to get
$\bar C\ge Q+\rho+r\ge1+\rho$. This is the final
contradiction and proves (1).
