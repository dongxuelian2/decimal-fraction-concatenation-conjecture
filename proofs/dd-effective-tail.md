# DD. Effective bounds for the last numerator and its digit excess

<a id="result"></a>

## 1. Two finite inequalities

Put $r=m_1$, $s=m_2$, $S=r+s$, $m=m_3$, $n=n_3$, $d=n-m$.
Every [DD lift](common.md#c01) satisfies
$$
       \boxed{\quad d<4S+2,\qquad n<\frac{183}{25}S+7 .\quad}   \tag{1}
$$
These are unconditional bounds valid at every size. The
[asymptotic result](dd-last-share.md#result) gives the smaller
limiting upper bound $6$ for $n/S$ without an effective threshold.
Neither result bounds $S$.

We use a positive rational number from the
[two translates calculation](dd-last-share.md#square).
We prove its integrality even when $n<2m$ in the range of interest.
In the most restrictive case, division by the first denominator
then gives a positive integer divisible by $2^s$.
The [checks](../checks/dd/effective_tail.py) verify the identities
and the numerical comparisons using exact arithmetic.

<a id="integer"></a>

## 2. An integer in two overlapping ranges

Write $(B,b,c)=(b_1,b_2,b_3)$, $(x,y,z)=(a_1,a_2,a_3)$ and
$$
 \begin{gathered}
 Q=10^s B+b,\qquad A=10^{n_2}x+y,\qquad
 \frac{10^m Q}{c}=\frac uv,\qquad (u,v)=1,\\
 q=\operatorname{lcm}(B,b,c)=lc,\qquad
 H=q\mathcal R,\qquad h=H-lz,\qquad J=\frac{Bb}{lv}.
 \end{gathered}
$$
Here $H,h$ are positive integers by [C02](common.md#c02).
Also $v\mid \gcd(c,\operatorname{lcm}(B,b))$ by
[the last share in lowest terms](word-last-difference.md#lowest).
Since $l=\operatorname{lcm}(B,b)/\gcd(c,\operatorname{lcm}(B,b))$,
this proves $lv\mid\operatorname{lcm}(B,b)$ and $J$ is integral.
The word and sphere give
$$
  (u+v)h=l(v10^n A-uz),\qquad
  h(2H-h)=(lc)^2((x/B)^2+(y/b)^2).
$$
Use $uH=lv10^n A-vh$ in the second equality. It follows that
$$
 \begin{aligned}
 \mathcal D&=\frac{u(u+2v)(hJ)^2}{10^{2m}}\\
 &=2uBb\,10^{n-2m}AhJ-Q^2(b^2x^2+B^2y^2)>0 .                \tag{2}
 \end{aligned}
$$
Positivity follows from the first line. The second proves
integrality when $n\ge2m$.

In fact $\mathcal D$ is also integral whenever
$$
                  n\log_{10}2>2S+2 .                          \tag{3}
$$
All logs below have base ten. Write $a=\log 2$, $f=\log 5=1-a$,
$V=\log v$ and $[j]_p=v_p(j)\log p$. For $p=2,5$ set
$$
 \begin{gathered}
 W_p=[u]_p,\quad T_p=[u+2v]_p,\quad I_p=[Q]_p,\\
 E_p=\max([B]_p,[b]_p)-[v]_p,\qquad
 e_p=\min(E_p,m\log p).
 \end{gathered}
$$
Use $W=W_2+W_5$, $e=e_2+e_5$. Since $u+2v<10^{S+1}v$
and $v\mid\operatorname{lcm}(B,b)$,
$$
 W,\ T_2+T_5<S+1+V,\qquad
 E_p\ge0,\qquad V+E_2+E_5<S .                               \tag{4}
$$
The gcd of $u,u+2v$ divides 2, so (3) implies
$W_p+T_p<n\log p$. Thus the
[local minimum inequality (6)](word-last-difference.md#lowest)
must use its second argument, giving
$$
             2m\log p+2I_p\le 3W_p+T_p+2E_p .                \tag{5}
$$
In particular $2m\log p\le3W_p+T_p+2e_p$.

If $p\nmid u+v$, the word gives $[h]_p\ge [l]_p+W_p$
since $W_p<n\log p$. Thus $[hJ]_p\ge W_p+E_p$.
If $p\mid u+v$, then $W_p=T_p=0$ and $E_p\ge m\log p+I_p$.
Now $[c]_p=m\log p+I_p+[v]_p$, so
$[l]_p=E_p-m\log p-I_p$ and $[J]_p\ge m\log p$.
In both cases
$$
                     [hJ]_p\ge W_p+e_p .                     \tag{6}
$$
Consequently $[\mathcal D]_p\ge0$ by (2) and (5).
The only possible denominator primes were 2 and 5, proving the claim.

<a id="real"></a>

## 3. Real bounds

If $d$ is not a largest excess then $d\le S$ by
[the other two lengths](common.md#c11). Otherwise put
$F=\max(s_1,s_2)$, so $s_1+s_2\le2$ and $F\le S$.
We have
$$
 Bb((x/B)^2+(y/b)^2)<2\cdot10^{S+2F+1},
 \qquad \mathcal R+z/c>2\cdot10^{d-1}.
$$
For example, $bx^2/B<10^{s+2n_1-r+1}$. As
$hJ=cBb((x/B)^2+(y/b)^2)/(v(\mathcal R+z/c))$, we obtain
$$
 \begin{aligned}
 \log(hJ)&<m+S+2F+2-V-d,\\
 \log\mathcal D&<4S+4F+4-2d .                               \tag{7}
 \end{aligned}
$$
For the second line use the expression
$$
 \mathcal D=Q(Q+2c/10^m)
     \left(\frac{Bb((x/B)^2+(y/b)^2)}{\mathcal R+z/c}\right)^2
$$
and $Q(Q+2c/10^m)<10^{2S}$, since $Q\le10^S-1$.

Whenever $\mathcal D$ is integral this gives $d<2S+2F+2$.
If both integrality ranges in Section 2 fail then
$d<n/2\le(S+1)/a<4S+2$ for $S\ge2$. This proves the first
part of (1).

<a id="mixed"></a>

## 4. The only remaining pair of local orders

Suppose now that $n\ge(183/25)S+7$. Then (3) holds.
The [bound at 5](word-last-difference.md#lowest) gives
$mf<3S+3/2$, so $d>2S+2$. Thus $d$ is a largest excess.
In fact $s_1+s_2\le1$. Otherwise the sum is 2 and the first
two terms of the numerator word give
$$
   \mathcal R>10^{d+1}(1+10^{-n_1}),\qquad
   10^{d+1-n_1}<\mathcal R-z/c<10^{2F+3-d}.
$$
The last inequality follows by dividing $r_1^2+r_2^2$ by
$\mathcal R+z/c$. But $n_1\le S+1$ and $F\le S$, giving
$2d<2F+2+n_1\le3S+3$, a contradiction. In particular
$$
                s_1\le s,\qquad s_2\le r .
$$

By (6), (7) and integrality we have
$$
 \begin{aligned}
 n&<2m+S+2F+2-V-W-e,\\
 n&<m+2S+2F+2 .                                             \tag{8}
 \end{aligned}
$$
If $W_5=0$, then $2mf\le T_5+2e_5<S+1+V+2e_5$.
Use $V+e_5<S$ in the first line of (8) to get
$n<(3/f)S+2F+2+1/f$, impossible.
If $W_5>0$ then $T_5=0$. For $T_2\le a$ we get
$2m\le3W+a+2e$ and hence $n<4S+2F+4+a$ by (4) and (8).
This too is impossible.

It remains that $W_5>0$, $T_2>a$. Thus $v$ is prime to 10,
$W_2=a$ and $u+v$ is a unit at both primes. In (6) and the
first line of (8) we can therefore use the full $E_p$ instead
of $e_p$. Put $E=E_2$, $I=E_5$ and $P=E-I_2$.
By (4) and (5),
$$
 \begin{aligned}
 2fm &\le 3(W-a)+2I<3(S+1+V-a)+2I,\\
 2am &< S+1+V+3a+2P,\\
 P &\le \max( r,E-as).
 \end{aligned}                                               \tag{9}
$$
For the last line use $I_2\ge\min(as+[B]_2,[b]_2)$.
Add three copies of the second inequality to the first and
use $V+E+I<S$. This gives
$$
 m<M_0-\frac{3(E-P)}{1+2a},\qquad
                 M_0=\frac{6S+3+3a}{1+2a} .                 \tag{10}
$$
If $F\le2S/3$, (8) gives $n<M_0+10S/3+2$, a contradiction.

<a id="prefix"></a>

## 5. Comparing the prefix lengths

We have $F>2S/3$. Suppose first $P\le S-F$.
Using $P\le E$ and $V+E<S$ in (9) gives
$$
 2am<2S+1+3a+P,\qquad
 V+E>2am-S-1-3a-P .
$$
In the first line of (8), with $e$ replaced by $E+I$,
insert this lower bound and $W\ge a+(2fm-2I)/3$. Thus
$$
 \begin{aligned}
 n&<(4f/3)m+2S+2F+3+2a+P\\
 &<(4+2j)S+(j-1)S/3+3+2a+j(1+3a),\qquad j=2f/(3a).
 \end{aligned}
$$
Here $0\le S-F<S/3$ and $j>1$. This contradicts the assumed
lower bound on $n$.

Hence $P>S-F$. If $F=s_1$ then $F\le s$, so $P>r$.
By (9), $E-P\ge as$. Thus (8) and (10) give
$$
      n<M_0+2S+(2-3a/(1+2a))s+2 ,
$$
again too small. This leaves
$$
               F=s_2\le r,\qquad s<S/3,\qquad E>s .          \tag{11}
$$

<a id="quotient"></a>

## 6. A positive multiple of the dyadic part of the middle power

We claim that
$$
           K=\frac{\mathcal D+b^4x^2}{B}\in 2^s\mathbb Z_{>0}.
$$
Expanding $Q$ in (2) yields
$$
 K=2ub\,10^{n-2m}AhJ
       -(10^{2s}B+2\cdot10^s b)b^2x^2-BQ^2y^2 .              \tag{12}
$$
At 5 the first term has log order at least
$2W_5+I+(n-2m)f\ge nf-W_5-I>0$ by (5), since
$W_5+I<2S+1<nf$ by (3) and (4).
At 2 its log order is at least $E+(n-2m)a$. By (9) and
$V+E<S$,
$$
 E+(n-2m)a>na-2S-1-3a>as
$$
using (11) and the assumed lower bound on $n$.
The middle term in (12) contains $2^s$.
For the last term, either $[B]_2=E>s$ or $[b]_2=E>s$
and $[Q]_2\ge as$. This proves the claim, including $n<2m$.

Consequently at least one of $\mathcal D,b^4x^2$ has log
at least $r-1+as-a$. If it is $\mathcal D$, use (7),
$F\le r$ and (10) to obtain
$$
                n<M_0+7S/2+2+(1+a)/2 .
$$
Otherwise $n_1\le r+1-F$ gives
$$
             2F< r+(4-a)s+3+a,\qquad 2F\le2r .
$$
Taking weights $2/(5-a)$ and $(3-a)/(5-a)$ respectively
eliminates $s$ on replacing $r$ by $S-s$. Thus
$$
     n<M_0+2S+\frac{2(4-a)}{5-a}S+2+\frac{2(3+a)}{5-a}.
$$
Both bounds contradict the assumption. This proves (1).

For clarity, the table gives strict upper bounds on the coefficient
of $S$ and the constant in the last five comparisons, replacing $s$
by $S$ for a positive coefficient in Section 5. All follow from
$0.301<a<0.302$ by rational arithmetic, as checked in
[the verification script](../checks/dd/effective_tail.py).

| Case | Coefficient | Constant |
|---|---:|---:|
| $F\le2S/3$ | 7.08 | 4.45 |
| $P\le S-F$ | 7.29 | 6.57 |
| $F=s_1,\ P>S-F$ | 7.19 | 4.45 |
| $\mathcal D$ large | 7.25 | 5.11 |
| $b^4x^2$ large | 7.32 | 5.86 |
