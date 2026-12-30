# A1 with one digit in each outer denominator

<a id="result"></a>

## 1. Result

There is **no A1 lift with $1\le b_1,b_3\le9$**, for any middle
denominator or numerators. In particular the middle lengths need
no cutoff. The [trailing exclusion](word-trailing-blocks.md#result)
covers $t=m_2\le5$. For $t\ge6$ we give a finite congruence proof
with [a standalone check](../checks/a1/outer_digits.py).

Write $B=b_1$, $b=b_2$, $c=b_3$, $x=a_1$, $y=a_2$, $z=a_3$.
In A1 we have $n_3=1$, $k=n_2-t\ge1$. Put
$$
 M=10^t,\quad Z=10^k,\quad P=10BM+c,\quad
 \frac bP=\frac hv,\quad (h,v)=1,\quad
 l=v+10h,\quad C=l^2-100h^2=v(v+20h).
$$
Then $v\mid P$, $\beta=lP/v$, and
$l\mathcal R-10h r_2=v(10xMZ+z)/P$. Subtracting the squares
of this form and $l r_2-10h\mathcal R$ gives
$$
 \boxed{J^2=(vBc(10xMZ+z))^2-DP^2},\qquad
 D=C((cx)^2+(Bz)^2),\quad J=BcP(lr_2-10h\mathcal R).
$$
The right side is integral, so the rational $J$ is integral.

## 2. Finite parameters

Use the [denominator rules](word-trailing-blocks.md#denominators).
At every prime where the maximum denominator depth is unique,
$\beta$ has at least that depth. At 3 and 7 this also holds for
a tied maximum, by the nonsquare of $-1$ when exactly two tie,
and by divisibility when all three tie.

If a prime divides $h$, the depth of $b$ exceeds that of $P$,
and $\beta$ has exactly the depth of $P$. This rules out 3 and
7, and primes above 9 would give a unique maximum at $b$.
At 2 and 5 the depth of $P$ equals that of $c$ since $t\ge6$.
Thus $b$ would have to tie $B$ above $c$, impossible at 2 by
[dyadic parity](common.md#c05). Hence $h=1$, with $h=5$ also
allowed if $B=5$ and $c\ne5$. From $M/10\le b<M$ we obtain
$10Bh<v\le100Bh$ since $10hc/M<1$.

The word gives $\mathcal R/Z>x/(B+1)$, while
$r_2/Z<v/(10Bh)\le10$ and $r_3/Z\le9/10$. Hence
$$
 \frac{x^2}{(B+1)^2}<
 \frac{x^2}{100B^2}+\frac{v^2}{100B^2h^2}+\frac{z^2}{100c^2}.
$$
This implies $x<11(B+1)$ since $(B+1)^2/(100B^2)\le1/25$.
Also $\mathcal R>r_2$ gives $vy<h(10xMZ+z)$, so $v\le100hx$
by $y\ge MZ/10$ and $10hz<MZ$. Keep only $(B,x)=(c,z)=1$.

## 3. Local checks

* For $p=2,5$ put $a=v_p(B)$, $r=v_p(c)$, $s=v_p(v)\le r$.
  The denominator depths are $a,r+v_p(h)-s,r$, and the word
  depth is $r-s+v_p(l)$. Apply the unique maximum rule. For
  $r>0$ the word depth cannot exceed the maximum since $\alpha$
  is a unit. At 2 a positive maximum must be unique, $c$ even,
  and for maximum at least two the number one level below it
  must be even.
* For $p=3,7$ define $a,r$ as above. If $a\ne r$, then $P$
  has depth $\min(a,r)$, so $v_p(\beta)\ge\max(a,r)$ forces
  $p\nmid v$ and $p^{|a-r|}\mid l$. In all cases
  $v_p(P)\ge v_p(v)+\min(a,r)$, since if $p\mid v$ then
  $p\nmid l$. Thus $w\mid P$ where $w$ is $v$ stripped of 2
  and 5 and multiplied by the 3 and 7 parts of $\gcd(B,c)$.
  Multiplication by 10 permutes the residues modulo $w$.
  Traverse the cycle of $10B$ and keep the index $i$ of $-c$,
  if present. For cycle length $L$ this requires $t=i\bmod L$.
* Modulo $p^{7+v_p(2c)}$ for $p=2,5$, the square above reduces
  to $(vBcz)^2-Dc^2$. Test membership in the full square table.
  Indeed the cross terms contain $2c\cdot10M$ and the quadratic
  terms contain $(10M)^2$. Likewise the
  [Gaussian norm](common.md#c05) multiplied by $v^2$ is
  $v^2(10BMZ)^2+v^2c^2-CP^2$, congruent to $-20hvc^2$ at 2
  to the same precision. Require odd part $1\bmod4$ whenever
  the modulus determines it.

## 4. Exhaustion by periods

Run `python3 checks/a1/outer_digits.py` from the repository root.
For each modulus $p$ listed in the script use the first period
$d$ in the table with $10^d=1\bmod p$. Starting at $(0,0)$
modulo one, lift each surviving $(t,k)$ to **all** pairs modulo
the next $d$. Require $t=i\bmod\gcd(d,L)$ and test the boxed
square modulo each new $p$. Earlier tests persist since the
periods divide their successors. This keeps the residue of
every possible lift, including when one exponent is zero modulo
the period. The 14,296 inputs are tuples $(B,c,h,v,x,z)$.

| Period | New moduli | Tuples left | Pairs summed over tuples |
|---:|---:|---:|---:|
| 1 | 1 | 13189 | 13189 |
| 2 | 1 | 11392 | 19338 |
| 6 | 3 | 9386 | 36035 |
| 12 | 2 | 8025 | 33910 |
| 60 | 10 | 1141 | 1621 |
| 120 | 2 | 843 | 1706 |
| 360 | 8 | 132 | 163 |
| 2520 | 22 | 0 | 0 |

The last row excludes every $t\ge6$ and $k\ge1$ simultaneously.
