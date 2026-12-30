# DD. A global bound from the last denominator share

<a id="result"></a>

## 1. Statement

For the entire DD branch, with $S=m_1+m_2$,
$$
       \boxed{\displaystyle\limsup_{S\to\infty}\frac{n_3}{S}
                             \le 6 .}          \tag{1}
$$
For each $\epsilon>0$ only finitely many solutions have
$n_3\ge(6+\epsilon)S$. We give
[necessary conditions at equality](#endpoint), including
$m_1/S\to1$ and $\liminf m_3/S\ge 11/4$.
The proof uses the ordinary Subspace Theorem. It is
unconditional and gives no effective cutoff.
The separate [finite inequalities](dd-effective-tail.md#result)
give $n_3<183S/25+7$ and $n_3-m_3<4S+2$ at every size.

Write $(B,b,c)=(b_1,b_2,b_3)$, $(x,y,z)=(a_1,a_2,a_3)$ and
$$
 Q=10^{m_2}B+b,\qquad A=10^{n_2}x+y,\qquad
 \frac uv=\frac{10^{m_3}Q}{c},\quad (u,v)=1 .
$$
The denominator word is $c(1+u/v)$. We first obtain the
constant $6.3088835\ldots$ of the [canonical case](dd.md#dd-06)
without its hypotheses. Near that bound one of $B,b$ has
to be much longer than the other. A comparison of $Q/b$
with 1 at both decimal primes rules out a longer $b$.

In the case (6) with a longer $B$, the sphere supplies a positive integer $K$.
Two of its translates behave differently. The first contains
the entire part of $u$ away from 2 and 5. The second contains
the dyadic part of $B$. We first use polynomials with a
double zero to exploit both divisibilities. An order estimate
on a possible algebraic curve then allows us to use zeros of
higher multiplicity.

<a id="sizes"></a>

## 2. Sizes and two inequalities

Suppose there is a sequence with $S\to\infty$ and
$n_3/S$ tending to a limit at least $6$. The lengths
are $O(S)$ by [the elementary tail bound](word-last-difference.md#lowest)
and [C11](common.md#c11). Use a nonprincipal ultrafilter and
the field $F$ of rational sequences of logarithmic height $o(S)$,
as in [the small-coefficient Subspace Theorem](a1-two-denominators.md#subspace).
All logarithms below are to base ten. Write
$$
 |f|_*=\lim\frac{\log|f|}{S},\qquad
 [f]_p=\lim\frac{v_p(f)\log p}{S}.
$$
The first notation denotes a **logarithm**, and both are
additive on products. Use $f^\circ$ for the part of an
integer away from 2 and 5. Set
$$
 \begin{gathered}
 \alpha_2=\log 2,\quad \alpha_5=\log 5,\qquad
 r=\lim m_1/S,\quad s=\lim m_2/S,\quad \rho=\max(r,s),\\
 M=\lim m_3/S,\qquad N=\lim n_3/S,\qquad
 D=|v|_*,\quad |u|_*=1+D,\\
 W_p=[u]_p,\quad T_p=[u+2v]_p,\quad I_p=[Q]_p,\quad
 E_p=\max([B]_p,[b]_p)-[v]_p,\\
 W=W_2+W_5,\quad T=T_2+T_5,\quad E=E_2+E_5,\quad
 \mathcal L=1-D-E .
 \end{gathered}
$$
By [lowest terms](word-last-difference.md#lowest),
$v\mid\operatorname{lcm}(B,b)$, so $E_p,\mathcal L\ge0$.
Also $W_p T_p=0$ since $(u,u+2v)\mid2$.

For independent rational entries over $F$ of height $O(S)$,
integral outside $2,5$ up to common denominators of height
$o(S)$, we use the following convention. For a basis of
forms over $F$ at each of infinity, 2 and 5, take the sum
of $|\cdot|_*$ at infinity and subtract the sums of
$[\cdot]_p$ at the two primes. This total is nonnegative by
the [Subspace Theorem](a1-two-denominators.md#subspace).
If we clear a common denominator outside $2,5$, we add
its log size times the number of entries.
Apply this first to $u,v$ at infinity and $u,u+2v$ at
each prime. The ratio has positive size exponent 1, so
independence holds. This gives
$$
             \sigma=1+2D-W-T\ge0 .                           \tag{2}
$$
The [last difference (6)](word-last-difference.md#lowest) gives
$$
       3W_p+T_p\ge
       \min(N\alpha_p+2W_p,\ 2M\alpha_p+2I_p-2E_p).           \tag{3}
$$

Put $P=\{p\in\{2,5\}:W_p>0\}$, $a=\sum_{p\in P}\alpha_p$,
$E_P=\sum_{p\in P}E_p$ and $M_0=\min(M,N/2)$.
Summing (3) separately over $P$ and its complement gives
$$
 \begin{aligned}
 3W&\ge 2aM_0-2E_P,\\
 T&\ge 2(1-a)M_0-2(E-E_P),\\
 (2-4a/3)M_0&\le 3-2\mathcal L-4E_P/3-\sigma .
 \end{aligned}                                               \tag{4}
$$
If $a=1$, the first line and $W\le1+D$ give
$M_0\le 3(1+D)/2+E\le3$. Otherwise $a\le\alpha_5$,
and the last line gives $M_0<2.81$. Thus $M=M_0$ unless
$a=1$, $N=6$ and $M_0=3$.
In that case equality above forces $D=1$, $E=0$, $W=2$
and, by (3), $W_p=2\alpha_p$ for both primes. Since
$3W_p<N\alpha_p+2W_p$, (3) now gives $M\le3$ as well.

<a id="gap"></a>

## 3. Lower bounds on the integer gap

Write $q=\operatorname{lcm}(B,b,c)=lc$, $H=q\mathcal R$,
$h=H-lz>0$. Both $H,h$ are integers by [C02](common.md#c02).
Put
$$
 p_i=\lim (n_i-m_i)/S,\qquad z_*=\max(p_1,p_2).
$$
The norm and the word give $p_1+p_2+p_3=\max_i p_i$.
As $p_3=N-M\ge3$ and $p_1,p_2\ge-1$, necessarily
$p_1+p_2=0$ and $0\le z_*\le\rho$.

Use both expressions
$$
     h=\frac{lc((x/B)^2+(y/b)^2)}{\mathcal R+z/c},\qquad
     (u+v)h=l(v\,10^{n_3}A-uz).
$$
The first gives $N=2M+2z_*+|l|_*-|h|_*$.
In the second, if $W_p+T_p>0$ then $[u+v]_p=0$,
so $[h]_p\ge[l]_p+\min(N\alpha_p,W_p)$.
We have $lv\mid Bb$ since at each prime
$v_p(l)=\max(0,\max(v_p(B),v_p(b))-v_p(c))$ and
$v\mid c,\ v\mid\operatorname{lcm}(B,b)$. Thus
$|l^\circ|_*\le\mathcal L$.
If $W_p=T_p=0$, (3) gives $E_p\ge M\alpha_p$ and
$$
                 [l]_p\le E_p-M\alpha_p .
$$
For such a prime only, reduce $E_p$ to $M\alpha_p$,
increasing $\mathcal L$ accordingly for the rest of
this section. All inequalities (4) persist. We get
$$
 N\le 2M+2\rho+\mathcal L-W+\epsilon_0,\qquad
 \epsilon_0=\sum_{p=2,5}\max(0,W_p-N\alpha_p)<0.194 .         \tag{5}
$$
Indeed $W\le2$ and only 2 can contribute. For $T=0$ we have
$\epsilon_0=0$. Otherwise $W_2>N\alpha_2>1.8$, forcing
$D>0.8$ and $W_5,E_5<0.2$. Equation (3) at 5 then gives
$2M\alpha_5\le3W_5+2E_5<1$, contrary to (5).

For $T=0$, use $2M\le3W+2E$ and $W\le1+D$ in (5)
to get
$$
 N\le 2W+2E+2\rho+\mathcal L
    \le 4+2\rho-\mathcal L\le6 .
$$
Equality requires $\rho=1$, $\mathcal L=0$, $W=1+D$,
$2M=3W+2E$, $z_*=1$. In fact $M=(3W+2E)/2=(5+D)/2\ge 5/2$.
If $W_5=0$, then $E_5\ge M\alpha_5>1$.
We handle the remaining cases at equality
in [Section 10](#endpoint).

Now take $T>0$.
For $a\le\alpha_5$ put $\lambda_a=(2-2a/3)/(2-4a/3)$.
Combining (4) and (5) gives
$$
 N\le 3\lambda_a+2+\epsilon_0
       -(2\lambda_a-1)\mathcal L
       -(4\lambda_a-2)E_P/3 .
$$
For $a\le\alpha_2$ the right side is below $5.58$.
This leaves only
$$
                 W=W_5>0,\qquad T=T_2>0.                    \tag{6}
$$
Neither $E_p$ has been reduced, $\epsilon_0=0$, and
$v$ is coprime to 10. In fact $v_2(u)=1$.

<a id="defect"></a>

## 4. Keeping the errors in the global bound

Write
$$
 \begin{gathered}
 A_0=2-4\alpha_5/3,\qquad \lambda=\lambda_{\alpha_5},\qquad
 \mu=\lambda-1=\frac{2\alpha_5}{3A_0},\\
 M_* =3/A_0,\qquad W_*=2\alpha_5 M_*/3,\qquad
 N_*=2+3\lambda,\qquad \delta=N_*-N .
 \end{gathered}
$$
The preceding inequality shows $0\le\delta<0.30889$.
Useful enclosures are
$$
 \begin{gathered}
 0.3010299<\alpha_2<0.3010301,\quad
 1.43629<\lambda<1.43630,\\
 2.80888<M_*<2.80889,\quad
 1.30888<W_*<1.30889,\quad
 6.30888<N_*<6.30889 .
 \end{gathered}
$$
They follow by substitution using, for example, the first
100 terms of $\log_e x=2\sum_{j\ge0} t^{2j+1}/(2j+1)$,
$t=(x-1)/(x+1)$, for 2 and 10 with the geometric tail bound.

By (3), (4) and (6), we have $M\le M_*$ and
$\Delta=N-2M>0.382$. Write
$$
 \begin{aligned}
  W&=2(\alpha_5 M-E_5)/3+f,&
  f&\ge\min(2I_5,\Delta\alpha_5)/3,\\
  T&=2(\alpha_2 M-E_2)+g,&
  g&\ge\min(2I_2,\Delta\alpha_2).
 \end{aligned}
$$
Use the nonnegative error $j=2M+2\rho+\mathcal L-W-N$
from (5). Substitution gives
$$
 \begin{aligned}
 A_0(M_*-M)&=2\mathcal L+4E_5/3+f+g+\sigma,\\
 \delta&=(2\lambda-1)\mathcal L+
         (4\lambda-2)E_5/3+(\lambda+1)f+
         \lambda(g+\sigma)+2(1-\rho)+j .
 \end{aligned}                                               \tag{7}
$$
In particular $g\ge\Delta\alpha_2$ is impossible. Indeed
$\Delta>0.382+2g/A_0$ by the first line, so this would give
$g>0.26$ whereas the second line gives $g<0.216$.
Consequently $I_2\le g/2<0.108$. We will also use
$$
 \begin{gathered}
 M_*-M\le\delta,\quad M>2.499,\quad
 \mathcal L<0.166,\quad E_5<0.248,\quad \rho>0.845,\\
 1\le W<1.44,\qquad D>0,\qquad
 W-W_*=-\mu(2\mathcal L+4E_5/3+f+g+\sigma)-2E_5/3+f .
                                                               \tag{8}
 \end{gathered}
$$
The first inequality uses $(\lambda-1/2)A_0=1$ in (7).
For the lower bound on $W$ use (5) and
$2M\le3W+T+2E$ to obtain $N\le5+W$ by (2). Since
$T>0$, (2) now gives $D>0$.

At 5 we have $[c]_5=M\alpha_5+I_5-W>E_5$ by (8).
At 2 the depth of $c$ tends to infinity and equals that
of $\beta$ since $v_2(u)=1$. The dyadic condition
[C05](common.md#c05) gives $H$ odd, so the word forces
$c$ to have the greatest depth. Thus $l$ is coprime to 10.
By the expression for $h$ in Section 3, $[h]_2=0$ and
$[h]_5=W$ since $z$ is a unit and $N\alpha_5>W$.
With $\ell=|l|_*,\ \eta=|h|_*-W,\ a_0=\rho-z_*$ we have
$$
 0\le\ell\le\mathcal L,\qquad \eta\ge0,\qquad
 j=\mathcal L-\ell+\eta+2a_0 .                                \tag{9}
$$
Here $a_0\ge0$ since $p_1+p_2=0$ and $p_1\ge-r$, $p_2\ge-s$.

<a id="prefix"></a>

## 5. Excluding a longer second denominator

Write
$$
 u=R U,\quad U=u^\circ,\qquad q_0=Q/U,\qquad
 \xi=|U|_*=1+D-W .
$$
Here $U\mid Q$ by $uc=10^{m_3}Qv$ and $(u,v)=1$.
For reference set
$$
 \begin{aligned}
 \Pi&=2-W_*>0.69111,\\
 \Omega&=W-W_*+\mathcal L+E_5\\
    &=(1-2\mu)\mathcal L+(1-4\mu)E_5/3
               +(1-\mu)f-\mu(g+\sigma).
 \end{aligned}
 \qquad
          \Pi=\xi+E_2+\Omega .                               \tag{10}
$$

Suppose $s=\rho$. Then $[b]_2=I_2$ since
$I_2<s\alpha_2$. Put
$$
 d=\gcd(v,b),\quad C_1=q_0v/d,\quad C_2=R b/d,\quad
                 t=u/v,\quad \tau=C_1/C_2 .
$$
Thus $t\tau=Q/b$. The six entries
$$
             (C_1,C_2)\,(u^2,uv,v^2)                          \tag{11}
$$
are independent over $F$. Indeed $t$ is transcendental by
real size. A dependence would make $\tau$ a rational function
of $t$ of degree at most two. Its degree cannot be two.
A rational function of degree $d'$ over $F$ evaluated at $t$
has logarithmic height divided by $S$ tending to $d'(1+D)$.
Clear the small coefficient denominators in relatively prime
homogeneous forms of degree $d'$. Their resultant has log size
$o(S)$ and bounds the common divisor after evaluation at $u,v$,
by the two resultant identities for powers of the coordinates.
At infinity at least one form has a dominant $u^{d'}$ term.
But the height exponent of $\tau$ is at most $1+W$ from
$C_1,C_2$, and $1+W\le 2+D<2(1+D)$.

A degree-one function would have a zero at infinity and
a pole at zero because $|\tau|_*=-s<0$ and
$[\tau]_5=I_5-W-[b]_5<0$ by $W>I_5$. For the latter use (6)
and the factor $v$ of $c$ to get
$M\ge D+[c]_2+[c]_5=D+M+I_2+I_5-W$. Thus $Q/b$ would
belong to $F$. Subtracting 1 then forces
$I_2=[b]_2=s\alpha_2+[B]_2$, a contradiction.

Use (11) at infinity and degree-two monomials in $u,u+2v$
at each finite place. At the primes replace the factor
$C_1u$ in each of its two occurrences by
$C_1u-C_2v=(Rv/d)10^{m_2}B$. These are invertible changes
since the subtractions lie in the $C_2$ span. Each occurrence
gains at least $s-I$ in the sum over the primes, with
$I=I_2+I_5$. Before these changes the total was
$$
          6\sigma+3\big(|C_1^\circ|_*+|C_2^\circ|_*\big) .
$$
Put $B_{10}=[B]_2+[B]_5$. Since $v/d\mid B^\circ$,
$$
 \begin{aligned}
 |C_1^\circ|_*+|C_2^\circ|_*
 &\le 1-\xi-I+|b^\circ|_*+2|B^\circ|_*-D\\
 &\le 1-\xi-I+\mathcal L+r-B_{10}.
 \end{aligned}
$$
Nonnegativity after the changes yields
$$
 \xi\le\tfrac13+2\sigma+\mathcal L+\tfrac53r-B_{10}-I/3 .
$$
Use $E_2\le B_{10}+I_2$ in (10) to conclude
$$
 \Pi-\tfrac13\le 2\sigma+\mathcal L+\tfrac53r+g/3+\Omega
                    \le 1.09\delta .
$$
The last comparison follows term by term from (7) and (8).
This contradicts $\delta<0.30889$.

<a id="square"></a>

## 6. Two translates of a positive integer

We now have $r=\rho$, so $s<0.155$.
Since $z_*=r-a_0>0.69$ and $p_1\le s$, we have
$p_2=z_*$ and $|x|_*=a_0$. Put
$$
 \begin{gathered}
 J=\frac{Bb}{lv}\in\mathbb Z_{>0},\qquad
 \mathcal D=\frac{h^2 J^2 u(u+2v)}{10^{2m_3}},\qquad
 d'=n_3-2m_3>0,\\
 K=\frac{\mathcal D+b^4 x^2}{B},\qquad
                   Z=10^{m_2}b^3 x^2 .
 \end{gathered}
$$
The identity $uH=lv\,10^{n_3}A-vh$ and the sphere difference
$h(2H-h)=l^2c^2((x/B)^2+(y/b)^2)$ give
$$
 \mathcal D=2uBb\,10^{d'}AhJ-Q^2(b^2x^2+B^2y^2).             \tag{12}
$$
In particular $K$ is a positive integer. Two expansions give
$$
 \begin{aligned}
 K+Z   &= 2ub\,10^{d'}AhJ-10^{m_2}Q b^2x^2-BQ^2y^2,\\
 K+2Z  &= 2ub\,10^{d'}AhJ-B(10^{2m_2}b^2x^2+Q^2y^2).
 \end{aligned}
$$
Consequently, with $Y=K+2Z$,
$$
            U\mid Y-Z,\qquad [Y]_2\ge [B]_2 .                \tag{13}
$$
The second fact uses $[J]_2=[B]_2+[b]_2$. These formulas
avoid any assumption of extra divisibility by $v$ in (12).

Define the exponents
$$
 \begin{aligned}
 \Gamma&=3+2W-2M+2\eta-2\ell
         =\sigma+3f+g+2j-4a_0,\\
 G&=\Gamma+s,\qquad Z_*=4s+2a_0,\qquad Y_*=\max(G,Z_*).
 \end{aligned}
$$
Here $|\mathcal D|_*=1+\Gamma$ by $|J|_*=1-D-\ell$.
Also $Z_*\le2\delta<0.618$ by (7), so $b^4x^2$ is smaller
than $\mathcal D$ in real exponent. Thus
$$
 |K|_*=G,\quad |Z|_*=Z_*,\quad |Y|_*=Y_*,
 \qquad \xi\le Y_*,\quad E_2\le Y_* .                          \tag{14}
$$
The last inequality uses (13) and $[b]_2\le s$.
In fact $Y_*\le2\delta$ by (7).

<a id="double"></a>

## 7. Vanishing at a point

Write $t=u/v$ and $w=Y/Z$. We first need independence of
the monomials $t^i w^a$ over $F$ for $a\le2$. At the end
of Section 8 we will be able to use **all** $a$.

### No relation of degree at most two in the second coordinate

The number $w$ is transcendental over $F$. Otherwise a
rational root estimate would put $w$ in $F$ itself. We
would have $G=Z_*$, since $w-2=K/Z$ is nonzero, and
$[Y]_2=[Z]_2$. When $E_2>s$ we have
$[B]_2=E_2>[b]_2$, so $[b]_2=I_2$. Thus in every case
$$
       E_2\le s+3g/2+2a_0 .
$$
By (10) and (14) this gives
$$
 \Pi\le G+s+3g/2+2a_0+\Omega\le2\delta ,
$$
using the coefficients of (7) and (10), a contradiction.

Also $2Y_*<1+D$. Indeed $E_2\le Y_*$ and
$3Y_*+\mathcal L+E_5\le6\delta<2$ by (7) and the two
expressions for $Y_*$. In a polynomial relation in $t,w$
of degree at most two in $w$, remove the initial power of
$t$. Clear the small coefficient denominators and homogenize
in $Y,Z$ to degree two. The constant term in $t$ is then
a nonzero integer of real exponent at most $2Y_*$. But it
is divisible by $u$ by the rational root test, a contradiction.

### The estimate for any allowed multiplicity

Use integers $k,h',q'$ with $1\le q'\le\min(k,h')$.
In this calculation assume that $t^i w^a$ are independent
for $0\le i\le k$, $0\le a\le h'$. Put
$$
 \begin{aligned}
 d_a&=\max(0,a+q'-h'),\qquad n_a=k+1-d_a,\qquad n=\sum_{a=0}^{h'} n_a,\\
 L_0&=\sum_{a=0}^{h'}n_a(q'-d_a),\qquad
 L_1=\sum_{a=0}^{h'} d_a(h'+1-d_a),\\
 L_2&=(nh'-L_1)/2,\qquad
 L_3=\sum_{a=0}^{h'}n_a(n_a-1)/2 .
 \end{aligned}
$$
Then
$$
 L_0\xi\le L_1Y_*+L_2(G+Z_*-s-E_2)+L_3\sigma.               \tag{15}
$$
For $h'=q'=2$ the four coefficients are
$3k+2,4,3k-2,(3k^2-3k+2)/2$.

To prove (15), take bihomogeneous forms of degrees $(k,h')$
in $(u,v)$ and $(Y,Z)$, vanishing to order at least $q'$
at $(t,w)=(0,1)$. At infinity take the basis
$$
 u^i v^{k-i}(Y-Z)^{h_i}K^a Z^{h'-h_i-a},
 \qquad h_i=\max(0,q'-i),\qquad 0\le a\le h'-h_i .           \tag{16}
$$
At 5 replace $K^a$ by $Y^a$. Here $0\le i\le k$.
For each $i$ the last two factors span all binary forms
of degree $h'-h_i$. Equivalently, for fixed $a$ the range
of $i$ is $d_a\le i\le k$, proving the dimension $n$.
All entries of (16) are divisible by $U^{q'}$ by (13).
Divide the vector at all three places by this integer.

At 2 put $j_i=\min(q',k-i)$ and $\lambda_i=h'-q'+j_i$.
Before division take
$$
 (u+2v)^i v^{k-i-j_i}u^{j_i}
            Y^a Z^{\lambda_i-a}(Y-Z)^{h'-\lambda_i},
 \qquad 0\le a\le\lambda_i,\qquad 0\le i\le k .              \tag{17}
$$
These forms have the required vanishing order. In the
local coordinates $t+2,w$ each has a nonzero term with
exponents $(i,a)$, and all other terms increase at least
one exponent without decreasing the other. Thus they are
independent. For fixed $a$ the range is $0\le i\le k-d_a$,
again giving dimension $n$.

For each $a$ the first pair of variables contributes
$kD+i$ per entry at infinity, $iW$ at 5 and $iT$ at 2.
Thus its total before division is
$$
       \sum_a n_a\left(d_a\xi+\frac{n_a-1}{2}\sigma\right).
$$
The division subtracts $nq'\xi$ since $U$ is coprime to
10. The powers of $Y-Z,K,Z$ in (16) sum to $L_1,L_2,L_2$
respectively. For the first sum use that the nonzero
$h_i$ run through $1,\ldots,q'$ once. At 5 the displayed
powers of $Z$ are unchanged, and at 2 the sums of the
powers of $Y,Z$ are both $L_2$ by reversing the rows.
All other factors in this second pair have nonnegative
order at the primes. Finally
$$
         [Y]_2+[Z]_2+[Z]_5\ge [B]_2+s+3[b]_2\ge E_2+s .
$$
Nonnegativity of the total proves (15).

<a id="curve"></a>

## 8. Using the dyadic order to exclude a curve

A consequence of (15) at $h'=q'=2$ will be
$$
       [w]_2>\tfrac35Y_*,
       \qquad T+\sigma<\tfrac35(1+D).                       \tag{18}
$$
Here the first inequality compares the order of $w$ with
an upper bound for its height. The second compares the order
of $t+2$, including the entire error $\sigma$, with the
height of $t$.

### Coefficient comparisons

Set $j'=j-2a_0\ge0$ and
$$
 C=G+Z_*-s=\sigma+3f+g+2j'+2a_0+4s,\qquad
 V_0=\alpha_2 s+3g/2+2a_0.
$$
For a fixed $k$ use $c_k=4/(3k+2)$ and
$d_k=(3k^2-3k+2)/(6k+4)$. By (10) and (15),
$$
 \Pi\le c(Y_*+E_2)+(1-c)C+d\sigma+\Omega                   \tag{19}
$$
for $(c,d)=(c_k,d_k)$ or any convex average of these pairs.

Here are the explicit comparisons used with (19). The third
column gives the weights of $k=5,6,7$ respectively. If
$E_2\le V$ in the indicated row then
$\Pi\le cV_{\rm const}+b_0\delta$, with $V_{\rm const}$
the constant term of $V$.

| Choice of $V$ | $Y_*$ | Weights | $b_0$ |
| --- | --- | --- | --- |
| $s$ | either | $(0,1,0)$ | $2.10$ |
| $V_0+3Y_*/5$ | $G$ | $(0,3/5,2/5)$ | $2.228$ |
| $V_0+3Y_*/5$ | $Z_*$ | $(0,0,1)$ | $2.235$ |
| $(9/5-W_*-\Omega-2(\mathcal L+E_5)/5)/(7/5)$ | either | $(1/8,7/8,0)$ | $2$ |

For detail, take the coordinates
$(\mathcal L,E_5,f,g,\sigma,s,j',a_0)$ with prices
$$
 P=(2\lambda-1,(4\lambda-2)/3,\lambda+1,\lambda,\lambda,2,1,2)
$$
in (7). In each row compare the coefficients of
$$
     c(Y_*+V-V_{\rm const})+(1-c)C+d\sigma+\Omega
$$
componentwise with $b_0P$. For example in the third row
the coefficient of $s$ divided by its price is
$2+c(\alpha_2+12/5)/2<2.235$ and the coefficient of
$\sigma$ divided by its price is
$(1-c+d-\mu)/\lambda<2.21$.
The [rational checks](../checks/dd/last_share.py) give
all the comparisons, using the endpoints in Section 4.

Each row is impossible. For the first three use
$2.235\cdot0.30889<0.69111$. For the last,
$cV_{\rm const}<0.072$ and
$0.072+2\cdot0.30889<0.69111$.
In particular $E_2>s$, so $[b]_2=I_2$ and
$[w]_2\ge E_2-V_0$. The middle rows prove the first
part of (18). The last row gives
$1+W>7(1+D)/5$ by (10), proving the other part by (2).

### An order estimate without a parametrization

Suppose there is an irreducible relation $P_0(t,w)=0$
over $F$, of degrees $e,d_0$ in $t,w$ respectively.
Both degrees are positive, and all relations are multiples of $P_0$. Thus
$$
                         e(1+D)\le d_0Y_* .                  \tag{20}
$$
Indeed for any large fixed $m$ take the span of monomials
of degrees at most $e-1,l'$ with $l'=\lfloor md_0/e\rfloor$.
It has dimension $e(l'+1)$. Its sum with its translate
by multiplication by $t^m$ has dimension at most
$e(l'+1)+md_0$, by subtracting all multiples of $P_0$
in the larger rectangle. Hence the two spaces intersect
nontrivially. Expressing $t^m$ as a ratio of two forms
of the original degrees gives
$$
       m(1+D)\le(e-1)(1+D)+l'Y_* .
$$
This uses homogenization in both pairs and clearing small
coefficient denominators. Let $m$ tend to infinity to get (20).

Now take all $t^i w^a$ for $0\le i\le k$, $0\le a<d_0$,
homogenizing with $v^k Z^{d_0-1}$. These $n=(k+1)d_0$
entries are independent. At infinity and 5 use the displayed
monomials. Their combined contribution is at most
$$
                  \frac{nk}{2}(1+2D-W)+O(n)
$$
with constants independent of $k$. At 2 work in the affine
ring $F[t,w]$ subject to $P_0=0$. The ideal $(w^j)$ has
codimension at most $ej$ there. Indeed the quotient by
$w$ has dimension at most $e$ since $P_0(t,0)\ne0$,
and each successive quotient is an image of that one.
Intersecting these nested ideals with the span of the
monomials gives a basis adapted to the resulting filtration.
At least $\max(n-ej,0)$ basis elements lie in $(w^j)$
for each $j\ge1$. Such an element has dyadic order at least
$j[w]_2$ since $[t]_2=0$ and $[w]_2>0$. The common
homogenizing factor has nonnegative order too.

The Subspace Theorem therefore gives
$$
    [w]_2\sum_{j\ge1}\max(n-ej,0)
                 \le\frac{nk}{2}(T+\sigma)+O(n).
$$
For fixed $k$ the bases have coefficients in $F$.
Taking $k\to\infty$ after the sequence limit gives
$(d_0/e)[w]_2\le T+\sigma$, contradicting (18) and (20).
Thus $t,w$ are algebraically independent.

<a id="finish"></a>

## 9. A higher multiplicity

We may now use $(k,h',q')=(263,100,70)$ in (15).
The dimension and coefficients are
$$
     n=24179,\qquad
 (L_0,L_1,L_2,L_3)=(1153285,134190,1141855,2909916).
$$
Write $c=L_1/L_0<0.1164$, $b'=L_2/L_0<1$ and
$d=L_3/L_0<2.524$. Using (10) and (14) gives
$$
 \begin{aligned}
 \Pi&\le cY_*+(1-b')E_2+b'C+d\sigma+\Omega\\
    &\le (1+c)(\sigma+3f+g+2j+4s)+d\sigma+\Omega
     \le 2.234\delta .
 \end{aligned}
$$
In the second line $Y_*,E_2,C$ are all at most the
parenthesized expression. For the last inequality use
(7) term by term. The coefficients of $j,s$ are at most
$2.2328,4.4656$ and that of $\sigma$ is at most
$1.1164+2.524-\mu<2.234\lambda$. The coefficients of
$\mathcal L,E_5,f,g$ are at most $0.128,0,3.914,0.681$
respectively. This contradicts
$2.234\cdot0.30889<0.69111$.

Thus no limit $N\ge6$ with $T>0$ is possible, and Section 3
already gave $N\le6$ for $T=0$. This proves (1).

<a id="endpoint"></a>

## 10. Necessary conditions at the endpoint

Suppose $N=6$. With the original definitions of $E_p$ we have
$$
 \boxed{\quad r=1,\qquad s=0,\qquad
  \tfrac12\le D\le1,\qquad M=(5+D)/2,\qquad
  W_p=2(M\alpha_p-E_p)/3>0\quad(p=2,5).\quad}                \tag{21}
$$
Also $n_1=o(S)$, $n_2/S\to1$ and $I_2=I_5=0$.
These are restrictions on a hypothetical sequence. They do
not supply one.

Indeed $T=0$ and Section 3 gives
$$
 \mathcal L=0,\quad \rho=z_*=1,\quad
 W=1+D,\quad E=1-D,\quad 2M=3W+2E=5+D .
$$
Neither $E_p$ was reduced, since that would have made
$\mathcal L$ positive. In (3) equality is necessary at each
prime with $3W_p=2M\alpha_p-2E_p$. The other argument
$N\alpha_p+2W_p$ of the minimum is strictly larger, since
either $N>2M$ or $D=1$ and $W_p=2\alpha_p$. Thus $I_p=0$.

The bounds on $l$ in Section 3 give $|l|_*=0$.
By equality in (5), $|h|_*=W$ and $[h]_p=W_p$ at both
primes. Since $\rho=1$, one of $B,b$ has size exponent
zero. Thus for $J=Bb/(lv)$ we have
$$
             |J|_*=E,\qquad [J]_p=E_p .
$$
The rational number
$$
             F_0=h^2J^2u/10^{2m_3}
$$
belongs to $F^\times$. Indeed the parts outside 2 and 5
in the three factors of the numerator all have size exponent
zero. The remaining powers have exponent zero after division
by $10^{2m_3}$, by $3W_p+2E_p=2M\alpha_p$.

We can therefore use (12) in the form
$$
 F_0(u+2v)=2uBb\,10^{n_3-2m_3}AhJ
                        -Q^2(b^2x^2+B^2y^2).                \tag{22}
$$
The identity holds as an equality of rationals even if
$n_3-2m_3<0$. Its negative part is $o(S)$ since $M\le3$.

### The longer block must be first

If $s=1$, then $B,y$ are small since $p_1=1,p_2=-1$.
Now $I_p=0$ gives $[b]_p=0$ for both primes by
$Q=10^{m_2}B+b$. Thus $E=0$, $D=1$ and $W_p=2\alpha_p$.
Write $C_0=10^S$. We have
$$
 u=\gamma C_0^2,\qquad 10^{m_2}=\epsilon C_0,\qquad
 b=\tau v,\qquad \gamma,\epsilon,\tau\in F^\times .
$$
For the last assertion use $v\mid Bb$ with $B$ small and
$|b|_*=D$. Divide (22) by $v$ and expand $Q^2$. All terms
are integers up to denominators of height $o(S)$ except
possibly the combination
$$
           (F_0\gamma+\epsilon^2 B^4 y^2)C_0^2/v .
$$
Its coefficient is positive and in $F$. But $v$ is coprime
to 10 since $W_2,W_5>0$, and $D=1$, impossible.

### The lower bound for the last length

Hence $r=1$ and $p_2=1,p_1=-1$. Now $b,x$ are small.
Use the same $K,Z,Y$ as in Section 6 with
$\mathcal D=F_0(u+2v)$. Then $|K|_*=D$, $|Z|_*=0$ and
$|Y|_*=D$ by positivity. Even when $n_3-2m_3$ is negative,
the second expansion in Section 6 gives a denominator of
height $o(S)$ and
$$
                       [Y]_p\ge E_p\qquad(p=2,5),
$$
since $[J]_p=E_p$ and $[B]_p\ge E_p$.
Thus $D\ge E=1-D$ and $M\ge11/4$. In particular
$E_p\le1/2<M\alpha_p$, so both $W_p$ are positive.
This proves (21) and the stated length limits.
