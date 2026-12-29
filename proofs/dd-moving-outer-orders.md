# DD. A lower bound from all the outer roots

<a id="result"></a>

## 1. Multiplicities and the outer equality

Use the [normalized identities](dd-moving-crossings.md#data)
and the hypotheses of the [middle interval](dd-moving-middle.md#result).
In particular
$$
      h=1,\quad \deg D>0,\quad
      0\le\alpha=q_A<\beta<1,\qquad
      \nu_\beta(TLA)=0 .
$$
As before the polynomial argument is unconditional. For sequences
we keep the [hypotheses of the reduction](dd-moving-crossings.md#result).
Write $p=\nu_q(TA)$, $w=\nu_q(\delta I)$,
$\lambda=-\nu_q(L)$ and $M=d+m$.

At **every** $q<\alpha$ and every nonzero point of the residue
line the orders of the normalized initial forms satisfy
$$
                   y_0\le d_0\le g_0                          \tag{1}
$$
for $Y,D,g$ respectively. This includes weights at which
$\lambda\le1$ or $\nu_q(G)>-1$.
There is a unique $\sigma<\alpha$ with $\nu_\sigma(G)=-1$ and
$$
       \boxed{\quad \frac{m}{d}\ge\frac12,\qquad
                     \lambda(\sigma)=1 .\quad}                \tag{2}
$$
In particular $-\nu_\alpha(L)$ is strictly between zero and one.
The [strict slope](dd-moving-strict-slope.md#result) excludes
equality at $m/d=1/2$ and requires $\nu_1(D)<0$.

Use subscripts $-,+$ on a polynomial to denote the smallest
and largest least indices at the weight being discussed. Put
$l=D_-$, $j=D_+$ and $e=Y_+$ at $\alpha$.
We will also show that the reduction $J=\bar G$ at $\alpha$
is polynomial of degree $n$ with
$$
 \boxed{\begin{gathered}
    j<m,\qquad n\ge d+l,\qquad \deg D+e+n\le M,\\
    d+2(n-d)+e+j\le 2m,\qquad m\le d+2l .
 \end{gathered}}                                               \tag{3}
$$

<a id="inside"></a>

## 2. The initial form at $\alpha$

Use the [scaled variable](dd-moving-roots.md#roots) $S$ with
$s=2^{\theta_\alpha}S$. Primes indicate normalized initial forms.
Write $b$ for the reduced denominator of $\theta_\alpha$,
$V=S^b$. Weight-zero rational functions over $\mathbb Q$ reduce
in $\mathbb F_2(V)$. The [middle interval](dd-moving-middle.md#bounds)
gives
$$
 \nu_\alpha(G)=0,\quad
 \nu_\alpha(F)=\lambda(\alpha)>0,\quad
 g_-=d+2l,\qquad l+j\le m .
$$
For the second equality use [the word to the left](dd-moving-outer-touch.md#result).
Since $w(\alpha)>0$ we have $X'=1$ and
$$
   U=S^dD',\qquad
   J=\frac{g'}{D'Y'},\qquad
   (1+U)(1+J)=1+S^M f',\qquad Y'\mid 1+U.                    \tag{4}
$$
Here $Y'(0)=1$, and $\operatorname{ord}_0 J=d+l$.
In particular $D'\mid g'$ by (4) or the polynomial $H=XYN$.

We have $b$ even and $J\in V\mathbb F_2(V)^2$.
Indeed $N-1-F-G$ has positive weight by the sphere. Squaring
$N=1+F+G+(N-1-F-G)$ gives
$$
  (N-1-F-G)^2/2=-F-G-FG-(1+F+G)(N-1-F-G).
$$
The right side reduces to $J\ne0$. This gives weight $1/2$
and the claim by dividing by a monomial of weight $1/2$,
as in the [first dyadic comparison](dd-moving-crossings.md#degree).

For $q<\alpha$ we have $\nu_q(G)<0$. Indeed $i_g\ge d$
by monotonicity of the indices, $i_I\le d$, and an interval
of equality $\nu_q(G)=0$ is impossible by the
[minimum rule](dd-moving-crossings.md#data) and $\nu_q(F)=\lambda$
there. The function is nondecreasing and reaches $-1$ since
$M>d$.

For the moment allow several weights with $\nu_q(G)=-1$,
and take the **smallest**, $\sigma$. The
[outer bound](dd-moving-outer-touch.md#weak) gives
$\lambda(\sigma)\ge1$. If $j=d$ then $I$ leads at degree $d$
alone everywhere below $\alpha$, so $\nu_q(G)$ has slopes
at most $m/d$ there. Thus
$\lambda(\sigma)\ge1+\lambda(\alpha)>1$.
The [outer equation](dd-moving-outer-touch.md#strict)
would give $K^2+K=I'/g'$ at $\sigma$. Its right side
has constant numerator in lowest terms since $g_-\ge d$.
This is impossible for a nonconstant denominator by the
[reduced fraction argument](dd-moving-descent.md#word)
and the constant 1 is impossible over $\mathbb F_2$.
Thus $j<d$.

Now
$$
                            g_+\ge d+e                       \tag{5}
$$
at $\alpha$. To see this first suppose $j<m$. All the terms
of $U$ have degrees below $M$ and below $2(d+l)$.
Thus (4) gives them as terms of $J$ by expansion at zero.
Consequently $U$ uses only odd powers of $V$, so $1+U$
is squarefree in $V$. All finite poles of $J$ away from zero
would have even order in $V$ by the parity already proved.
They are impossible by (4). Hence $J$ is polynomial and
$g_+=j+e+n$ with $n\ge d+l$, proving (5). Also $UJ$
has only even powers of $V$, whereas $U+J$ has only odd
ones. The term of $UJ$ at degree $2(d+l)$ gives $M\le2(d+l)$.

If $j=m$, the inequalities $l+j\le m$ and $\deg g\le M$
force $l=0$ and $g'=S^dD'$. Thus $J=S^d/Y'$ forces $Y'$
to be a square in $V$. Here $b\mid d$ since $d/b$ is the
order of $J$ at zero in $V$. All terms of $U$ below $M$
are odd powers of $V$ by the same expansion. Since $Y'$
divides $1+U$ it divides $V\,dU/dV$ as well.
If the top term at $M$ is odd in $V$ this makes $Y'=1$.
Otherwise $Y'$ divides $U+S^M$, so $e<m$ after removing
the factor $S^d$. In both cases $g_+=M\ge d+e$.

<a id="barrier"></a>

## 3. An inequality for the two denominator weights

On $q<\alpha$, $p<\min(w,0)$ and
$\nu_q(F)-\nu_q(G)=\lambda>0$.
Use the [polynomials](dd-moving-discs.md#setup)
$R=P/(XY)$ and $H=XYN$. At every such weight their
normalized initial forms satisfy
$$
     R'Y'=S^d D',\qquad D'H'=X'g',\qquad
                    S^m Y'f'=X'g'.                           \tag{6}
$$
These follow from $P\sim TA$, $N\sim G$ and $PN\sim TLf$,
with $\sim$ denoting equality of leading parts.
In particular $y_0\le d_0$ at every nonzero point.
Counting the roots passed since $\alpha$ gives
$i_Y\le e+i_D-j$ on all open pieces. Since $i_D+i_Y\le d$,
$$
               2i_Y\le d+e-j\le i_H .
$$
The last inequality follows from (5), since $i_H=i_X+i_g-i_D$
starts at $g_+-j$ just to the left of $\alpha$ and cannot
decrease towards smaller weights.

It follows that $p-2w-\lambda$ is nondecreasing. Indeed its
slope times $d$ equals
$$
    M-i_D+i_X-2i_Y=(M-i_g)+i_H-2i_Y\ge0 .
$$
This proves the strict bound
$$
         p-2w-\lambda\le -2(1-\alpha)-\lambda(\alpha)<0
                          \qquad(q<\alpha).                  \tag{7}
$$

<a id="orders"></a>

## 4. No loss of multiplicity

Suppose $d_0>g_0$. Follow nested discs with $i_D>i_g$,
where now the indices are the root counts in the disc.
As in the [path construction](dd-moving-descent.md#orders)
this leads to a root $\xi$ of $D$.
Use the translated weights $v$ in $s-\xi$. The values of
$T,L$ are unchanged and $v(G)$ strictly decreases.
The difference
$$
                  \mu=v(Yf)-v(Xg)
$$
starts at $\lambda>0$ and ends at zero by the sphere at $\xi$.
While it is positive, $v(DH)=v(Xg)$, so
$i_X=i_D-i_g+i_H>0$. Hence $v(\delta I)<0$ before
the first zero of $\mu$, by $X\mid1+\delta I$ and the
strict increase of $v(I)$.

As we approach that zero, $0<\mu<\lambda$ and the
[translated word](dd-moving-discs.md#zero) gives
$v(TA)-v(\delta I)=\lambda-\mu$.
In fact $v(N)=v(G)$, so on subtracting $v(G)$ the three
weights on the right of the word are
$-v(G),v(TA)-\lambda+\mu,v(\delta I)+v_2(Z)$.
The middle one must equal $v(\delta I)$ with $v(TA)>v(\delta I)$.
At the zero itself write $c_B=v(B)-\nu_q(B)$ for each
polynomial. These increases are nonnegative. From
$X\mid1+\delta I$ up to that weight,
$$
              c_X\le c_D+c_Y\le -w .
$$
But taking the limit in the word gives
$$
             \lambda=p-w+c_X-c_Y\le p-2w ,
$$
contrary to (7). This proves (1).

Now $i_g-i_D$ is nondecreasing as $q$ decreases.
A zero slope of $\nu_q(G)$ on an open interval would require
$i_g=i_I=d$ there. Then $g_+=d$ at $\alpha$ and $g$ has
no roots in the intervening weights. Neither does $I$ by (1).
This gives $j+e=d$ even though $j<m$ and $g_+=j+e+n$
with $n\ge d$, a contradiction. Here $j=m$ was already
impossible in this argument since it gives $g_+=M$.
Thus $\sigma$ is unique.

In fact $j=m$ cannot occur at all. It would give $g_+=M$
at $\alpha$, so by (1) there are no roots of $I$ below
$\alpha$. As in Section 2 this gives $\lambda(\sigma)>1$
and a constant numerator in $I'/g'$ at $\sigma$.
We now have $j<m$ and $g_+=j+e+n$ at $\alpha$.
Counting (1) over the whole outer interval gives
$$
        \deg Y-e\le\deg D-j\le M-j-e-n .
$$
Together with $\deg Y+\deg D=d$ this proves (3) and $2m\ge d$.

<a id="equal"></a>

## 5. The outer equality

Suppose $\lambda(\sigma)>1$. At $\sigma$ write
$W=I'/g'=K^2+K$ by the [outer equation](dd-moving-outer-touch.md#strict).
This time all indices refer to $\sigma$.
Set $r=g_+-I_+>0$, using strict increase on the left of $\sigma$.
Then $W$ has a zero of order $r$ at infinity, so after possibly
adding 1 to $K$ we may assume $K$ has the same order of vanishing.
The degree of $K$ as a rational map is at least $r$.
Thus $W$ has at least $r$ zeros counted with multiplicity
away from infinity, since its degree is twice that of $K$.
None are at zero by $g_-\ge d$. By (1) their total multiplicity
satisfies
$$
  g_+-I_+\le \sum_{a\ne0}\max(d_a+y_a-g_a,0)
            \le\sum_{a\ne0}g_a=g_+-g_-\le g_+-I_+ .
$$
The sums run over finite nonzero points. This forces
$g_-=I_+=d$ and $d_a=y_a=g_a$ at every such point,
with some positive order.

From $\sigma$ to $\alpha$ the leading index of $g$ is $d$.
Hence $j=e=l=0$ and $n=d$ by Section 4. This gives $\alpha=0$
and no roots of $I$ in that open interval by (1).
In particular $w(\sigma)=1$ and $X'=1$.
By (6), $R,H,f$ have no nonzero roots in their reductions
at $\sigma$.

Take a root $\xi$ of $D$ at this weight. In the translated
variable $s-\xi$ the polynomials $R,H,f,X$ retain their
weights and have constant normalized reductions for every
strict increase of the variable weight. Also $v(\delta I)>0$.
Write $p_0=\nu_\sigma(TA)<0$ and let $c_D,c_Y$ again
denote increases. Since $D(\xi)=0$, $c_D$ increases strictly
to infinity. The identity
$$
                     RXY=1+TA+\delta I
$$
gives $c_Y=\min(c_D,-p_0)$ by continuity, since the two
weights $0,p_0+c_D$ cross only once.

Take a rational translated weight just past that crossing,
with $0<c_D+p_0<\lambda(\sigma)-1$.
Then $Y$ has constant normalized reduction and
$$
 \begin{aligned}
 v(N)&=-1-c_Y<0,\\
 v(Yf)-v(DH)&=\lambda(\sigma)+c_Y-c_D>1 .
 \end{aligned}
$$
The [polynomial sphere](dd-moving-discs.md#setup) now gives
$v(Xg)=v(DH)$ with proportional normalized reductions.
So at zero in this translated variable $Xg$ has the same
positive reduced order as $D$, and $Yf$ has reduced order zero.
This contradicts the [remainder lemma](dd-moving-indices.md#lemma)
for $D^2\mid (Xg)^2+(Yf)^2$. Thus $\lambda(\sigma)=1$,
as asserted.
