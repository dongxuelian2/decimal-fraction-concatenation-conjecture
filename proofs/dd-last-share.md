# DD. A global bound from the last denominator share

<a id="result"></a>

## 1. Statement

For the entire DD branch, with $S=m_1+m_2$,
$$
       \boxed{\displaystyle\limsup_{S\to\infty}\frac{n_3}{S}
                             <\frac{311}{50}=6.22 .}          \tag{1}
$$
Equivalently, there are an absolute $\epsilon>0$ and only
finitely many exceptions to $n_3\le(6.22-\epsilon)S$.
The proof uses the ordinary Subspace Theorem. It is
unconditional and gives no effective cutoff.

Two ratios explain the choice of variables. Use
$(B,b,c)=(b_1,b_2,b_3)$, $(x,y,z)=(a_1,a_2,a_3)$ and
$$
 \begin{gathered}
 Q=10^{m_2}B+b,\quad A=10^{n_2}x+y,\\
 \frac{u}{v}=\frac{10^{m_3}Q}{c},\quad (u,v)=1,\qquad
                     \frac{Q}{e}\quad(e=10^{m_2}B\ \text{or}\ b).
 \end{gathered}
$$
The first ratio records the last term of the denominator
word, since $1+u/v=\beta/c$. The second records one of
the two terms of the prefix. The identity
$$
       \frac{u}{v}\cdot\frac{c}{10^{m_3}e}
                =\frac{Q}{e}
$$
lets us measure how close the product is to 1. This works
at infinity for the first choice of $e$ and at 2 and 5
for the second. The sphere then supplies a second
approximation, this time to $u(u+2v)$ at 2.

