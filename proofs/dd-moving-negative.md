# DD. When the second fraction is already large at the first crossing

<a id="result"></a>

## 1. The opposite order

Use the [one-variable DD hypotheses](dd-moving-crossings.md#result),
in particular $h>0$ and $\deg D>0$. Keep
$\alpha=\max(q_A,q_I)$, the larger of the zeros of
$\nu_q(TA)$ and $\nu_q(\delta I)$. Here we consider
$$
                 q_A\ge q_I,\qquad \nu_\alpha(G)<0 .           \tag{1}
$$
The negative value refers to the dyadic valuation of the
normalized second fraction. This is a different order
from the one in the [paired-root list](dd-moving-list.md#result).

We obtain the bounds below with
$\eta=-\nu_\alpha(G)$, $\kappa=m/d$ and the displacement
$u$ of the crossing theorem.
$$
 \boxed{\begin{gathered}
  \alpha=0,\qquad 0<\eta<1,\qquad
  u=-1-\eta,\qquad h\in\{1,2\},\\
  \kappa\le\frac{1-\eta}{4h+5-\eta}<\frac1{4h+5},\qquad
  \frac{\deg D}{d}<\frac1{2h+3}.
 \end{gathered}}                                              \tag{2}
$$
In particular for odd one-digit DD tails we get
$\kappa<1/9$ and $-2<k-\kappa(m_2+1)<-1$ in (1).
The case $\nu_\alpha(G)\ge0$ in this order is not covered.

The [last passage through one](dd-moving-last-disc.md#result)
uses Sections 2–4 below to rule out (1) altogether. In
particular (2) describes an intermediate step in that proof.

The argument below includes a local inequality that applies
even when the hypothesis $\lambda>2$ in the
[disc proof](dd-moving-discs.md#setup) fails.

<a id="first"></a>

## 2. The right side of the first crossing

At $\alpha$, $X,Y$ have weight zero by continuity from
the right and the [two divisibilities](dd-moving-crossings.md#data).
Thus $\nu_\alpha(D)=-\alpha$. For irrational $q$ just above
$\alpha$ we have $\nu_q(P)=0$, $\nu_q(N)<0$. In
$$
 P N=1+TL f+\delta Zg,\qquad
 P=1+TA+\delta I,\qquad N^2=1+F^2+G^2,
$$
only $TL f$ can lead on the right, since $G$ has weight
at least that of $N$. The first fraction $F$ cannot give
the least term of the sphere. Indeed that would give
$\nu_q(TA)+\nu_q(L)=0$ throughout an open interval,
impossible by strict increase. Hence $G$ leads, giving
$$
                 M+i_f=i_g-i_I,\qquad M=d+m=\deg g .
$$
We get $i_g=M$, $i_f=i_I=0$ just above $\alpha$, and
$\nu_\alpha(I)=0$. Thus $\alpha=0$, $q_A>q_I$ since $h>0$,
and the highest term of $g$ leads alone at every $q\le0$.
Also $\ell=v_2(f(0))$ is finite and at least one, with
$$
                  \nu_0(f)=\ell,\qquad u=-\ell-\eta .         \tag{3}
$$

At $q=0$, $X$ has initial form 1 because it divides
$1+\delta I$. The polynomial $D$ also has initial form 1.
Indeed $H=XYN$ is [polynomial](dd-moving-discs.md#setup)
and $(DH)^2=(Xg)^2+(Yf)^2+(DXY)^2$. Since only $Xg$
gives the lowest weight on the right, the initial form
of $D$ divides the monomial $S_0^M$. Its constant is 1.
Consequently all roots of $D$ have weights $q<0$.

For $q<0$ write $p=\nu_q(TA)$, $w=\nu_q(\delta I)$.
Then $p<\min(0,w)$ by strict increase of $p$ and $p-w$.
Also $\nu_q(G)<0$ by the strict degree inequality
$M>\deg I$. Only $TL f$ can lead in the word. The
[minimum rule](dd-moving-crossings.md#data) for the
sphere now gives
$$
     \nu_q(N)=\nu_q(G),\qquad
     \nu_q(F)-\nu_q(G)=-\nu_q(L)=\ell+\eta-\kappa q .          \tag{4}
$$
Indeed if $F$ attained the minimum, the leading weights
in the word would force $\nu_q(L)=0$.

<a id="disc"></a>

## 3. A local inequality without a large multiplier

Suppose $D$ has a root $\xi$ at weight $q<0$. We claim
$$
              \lambda:=\ell+\eta-\kappa q\le 2,\qquad
                        p-2w\ge\lambda .                     \tag{5}
$$
Here $\lambda>1$ by (3). The
[translated valuations](dd-moving-discs.md#setup) about
$\xi$ are available because $g$ leads at a single index
and $\nu_q(G)<0$. The proof through
[the first zero of $\mu$](dd-moving-discs.md#zero)
needs only $\lambda>0$ and $\mu_0>0$, both true by (4).
It gives a final translated valuation with weights of
$TA,\delta I$ equal to $\lambda,0$ respectively. If
$\lambda>2$, the [last interval](dd-moving-discs.md#finish)
gives a contradiction because $\mu_0=\lambda>1$.
As $D$ has positive degree, this already proves
$\ell=1$ and $0<\eta<1$.

For the second inequality let $c_D,c_X,c_Y$ denote the
increases of the valuations of $D,X,Y$ from $q$ to that
final valuation. They are nonnegative, and $T$ has
unchanged weight. We have
$$
               c_D+c_X=\lambda-p,\qquad c_D+c_Y=-w .
$$
Writing $XU_1=1+\delta I$, the initial weight of $XU_1$
is $w<0$ as follows from $c_D>0$. Its final weight is
zero. Indeed up to that valuation $\delta I$ has negative
weight and we can take the limit by continuity.
Since the polynomial $U_1$ cannot decrease in weight,
$c_X\le-w$. Together with $c_D\le-w$ this gives (5).

For the restriction on $h$, the equations at $s=0$ give
$$
     (1+\delta)^2(f(0)^2+g(0)^2)
               =(1+\delta Zg(0))^2-(1+\delta)^2 .
$$
Since $v_2(f(0))=1$ and $v_2(g(0))\ge1$, the left side
has valuation at most 3. For $h\ge3$ the right side
has valuation at least 4. Thus $h=1$ or 2.

<a id="degree"></a>

## 4. Before the first root of $D$

Let $e$ be the largest least index of $Y$ at zero weight
$q=0$, and write $r=d-e\ge\deg D>0$.
Let $-Q<0$ be the largest weight of a root of $D$.
There are no roots of $Y$ for $-Q<q<0$. Indeed $p<0$
so at any such root the initial form of $Y$ divides
that of $X$ up to monomials by $Y\mid1+TA$, since $D$
has monomial initial form. If $w>0$ then $X$ has initial
form 1. If $w=0$ its initial form is coprime to that of
$Y$ by $X\mid1+\delta I$. For $w<0$ the
[pairing argument](dd-moving-indices.md#interval) would
require $p=w$, which is impossible here.

Thus at $-Q$ we have
$$
      p\le-Q,\qquad w=h-eQ/d,\qquad
                      \nu_{-Q}(G)=-\eta-(r+m)Q/d .
$$
By (5),
$$
                   (d-2r-m)Q\ge d(2h+1+\eta).                \tag{6}
$$

There is a unique $\sigma<0$ with $\nu_\sigma(G)=-1$.
Here $\nu_\sigma(F)>0$ by (4). Exactly as in the
[Laurent equation](dd-moving-crossings.md#second),
$W=\overline{1/(2G)}$ equals $K^2+K$ for a Laurent
polynomial with no positive powers. Its smallest pole
order is at least $m$. Its largest is at least twice
the smallest and at most $M-e=r+m$. Hence
$$
                        r\ge m .
$$
Also $W$ is not a monomial. Therefore $I$ has at least
two least indices at $\sigma$. Since $I=DY$ has no roots
for $-Q<q<0$ we get $\sigma\le-Q$, giving
$$
                   (r+m)Q\le d(1-\eta) .                    \tag{7}
$$
Combining (6) and (7) gives the more precise bound
$$
         \boxed{\quad (2h+3-\eta)r+(2h+2)m
                              \le(1-\eta)d .\quad}            \tag{8}
$$
Using $\deg D\le r$ and $m\le r$ gives (2).

<a id="parity"></a>

## 5. Parity of the complementary degree

There are also restrictions on the monomial coefficient
and the missing degree $r$:
$$
          d\text{ even},\qquad a=v_2(T_0)\text{ odd},
          \qquad v_2(r)=v_2(d),\qquad r\le2\deg D .            \tag{9}
$$

At $q=0$ substitute $s=2^{-a/d}S_0$. All congruences in
this section are coefficientwise at this scaling, with
integral meaning valuation at least zero. Since
$\nu_0(2G)=1-\eta>0$, both $N+G$ and $N-G$ have weight
zero and reduction 1 by their product $1+F^2$.
In particular $G$ has integral series coefficients below
degree $M$. Indeed
$$
        P(N-G)=1+TLf-(P-\delta ZI)G .
$$
The left side has integral series coefficients because
$N-G=(DH-Xg)/(DXY)$ with integral numerator and integral
denominator of constant coefficient 1. On the right $TLf$
starts in degree $M$ and $P-\delta ZI$ has unit constant.
Consequently $g=IG$ is integral in the same range.

Now use $(PG)^2=(1+TLf+\delta Zg)^2-P^2-(PF)^2$.
Through degree $d<M$ we have
$$
                     (PG)^2\equiv -2TA\pmod4 .
$$
Here $F$ has all coefficients divisible by 2, and the
terms with $\delta I$ in $P^2$ vanish modulo 4.
The right side starts at degree $d$, there with valuation
one. As in [the coefficient induction](dd-dyadic-gap.md#gap),
each coefficient of $PG$ at index $i<d/2$ has valuation
at least one by considering index $2i$ in the square.
At degree $d$ all off-diagonal terms therefore vanish
modulo 4. This gives even $d$ and valuation $1/2$ at
index $d/2$ in $PG$, forcing odd $a$.

Both polynomials $DH\pm Xg=DXY(N\pm G)$ have the same
reduction as $Y$ here. Each has precisely $e$ roots of
this weight since its constant coefficient is a unit.
Their product is $Y^2(A^2+f^2)$, with the last factor
reducing to 1. No root of $Y$ goes to both signs because
$Y$ is relatively prime to $Xg$. Thus either sign
selects exactly $e/2$ roots of $Y$ counted with their
multiplicities in $Y$. This selection is defined over
the dyadic field by the sign and the root valuation.
For instance, take the polynomial gcd with $Y$ first,
then take the factor for roots of this valuation, invariant
under the local Galois group. Its constant-to-leading
coefficient ratio has valuation $-ae/(2d)$, an integer.
Hence $v_2(e)>v_2(d)$ and $v_2(r)=v_2(d)$.
Finally $R=P/(XY)$ has degree $2\deg D$.
At $q=0$ its initial form has degree $d-e=r$ by
$P=1+TA+\delta I$ and the initial forms of $D,X$.
This proves (9).

The [finite checks](../checks/dd/moving_crossings.py)
verify the elimination of $Q$ and the strict bounds in (2).
