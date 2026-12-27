# DD and A1. Comparing the last two corrections at both primes

<a id="difference"></a>

## 1. An exact local identity

Use $(B,b,c)=(b_1,b_2,b_3)$ and $(x,y,z)=(a_1,a_2,a_3)$.
In **either** branch write
$$
 \begin{gathered}
 Q=10^{m_2}B+b,\qquad A=10^{n_2}x+y,\\
 X=10^{n_3}A/z,\qquad Y=10^{m_3}Q/c .
 \end{gathered}
$$
At any prime $p$ set
$$
 \begin{aligned}
 h_p&=\max(v_p(B),v_p(b)),& D_p&=v_p(c)-h_p,\\
 f_p&=v_p(Q)-h_p,& M_p&=v_p(Y)=m_3+f_p-D_p .
 \end{aligned}
$$
For $p=2,5$, if $v_p(B)\ne v_p(b)$ and $M_p>0$, then $D_p>0$ and
$$
       \boxed{\,2D_p=v_p(X-Y)+v_p(2+X+Y)\,} .                \tag{1}
$$
Sections 1 through 4 are unconditional.

Indeed the word and the sphere give
$$
 (X-Y)(2+X+Y)
       =(1+Y)^2\left[\left(\frac{xc}{Bz}\right)^2+
                       \left(\frac{yc}{bz}\right)^2\right]. \tag{2}
$$
If $v_p(c)<h_p$, precisely one fraction has valuation $-h_p$,
by reducedness. Its square forces $v_p(\mathcal R)=-h_p$,
but $v_p(\beta)=v_p(c)$ is too small. Thus $v_p(c)\ge h_p>0$
and $z$ is a unit. The square on the right corresponding
to the deeper prefix denominator has strictly smaller
valuation than the other one. This gives (1), and the
left side of (2) is divisible by $p$, so $D_p>0$.

In particular, when $M_p,n_3\ge 1+[p=2]$ and
$v_p(X)\ne M_p$, we have
$$
       2D_p=\min(n_3+v_p(A),M_p)+[p=2].                      \tag{3}
$$
At equality of the two orders the right side is a lower
bound, improved by at least one at 2.

<a id="dd"></a>

## 2. DD

Suppose the prefix depths are unequal at each of 2 and 5 and
$$
                  M_2\ge2,\qquad M_5\ge1 .
$$
Then in DD
$$
     f_p\le0\quad\Longrightarrow\quad
                  3D_p=m_3+f_p+[p=2] .                       \tag{4}
$$
In particular **a common nonpositive value of $f_2,f_5$ is
impossible**, even with unrelated values of $v_2(c),v_5(c)$
and arbitrary numerators. Indeed $n_3>m_3$ gives
$v_p(X)>M_p$ and (3) proves (4). Subtract the two instances
modulo 3. For example $f_2=f_5=0$ whenever at both primes
$$
                  v_p(B)<v_p(b)<m_2+v_p(B).
$$

<a id="a1"></a>

## 3. A1

Keep the unequal prefix depths at each prime, $M_2\ge2$,
$M_5\ge1$. Suppose also
$$
 \gcd(y,10)=1,\qquad v_p(Q)=v_p(b),\qquad
 h_p-v_p(b)=h\quad(p=2,5)
$$
for the same $h$. The unit condition holds automatically if
$10\mid b$. Put $d_p=v_p(c)-v_p(b)$ and $g=m_3-n_3$.
Then
$$
         \boxed{\quad \max(d_2,d_5)=g,\qquad
                       n_3\le2(g-h)-2 .\quad}                \tag{5}