The argument first obtains the constant
$6.3088835\ldots$ of the [canonical case](dd.md#dd-06)
without its hypotheses. The two additional approximations
give (1).

<a id="sizes"></a>

## 2. Sizes and two inequalities

Suppose there is a sequence with $S\to\infty$ and
$n_3/S$ tending to a limit at least $6.22$. The lengths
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
and the last line gives $M_0<2.81$. Since $N/2\ge3.11$,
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
 \epsilon_0=\sum_{p=2,5}\max(0,W_p-N\alpha_p)<0.13 .          \tag{5}
$$
Indeed $W\le2$ and only 2 can contribute.
If $T=0$, use $2M\le3W+2E$ and $W\le1+D$ in (5)
to get $N\le6+\epsilon_0$, impossible.
For $a\le\alpha_5$ put $\lambda_a=(2-2a/3)/(2-4a/3)$.
Combining (4) and (5) gives
$$
 N\le 3\lambda_a+2+\epsilon_0
       -(2\lambda_a-1)\mathcal L
       -(4\lambda_a-2)E_P/3 .
$$
For $a\le\alpha_2$ the right side is below $5.52$.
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
The preceding inequality shows $0\le\delta<0.089$.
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

By (3), $N-2M>0.60$ and (6) we can write
$$
 \begin{aligned}
  W&=2(\alpha_5 M-E_5)/3+f,&
  f&\ge\min(2I_5,0.60\alpha_5)/3,\\
  T&=2(\alpha_2 M-E_2)+g,&
  g&\ge\min(2I_2,0.60\alpha_2).
 \end{aligned}
$$
Here $M\le M_*$ follows from (4).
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
In particular $I_5\le3f/2,\ I_2\le g/2$ since the
other alternatives would exceed the budget in (7).
The same two lines give $M_*-M\le\delta$ since
$(\lambda-1/2)A_0=1$.
For later use,
$$
 \begin{gathered}
 M>2.719,\quad \mathcal L<0.048,\quad E_5<0.072,\quad
 \rho>0.955,\quad I_2<0.032,\quad I_5<0.055,\\
 1.22\le W<1.346,\qquad D\ge0.22,\quad E_2\le0.78 .
 \end{gathered}                                               \tag{8}
$$
For the lower bound on $W$ use (5) and
$2M\le3W+T+2E$ to obtain $N\le5+W$ by (2).
The upper bound uses $W\le W_*+f$.
Consequently $[c]_p=M\alpha_p+I_p-W_p>E_p$ at
both primes, so $[l]_p=0$.
Writing $\ell=|l|_*$ and $\eta=|h|_*-W$, we now have
$$
      0\le\ell\le\mathcal L,\quad \eta\ge0,\qquad
      j=\mathcal L-\ell+\eta+2(\rho-z_*) .                    \tag{9}
$$

<a id="prefix"></a>

## 5. An approximation from the prefix

Factor $u=R U$, where $R$ contains exactly the factors 2 and 5.
Then $U\mid Q$. Set
$$
 \begin{gathered}
 q_0=Q/U,\quad \xi=|U|_*=1+D-W,\qquad
 e=\begin{cases}
 10^{m_2}B&r\ge s,\\ b&r<s,
 \end{cases}\\
 d=\gcd(v,e),\qquad
 C_1=q_0v/d,\quad C_2=R e/d,\qquad
 t=u/v,\quad \tau=C_1/C_2 .
 \end{gathered}
$$
We will prove
$$
        \xi\le \frac17+6\sigma+\mathcal L+
                   \frac{13}7(1-\rho)+\frac67(I_2+I_5).      \tag{10}
$$

### Independence

The $2(k+1)$ numbers
$$
                 (C_1,C_2)\,u^i v^{k-i},\qquad 0\le i\le k  \tag{11}
$$
are independent over $F$ for every fixed $k$.
Indeed $t$ is transcendental by its real size, so a
dependence would make $\tau$ a rational function of $t$ over $F$.
A nonconstant such function of degree $d'$ has logarithmic
height divided by $S$ tending to $d'(1+D)$. Indeed clear
the small coefficient denominators in relatively prime
homogeneous forms of degree $d'$. Their resultant has
height $o(S)$ and is nonzero, so the common divisor at
$u,v$ has log size $o(S)$ by the two resultant identities
for powers of the coordinates and $(u,v)=1$.
The maximum real size has the required exponent as well,
by dominance of the $u^{d'}$ term in at least one form.
But the height of $\tau$ divided by $S$ has limit at most
$1+W\le2+D<2(1+D)$ from $C_1,C_2$ and (8).

Since $t\tau=Q/e$, we have $|\tau|_*=-|e|_*<0$.
Also $[\tau]_5=I_5-W-[e]_5<0$. Thus the only possible
degree is one, with a zero at infinity and a pole at zero
as a function of $t$. This would give $Q/e\in F$.
For $e=10^{m_2}B$, subtract 1 to get a nonzero element
of size exponent $-r<0$. For $e=b$ we would also have
$Q/(10^{m_2}B)\in F$, implying $I_5\ge s\alpha_5$,
contrary to (8). This proves independence.

### The three local bases

Use (11) at infinity and replace $v$ by $u+2v$ in the
monomials at each finite place, retaining $C_1,C_2$.
Each copy of the degree-$k$ monomials contributes
$k(k+1)\sigma/2$ before the factors $C_i$. Thus the total is
$$
      k(k+1)\sigma+(k+1)\big(|C_1^\circ|_*+|C_2^\circ|_*\big).
$$
For $e=10^{m_2}B$ change the basis at infinity. For $e=b$
make the same change at **both** finite places. Replace
each of the $k$ entries containing $C_1 u$ by the entry
with that factor changed to $C_1 u-C_2 v$. This is a basis
since all the subtracted terms belong to the $C_2$ span.
By $C_1u-C_2v=(Rv/d)(Q-e)$, the improvement per entry
is $r$ at infinity in the first case, and in total at
least $s-I_2-I_5$ in the second case.

For the cost of the two factors, denote by $b_*$ the
denominator in $e$ and by $b'$ the other prefix denominator.
Then $v/d\mid (b')^\circ$ and
$$
 \begin{aligned}
 |C_1^\circ|_*+|C_2^\circ|_*
 &\le W+|b_*^\circ|_*-2|d|_*\\
 &\le W+|b_*^\circ|_*+2|(b')^\circ|_*-2D\\
 &\le W+1-E+1-\rho-2D\\
 &=1-\xi+1-\rho+\mathcal L .
 \end{aligned}
$$
Here $|q_0|_*=1-\xi=W-D$. The total after the change
must be nonnegative. Take $k=6$ and divide by 7 to get
(10). This choice of $k$ will allow the coefficient of
$\sigma$ in the final bound to be at most $6\lambda$.

<a id="square"></a>

## 6. A second approximation from the sphere

From $D=W+\xi-1$,
$$
 E_2=2-W-\xi-\mathcal L-E_5 .
$$
Insert (10) and use
$W=W_*-\mu(2\mathcal L+4E_5/3+f+g+\sigma)-2E_5/3+f$
from (7). Since $I_2\le g/2,\ I_5\le3f/2$ we obtain
$$
 \begin{aligned}
  2-W_*-\tfrac17\le\;&E_2+(6-\mu)\sigma
   +(2-2\mu)\mathcal L+(\tfrac13-4\mu/3)E_5\\
   &+(\tfrac37-\mu)g+(1-\mu+\tfrac97)f
                          +\tfrac{13}7(1-\rho).              \tag{12}
 \end{aligned}
$$
Every term after $E_2$ is bounded by 4 times its counterpart
in (7), so $E_2>0.548-4(0.089)>0.19$.
If $s=\rho$ then $[B]_2\le r<0.045$, giving $[b]_2=E_2$
and $I_2\ge\min(s\alpha_2,E_2)>0.19$. This contradicts (8).
Therefore
$$
          r=\rho,\qquad [B]_2=E_2,\qquad [b]_2=I_2\le s .
$$
In particular $x$ is odd. Since $z_*\ge\rho-j/2>0.91$
and $p_1\le s$, we have $p_2=z_*$ and $|x|_*=\rho-z_*$.

### A four-dimensional space

Define
$$
      J_0=\frac{Bb}{lv}\in\mathbb Z_{>0},\qquad
      C=\frac{10^{2m_3} b^4 x^2}{h^2 J_0^2}.
$$
We claim that
$$
      [C]_2=T,\qquad [u(u+2v)+C]_2\ge T+E_2-I_2 .            \tag{13}
$$
To see the reason for this choice of $C$, use
$uH=lv\,10^{n_3}A-vh$ and multiply the sphere difference
$h(2H-h)=l^2c^2((x/B)^2+(y/b)^2)$ by $u^2/h^2$. This gives
$$
  u(u+2v)=
   \frac{2ulv\,10^{n_3}A}{h}
       -C\left(\frac Qb\right)^2
                   \left(1+\left(\frac{yB}{xb}\right)^2\right).
$$
Here $[h]_2=0$ by the second expression for $h$ in Section 3,
as $[l]_2=0$, $v_2(u)=1$ and $z$ is odd.
Hence
$$
 [C]_2=2M\alpha_2-2E_2+2I_2,\qquad
 [Q/b-1]_2,\ [yB/(xb)]_2\ \ge E_2-I_2>0 .
$$
The first term has depth at least $N\alpha_2$,
greater than $[C]_2+E_2-I_2$ by (8) and $N-2M>0.60$.
This proves (13).

The four entries $u^2,uv,v^2,C$ are independent over $F$.
Indeed
$$
 |C|_*-2D=2M-2-2W+4s+2|x|_*+2\ell-2\eta
                      \ \in (0,2)
$$
by (8), (9), $s<0.045$, $|x|_*\le j/2$ and $j<0.089$.
Thus any relation has zero coefficient on $u^2$ by real
size. At 5 we have
$$
 [C]_5=2M\alpha_5+4[b]_5+2[x]_5-2W-2[J_0]_5>0 .
$$
Indeed $[h]_5=W$ by the gap formula since $[l]_5=0$,
$z$ is a unit and $N\alpha_5>W$. Also $[J_0]_5\le2E_5$,
so (8) gives the strict sign. Now $v^2$ is the only
remaining entry of order zero at 5. Finally $uv$ has
order zero at 2 and $C$ has positive order there.
This proves independence.

Use the degree-two monomials in $u,v$ at infinity, in
$u,u+2v$ at both finite primes, and include $C$ at all
three places. At 2 replace $C$ by $u(u+2v)+C$, gaining
at least $E_2-I_2$. A common denominator outside 2 and 5
comes from $(h^\circ J_0^\circ)^2$, of log size at most
$2(\eta+\mathcal L-\ell)$ after division by $S$.
In fact $|J_0^\circ|_*\le\mathcal L-\ell$ since $[l]_2=[l]_5=0$.
Clearing this denominator in the four entries, the total
cost from $C$ and the scaling is at most
$4s+2|x|_*+6(\eta+\mathcal L-\ell)$ by the product formula.
The three monomials contribute $3\sigma$. Thus (13) yields
$$
          E_2\le3\sigma+5(1-\rho)+6j                         \tag{14}
$$
by (9) and $I_2\le s$.

### Conclusion

Insert (14) in (12). The coefficient of $\sigma$ is
$9-\mu<6\lambda$, and that of $1-\rho$ is
$5+13/7<12$. All other coefficients are at most six times
their counterparts in (7). Hence
$$
          0.548<2-W_*-\tfrac17\le6\delta<0.534 ,
$$
a contradiction. This rules out every limiting value
$N\ge6.22$. Boundedness of the lengths relative to $S$
gives (1), including a uniform strict margin.
