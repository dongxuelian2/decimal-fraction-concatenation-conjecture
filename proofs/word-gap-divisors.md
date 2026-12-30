# DD and A1. Recovering denominators from one numerator and a gap

<a id="result"></a>

## 1. Counting all multiples

For $M=m_1+m_2+m_3$, count all positive reduced triples in
[DD and A1](common.md#c01), including all choices of lengths
and all multiples of primitive numerator directions. The
unconditional upper bound is
$$
                     \boxed{10^{(318/389)M+o(M)}} .            \tag{1}
$$
The [bound for directions](word-denominator-planes.md#result)
is $10^{M/2+o(M)}$ with the denominators retained. Here we use
that proof along with two new divisor counts for groups with a
nontrivial shared factor. This improves the earlier
[all-multiples bound](word-integral-count.md#result) with
exponent $17/20$. The estimates do not rule out isolated
solutions or unbounded families.

Use the [factorization and log groups](word-gap-count.md#basic)
and the [decimal refinements](word-integral-count.md#result).
All logs have base ten. Put
$$
 \begin{gathered}
 R=s_\ell=\max(s_2,s_3),\quad \{i,\ell\}=\{2,3\},\quad
 k=s_2+s_3,\quad F=|R-k|,\\
 J=\gcd_s a_s,\quad a'_s=a_s/J,\quad j=\log J,\quad
 N_s=n_s-j,\quad w=\log(2^{v_2(a'_1)}5^{v_5(a'_1)}),\\
 b_s=C B_s u_s v_d v_e,\quad Y=(10^{m_2+m_3},10^{m_3},1),
 \quad L_s=Y_s B_s v_d v_e,\qquad \{s,d,e\}=\{1,2,3\},\\
 x=u_1,\quad y=u_i,\quad B_0=L_\ell u_\ell,\quad
 L_1x+L_i y+B_0=\beta/C=\rho xy u_\ell .
 \end{gathered}                                                 \tag{2}
$$
The $u_s,v_s$ are pairwise coprime and prime to 10.
As before take
$$
 \begin{gathered}
 (p,t,z)=\log(u_1,u_i,u_\ell),\qquad
 (a,b,r)=\log(v_1,v_i,v_\ell),\qquad v=a+b+r,\\
 c=\log C,\quad \sigma_s=\log B_s,\quad
 \sigma=\sigma_1+\sigma_i+\sigma_\ell,\quad \rho_0=M-c-p-t-z .
 \end{gathered}
$$
Here the logs on tuples are componentwise. In the calculation
split the groups further according to whether $v=0$ exactly.
Let $D$ be the log count of pairs of denominators and primitive
numerator directions in a group. We suppress $O(1)$ in log
sizes and $o(M)$ in log counts. By
[separation](word-separation.md#result) we can bound $D$ by
counting the denominators alone. Adding $j$ restores the
possible multipliers.

<a id="divisors"></a>

## 2. Two divisors when $v>0$

Recall the [sphere and gap identities](word-gap-count.md#gap).
For $B=\operatorname{lcm}_s B_s$ write
$$
 \begin{gathered}
 Z_s=a'_s(B/B_s)v_s u_d u_e,\qquad
 H^2=Z_1^2+Z_i^2+Z_\ell^2,\qquad v_s\mid H,\\
 E_s=a'_s(B/B_s)v_s u_\ell\quad(s=1,i),\qquad
 Z_1=E_1 y,\quad Z_i=E_i x,\quad
 \delta=H-Z_\ell=v_\ell G>0,\\
 g=c+\sigma+p+t+z+v-r+2F-j-R,\qquad
 \gamma=\begin{cases}
 g &\ell=2,\\
 g-m_\ell+\sigma_\ell &\ell=3.
 \end{cases}
 \end{gathered}                                                 \tag{3}
$$
The integer $G\ll10^g$ costs at most $\gamma$ to choose in log
count. Indeed for $\ell=3$ it is divisible by the part of
$10^{m_3}$ left after division by $\gcd(10^{m_3},B_3)$ by
[the last block congruence](word-integral-count.md#gap).

For $v>0$ we have both upper bounds
$$
 \boxed{\begin{aligned}
 \mathsf G&=c+v+z+\gamma+N_i,\\
 \mathsf E&=c+v+z+\gamma+N_1-w .
 \end{aligned}}                                                 \tag{4}
$$
Choose $C$, the three $v_s$, $u_\ell$ and $G$. Reduction
of the sphere modulo $y$ gives
$\delta^2\equiv E_i^2 x^2$, since $y$ divides $Z_1,Z_\ell$.
Also $L_1x\equiv-B_0\bmod y$. The same calculation at $x$
gives the two divisibilities
$$
       y\mid(\delta L_1)^2-(E_i B_0)^2,\qquad
       x\mid(\delta L_i)^2-(E_1 B_0)^2 .                       \tag{5}
$$

**Neither integer in (5) vanishes.** For $s=1,i$, at each
prime of $v_s$ the numbers $H,Z_s$ vanish and $Z_\ell$ is
a unit, by reduction of the original fractions. Thus
$\gcd(\delta,v_1v_i)=1$. If the first integer were zero,
positivity and cancellation in $\delta L_1=E_i B_0$ would give
$$
      v_\ell^2 G Y_1 B_1
        = a'_i (B/B_i)Y_\ell B_\ell v_1 v_i u_\ell^2 .        \tag{6}
$$
The left side is coprime to $v_1v_i$. The right side is coprime
to $v_\ell$, since $v_\ell\mid b_i$ and $a'_i$ is coprime to
$b_i$. Hence all $v_s$ would equal one. The other equality
interchanges $1,i$, with the same contradiction.

For $\mathsf G$ choose $a'_i$ at cost at most $N_i$. The first
integer in (5) now gives only divisor choices for $y$. Then
$x\mid L_i y+B_0$ by (2), determining the remaining factor up
to divisor choices. For $\mathsf E$ choose $a'_1$ at cost
$N_1-w$ with its decimal part fixed. Use the second integer
in (5) and then $y\mid L_1 x+B_0$. All integers in these
divisor counts have size $10^{O(M)}$ by [C11](common.md#c11).

<a id="bounds"></a>

## 3. Other bounds used in the combination

Use the following bounds on $D$ for every group.
$$
 \begin{array}{ll}
 \mathsf A=c+v+t+z,&\mathsf B=c+v+p+z,\\
 \mathsf Q=M-c-\sigma_1-2p,&
 \mathsf T=M-c-\sigma_3-2\log u_3,\\
 \mathsf N=(M-c-\sigma)/2,&
 \mathsf U=c+r+z+\rho_0-\sigma_i+\sigma_1 .
 \end{array}                                                   \tag{7}
$$
The first two are the [basic counts](word-gap-count.md#basic).
Use [both end quotients](word-denominator-planes.md#ends) for
$\mathsf Q,\mathsf T$ and [homogeneous planes](word-denominator-planes.md#result)
for $\mathsf N$.

For $\mathsf U$ use the
[one private factor count](word-quotient-count.md#one) at
$\ell$, enumerating only the part of $\rho$ prime to 10. We
explain the saving also when $i=2$. For $\pi=2,5$ write
$e_s=v_\pi(B_s)$. If $e_i>e_1$ and $e_i\ne e_\ell$, the unique
maximum gives $v_\pi(\rho)\ge\max(e_i,e_\ell)$ by [C04](common.md#c04)
after removing $C$. If $e_i=e_\ell>e_1$, then $\pi=2$ is
impossible by [C05](common.md#c05). At 5, $m_2+m_3\ge
2e_i\log_{10}5\ge e_i$ so all three terms of $\beta/C$ are
divisible by $5^{e_i}$. Thus the decimal part of $\rho$ has
log at least $\sigma_i-\sigma_1$ in total. It takes only
polynomially many values, proving $\mathsf U$.

Finally take $\mathsf Z$ from
[the determinant bound (4)](word-integral-count.md#shear),
$\mathsf S,\mathsf P$ from
[the gap bounds (8)](word-integral-count.md#gap) and the
nonnegative forms $\mathtt u,\mathtt w,\mathtt f$ from (9)
there. In the group $v=0$ also use $\mathtt i=-v=0$.
Only the groups $v>0$ use $\mathsf G,\mathsf E$.

<a id="weights"></a>

## 4. Integer certificate

Use the [weight convention](word-integral-count.md#weights)
with target $318M/389-j$. Each string below puts the indicated
positive integer weight on the following letter. Uppercase
letters are bounds on $D$, lowercase letters are nonnegative
forms. For total uppercase weight $d$ and weighted sum $U$
of **all** forms, test that
$$
                      d(318M/389-j)-U                          \tag{8}
$$
has nonnegative coefficients on
$c,\sigma_1,\sigma_i,\sigma_\ell,p,t,z,a,b,r,j,k,R,w$.

There are $2\cdot2\cdot2\cdot3\cdot2\cdot2=96$ cases.
Choose the sign of $k-R$, the index $\ell$, the maximizing
terms of $\mathsf S,\mathsf P,\mathsf Z$ and whether $v=0$.
Either choice at a tie suffices. For each case at least one
of the strings uses only available letters and passes (8).

<!-- gap-divisor-certificate -->
~~~text
46B23Q109S20f40N155i 189Q660P330u280f3T846N282U 76P41w20f19T98N38U
7S250P100f7T200N50U379i 306B9S612P306w560f510N417U 2A1Q2Z2u5N2E
26A21Q36Z34u91N34E 42P15u18w20f60N15U87i 420A177Q210Z630P420u440f39T978N66U
2100A1153Q1260Z3570P2380u2360f241T5742N354U 3Q1Z3P4u7w4T10N11i 38B19Z19S22w20f60N19G
64B7Q25Z11S25w20f40N25G 96B48Z5S48w40f80N48G21U 680B360Z49S340w280f560N340G189U
1138B144Q450Z237S425w340f680N425G 1710B1026Z969S1119w1000f114T3228N969G 3450Q1026Z2907P4962u7872w20f4419T10836N12603i
38B38Z19S57P47w60f19T180N38G 102A51Z72S51u140f174N51E 94A32Q64Z47S141P64u200f318N64E
230B182Q67Z201P134u40f80N44U295i 114Z171P243w100f114T642N57G 862B230Q201Z603P402w80f160N356U925i
2082A918Z1071S1155u2320f2796N144G723E 969A513B2052Z2907P4125w1660f2166T9312N969G 1482B2052Z969S2907P2391w3020f1197T9516N1938G
3966A2016Q3456Z2367S7101P3264u9800f16734N3264E 14626B3896Q3618Z10251P6834w1460f2920N6095U15022i 11702B9268Q3618Z10251P6834u2140f4280N2287U14342i
~~~

The [checker](../checks/word/gap_divisors.py) evaluates
$180\cdot389$ times (8) on the fourteen coordinate vectors
using only integers. Since $U\ge dD-o(M)$ and $d>0$, this
gives $D+j\le318M/389+o(M)$ in every group. Summation over
polynomially many groups proves (1).
