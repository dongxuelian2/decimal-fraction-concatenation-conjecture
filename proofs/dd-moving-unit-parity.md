# DD. The parity of the middle length

<a id="result"></a>

## 1. The length at a specialization

Use [alternative I](dd-moving-high.md#result) with $h=1$,
$\deg D>0$, $\alpha<1$ and $\nu_\alpha(G)=0$.
Write $T=T_0s^d$, $a=v_2(T_0)$ and
$\theta_q=(q-a)/d$. Then
$$
 \boxed{\quad 2\mid\gcd(d,1-a),\qquad
          m_2+v_2(B)-v_2(b)\equiv0\pmod 2 .\quad}              \tag{1}
$$
In particular $m_2$ is even for
[odd one-digit tails](dd-dyadic-gap.md#result) in this case.
Here the second assertion uses the evaluation $s=10^j$ in
[the polynomial data](dd-moving-crossings.md#data).
Indeed $dj+a-1=v_2(T)-v_2(\delta)=m_2+v_2(B)-v_2(b)$
at that evaluation. The first assertion is a statement on
identities alone. Passing from arbitrary sequences to these
identities requires the [reduction hypotheses](dd-moving-crossings.md#result).

Write $\rho>1$ for the largest weight of a root of $D$ and
$b(q)$ for the reduced denominator of $\theta_q$ at rational $q$.
At every rational $\alpha<q<\rho$, **all** least terms $D_i s^i$
of $D$ have even $i$ and even $v_2(D_i)$. Their indices are
congruent modulo $2b(q)$.

<a id="word"></a>

## 2. A strict inequality throughout the upper interval

Put $p=\nu_q(TA)$, $w=\nu_q(\delta I)$,
$\lambda=-\nu_q(L)$ and $t=\min(p,w)$.
Above $\alpha$ both $X$ and $Y$ lead at the constant term only.
By [the initial forms](dd-moving-strict-slope.md#result),
$\nu_\alpha(F)=\lambda(\alpha)$, and the smallest least
index $l$ of $D$ there satisfies $l<m$. Hence
$$
        d\,\frac{d}{dq}\big(\nu_q(F)-\lambda\big)
                   =i_f-i_D+m\ge m-l>0
$$
on every open piece to the right. In particular $\nu_q(TLf)>p$.
Throughout $\alpha<q<\rho$ we have $0<t<1$. In
$$
               P(N-1)=TLf-TA-\delta I+\delta Zg
$$
the last term has weight greater than one since $\nu_q(G)\ge0$.
At $q=1$ the two middle terms have combined initial form
$(1+S^d)D'$ with $s=2^{\theta_q}S$ and normalized initial
forms denoted by primes. Thus $\nu_q(N-1)=t$ everywhere on
the interval. At irrational weights we obtain
$\min(\nu_q(F),\nu_q(G))=t$ by the
[tie calculation](dd-moving-middle.md#positive), and this
extends to rational weights by continuity.

<a id="support"></a>

## 3. Two separate ranges of powers

Let $C=N-1-F-G$. At weight $2t$ the sphere gives
$(N-1)^2\sim F^2+G^2$, so $\nu_q(C)>t$ and
$F+G\sim N-1$. Here $\sim$ denotes equality of leading parts.
Consequently
$$
       C^2/2=-F-G-FG-(1+F+G)C\sim N-1 .
$$
In the scaled variable this gives
$$
       (C')^2=
       \begin{cases}
              S^dD' & \alpha<q<1,\\
              (1+S^d)D' & q=1,\\
              D' & 1<q<\rho .
       \end{cases}                                            \tag{2}
$$
For a rational weight all indices of a normalized polynomial
lie in one class modulo $b(q)$, by integrality of the coefficient
valuations. Hence $C'$ belongs to $S^u\mathbb F_2(S^{b(q)})$
for some integer $u$. Its square is polynomial by (2), with
all indices in one class modulo $2b(q)$. Moreover if $k$ is
any index of this square, then
$$
                1+t-k\theta_q\in2\mathbb Z .
$$
Indeed it is twice $\nu_q(C)-(k/2)\theta_q$, an integer
before doubling by the same index rule for a quotient.

At one, $\deg D'\le l<d$. Each term of $D'$ therefore gives
**two** terms of the square differing in index by $d$.
This gives $2b(1)\mid d$, precisely the first assertion of (1)
since $b(1)=d/\gcd(d,1-a)$.
For $q\ge1$ every least term of $D$ contributes at index $i$
with $t=1+v_2(D_i)+i\theta_q$. Thus both $i$ and $v_2(D_i)$
are even. For $q<1$ its index in the square is $d+i$, and
$t=a+v_2(D_i)+(d+i)\theta_q$. Now use $d$ even and $a$ odd.
This also proves the congruence of the least indices in all
three cases.

The [finite checks](../checks/dd/high_crossing.py) include
the two ranges in (2) and the modulus at weight one.