$$
This extends the [equal decimal depth conclusion](a1.md#a1-k04)
to prefixes and tails whose two prime depths can differ.

Here $M_p=n_3+g-d_p$, $D_p=d_p-h>0$ and $v_p(X)=n_3$.
For $n_3\ge2$, the three possibilities in (1) give
$$
 \begin{array}{c|l}
 d_p<g & 2(d_p-h)=n_3+[p=2]\\
 d_p=g & 2(g-h)\ge n_3+2[p=2]\\
 d_p>g & 3d_p=n_3+g+2h+[p=2].
 \end{array}
$$
The first row cannot hold twice by parity, nor the last row
twice modulo 3. The last row requires $n_3\ge2(g-h)+2$
and the other two give $n_3\le2(g-h)$, so the last row
is impossible. Now the row at 2 gives the claimed bound.
For $n_3=1$, $M_2\ge2$ gives $d_2<g$, so $g\ge h+2$.
At 5 we have $M_5\ge1$, and strict inequality would give
$2D_5=1$. Thus $d_5=g$ in this case too.

<a id="lowest"></a>

## 4. A bound with no conditions on the prime depths

Put $S=m_1+m_2$, and write $Y=u/v$ in lowest terms.
At every prime $p$ we have $v_p(v)\le h_p$ by
[the complement divisibility](common.md#c04), since
$v_p(c)\le\max(h_p,v_p(10^{m_3}Q))$. Hence
$v\mid\operatorname{lcm}(B,b)$ and
$$
              u+2v<10^{S+1}v .
$$
The strict inequality uses $Y\le10Q$ and $Q\le10^S-1$.

For $p=2,5$ put $w=v_p(u),\ t=v_p(u+2v)$ and
$e_p=h_p-v_p(v)\ge0$. Then
$$
       3w+t\ge\min(n_3+2w,\ 2m_3+2v_p(Q)-2e_p).             \tag{6}
$$
Indeed
$$
 u(u+2v)z^2
   =v^2(2z\,10^{n_3}A+10^{2n_3}A^2)
     -(u+v)^2 c^2\big((x/B)^2+(y/b)^2\big).
$$
For $p\mid c$ use that $z$ is a unit and
$v_p(c)=m_3+v_p(Q)+v_p(v)-w$. If $p\nmid c$,
$w\ge m_3+v_p(Q)$ suffices.

It follows in both branches that
$$
      \boxed{\,\min(m_3,n_3)\log_{10}5<3S+3/2.\,}            \tag{7}
$$
In fact at 5 at most one of $w,t$ is positive.
Writing $D=\log_{10}v$ gives
$$
 (w+t)\log_{10}5<S+1+D,\qquad e_5\log_{10}5\le S-D ,
$$
the latter by $5^{e_5}\mid Bb/v$. If the first argument
of the minimum in (6) applies then $n_3\le w+t$.
Otherwise $m_3\log_{10}5<3(S+1+D)/2+S-D<3S+3/2$.
For DD, [using both primes](dd-last-share.md#result) gives
a bound on the longer length as well.

<a id="orders"></a>

## 5. The orders on an algebraic A1 family

Here assume [(V)](window-torus.md#scope) and use the
[sequence and order notation](word-specialization.md#orders).
Suppose $[B:b:c]$ is algebraic over the decimal field.
Write $a,b',e$ for the least weights of its normalized
primitive triple, $r,s,m,n$ for the limits of $m_1,m_2,m_3,n_3$
divided by $S=m_1+m_2$ and $G=m-n$.
If $a\ne b'$ and $\gcd(y,10)=1$, then
$$
 \boxed{\quad e-b'=G,\qquad
          n\le 2\big(G-\max(a-b',0)\big).\quad}             \tag{8}
$$
The unit hypothesis is automatic for $b'>0$.
If $n>0$ and the second inequality is strict, we have the
**exact** conclusion
$$
             v_p(c)-v_p(Q)=g\qquad(p=2,5)                   \tag{9}
$$
along the chosen ultrafilter.

To see this, both projective points are algebraic by
[specialization](word-specialization.md#result). The two
orders of $10^{m_2+m_3}B/c$ and $10^{m_3}b/c$ at zero are
$$
                s+m+a-e\ \ge\ \ell=m+b'-e .
$$
Their leading coefficients are positive along the
[positive specialization](word-specialization.md#zero).
Consequently $M_p/S\to\ell$ at both primes, even if the
orders tie. Also $1+Y$ has order zero since $\ell\ge0$.
The [dyadic sphere](common.md#c05) gives $e\ge\max(a,b')$
by comparing $v_2(\beta)$ with the denominator depths.
Hence $e>0$ and $z$ is a unit at both primes.
Since $y$ is a unit too, $v_p(X)=n_3$. On the positive
ray the sphere requires $|1+X|\ge1+Y$, so $n\le\ell$.

If $n<\ell$, we have $M_p>n_3$ for both primes.
For $n_3=1$ equation (1) at 5 gives $2D_5=1$.
For $n_3\ge2$ equation (3) gives $2D_2=n_3+1$ and
$2D_5=n_3$, also impossible. Therefore $n=\ell$,
which gives the first assertion of (8). For $n>0$,
(1) now gives
$$
          2(e-\max(a,b'))\ge n .
$$
For $n=0$ the same follows from $e\ge\max(a,b')$.

For strict inequality and $n>0$, the depth of $2+X+Y$
is $[p=2]$, so (1) forces $M_p=n_3$. This is (9).
When $s+a>b'$ we may also replace $Q$ in (9) by $b$.

### A consequence for small prime support

In the setting of the
[denominator radical theorem](word-radical.md#result)
in A1, suppose $s>r$. Then
$$
                        n=s,\qquad m=G+s .
$$
Indeed the three primitive entries are monomials, so
$b'-a=s-r>0$ and $e-b'=m-s$. Apply (8).
In particular all four normalized denominator and tail
lengths are rational in this case. If also $2G>s$,
(9) holds, with $Q$ replaceable by $b$ for $r>0$.
