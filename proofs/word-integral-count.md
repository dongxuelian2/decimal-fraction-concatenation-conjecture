# DD and A1. A joint count including all multiples

<a id="result"></a>

## 1. Result

Let $M=m_1+m_2+m_3$. Count all positive reduced lifts in
[the original problem](common.md#c01) with $k=s_2+s_3\ge1$,
including all length profiles at this $M$. Unconditionally,
$$
\begin{array}{l|c}
 \text{objects counted} & \text{upper bound}\\ \hline
 (b_1,b_2,b_3,a_1,a_2,a_3) & 10^{(17/20)M+o(M)}\\
 (b_1,b_2,b_3,[a_1:a_2:a_3]) & 10^{(4/7)M+o(M)}
\end{array}                                                       \tag{1}
$$
For the second row see [the quotient count](word-quotient-count.md#result).
Here we prove the first. These estimates leave open whether there
is even one lift.

For stronger estimates see [the plane count](word-denominator-planes.md#result)
and [the two gap divisors](word-gap-divisors.md#result).

We refine [the gap argument](word-gap-count.md#basic) and use
its notation (2)–(4), (8)–(10), with base-ten logs. In particular
$\ell\in\{2,3\}$ maximizes $s_\ell=R$, $i$ is the other index,
$F=|R-k|$, $J=\gcd_s a_s$, $j=\log J$ and $N_s=n_s-j$.
For $a'=a/J$, let
$$
        w_s=\log\big(2^{v_2(a'_s)}5^{v_5(a'_s)}\big),
        \qquad w=w_1 .
$$
Fix all six lengths, the $B_s$ and the decimal parts of the
$a'_s$, and group the other log parameters in unit intervals
as before. The number of groups is polynomial in $M$.
Choosing $a'_s$ now costs at most $N_s-w_s$ in log count.
We bound the log count $D$ of pairs $(b,a')$ in a nonempty
group. Add $j$ to restore all possible multipliers. Throughout
we suppress additive $O(1)$ in log sizes and $o(M)$ in log
counts.

<a id="denominators"></a>

## 2. Bounds from denominators alone

Use sans serif letters for upper bounds on $D$. Write
$\rho_0=M-c-p-t-z$, $\lambda=\sigma_3-\sigma_1$. We use
$$
\begin{array}{ll}
 \mathsf A=c+v+t+z, &\mathsf B=c+v+p+z,\\
 \mathsf C=c+v+p+t, &\mathsf Q=M-c-\sigma_1-2p,\\
 \mathsf L=c+a+p+\rho_0, &\mathsf H=c+r+z+\rho_0,\\
 \mathsf X=\mathsf L-\lambda, &\mathsf Y=\mathsf H-\lambda,\\
 \mathsf F=\mathsf Q-\min(\sigma_3,3m_3/10).
\end{array}                                                       \tag{2}
$$
The first four are [the basic counts](word-gap-count.md#basic).
The next two follow from [eliminating two shared factors](word-quotient-count.md#one)
and the last three from [decimal divisibility](word-quotient-count.md#decimal).

If any of $r\ge p+t$, $a\ge t+z$, $b\ge p+z$ holds,
use $\mathsf I=c+v$ by
[the count with two private parts fixed](word-quotient-count.md#two).
Otherwise that same count gives
$$
 \mathsf I=c+v-r+p+t,\quad
 \mathsf J=c+v-a+t+z,\quad
 \mathsf K=c+v-b+p+z .                                          \tag{3}
$$

<a id="shear"></a>

## 3. A congruence before applying the sextic determinant

We claim
$$
 \mathsf Z=c+N_1+N_i+N_\ell-w+
                \frac{\max(0,M-R+j-10c-4v)}{18}.              \tag{4}
$$
Fix $a'$ and use the [sextic equation](word-sextic-count.md#equation)
for the primitive denominator coordinates $x=b/C$.
For $R_0=\rho^\circ$, the part of $\rho$ prime to 10,
$$
       R_0\mid\alpha',\qquad d=\log R_0\ge2c+2v,\qquad
       Y\cdot x\equiv0\bmod R_0 .
$$
Indeed $H=B V\alpha'/\rho$ is integral with $B$ supported on
2 and 5, and $\rho$ is coprime to $V=v_1 v_i v_\ell$.
See [the lower bound on the quotient](word-quotient-count.md#one).
Thus $R_0$ costs only divisor choices.

Put $x=Lx'$ where
$$
              L=\begin{pmatrix}
                 1&0&0\\0&1&0\\-Y_1&-Y_2&R_0
                \end{pmatrix}.
$$
The new coordinates are integral and primitive since $x$ is.
After this substitution the equation before removing content is
$$
 (\alpha' x_1x_2x_3)^2-R_0^2(x'_3)^2
               \sum_h(a'_h)^2\prod_{s\ne h}x_s^2 .              \tag{5}
$$
Its content divides $R_0^2\,10^{2w_2}$. At a prime outside
$R_0$ the substitution is invertible locally. At 2 and 5
use the original coefficient $-(a'_2)^2$ of $x_1^2 x_3^4$.
At any other such prime choose $a'_h$ a unit and set $x_h=0$
in the original equation, leaving a nonzero polynomial.
For $\pi\mid R_0$ divide (5) by $R_0^2$. If $\alpha'/R_0$
is a unit at $\pi$, the first term has a nonzero coefficient
polynomial at degree zero in $x'_3$ modulo $\pi$.
Otherwise the sum in the second term remains nonzero on
$Y\cdot x=0$ modulo $\pi$. Set $x_h=0$ with $a'_h$ a unit,
so the other two coordinates are proportional by a unit.
This proves the content claim.

Let $P$ be the primitive polynomial obtained from (5).
With $T_s=10^{m_s-c}$ and $U=L^{-1}\operatorname{diag}(T_s)$
we have $x'=U y$, $|y_s|\le1$, and
$$
 \log|\det U|=M-3c-d,\qquad
 \log\|P(Uy)\|\ge 2(2M+R-j-3c-d-w_2)-O(1).                  \tag{6}
$$
For the coefficient bound use the same $x_1^4 x_i^2$ term
as in the sextic proof before removing content.

Here are details of [the minors estimate](word-sextic-count.md#minors)
for this triangular box. Use auxiliary degree $n\ge6$ and
$N(n)=\binom{n+2}2$. Write $S_n$ for the matrix mapping the
column of degree $n$ monomials at $y$ to that at $U y$.
By triangularity and symmetry
$\det S_n=(\det U)^{nN(n)/3}$. For the integral evaluation
matrix $E$ at $x'$ and multiplication matrix $A$ of $P$,
the corresponding real matrices at $y$ and for $P(Uy)$ are
$$
        E_y=E S_n^{-\top},\qquad A_y=S_{n-6}^{-1} A S_n .
$$
Under full row rank the common multiplier $z_*$ of complementary
minors for $E,A$ is a nonzero integer as before. For $E_y,A_y$
its absolute value becomes
$|z_*\det S_{n-6}/\det S_n|$. Indeed the complementary minors
identity is equivalent, up to a fixed sign, to
$\det(E B_0^\top)=z_*\det\binom{A}{B_0}$ for every test
matrix $B_0$ with the same shape as $E$. Substitute
$B_0 S_n^{-1}$ and use the two transformations above.

The evaluation minors at $y$ are bounded in terms of $n$ alone
and a multiplication minor has absolute value at least a positive
constant depending only on $n$ times $\|P(Uy)\|^{N(n-6)}$ by
the same compactness argument. Hence
$$
 \begin{aligned}
 \log |z_*|
 &\le \frac{nN(n)-(n-6)N(n-6)}3\log|\det U|
             -N(n-6)\log\|P(Uy)\|+O_n(1)\\
 &\le n^2(M-R+j-6c-2d+w_2)+O(nM)+O_n(1).
 \end{aligned}
$$
The triangular change preserves geometric irreducibility and
smoothness at the rational points, and the heights of both
$P$ and the $x'$ have logs $O(M)$. Thus the
[smooth residue class argument](word-sextic-count.md#classes)
applies verbatim with exponent
$\max(0,M-R+j-6c-2d+w_2)/18$. Use $d\ge2c+2v$.
Choosing $a'_2$ saves $w_2$, which absorbs $w_2/18$.
We keep the separate saving $w$ on $a'_1$. Restoring $C$
proves (4).

<a id="gap"></a>

## 4. Spending the last block congruence twice

We continue to use the [sphere and gap](word-gap-count.md#gap)
and [lattice constraints](word-gap-count.md#lattice). Recall
$$
 \begin{gathered}
 q=c+\sigma+p+t+z+v,\qquad g=q-r+2F-j-R,\qquad
         1\le G=(H-Z_\ell)/v_\ell\ll10^g,\\
 x=u_1,\quad y=u_i,\qquad Z_1=E_1 y,\quad Z_i=E_i x,\qquad
 E_s=a'_s(B/B_s)v_s u_\ell\quad(s=1,i),\\
 d_\pi=\max(0,\min(m_3,n_3)-v_\pi(B_3)),\qquad
          v_\pi(H-Z_3)\ge d_\pi\quad(\pi=2,5).
 \end{gathered}                                                  \tag{7}
$$
Put
$$
 \begin{aligned}
 e_*&=
 \begin{cases}
 m_\ell-3\sigma_\ell-\sigma_i-\sigma_1-w &\ell=3,\\
 0&\ell=2,
 \end{cases}\\
 E_*&=
 \begin{cases}
 m_\ell-\sigma_\ell+e_* &\ell=3,\\
 m_i-\max(0,R-k)-2\sigma_i-\sigma_\ell-w &\ell=2.
 \end{cases}
 \end{aligned}
$$
We claim
$$
 \begin{aligned}
 \mathsf S &= c+v+N_1+N_i-w+\max(0,p+t-2r-e_*),\\
 \mathsf P &= c+v+z+N_1+N_i-w+\max(0,T_1,T_2),\\
 T_1&=(p+t+g-z-r-v-E_*)/3,\qquad
 T_2=(p+t-b_*)/2,\quad b_*=3r+c+v+j-F-\sigma_3 .
 \end{aligned}                                                  \tag{8}
$$
The following quantities are nonnegative up to $O(1)$,
where the last applies only to $\ell=3$.
$$
 \begin{gathered}
 \mathtt u=N_1,\qquad \mathtt w=N_i,\qquad \mathtt g=g,\\
 \mathtt f=w-3\min(m_3,n_3)/20+\sigma_3/2+\sigma_i+\sigma_\ell,
       \qquad \mathtt l=g-m_\ell+\sigma_\ell\quad(\ell=3).
 \end{gathered}                                                  \tag{9}
$$

First let $\ell=3$. The conditions in (7) give the divisibility
of $G$ by both prime powers, proving the assertion about
$\mathtt l$. We also have
$$
          (E_1 y)^2+(E_i x)^2\equiv0\bmod{\pi^{d_\pi}} .
$$
Write $h_s=v_\pi(E_s)$. If $d_\pi>h_1+h_i$, the two depths
are equal, since $x,y$ are units. Divide by the common power
$\pi^{2h_1}$. Up to a choice of square root of $-1$,
$y/x$ is fixed modulo $\pi^{d_\pi-h_1-h_i}$. The total
log index for the ratio at these primes, using zero whenever
the exponent is negative, is at least
$$
       m_\ell-\sigma_\ell-w-w_i
          -(\sigma_i+\sigma_\ell)-(\sigma_1+\sigma_\ell)
            = e_*-w_i .
$$
Here $B/B_s$ divides the product of the two other $B$ factors.
The ratio condition is independent of the divisibility of
$G$ since it has unit coefficient of $y$ and does not involve
$G$. It also applies before choosing $u_\ell$, as the common
unit $u_\ell$ cancels.

Thus in the [spacing calculation](word-gap-count.md#gap)
the log modulus $2r$ increases to at least $2r+e_*-w_i$,
and in the lattice (11) there the last term of the log index
can be taken to be $E_*-w_i$. The cost $N_i-w_i$ for
choosing $a'_i$ absorbs the loss of $w_i$ inside either
maximum. For $\ell=2$ the spacing calculation needs no change.
In the lattice argument at (13) there, the decimal part of
$E_1$ has log at most $w+\sigma_i+\sigma_\ell$, giving
the stated $E_*$ for this case as well.

For $\mathtt f$, at 2 the valuation of a sum of two squares
is at most twice the smaller depth plus one. Apply this to
$Z_1^2+Z_i^2$ when $\ell=3$ and to
$(v_\ell G-Z_i)^2+Z_1^2$ in (13) there when $\ell=2$.
Both sums are divisible by $2^{d_2}$. Consequently
$$
 w+\sigma_i+\sigma_\ell
     \ge v_2(E_1)\log_{10}2
     \ge \tfrac3{20}\min(m_3,n_3)-\sigma_3/2-O(1).
$$

<a id="plane"></a>

## 5. The plane coefficient

For $\mathsf P$ we must still justify the improved $b_*$
in (8). In [the lattice covering](word-gap-count.md#cover)
every plane used has right side $m$ divisible by the lattice
index $K$, which in turn is divisible by $v_\ell^2$ from
the ratio condition. The only use of the cutoff on the
coefficient $L$ of $G$ in [the plane count](word-gap-count.md#planes)
is in (16) there with $\theta\ne0$. In that case
$$
               L\theta B_0=v_\ell m,\qquad
               \gcd(v_\ell,B_0)=1 .
$$
Thus the numerator of $L\theta$ in lowest terms is divisible
by $v_\ell^3$. Its denominator still divides $B_3$, giving
$|L\theta|\ge v_\ell^3/B_3$. Since
$|\theta|\ll10^{q+F-j-M+c}$, this rules out the exceptional
case for $|L|<c_0 10^{b_*}$ with $c_0$ sufficiently small.
The covering proof now gives (8), using the improved log
index for $T_1$ and this cutoff for $T_2$.

<a id="weights"></a>

## 6. Integer certificate

The linear forms (2)–(4), (8) and (9) suffice. To specify
which forms to use, consider the following independent choices.

1. $R\ge k$ or $k\ge R$, to expand $F$ and $\max(0,R-k)$.
2. $\ell=2$ or $\ell=3$. In the first case
   $\min(m_3,n_3)=m_i-\max(0,R-k)$, in the second it is $m_\ell$.
3. Either maximizing term in $\mathsf S$.
4. Any of the three maximizing terms in $\mathsf P$.
5. The single bound $\mathsf I$ or all three in (3).
6. Either maximizing term in $\mathsf Z$.
7. Either minimizing term in $\mathsf F$.

At ties take either applicable choice. This gives 192 cases.
For each, **at least one** of the following strings applies.
Each positive integer is the weight on the letter immediately
after it, with uppercase denoting bounds and lowercase denoting
(9). Let $d$ be the sum of just the uppercase weights and
$U$ the sum of all weighted forms. Applicability means all
letters are available and
$$
                  d(17M/20-j)-U                              \tag{10}
$$
has nonnegative coefficients in the nonnegative variables
$c,\sigma_1,\sigma_i,\sigma_\ell,p,t,z,a,b,r,j,k,R,w$.
For example the first string tests
$20(17M/20-j)-4\mathsf A-4\mathsf B-3\mathsf S-7\mathsf P-2\mathsf I$.

<!-- integral-certificate -->
~~~text
4A4B3S7P2I                                          3L11S6P20I3w
35A21B32S12P6u                                      27B7Q6Z12S7I1J12w6g
79B22Q18Z38S22I1J34w17g                             9A17B1C4Z8S1I8w4g
5B9Q4Z8S9I5K8u4g                                    17A9B1C4Z8S1I8u4g
3Q3H32S12P50I6u                                     83A151B7C36Z76S7I68w34g
53B79Q36Z76S79I37K68u34g                            151A83B7C36Z76S7I68u34g
3B8S9P20I3w                                         19B1Q13S17P10F
6A3Z22S9P40I6u                                      5H23S38P33F14Y47K19u
30B33Q37H37S42P6Y15K21u                             17A26S76P17F55Y89K38w
102B102Q54Z371S153P578I102u                         1A4Z3S5P6F21K8w4l
9A4Z3S5P6F13K8u4l                                   13A6Z12P9F1I19K12u2l
27B23H14S24P7F3Y1I1J12w                             19Q12Z24P3I62K24w4l
3A18Z14S24P28F93K34w17l                             23A18Z38P28F28I45K34u17l
78B90Q21Z64S63P25Y39K42u                            29B7L18Z183S54P115Y194I54w
107A54Z114P84F8I173K102u13l                         173Q108Z228P21I550K204w26l
714B108Z331S306P300F241Y306w                        450B509Q126Z359S357P148Y211K238u
699B530H491S606P210F225Y39J303w                     66B99Q42Z114P114I45K84u42g20f
363B105Q78Z234P12F102X51I75J240w40f                 324B15Q57Z324P90F210I144w57g200f
705B879Q378Z1128P1044I306K714u357g220f              2568B366Z1201S1098P1080F847Y1098w
1906B90Q342Z1982P540F1260I826w323g1200f             463B149L324Z3093S918P1931Y3322I918w
6105B993Q1404Z3978P996F1914X801I1389J4164w1240f
~~~

This is a finite test on integers. For each case substitute
[the lengths and log identities](word-gap-count.md#basic)
(2) and (4) there, expand the specified forms, and evaluate
180 times (10) on each of the fourteen standard basis vectors.
Discard strings with unavailable letters and try the others
until all fourteen values are nonnegative for one string.
The [checker](../checks/word/integral_count.py) performs this
test directly on the displayed list. Since $d>0$ and
$U\ge dD-o(M)$, we have $j+D\le17M/20+o(M)$ in every group.
Summation proves (1).
