# DD. A global bound from the last denominator share

<a id="result"></a>

## 1. Statement

For the entire DD branch, with $S=m_1+m_2$,
$$
       \boxed{\displaystyle\limsup_{S\to\infty}\frac{n_3}{S}
                             <\frac{301}{50}=6.02 .}          \tag{1}
$$
Equivalently, there are an absolute $\epsilon>0$ and only
finitely many exceptions to $n_3\le(6.02-\epsilon)S$.
The proof uses the ordinary Subspace Theorem. It is
unconditional and gives no effective cutoff.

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

For a longer $B$, the sphere supplies a positive integer $K$.
Two of its translates behave differently. The first contains
the entire part of $u$ away from 2 and 5. The second contains
the dyadic part of $B$. The last step uses polynomials with a
double zero to exploit both divisibilities at once.

<a id="sizes"></a>

## 2. Sizes and two inequalities

Suppose there is a sequence with $S\to\infty$ and
$n_3/S$ tending to a limit at least $6.02$. The lengths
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
and the last line gives $M_0<2.81$. Since $N/2\ge3.01$,
we have $M=M_0\le3$.

<a id="gap"></a>

## 3. Lower bounds on the integer gap

Write $q=\operatorname{lcm}(B,b,c)=lc$, $H=q\mathcal R$,
$h=H-lz>0$. Both $H,h$ are integers by [C02](common.md#c02).
Put
$$
 p_i=\lim (n_i-m_i)/S,\qquad z_*=\max(p_1,p_2).
$$
The norm and the word give $p_1+p_2+p_3=\max_i p_i$.
As $p_3=N-M>3$ and $p_1,p_2\ge-1$, necessarily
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
 \epsilon_0=\sum_{p=2,5}\max(0,W_p-N\alpha_p)<0.19 .          \tag{5}
$$
Indeed $W\le2$ and only 2 can contribute. For $T=0$ we have
$\epsilon_0=0$. Otherwise $W_2>N\alpha_2>1.8$, forcing
$D>0.8$ and $W_5,E_5<0.2$. Equation (3) at 5 then gives
$2M\alpha_5\le3W_5+2E_5<1$, contrary to (5).

For $T=0$, use $2M\le3W+2E$ and $W\le1+D$ in (5)
to get $N\le6+\epsilon_0$, impossible.
For $a\le\alpha_5$ put $\lambda_a=(2-2a/3)/(2-4a/3)$.
Combining (4) and (5) gives
$$
 N\le 3\lambda_a+2+\epsilon_0
       -(2\lambda_a-1)\mathcal L
       -(4\lambda_a-2)E_P/3 .
$$
For $a\le\alpha_2$ the right side is below $5.57$.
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
The preceding inequality shows $0\le\delta<0.289$.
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
$\Delta=N-2M>0.40$. Write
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
$\Delta>0.40+2g/A_0$ by the first line, so this would give
$g>0.27$ whereas the second line gives $g<0.202$.
Consequently $I_2\le g/2<0.101$. We will also use
$$
 \begin{gathered}
 M_*-M\le\delta,\quad M>2.519,\quad
 \mathcal L<0.155,\quad E_5<0.232,\quad \rho>0.855,\\
 1.02\le W<1.428,\qquad D\ge0.02,\qquad
 W-W_*=-\mu(2\mathcal L+4E_5/3+f+g+\sigma)-2E_5/3+f .
                                                               \tag{8}
 \end{gathered}
$$
The first inequality uses $(\lambda-1/2)A_0=1$ in (7).
For the lower bound on $W$ use (5) and
$2M\le3W+T+2E$ to obtain $N\le5+W$ by (2).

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
a pole at zero since $|\tau|_*=-s<0$ and
$[\tau]_5=I_5-W-[b]_5<0$ by $I_5\le1$. Thus $Q/b$ would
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
This contradicts $\delta<0.289$.

<a id="square"></a>

## 6. Two translates of a positive integer

We now have $r=\rho$, so $s<0.145$.
Since $z_*=r-a_0>0.71$ and $p_1\le s$, we have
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
Also $Z_*\le2\delta<0.578$ by (7), so $b^4x^2$ is smaller
than $\mathcal D$ in real exponent. Thus
$$
 |K|_*=G,\quad |Z|_*=Z_*,\quad |Y|_*=Y_*,
 \qquad \xi\le Y_*,\quad E_2\le Y_* .                          \tag{14}
$$
The last inequality uses (13) and $[b]_2\le s$.
In fact $Y_*\le2\delta$ by (7).

<a id="double"></a>

## 7. A double zero

Let $k\ge2$ be fixed. We will prove
$$
 \begin{aligned}
 (3k+2)\xi\ \le\ &
    4Y_*+(3k-2)(G+Z_*-s-E_2)\\
    &+\tfrac12(3k^2-3k+2)\sigma .                            \tag{15}
 \end{aligned}
$$
The different orders in (13) enter this estimate separately.
The powers of $U$ are common divisors outside the decimal
primes. The powers of 2 in $Y$ contribute to the local forms
at 2.

### No relation of the required bidegree

First $G\ne Z_*$. Otherwise (10) and (14) imply
$$
 \Pi\le 2Y_*+\Omega
     =\tfrac27(4G+3Z_*)+\Omega\le\tfrac{16}7\delta .
$$
For the last inequality use $4G+3Z_*=4(\sigma+3f+g+2j+4s)-10a_0$
and compare coefficients using (7) and (10). This contradicts
$\delta<0.289$.

Thus $Y/Z$ is transcendental over $F$. Indeed either $Y/Z$
or $Y/Z-2=K/Z$ has nonzero real exponent. Moreover
$$
 2Y_*<1+D,
$$
since $E_2\le Y_*$, $3Y_*\le6\delta$ and
$\mathcal L+E_5<0.232$ by (7).
There is no polynomial relation over $F$ between $u/v$ and
$Y/Z$ of degree at most two in the latter. Otherwise
clear the small coefficient denominators, homogenize to
degree two in $Y,Z$ and remove any initial power of $u/v$.
The constant term in $u/v$ is a nonzero integer of real
exponent at most $2Y_*$. But it is divisible by $u$, by
the rational root test, a contradiction.

### The vector space and its bases

Use bihomogeneous polynomials of degrees $(k,2)$ in
$(u,v)$ and $(Y,Z)$, vanishing to order at least two at
$(u/v,Y/Z)=(0,1)$. The dimension is $3k$ since the value
and the two first-order conditions are independent.
The preceding paragraph proves that evaluation is injective.

For $0\le i\le k$ put $h_i=\max(0,2-i)$. Use the following
basis at infinity, with $0\le a\le 2-h_i$.
$$
    u^i v^{k-i}(Y-Z)^{h_i}K^a Z^{2-h_i-a} .                  \tag{16}
$$
At 5 replace $K^a$ by $Y^a$. These are bases since for each
$i$ the last two factors span all binary forms of degree
$2-h_i$. By (13) every entry of (16) is divisible by $U^2$.
Divide all coordinates at every place by this integer.

At 2 put $\lambda_i=\min(2,k-i)$ and take
$$
 (u+2v)^i v^{k-i-\lambda_i} u^{\lambda_i}
              Y^a Z^{\lambda_i-a}(Y-Z)^{2-\lambda_i},
               \qquad 0\le a\le\lambda_i,\quad 0\le i\le k .
                                                               \tag{17}
$$
All these forms vanish to order at least two at the same
point. They are independent by the lowest terms at
$(u/v,Y/Z)=(-2,0)$. In the local coordinates $u/v+2,Y/Z$
each has a nonzero term with exponents $(i,a)$ and all
other terms increase at least one exponent while decreasing
neither. There are $3k$ entries, so they too form a basis.

### Counting the exponents

For each $a=0,1,2$, the indices at infinity and 5 run from
$a$ to $k$, and those at 2 run from 0 to $k-a$. Thus the
contribution of the first pair $u,v$, before division by $U^2$,
is
$$
 \sum_{a=0}^2 (k-a+1)\left(a\xi+\frac{k-a}{2}\sigma\right)
       =(3k-2)\xi+\frac{3k^2-3k+2}{2}\sigma .
$$
Here the sum at infinity uses $kD+i$ per entry, that at
5 uses $iW$, and that at 2 uses $iT$. Division by $U^2$
subtracts $6k\xi$.

At infinity the sums of the powers of $Y-Z,K,Z$ in (16)
are $4,3k-2,3k-2$ respectively. At 5 the displayed powers
of $Z$ are unchanged. At 2 the sums of the powers of $Y,Z$
in (17) are both $3k-2$. The other factors in this second
pair of variables have nonnegative order. Finally
$$
         [Y]_2+[Z]_2+[Z]_5\ge [B]_2+s+3[b]_2\ge E_2+s .
$$
Nonnegativity of the total now proves (15).

<a id="finish"></a>

## 8. Finishing the estimate

Set $c_k=4/(3k+2)$ and $d_k=(3k^2-3k+2)/(6k+4)$.
By (10), (14) and (15),
$$
 \begin{aligned}
 \Pi&\le c_k(Y_*+E_2)+(1-c_k)(G+Z_*-s)+d_k\sigma+\Omega\\
    &\le (1+c_k)(\sigma+3f+g+2j+4s)+d_k\sigma+\Omega .
 \end{aligned}
$$
Indeed $Y_*$ and $G+Z_*-s$ are both at most the
parenthesized expression. Average $k=6,7$. The means satisfy
$\bar c<0.187$ and $\bar d<2.542$.
The coefficients of $j$ and $s$ are then at most $2.374$
and $4.748$. That of $\sigma$ is at most
$1.187+2.542-\mu<2.374\lambda$.
The coefficients of $f,g,\mathcal L,E_5$ are at most
$4.126,0.751,0.128,0$ respectively by (10).
Comparing with (7) gives
$$
           0.69111<\Pi\le2.374\delta<2.374\cdot0.289<0.687 .
$$
This contradiction rules out all limiting values $N\ge6.02$.
Boundedness of the lengths relative to $S$ gives (1) with a
uniform strict margin.
