# A1. Excluding the fixed families on the first curvature shell

<a id="result"></a>

There is **no fixed polynomial family** in the
[shallow first curvature range](a1-js-rays.md#result).
Consequently, under [(V)](window-torus.md#scope), the first
curvature shell with $b_2=10^\nu$ and $v_2(b_1),v_5(b_1)<\nu$
has only finitely many lifts. Combining this with the
[low-tail reduction](a1-js-shells.md#result) gives finiteness
on **both first JS shells with $b_2=10^\nu$ and $n_3\le2g$**
under the same hypothesis. The exceptional sets are ineffective.

The proof works at 5. First a rational square with a gap in
its coefficients rules out a crossing while the first denominator
has negative weight. A longer expansion of the square then puts
both denominator weights on one side of the weight of $Z$.
At that weight the reduction leaves just one possibility.
The final contradiction comes from the coefficient of degree
$3a$ in the low-degree quotient of the two denominators.

<a id="data"></a>

## 1. The two orders in the square identity

Work with a [fixed polynomial family](a1-js-rays.md#setup)
on the first curvature shell with $b_2=10^\nu$ and
$v_2(b_1),v_5(b_1)<\nu$. The calculations on such a family
do not use (V). Use the [reciprocal variable](a1-js-exclusion.md#reciprocal)
$t=1/S$ and the notation
$$
 \begin{gathered}
 p=[G],\quad k'=[Z],\quad e=[E],\quad n'=[T],\quad
 r'=[10^r],\quad s'=[10^s],\quad L=2k',\quad h'=L+r',\\
 a=p-k',\qquad \tau=e-p,\qquad c=2p-n',\qquad m=n'-e,\\
 d=p-3a,\quad \alpha=e+r'-L,\quad
 N_0=2p+k'=2L-d,\qquad L-2d=4a .
 \end{gathered}
$$
Here $L$ denotes an exponent. We have $p\ge3a+\tau$,
$a>0$, $a\le r'\le L-p$, $s'=p+a+\tau\le L$ and
$0<m\le p<L$. Also $0\le\alpha\le\tau$. In fact either
$r'=L-p$ or $s'=L$ by the maximum defining
[curvature](a1-curvature.md#result). On the latter side
$p=3a+\tau$ and $\alpha=r'-a$.

Use the polynomials
$$
 A=b/H=1-\varepsilon W,\qquad u=EV,\qquad
 X=x/(10GH),\qquad Y=y/(10EGZ),\qquad \eta=z/T ,
$$
where $\varepsilon=Z^{-2}$. Thus $A,X,Y$ have constant term
1, $\deg Y=L+s'\le2L$, $\deg u=m$, and $\eta,u$ have
nonzero constants. Write
$$
 \delta=1/(10H),\quad J_1=A+\delta,\quad
 C=\mathcal K\varepsilon^2/10,\quad
 \zeta=\frac{\eta}{10G^2 Z u},\quad R_*=\frac{\rho}{10EG^2Z}.
$$
The [word, sphere and affine relation](a1-js-rays.md#setup)
now read
$$
 \begin{aligned}
 X-Y&=J_1-1+\varepsilon/2-\delta/G+C,\\
 (J_1+\delta V)R_*&=X+\delta Y/G+\delta V\zeta,\\
 R_*^2&=Y^2+\varepsilon(X/A)^2+\zeta^2 .
 \end{aligned}                                                   \tag{1}
$$
Here $\mathcal K=2$ or 3. Define $K=(J_1+\delta V)\zeta-\delta V R_*$.
Subtracting squares as on [the first wall](a1-js-exclusion.md#square)
gives
$$
 \begin{aligned}
 K^2&=(X+\delta Y/G)^2
          -J_1(J_1+2\delta V)\big(Y^2+\varepsilon(X/A)^2\big),\\
 \operatorname{ord}_0(A^2 K^2)&\ge 2N_0=3L+4a .
 \end{aligned}                                                   \tag{2}
$$
Indeed $\zeta$ has order $N_0$, while $\delta V$ has order
$h'+e=2L+\alpha\ge N_0$. The expression $A^2 K^2$ is a
polynomial. These two orders allow $r'$ to vary on curvature.

<a id="lemma"></a>

## 2. A rational square with a long gap

Let the field be algebraically closed of characteristic zero or
at least 5. Suppose
$$
 R=z_*^j P/Q,\quad P(0)Q(0)\ne0,\quad \gcd(P,Q)=1,\quad
 b_P=\deg P,\quad b_Q=\deg Q,\quad j>b_P+b_Q .
$$
There is no polynomial $Y_1$ of degree $y$ with $Y_1(0)=1$
and rational function $K_1$ satisfying
$$
 \begin{gathered}
 K_1^2=1-(1+2R)Y_1^2,\qquad
 2\operatorname{ord}_0 K_1>j+b_P+b_Q,\qquad
 2j>y+b_P+2b_Q .
 \end{gathered}                                                   \tag{3}
$$

The right side has a pole at infinity, so $K_1\ne0$.
Comparison at zero gives $\operatorname{ord}_0(Y_1-1)=j$.
First suppose $K_1'\ne0$. Then
$$
                         QK_1'/Y_1
$$
is a polynomial. To check this at a finite point let $n$ be
the order of $Q$ and $b$ that of $Y_1$. If $2b>n$, the
difference of $K_1$ from one of the two signs has order at
least $2b-n$, so $n+\operatorname{ord} K_1'-b\ge b-1\ge0$.
If $2b=n$, $K_1$ is regular. If $2b<n$, $K_1$ has pole
order $n/2-b$, and $n/2-1\ge0$ suffices. This proves
polynomiality. The degree at infinity is at most
$(j+b_P+b_Q)/2-1$ by (3), whereas the order at zero is at
least $\operatorname{ord}_0 K_1-1$. This is impossible.

Suppose now $K_1'=0$ and $R'\ne0$. The polynomial
$Q+2z_*^jP$ has at least $j-b_P-2b_Q$ simple roots.
Indeed the sum of multiplicities in excess of one is at most
$b_P+b_Q$ by taking the numerator of
$$
       z_* R'/R=j+z_*P'/P-z_*Q'/Q
$$
over $P Q$. At these roots $P,Q,z_*$ are units.
The characteristic is positive as $K_1$ is nonconstant.
Every simple root must be a multiple root of $Y_1$, since
its order in $1-K_1^2$ is $1+2\operatorname{ord}Y_1$ and
must be divisible by the characteristic, which is at least 5.
By differentiating (3), $Y_1'\ne0$. It has order at least
$j-1$ at zero and degree at most $y-1$. Hence at most
$y-j$ distinct nonzero multiple roots of $Y_1$ are possible,
contrary to (3).

Finally if both derivatives vanish, so does $Y_1'$.
Take a common root of order equal to the characteristic
of $K_1,R,Y_1$. This divides all degrees, $j$ and orders in
(3) by the same integer. Repeating eventually leaves a nonzero
derivative since $j>0$. This proves the assertion in characteristic
zero and in every characteristic at least 5.

<a id="crossing"></a>

## 3. A crossing where the first denominator has negative weight

Let $v$ be a Gauss valuation at a rational weight of $t$ over
the $\ell$-adic field, $\ell\ge5$. We claim the following
conditions are incompatible.
$$
 \boxed{\begin{gathered}
     v(\varepsilon)>0,\quad
     v(A)<\min(0,v(\delta),v(\delta/G),v(C)),\\
                    v(\delta V)=v(A).
 \end{gathered}}                                                 \tag{4}
$$
Replace $t$ by $\sigma z_*$ with $\sigma$ of this weight,
and take reductions over the algebraic closure of the residue
field. For a polynomial $F$ write $i_F,j_F$ for the lowest and
highest indices of the reduction after normalizing by a scalar
of its weight. Both indices add in products.

Use the [complementary factors](a1-js-exclusion.md#radius)
$$
  A=D A_1,\qquad u=D B,\qquad
  M=\deg A=L+R_0,\quad R_0=\deg W>0,\qquad d_D=\deg D\ge M-m.
$$
In particular $\deg A_1=M-d_D\le m$ and $\deg B=m-d_D$.
Because $A$ has negative weight, $i_D+i_{A_1}=i_A\ge L$.
As $J_1$ has the initial form of $A$, the reduction of
$\delta V/J_1$ is
$$
       R=z_*^j P/Q,\qquad j=2L+\alpha+i_B-i_{A_1}
$$
after removing powers of $z_*$ and cancelling common factors.
Here $b_P\le\deg B-i_B$ and $b_Q\le\deg A_1-i_{A_1}$.
In particular $j>b_P+b_Q$ since $\deg B+\deg A_1\le2m<2L$.

As $Y(0)=1$ we have $v(Y)\le0$. From (1),
$v(X)\ge\min(v(Y),v(A))$. If $v(Y)<0$, divide (2) by
$J_1^2Y^2$. The square on the left reduces to $-(1+2R)$.
This is impossible. A square root of $Q(Q+2z_*^jP)$ would
be a polynomial of degree less than $j$ congruent to $\pm Q$
modulo $z_*^j$ by the unit constant, hence equal to $\pm Q$.

Thus $v(Y)=0$, and $(X+\delta Y/G)/J_1$ reduces to 1.
Put $Y_1=\bar Y$ and $K_1=\overline{K/J_1}$, which is defined
by (2). They satisfy the first identity of (3). To bound
the order of $K_1$ use
$$
 (1+\delta V/J_1)K/J_1
       =(1+2\delta V/J_1)\zeta-(\delta V/J_1)(X+\delta Y/G)/J_1 .
$$
This proves integrality of $\zeta$, and its reduction has
order at least $N_0-i_u$ by its definition. Hence
$\operatorname{ord}_0 K_1\ge\min(j,N_0-i_u)$. We have
$$
 \begin{aligned}
 2(N_0-i_u)-j-b_P-b_Q
 &\ge 2N_0-2m-2L-\alpha-\deg B-\deg A_1+2i_{A_1}\\
 &\ge 2N_0-3m-\alpha-M>0 .
 \end{aligned}
$$
Here $i_{A_1}\ge L-d_D$ and the final expression equals
$p+3\tau+3c-\alpha-R_0>0$, since $R_0\le r'<p$.
Finally
$$
 2j-\deg Y_1-b_P-2b_Q
       \ge 2L-\deg B-2\deg A_1
       \ge 3L-4m+R_0>0
$$
by $p\ge3a$. This contradicts Section 2, proving (4).

<a id="integral"></a>

## 4. Integrality of the second numerator at 5

In the rest of the proof take $\ell=5$. Suppose
$$
 \begin{gathered}
 v(A)=0,\quad v(\delta),v(\delta V),v(C)\ge0,\qquad
 v(\varepsilon),v(\delta/G)>0,\qquad \bar J_1\ne1 .
 \end{gathered}                                                   \tag{5}
$$
We prove $v(Y)=0$. The degree estimate in this step also
handles a first denominator whose reduction is constant.

Use the polynomial abbreviations
$$
 \begin{gathered}
 q=J_1-1+\varepsilon/2,\qquad f=Y-1+\varepsilon/2,\qquad
 D_1=\delta/G,\quad U=\delta V,\quad b_0=L-p-r',\\
 B_0=C-\varepsilon\delta-U-\varepsilon^2/8,\\
 B_1=D_1-q^2+\varepsilon q-\varepsilon\delta-U-\varepsilon^2/8,\\
 B_2=C(q-3\varepsilon/2)+\varepsilon D_1/2-\varepsilon q\delta
     -qU-\varepsilon^2q/4-3\varepsilon\delta^2/2
     +\varepsilon^2\delta/2+\varepsilon U/2+\varepsilon^3/8 .
 \end{gathered}
$$
The orders at $t=0$ of $q,f,\varepsilon,\delta$ are at least
$L$, those of $U,C$ at least $2L$, and that of $D_1$ is
$2L-b_0$ with $0\le b_0\le d$. Use $X=J_1+f+C-D_1$ in
(2), expanding the right side through degree three when the
first four quantities count once and $U,C,D_1$ count twice.
We obtain
$$
 0\equiv K^2/2\equiv B_0-qf+B_2+B_1 f-f(qf-B_0)
                         \pmod{t^{2N_0}} .
$$
Every discarded term has order at least $4L-2b_0\ge2N_0$.
Thus $qf-B_0$ has order at least $3L-b_0$, allowing us
to drop the last term. Multiply by $q$ and use
$\operatorname{ord}_0 B_1\ge2L-b_0$ to get
$$
            q^2 f\equiv q(B_0+B_2)+B_1 B_0
                            \pmod{t^{4L+4a}} .                \tag{6}
$$
The right side is integral at the given weight by (5).

Suppose $v(Y)<0$. Use $Y_1$ for the nonzero reduction after
scaling $Y$ to weight zero. Put $h=\bar J_1-1$, $n=\operatorname{ord}_0 h$
and $y_0=\operatorname{ord}_0 Y_1$. By scaling (6) we have
$$
                        2n+y_0\ge4L+4a .
$$
Since $y_0\le2L$, this requires $n\ge L+2a$. But
$\deg A=L+R_0<L+2a$ by [the strict degree bound](a1-js-exclusion.md#reciprocal).
Thus $\bar A=1$, $v(\delta)=0$ and $n=L+r'$.
Use $u=D B$ as in Section 3. The constant-normalized factors
$D,B/B(0)$ divide $A,J_1$ respectively, so both have
valuation zero and the first reduces to 1. The reduction
$u_1$ of $u/u(0)$ therefore satisfies
$$
 u_1(0)=1,\qquad \deg u_1\le\deg B\le2m-M<2a.
$$

Scale $R_*,\zeta$ by the same scalar as $Y$. Both scaled
quantities are integral. Indeed (1) gives $v(X)=v(Y)$,
(2) gives $v(K)\ge v(Y)$, and $J_1,J_1+U,J_1+2U$ have
valuation zero by their constant terms and (5). Solve for
$R_*,\zeta$ using the word and the definition of $K$.
Write $R_2,Z_2$ for their scaled reductions. By (1),
$$
 R_2^2-Z_2^2=Y_1^2,\qquad
 (1+h+\bar U)R_2=Y_1+\bar U Z_2 .
$$
Both $u_1 Z_2$ and $u_1 R_2$ are polynomials, the first
by definition and the second by the sphere. Write
$V_2=(R_2+Z_2)/Y_1$. Then
$$
        (1+h)V_2^2-2V_2+1+h+2\bar U=0 .
$$
At zero $V_2$ is regular with value 1. Since $n<2L$ and
$\bar U$ has order at least $2L$, expansion in $V_2-1$
gives $\operatorname{ord}_0(V_2-1)=n/2$. Hence at least one
of the two degrees of the reduced fraction for $V_2$ is
at least $n/2$. Both numerator and denominator divide $u_1 Y_1$
by using also $V_2^{-1}=(R_2-Z_2)/Y_1$. They are units at
zero, so their degrees are at most
$$
 \deg u_1+2L-y_0
      \le 2m-M+2r'-4a
      \le 2m-M+2(L-p)-4a .
$$
To compare with $n/2$ use the sharper bound
$\deg Y_1\le L+s'$. We get
$$
 \deg u_1+\deg Y_1-y_0
      \le 2m-M+2r'+s'-L-4a
      \le p-3a-\tau-2c-R_0<p\le n/2 .
$$
This contradiction proves $v(Y)=0$.

<a id="boundary"></a>

## 5. The third coordinate after reduction

Under (5) one has
$$
      \boxed{\quad \bar\zeta=0,\qquad \bar R_*=\bar Y,\qquad
        (\bar J_1-1)(\bar Y-1)+\bar U\bar Y=\bar C .\quad}       \tag{7}
$$
Again solve for $R_*,\zeta$ as in Section 4 to get integrality.
Even when $\bar A$ is nonconstant, $u_1=\overline{u/u(0)}$
has constant term 1 by the same two factors. Thus $\bar\zeta$
has order at least $N_0$ and $u_1\bar\zeta$ is polynomial of
degree at most $N_0+n'$. By the sphere
$$
          \bar R_*^2=\bar Y^2+\bar\zeta^2,\qquad
                           \bar R_*(0)=1
$$
where the sign follows from the word. In particular
$u_1\bar R_*$ is polynomial. Now $u_1(\bar R_*-\bar Y)$
has order at least $2N_0$ but degree at most
$$
                   \max(m+2L,N_0+n')<2N_0 .
$$
It vanishes identically. This gives the first two claims
of (7). Substitution in (1) proves the third.

In particular, if $v(C)>0$ then $v(\delta V)>0$ and
$\bar Y=1$. Indeed for nonzero $\bar U$ the term
$\bar U\bar Y$ has degree at least $2L+\deg\bar Y$, whereas
$\deg(\bar J_1-1)<2L$. If $v(C)=0$ and $\bar U\ne0$,
the same degree comparison forces $\bar Y=1$ and
$\bar U=\bar C$.

<a id="weights"></a>

## 6. Three weights

Use the substitution $t=10^w z_*$ at 5, for rational $w$.
As in [the wall calculation](a1-js-exclusion.md#square), we
work in a totally ramified extension with residue field
$\mathbb F_5$. A decimal monomial of weight zero reduces to
the corresponding power of $z_*$. Let $w_A$ be the
[first root weight](a1-js-exclusion.md#radius) of $A$ and
write $w_H,w_Z,w_Q$ for the weights where
$$
               v(\delta)=0,\qquad v(Z)=0,\qquad
                            v(C)=0
$$
respectively. Put $E_*=v(\varepsilon)$, so $E_*=0$ at $w_Z$
and $E_*=1/2$ at $w_Q$. Throughout $w\ge w_Z$ we have
$g_v=v(G)<0$ by the [real inequality](a1-js-rays.md#offsets)
at $G=1$. Also
$$
 v(J_1)=\min(v(A),v(\delta))
$$
at every weight. Indeed the term of degree $h'$ in $J_1$
is that of $\delta$ multiplied by $1+10b(0)$, a unit by
integrality of $b(0)$ at $S=0$. If $w\ge\max(w_A,w_H)$
we have $v(u)=v(u(0))$ as in Section 5. For strict inequality
both $A,u/u(0)$ reduce to 1. At equality $\bar J_1\ne1$.

We will prove
$$
         \boxed{\quad w_A,w_H\le w_Z,\quad v_{w_Z}(U)\ge0,
                   \qquad s=2k+1>r+g+1 .\quad}               \tag{8}
$$
Here the last inequalities concern the actual lengths. If
$r+g=2k$ then $D_1=\varepsilon^2/10$, so at $w_Q$ we have
$v(\delta)=g_v<0$. Thus $w_H>w_Q$ in this case.
Consequently whenever $w_H\le w_Q$ we have
$s=2k+1>r+g+1$. Then
$$
             \deg Y=2L,\qquad
        [t^{2L}]Y=y(0)[t^{2L}]\left(\varepsilon^2/10\right)
$$
with $y(0)$ a unit at 5, by reducedness with $b_2$.
In fact $y(0)\equiv-\mathcal K\pmod5$ by (1).
To check this multiply the first equation by $10/\varepsilon^2$
and take the constant coefficient at $S=0$. The multiplier
on $x$ from $X$ is $10^{2k-r-g}$, either vanishing there or
divisible by 5. The same holds for the term from $D_1$.
In particular $v(Y)\le v(C)$ in this range.

### Before either first root

We first rule out a weight $w>\max(w_A,w_H,w_Z)$ with
$v(U)=0$. Here $\bar J_1=1$, $\bar U$ is a monomial of
degree $2L+\alpha$, and $v(Y)\le\min(0,v(C))$. For the
last assertion, $v(C)<0$ would imply $w_H<w_Q$.

If $v(Y)<\min(0,v(C))$, scale $Y,R_*,\zeta$ as in Section 4.
The same equations for $V_2$ apply with $h=0$ and $u_1=1$.
Thus $(V_2-1)^2=-2\bar U$, so its order of contact with 1
is at least $L$. But both degrees of $V_2$ are bounded by
$\deg Y_1-\operatorname{ord}_0 Y_1<L$. Indeed the order
is at least $L$, and if $\deg Y=2L$ its top term has
valuation at least $v(C)$, since $2k+1-s$ is then a
nonnegative constant. This gives a contradiction.

If $v(Y)=0$ and $v(C)\ge0$, the proof of (7) applies
verbatim since it only needs integrality of $Y$.
It gives $\bar U\bar Y=\bar C$, impossible for $v(C)>0$
and also for $v(C)=0$, when $\deg\bar Y=2L$.
In the remaining case $v(Y)=v(C)<0$ divide (6) by $C$
and reduce. As $\bar q=0$, the right side is $-\bar U$
and the left side vanishes, impossible since $2L+\alpha<4L+4a$.

Since $v(U)$ tends to positive infinity with $w$, we have
proved
$$
                  v(U)\ge0\quad\text{at }\max(w_A,w_H,w_Z).
                                                               \tag{9}
$$

<a id="above"></a>

## 7. Excluding a maximum above $w_Q$

First suppose $w_A>\max(w_H,w_Q)$. At $w_A$ we have
$v(U)>0$ and $\bar Y=1$ by (7) and (9). Also $v(V)\le0$
by the [first root bound](a1-js-exclusion.md#radius).
The valuation of $V/A$ is nondecreasing with $w$ because
$V/A=B/(E A_1)$ has slopes at least $e-\deg A_1\ge0$.

If $w_H\ge w_Q$, then $v(U/A)\le0$ at $w_H$. There is
therefore a crossing $v(U)=v(A)$ in $[w_H,w_A)$, excluded
by (4) since $v(A)<0$ there. If $w_H<w_Q$, the same
exclusion holds on $[w_Q,w_A)$, so $v(U/A)>0$ there.
By the top term of $Y$, $v(Y-1)\le0$ at $w_Q$.
Choose a weight in $[w_Q,w_A)$ with $v(Y-1)=0$.
Now $X/J_1$ reduces to 1 and $v(X/A)=0$. Dividing the
word by $J_1$ and using (2) shows integrality of the
coordinates as before. Reduction gives
$$
                           1=\bar Y^2+\bar\zeta^2 .
$$
Thus $\bar\zeta$ is a polynomial and factoring over the
algebraic closure makes $\bar Y$ constant, a contradiction.

It remains in this section to suppose $w_H\ge w_A$,
$w_H>w_Q$. Take $w=w_H$. Again (7) gives $v(U)>0$ and
$\bar Y=1$. In fact $w_A<w_H$, since $v(V)=v(U)>0$
contradicts the first root bound at equality. Thus
$\bar A=1$ and $\bar J_1=1+h$ with $h=z_*^{L+r'}$.
Put $F=Y-1$ and
$$
            \mu=\min(v(F),E_*,v(C),v(U))>0 .
$$
In (2) the terms through value $\mu$ are
$$
  K^2\equiv 2J_1\big((1-J_1)F+
             \varepsilon(1-J_1^3)/2+C-U\big)
                         \pmod{\text{value}>\mu}.             \tag{10}
$$
Indeed $X+D_1 Y=J_1+F+\varepsilon/2+C+D_1 F$ and
$v(D_1)>0$. After scaling to value zero, the right side
must vanish through degrees below $3L+4a$ by (2).
Inside the parentheses all terms except possibly those
with $\varepsilon h^2,\varepsilon h^3$ have degree below
this cutoff. For $h F$ use $r'<4a$ from
[the two derivative bounds](a1-js-exclusion.md#twosides),
and for $U$ use $\alpha+m<L$.

If $\mu=E_*$ the terms left after the lower degrees
vanish give $-(1+h)z_*^L h^2(3+h)$ for the scaled square.
Here the scale is $10^{-E_*}$ and we may adjoin its square
root without changing the residue field. Its lowest coefficient
$-3$ is a nonsquare at 5, impossible.

Thus $\mu<E_*$. The surviving terms in parentheses must
cancel exactly. Since $hF$ starts at degree at least $2L+r'$
and $\alpha<r'$, the two terms $C,U$ must both occur with
$\alpha=0$, $\mu=v(C)=2E_*-1$. Moreover the top term of
$Y$ cannot have valuation $\mu$ if $\deg Y=2L$, since
$\deg U<3L$. This excludes $s=2k+1$.
Otherwise $r+g=2k$, so $\alpha=0$ gives $\tau=0$ and
$\nu-g$ is a constant at least one. Now
$g_v=1-2E_*$ by $D_1=\varepsilon^2/10$. The top term of
$Y$ has valuation
$$
       -1-2g_v-(\nu-g)+E_*/2
            =\mu+5E_*/2-2-(\nu-g)<\mu ,
$$
since $\mu<E_*$ gives $E_*<1$. This contradicts
$v(F)\ge\mu$ and finishes the exclusion above $w_Q$.

<a id="between"></a>

## 8. The interval down to $w_Z$

We now have $w_H\le w_Q$, so $s=2k+1>r+g+1$.
In particular $p=3a+\tau$ and $r'=a+\alpha<2a$ by
[the first derivative inequality](a1-js-exclusion.md#twosides).
Suppose $w=\max(w_A,w_H)>w_Z$. At $w=w_Q$ equation (7)
is impossible since $\deg\bar Y=2L$ and $\bar J_1\ne1$.
Otherwise $w<w_Q$ and $v(Y)\le v(C)<0$.
As in (6) the right side has value at least $v(C)$,
since it is affine in $C$ and $U$ is integral by (9).
If $v(Y)<v(C)$, reduction after scaling by the weight of
$Y$ would give $h^2Y_1=0$ with $h=\bar J_1-1\ne0$,
since $2(L+r')+2L<4L+4a$. Thus $v(Y)=v(C)$.
Divide (6) by $C$ and reduce to get
$$
                  h^2\overline{Y/C}=h-\bar U .
$$
This is an equality of Laurent polynomials since before
division the terms have degrees below $4L+4a$. In particular
$\deg U\le2L+p$ and $p<4a$.
At zero $h$ has order at least $L$ and less than $2L$,
while $\overline{Y/C}$ has order at least $-L$.
Comparison forces $\operatorname{ord}_0 h=L$.
But the term of degree $L$ in $J_1-1$ is
$-\varepsilon W(0)$, and $0<E_*<1/2$ prevents a rational
$W(0)$ from giving this term weight zero. This proves (8).

<a id="at-z"></a>

## 9. Reduction at the weight of $Z$

Take $w=w_Z$. By (8), $E_*=0$, $v(D_1)>0$,
$v(C)=-1$ and $v(Y)\le-1$. We use
$$
 \theta=\delta/\varepsilon,\qquad
 l=1/2+\theta-W,\qquad V_1=U/\varepsilon^2,\qquad
 \kappa=\mathcal K/10=3/10,\qquad P_1=(Y-1)/(\kappa\varepsilon).
$$
Here $\mathcal K=3$ follows from
[the curvature slots](a1-contact-windows.md#shells)
since $s>r+g+1$. We have $q=\varepsilon l$ and
$\varepsilon=z_*^L$ at this substitution. All the new
polynomials except possibly $P_1$ are integral, and
$\deg P_1=L$ with top coefficient congruent to $-1$.

Divide (6) by $\kappa\varepsilon^3$ and reduce. The product
$l^2 P_1$ is integral since its degree is at most
$L+2r'<L+4a$ and the right side after division is integral.
The result is
$$
 \overline{l^2 P_1}=\bar l-\varepsilon
           (\bar l/2+\bar\theta+1/8+\bar V_1) .               \tag{11}
$$
Indeed the term from $f-(Y-1)$ disappears and
$\deg V_1=\alpha+m\le p<4a$, so this is an exact identity.

### When $l$ reduces to zero

If $\bar l=0$ then $\bar\delta=0$ by the top coefficient of
$J_1$ and $\bar A=1-\varepsilon/2$. We claim that the right
side of (11) is nonzero. In fact if $\bar V_1\ne0$ then
$v(V)<0$, whence $\bar A\mid u_1^2$ by
$A C^\circ=u^2+E(1-A)u$, as $v(E)>v(u)$.
Consequently
$$
        \deg\bar V_1=\alpha+\deg u_1\ge\alpha+L/2\ge2r'
$$
by $\alpha\le\tau$ and $r'=a+\alpha$. This proves the claim.
It also excludes $\bar V_1\ne0$, since after scaling $l,P_1$
to weight zero separately, the reduction of $P_1$ has degree
strictly below $L$ by its unit top coefficient and $v(P_1)<0$.

Thus the right side of (11) is a monomial. Both scaled
reductions on the left must be monomials. In particular the
scaled reduction $Y_1$ of $Y$ is a monomial. Use the same
scaling on $R_*,\zeta$ as in Section 4. Since $v(Y)<-1$
and $v(U)>0$, the reduced word and sphere give
$$
 R_2=Y_1/\bar A,\qquad
 Z_2^2=(1-\varepsilon-\bar A^2)Y_1^2/\bar A^2
                          =-\varepsilon^2Y_1^2/(4\bar A^2).
$$
But $u_1 Z_2$ is polynomial, forcing $\bar A\mid u_1$,
impossible since $L>m$. This proves $\bar l\ne0$.

### The degree of $\bar l$

Now $v(P_1)=0$. Suppose $j=\deg\bar l>0$. Comparing
degrees in (11) requires $\bar V_1\ne0$ and
$\deg\bar V_1=2j$ since $\bar\theta=0$ or $j=r'$.
If $\bar\delta=0$ then again $\bar A\mid u_1^2$. This
would give $L+j\le 4j-2\alpha$, impossible since
$3j\le3a+3\alpha<L+2\alpha$.

Otherwise $\bar\delta=z_*^{L+r'}$, $j=r'$ and $\bar l$
is monic. Hence $\bar V_1$ is also monic by (11).
The polynomial $\bar A$ must be nonconstant. If it were 1
then $\deg u_1\le\deg B<2a$ as in Section 4, whereas
$\deg u_1=2r'-\alpha=2a+\alpha$. Divide (2) by
$\kappa^2$ and reduce. The reduction of $Y/\kappa$ has
degree $2L$ and top coefficient $-1$, that of $X/\kappa$
has degree less than $2L$ by (1), and $\deg\bar A\ge L$.
At infinity the sole leading term of the resulting square
is therefore
$$
              -2\bar J_1\bar U\,(\overline{Y/\kappa})^2 .
$$
This has coefficient $-2$, a nonsquare in $\mathbb F_5$,
again impossible.

It follows that $\bar l$ is a nonzero constant and
$\bar\theta=0$. If $\bar V_1=0$, the coefficient of
degree $L$ in (11) gives $\bar l^2-\bar l/2-1/8=0$,
whose discriminant $3/4$ is a nonsquare. Thus $\bar V_1$
is a nonzero constant, forcing $\alpha=0$ and $u_1=1$.
Now $\bar A\mid u_1^2$ gives $\bar A=1$. In summary,
$$
 \boxed{\quad r'=a,\quad \bar\theta=\bar W=0,\quad
     \bar V_1=-1/8,\qquad \bar P_1=2-\varepsilon .\quad}        \tag{12}
$$

<a id="lift"></a>

## 10. Lifting through the cubic term

Keep the substitution at $w_Z$. All orders of coefficients
in this section refer to the 5-adic valuation. Put
$$
 d_1=D_1/\varepsilon=\theta/G,\qquad \lambda=v(\theta)>0,
 \qquad J_0=k+r-g\ge1 .
$$
Since $r'=a$, $J_0$ is constant and
$V_1=10^{-J_0-1}u$. Moreover
$$
              v(d_1)=2\lambda+J_0+1>2\lambda,\qquad
              \deg d_1=L-\tau .
$$
For the first equality use $v(Z)=0$ and $v(\theta)=-1-v(10^r)$.
Write $v_0=V_1(0)$, $p_0=P_1(0)$, $p_L=[z_*^L]P_1$
in this substitution.

We need two exact relations. The first is
$$
       V_1^2+\theta W V_1=(1-\varepsilon W)C_1,\qquad
       \deg C_1=2m-M=2a-R_0-2\tau-2c<2a .                    \tag{13}
$$
Here $C_1=10^{-2J_0-2}C^\circ$ by the low-degree quotient
and $v(C_1)=0$ by (12). The second is the expansion of
(6) used for (11), now retaining the rational coefficients.
$$
 \begin{aligned}
 l^2 P_1&\equiv F_0+\varepsilon F_1\pmod{z_*^{L+4a}},\\
 F_0&=\big((d_1+l)(7-40\theta-40V_1)+20l(d_1-l)\big)/12,\\
 F_1&=-5l^2/12-5l\theta^2-5l\theta/3-5lV_1/3-l/2\\
    &\quad+10\theta^2/3+20\theta V_1/3-\theta/6
                     +10V_1^2/3-V_1/6-7/96 .
 \end{aligned}                                                   \tag{14}
$$
In particular modulo 5 the expression for $F_1$ is
$-l/2-\theta-V_1-1/8$. The coefficients of all its terms
of degree two or more in $l,\theta,V_1$ are divisible by 5.
The congruence in (14) concerns powers of $z_*$, independently
of the valuation.

### First correction

Let $\sigma$ be the minimum of
$$
 \lambda,\quad v(W),\quad v(V_1-v_0),\quad
 v(P_1-p_0-p_L\varepsilon).
$$
By (12) it is positive. In degrees at least $L$ the left
side of (13) has valuation at least $2\sigma$, since
$\deg V_1=m<L$. On the right this part is exactly
$-\varepsilon W C_1$. Thus $v(W)\ge2\sigma$.

Compute (14) up to errors of valuation at least $2\sigma$.
Then $l=1/2+\theta$ to this precision. For degrees
$L+j$ with $1\le j\le m$ the left side contributes only
$p_L\varepsilon\theta$. Indeed $P_1$ has degree $L$,
and the product of $\theta$ with the terms of $P_1$ between
its two ends has valuation at least $2\sigma$.
The term $F_0$ has no contribution since $d_1$ can be
omitted and $a+m\le L$. Taylor expansion of $F_1$ at
$(l,\theta,V_1)=(1/2,0,v_0)$ now gives
$$
              V_1-v_0\equiv c_1\theta
                          \pmod{\text{value}\ge2\sigma},
                   \qquad c_1\equiv-1/2\pmod5 .               \tag{15}
$$
Indeed if $b_1,b_2$ are the coefficients of $\theta,V_1-v_0$
in the linear expansion after putting $l=1/2+\theta$, they
reduce to $-3/2,-1$. Thus $c_1=(p_L-b_1)/b_2$.
Here $m=3a-c>a$ by the degree bounds.

If $\sigma<\lambda$, (15) gives $v(V_1-v_0)>\sigma$.
Comparing the degrees strictly between 0 and $L$ in (14)
then gives $v(P_1-p_0-p_L\varepsilon)>\sigma$ as well.
This contradicts the choice of $\sigma$. Therefore
$\sigma=\lambda$. In (13) the part of $(V_1-v_0)^2$
of valuation below $3\lambda$ is now supported in degree
$2a<L$ by (15). Repeating the comparison in degrees at
least $L$ gives $v(W)\ge3\lambda$.

### The coefficients of degrees $2a$ and $3a$

Put $v_i=[z_*^i]V_1$ for $i>0$, and write
$\theta=t_1 z_*^a$. We claim
$$
     v_{2a}\equiv t_1^2\pmod{\text{value}>2\lambda},
              \qquad v_5(v_{3a})>3\lambda .                  \tag{16}
$$
Read (14) at degree $L+2a$. The left side gives
$p_L([z_*^a]l)^2\equiv-t_1^2$ to the indicated precision.
All terms involving $d_1$ are negligible and the rest of
$F_0$ has degree at most $L$. In $F_1$ the only contribution
at degree $2a$ through this precision is $-v_{2a}$.
Indeed $l,\theta$ have degree at most $a$, (15) bounds
every positive index of $V_1$ other than $a$ by valuation
at least $2\lambda$, and the nonlinear coefficients of $F_1$
are divisible by 5. This proves the first claim.

At degree $L+3a$ the left side vanishes. In $F_0$ a term
with $d_1$ would also need a positive index of $l,\theta$
or $V_1$, so it has valuation greater than $3\lambda$.
In $F_1$ any nonlinear term of degree $3a$ has valuation
greater than $3\lambda$ by the same bounds and the factor 5.
The linear coefficient of $V_1$ is a unit, proving (16).

Finally take degree $3a$ in (13). The right side is zero
in that degree since $2a<3a<L$. The term $\theta W V_1$
has valuation at least $4\lambda$. But by (15)–(16)
the coefficient of $V_1^2$ in that degree agrees with
$2c_1t_1^3$ up to terms of valuation greater than $3\lambda$.
It has valuation exactly $3\lambda$, a contradiction.

This excludes the fixed polynomial families. Applying
[the fixed-family theorem](a1-js-rays.md#result) and
[the low-tail reduction](a1-js-shells.md#result) gives
the finiteness statements at the beginning.

The [exact checks](../checks/a1/curvature_crossing.py) verify
the two expansions, the coefficients in the last lift modulo
5 and a finite grid of degree comparisons. They do not prove
the height hypothesis or give an effective cutoff.
