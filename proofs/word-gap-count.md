# DD and A1. Counting with the integral gap on the sphere

<a id="result"></a>

## 1. Two unconditional bounds

Let $M=m_1+m_2+m_3$. Count all positive reduced lifts in
[the original problem](common.md#c01) with $k=s_2+s_3\ge1$,
including all length profiles at this $M$. Then

$$
\begin{array}{l|c}
 \text{objects counted} & \text{upper bound}\\ \hline
 (b_1,b_2,b_3,a_1,a_2,a_3) & 10^{(7/8)M+o(M)}\\
 (b_1,b_2,b_3,[a_1:a_2:a_3]) & 10^{(3/5)M+o(M)}
\end{array}                                                       \tag{1}
$$

The brackets identify proportional numerators at the **same**
denominators. These estimates improve the
[spacing bounds](word-spacing.md#result) $33/35$ and $5/8$.
Neither gives nonexistence. The shorter proof for the second
row ends in [Section 2](#basic).
For stronger bounds see [the quotient calculation](word-quotient-count.md#result)
and [the combined count](word-integral-count.md#result).

For the first row the difficulty is a primitive direction admitting
many multiples. Two of its entries are then small. Fix those entries
and use the integral gap between the radius and the remaining
coordinate on the sphere. The two unfixed private denominator
factors and this gap lie in a small number of lattices in three
dimensions. We give a divisor bound **on each plane** used to
cover their intersection with the box. This includes the planes
for which both of the usual divisibility tests vanish.

<a id="basic"></a>

## 2. Counts by fixing factors

Use base-ten logs. By [C11](common.md#c11) we can fix the six
lengths at polynomial cost. Set $J=\gcd(a_1,a_2,a_3)$,
$a'_s=a_s/J$, $C=\gcd(b_1,b_2,b_3)$ and
$$
\begin{gathered}
 j=\log J,\quad c=\log C,\quad N_s=n_s-j,\qquad
 R=\max(s_2,s_3)=s_\ell,\quad \{i,\ell\}=\{2,3\},\quad F=|R-k|,\\
 n_1=m_1+R-k+O(1),\qquad n_i=m_i+k-R,\qquad n_\ell=m_\ell+R .
\end{gathered}                                                    \tag{2}
$$
The first length estimate follows from
[the word comparison](word-line-search.md#filter).
In particular $0<k\le2R$. For each log parameter use unit
intervals throughout. Their number is polynomial and for the
linear estimates below we suppress additive $O(1)$ from these
intervals. Also suppress $o(M)$ from boundedly many divisor
counts on nonzero integers of size $10^{O(M)}$.

Let $D$ denote the log of the number of pairs $(b,a')$ in a
nonempty group. Each pair costs at most $10^{j+O(1)}$ to restore
all possible $J$. By [separation](word-separation.md#result)
any upper bound on the log count of $b$ alone applies to $D$
up to $o(M)$.

Use [the denominator factorization](word-spacing.md#denominators)
$$
\begin{gathered}
 X=(10^{n_2+n_3},10^{n_3},1),\quad Y=(10^{m_2+m_3},10^{m_3},1),
       \quad \alpha'=X\cdot a',\quad \beta=Y\cdot b,\\
 b_s=C B_s u_s v_d v_e,\qquad L_s=Y_s B_s v_d v_e
                  \quad(\{s,d,e\}=\{1,2,3\}),\\
 \beta'=\beta/C=L_1u_1+L_i u_i+L_\ell u_\ell=\rho u_1u_i u_\ell,
                     \qquad \rho\in\mathbb Z_{>0}.
\end{gathered}                                                    \tag{3}
$$
The $B_s$ are supported on 2 and 5 and have only polynomially
many choices. The six $u_s,v_s$ are pairwise coprime and prime
to 10. Our notation for the logs is
$$
\begin{gathered}
 \sigma_s=\log B_s,\quad \sigma=\sigma_1+\sigma_i+\sigma_\ell,\quad
 (p,t,z)=(\log u_1,\log u_i,\log u_\ell),\quad u=p+t+z,\\
 (a,b,r)=(\log v_1,\log v_i,\log v_\ell),\quad v=a+b+r,\\
 m_1=c+\sigma_1+p+b+r,\quad m_i=c+\sigma_i+t+a+r,\quad
 m_\ell=c+\sigma_\ell+z+a+b,\\
 M=3c+\sigma+u+2v,\qquad \rho_0=M-c-u=\log\rho .
\end{gathered}                                                    \tag{4}
$$
Here $a,b$ without indices in linear expressions are scalar logs.

Use letters in sans serif for upper bounds on $D$. We have
$$
\begin{array}{ll}
 \mathsf A=c+v+t+z, &\mathsf B=c+v+p+z,\\
 \mathsf C=c+v+p+t, &\mathsf Q=M-c-\sigma_1-2p,\\
 \mathsf L=c+v+p+\rho_0, &\mathsf H=c+v+z+\rho_0 .
\end{array}                                                       \tag{5}
$$
First choose $C,B_s,v_s$. In $\mathsf A,\mathsf B,\mathsf C$
choose two of the $u_s$. The third divides the sum of the two
chosen terms in (3). For $\mathsf Q$ choose the positive integer
$(L_2u_2+L_3u_3)/(v_1u_1)$. Its log is at most
$m_2+m_3-c-a-p$. Multiplying it by $v_1$ and adding $L_1$
gives a multiple of $u_2u_3$. This determines $u_2,u_3$ up to
divisor choices and then gives $u_1$. For $\mathsf L,\mathsf H$
choose $\rho$ and $u_s$ with $s=1,\ell$ respectively and use
$$
 (\rho u_s u_d-L_e)(\rho u_s u_e-L_d)=\rho L_s u_s^2+L_dL_e . \tag{6}
$$

Now $5D\le 2\mathsf B+2\mathsf C+\mathsf Q
=3M-3c-2\sigma-\sigma_1$ by (4), proving the second row of (1).

<a id="gap"></a>

## 3. The small coordinates and the gap

Two more upper bounds on $D$ are
$$
\begin{aligned}
 \mathsf S&=c+v+N_1+N_i+\max(0,p+t-2r),\\
 \mathsf Z&=c+N_1+N_i+N_\ell+(M+m_1)/18.
\end{aligned}                                                     \tag{7}
$$
For $\mathsf Z$ choose the three primitive numerators, use
[the sextic count](word-sextic-count.md#result) for the denominator
direction, then restore $C$. We have weakened the exponent there
by dropping $-k-6c$ inside the maximum.

For $\mathsf S$ and the next count put
$$
\begin{gathered}
 B=\operatorname{lcm}_s B_s,\quad V=v_1 v_i v_\ell,\quad
 q_*=\operatorname{lcm}_s b_s=C B V u_1u_i u_\ell,\quad
 \log q_*\le q=c+\sigma+u+v,\\
 Z_s=q_*a'_s/b_s,\quad H=q_*\alpha'/\beta=B V\alpha'/\rho,\quad
 H^2=Z_1^2+Z_i^2+Z_\ell^2.
\end{gathered}                                                    \tag{8}
$$
The $Z_s$ are integers and so is $H$ since its square is.
Each $v_s$ divides both $Z_s$ and $H$, the latter since
$\beta'$ is a unit at each prime of $v_s$ by (3).
In particular $v_\ell^2\mid Z_1^2+Z_i^2$. Fix $C,B_s,v_s$
and $a'_1,a'_i$. Cancelling the common $u_\ell$ from $Z_1,Z_i$
leaves the ratio $u_1/u_i$ fixed modulo $v_\ell^2$ up to
the choice of a square root of $-1$. All factors in this
ratio calculation are units by coprimality. Such roots cost
$10^{o(M)}$ by the Chinese remainder theorem. For each choice
the distinct real ratios are spaced by at least
$10^{2r-2t-O(1)}$ in a range of length $O(10^{p-t})$.
Each ratio determines a coprime pair. Recover $u_\ell$ as a
divisor by (3). This proves $\mathsf S$ as in
[the spacing argument](word-spacing.md#multiples).

The positive integer gap
$$
 G=(H-Z_\ell)/v_\ell
   =\frac{Z_1^2+Z_i^2}{v_\ell(H+Z_\ell)}
   \ll 10^g,\qquad g=q-r+2F-j-R                                  \tag{9}
$$
gives $g\ge -O(1)$, since the two small coordinates are
$O(q_*10^{F-j})$ while $Z_\ell\gg q_*10^{R-j}$.

<a id="lattice"></a>

## 4. Congruences in three variables

Fix $C,B_s,v_s,u_\ell,a'_1,a'_i$ at cost $10^{W+o(M)}$ where
$W=c+v+z+N_1+N_i$. Write
$$
\begin{gathered}
 x=u_1,\quad y=u_i,\quad B_0=L_\ell u_\ell,\qquad
 \beta'=L_1x+L_i y+B_0,\\
 Z_1=E_1y,\quad Z_i=E_i x,\quad
 E_s=a'_s(B/B_s)v_s u_\ell\quad(s=1,i),\qquad
 Z_\ell=a'_\ell(B/B_\ell)v_\ell xy .
\end{gathered}                                                    \tag{10}
$$
The triples $(x,y,G)$ lie in a union of $10^{o(M)}$ sublattices
of $\mathbb Z^3$ of indices $K$ with
$$
\begin{gathered}
 z+2r+a+b+E-O(1)\le\log K\ll M,\\
 E=
 \begin{cases}
 m_\ell-\sigma_\ell & \ell=3,\\
 m_i-\max(0,R-k)-2\sigma_i-\sigma_\ell-N_1 & \ell=2 .
 \end{cases}
\end{gathered}                                                     \tag{11}
$$

Indeed $u_\ell\mid L_1x+L_i y$, with unit coefficients, and
$y/x$ is prescribed modulo $v_\ell^2$ as above. Modulo $v_1$
we have $(v_\ell G)^2+Z_i^2\equiv0$ since $v_1$ divides $H,Z_1$.
This prescribes $G$ as a linear function of $x$ up to a root
of $-1$. Modulo $v_i$ it is likewise a linear function of $y$.
Those moduli are pairwise coprime. They supply the first four
terms in the lower bound of (11).

For the remaining term let $\pi=2,5$ and put
$d_\pi=\max(0,\min(m_3,n_3)-v_\pi(B_3))$. Then
$$
 v_\pi(H-Z_3)\ge d_\pi,\qquad
 \beta'(H-Z_3)=(q_*/C)(\alpha'-a'_3)-(\beta'-b_3/C)Z_3 .
                                                                  \tag{12}
$$
In fact the right hand side is divisible by $\pi^{\min(m_3,n_3)}$
and $v_\pi(\beta')=v_\pi(B_3)$ whenever $d_\pi>0$.
For $\ell=3$ this is a condition on $G$ of log index at least
$m_\ell-\sigma_\ell$ using both primes.

For $\ell=2$ we have $i=3$. Use
$$
 (v_\ell G-Z_i)^2+Z_1^2=2(H-Z_i)(H-Z_\ell).                    \tag{13}
$$
Write $w_\pi=v_\pi(E_1)=v_\pi(Z_1)$. At 5 factor the left
side over $\mathbb Z_5$ using a square root of $-1$.
The smaller valuation is at most $w_5$ by subtraction,
so one linear factor has depth at least $d_5-w_5$. At 2
the valuation of a sum of two squares is at most one plus
twice the smaller valuation of the entries. Thus both entries
have depth at least $d_2/2$ and in particular
$v_\ell G-Z_i$ has depth at least $d_2-w_2$.
These linear conditions have unit coefficient of $G$.
Ignoring negative depths, they have combined log index at least
$$
 \min(m_i,n_i)-\sigma_i-\sum_{\pi=2,5} w_\pi\log\pi
 \ \ge\ m_i-\max(0,R-k)-2\sigma_i-\sigma_\ell-N_1 .
$$
Here the part of $E_1$ supported on $2,5$ is at most
$10^{N_1} B_i B_\ell$. This proves (11), also when its last
term is negative.

<a id="planes"></a>

## 5. Counting on a plane

Keep the data fixed as in (10). Consider any plane
$$
     A x+D_0 y+L G=m,\qquad
     |L|<c_0 10^{b_0},\quad b_0=r+c+v+j-F-\sigma_3              \tag{14}
$$
with integer coefficients and right hand side of size $10^{O(M)}$,
where $c_0>0$ is a sufficiently small absolute constant. The
normal is nonzero. There are at most $10^{o(M)}$ pairs $(b,a')$
on this plane.

First, given either $x$ or $y$, the other has only divisor
choices by (3). Then $G$ divides $Z_1^2+Z_i^2$, so by (9) the
sum and difference of $H,Z_\ell$ are known up to divisor
choices and determine $a'_\ell$. If $L=0$, use
$$
 x\mid L_i m+D_0 B_0,\qquad y\mid L_1m+A B_0
$$
by (3) and (14). Both right sides cannot vanish, as this would
give $m\beta'=0$ and then $A=D_0=0$. This proves the claim
for $L=0$.

Suppose $L\ne0$. Modulo $x$ the sphere gives
$(v_\ell G)^2\equiv E_1^2 y^2$ and (3) gives $L_i y\equiv-B_0$.
Thus
$$
\begin{aligned}
 x&\mid v_\ell^2(L_i m+D_0 B_0)^2-L^2 E_1^2 B_0^2,\\
 y&\mid v_\ell^2(L_1m+A B_0)^2-L^2 E_i^2 B_0^2 .
\end{aligned}                                                     \tag{15}
$$
If either integer is nonzero we are done. If both vanish the
plane can be written
$$
 v_\ell G=\epsilon Z_1+\eta Z_i+\theta\beta',\qquad
 \epsilon,\eta\in\{-1,1\},\qquad \theta=\frac{v_\ell m}{L B_0}.
                                                                   \tag{16}
$$
This follows by comparing coefficients of $x,y$ in (14)
after solving for $v_\ell G$.

If $\theta=0$, square (16) and use (8) and (9) to get
$v_\ell G Z_\ell=-\epsilon\eta Z_1Z_i$. After cancellation
of $xy$ the positive product $G a'_\ell$ is fixed. If integral,
it has only divisor choices. With $a'$ now known, (8) gives
$\rho\mid B V\alpha'$ and (6) with $s=\ell$ gives $x,y$ up
to divisor choices.

If $\theta\ne0$, the denominator of $L\theta$ divides
$\gcd(L_1,L_i,B_0)$ by (16) and (14). This gcd divides $B_3$
because no prime outside 10 occurs in all three and $Y_3=1$.
The numerator is divisible by $v_\ell$ since
$L\theta B_0=v_\ell m$ with $\gcd(v_\ell,B_0)=1$. Therefore
$$
 \frac{v_\ell}{B_3}\le |L\theta|,\qquad
 |\theta|\le 4\max(Z_1,Z_i)/\beta'
                 \ll 10^{q+F-j-M+c}.
$$
For the upper bound use $H-Z_\ell\le Z_1+Z_i$.
Since $M-c-q=c+v$ in (4), this contradicts (14) for small
enough $c_0$. This completes the plane count.

<a id="cover"></a>

## 6. Covering the lattice points

We claim a last bound on $D$,
$$
\begin{aligned}
 \mathsf P &= W+\max(0,T_1,T_2),\\
 T_1&=(p+t+g-z-r-v-E)/3,\qquad
 T_2=(p+t-b_0)/2 .
\end{aligned}                                                      \tag{17}
$$
For any lattice $\Lambda$ of (11), $K\Lambda^*$, with
$\Lambda^*$ the dual lattice, is an integral sublattice of
index $K^2$ in $\mathbb Z^3$. Indeed $K\mathbb Z^3\subset\Lambda$
and $\Lambda^*$ has covolume $1/K$. Put
$T=C_0 10^{\max(0,T_1,T_2)}$ for a sufficiently large absolute
constant $C_0$. Take the nonnegative integer box with upper
bounds
$$
 KT10^{-p},\qquad KT10^{-t},\qquad
     \min(KT10^{-g},c_0 10^{b_0}/2).
$$
Their product is greater than $K^2$, by (11) for the first
option in the minimum and by $T_2$ for the other. The number
of integer points exceeds $K^2$ even when one upper bound
is less than one. Subtract two in the same coset of
$K\Lambda^*$ to obtain a nonzero normal $(A,D_0,L)$.
Its dot product with $(x,y,G)\in\Lambda$ is a multiple of
$K$ of absolute value $O(KT)$ by the box for $x,y,G$.
Thus $O(T)$ planes of (14) suffice, with all coefficients
and right sides of size $10^{O(M)}$. Section 5, the lattice
count and the initial choices at cost $W$ prove (17).

<a id="weights"></a>

## 7. Combining the counts

Here is an integer certificate for $j+D\le7M/8+o(M)$.
In the table the row bits, in order, are

1. $0$ for $R\ge k$, $1$ for $k\ge R$, specifying $F$ in (2)
   and $\max(0,R-k)$ in (11).
2. $0$ for $\ell=2$, $1$ for $\ell=3$.
3. $0$ for using $0$ in the maximum in $\mathsf S$, $1$ for
   using $p+t-2r$.

The columns specify the maximizing term in (17). At a tie
either choice works. Uppercase letters denote (5), (7), (17).
The lowercase letters in the certificate represent the
nonnegative quantities, up to $O(1)$,
$$
  \mathtt u=N_1,\quad\mathtt w=N_i,\quad
  \mathtt g=g,\quad\mathtt h=2R-k .
$$
Each integer preceding a letter is its weight. If $d$ is the
sum of the **uppercase** weights and $U$ is the sum of **all**
weighted expressions, the certificate states
$$
         d(7M/8-j)-U\ \ge\ 0 .                                  \tag{18}
$$
For instance the top left entry uses
$U=5\mathsf A+10\mathsf B+5\mathsf S+2\mathsf Z+4N_i+2g$
and $d=22$.

<!-- gap-count-certificate -->
~~~text
bits       0                     T1                            T2
000   5A10B5S2Z4w2g       6A8B3S1Z3P4w                  1A3B1Q1S2P1w
001   2A2B1S3P            155B65Q10L1H33S18Z54P72w       3B1Q1H1S2P1w
010   5A10B5S2Z4w2g       2A6B1Q1S1Z3P2w                1A3B1Q1S2P1w
011   2A2B1S3P            24B1C8Q1H2S4Z12P8w            3B1Q1H1S2P1w
100   9A5B1C5S2Z4u2g      2B1C2Q3P1h                    2A2B1Q1S2P1u
101   2A2B1S3P            2B1C2Q3P1h                    1A2B1Q1H1S2P1u
110   9A5B1C5S2Z4u2g      4A4B1Q1S1Z3P2u                2A2B1Q1S2P1u
111   2A2B1S3P            1A5B3Q1S1Z3P2u                1A2B1Q1H1S2P1u
~~~

For verification substitute (2), (4), (9), (11), (14), (17)
and the specified terms in the maxima. In every cell the left
side of (18) is a linear form with nonnegative coefficients
in the nonnegative variables
$$
     c,\sigma_1,\sigma_i,\sigma_\ell,p,t,z,a,b,r,j,k,R .
$$
The [exact checker](../checks/word/gap_count.py) reads this
table and checks all the coefficients. Since $U\ge dD-o(M)$
with $d>0$, (18) bounds $j+D$ as claimed. Summing over the
polynomially many groups proves the first row of (1).
