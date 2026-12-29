# DD. A descent at an outer root of the common divisor

<a id="result"></a>

## 1. A necessary overlap

Use the [polynomial system](dd-moving-crossings.md#data), with
$h>0$, $\deg D>0$, $q_A\ge q_I$, $\alpha=q_A$.
Keep $\nu_q(T)=q$, $\nu_q(L)=u+\kappa q$. These results concern
the identities. Their use on sequences retains the
[reduction hypotheses](dd-moving-crossings.md#result).

At a rational $q<\alpha$ write
$$
     \lambda=-\nu_q(L),\qquad p=\nu_q(TA),\qquad
                             w=\nu_q(\delta I).
$$
We have $p<\min(w,0)$ by the strict increase of $p$ and $p-w$.
Suppose
$$
                      \nu_q(G)\le-1,\qquad \lambda>1 .         \tag{1}
$$
Then **every nonzero root of the initial form of $D$ is a
root of the initial form of $g$**, over the algebraic closure
of the residue field. At each nonzero residue point write
$d_0,g_0,y_0$ for the orders of the three normalized reductions
of $D,g,Y$. There is also a [multiplicity bound](#orders)
$$
                      d_0-g_0\le 2y_0 .                       \tag{7}
$$
In particular a single leading term of $g$ forbids any
root of $D$ at this weight.

We normalize each nonzero polynomial by a scalar of its
valuation before taking initial forms, as in the
[root count](dd-moving-roots.md#roots). All comparisons of
initial forms up to scalar ignore the choice of normalizing
scalar.

<a id="disc"></a>

## 2. Follow one residue direction

Suppose a nonzero root of the reduction of $D$ is absent
from the reduction of $g$. Take a root $\xi$ of $D$ in
this direction. We use
$$
 \begin{gathered}
       A=DX,\quad I=DY,\quad H=XYN,\quad R=P/(XY),\\
       (DH)^2=(Xg)^2+(Yf)^2+(DXY)^2,\qquad
       RH=1+TLf+\delta Zg,\qquad P=1+TA+\delta I ,
 \end{gathered}                                               \tag{2}
$$
where $H,R$ are [polynomials](dd-moving-discs.md#setup).
At $q$, $\nu_q(N)=\nu_q(G)$ and $\nu_q(F)-\nu_q(G)=\lambda$.
Indeed by the [minimum rule](dd-moving-crossings.md#data)
the minimum of the sphere weights is negative. Only $TLf$
can match $PN$ in the word. This gives
$\nu_q(F)=\nu_q(N)+\lambda$ and proves the assertion.

Give $s-\xi$ weight $\tau$ increasing from $\theta_q$.
Denote the valuation by $v$ and use $p,w$ also for the
new weights of $TA,\delta I$. For $\tau>\theta_q$ the
weights of $T,L,g$ do not change and they have only
their constant term leading. For $g$ this follows from
the specific choice of direction. Thus $v(G)<-1$, since
$D$ has the central root and $v(I)$ strictly increases.

Let $\mu=v(Yf)-v(Xg)$. It starts at $\lambda$ and is
eventually zero by (2) at $\xi$, since $X,Y,g$ are
nonzero there. Take the **first** $\tau$ with $\mu=1$.
On the preceding path $\mu>0$, so $v(DH)=v(Xg)$.
The slopes on open pieces give $i_D+i_H=i_X$, since
$i_g=0$. In particular $i_X>0$, and $X\mid1+\delta I$
forces $w\le0$. In fact $w<0$ at the chosen weight
since $\mu>0$ continues just to its right and $w$ strictly
increases.

In a neighbourhood of this weight $0<\mu<\lambda$.
The [translated word calculation](dd-moving-discs.md#zero)
gives
$$
              p-w=\lambda-\mu,\qquad
               i_D=i_X>0,\qquad i_H=i_R=i_f=0 .             \tag{3}
$$
For clarity, after subtracting $v(G)$ the right side of
the word has weights $-v(G),p-\lambda+\mu,w+v_2(Z)$.
Thus $p>w$ and the middle one equals $w$.
As $P=XYR$ has the initial form of $\delta D Y$,
$i_D=i_X+i_R$, proving the slope identities by (2).

Use $X_1,Y_1$ for the normalized reductions on this disc.
The degrees are the left slopes, so
$$
                       \deg X_1>\deg Y_1 .                   \tag{4}
$$
Indeed the left slope of $\mu$ at the first passage is
strictly negative. The reduction of $D$ is proportional to
$X_1$, since $R$ has degree zero in reduction. Also $f,g$
reduce to nonzero constants after normalization.

<a id="word"></a>

## 3. The extra term from the word

Put
$$
        E=\frac{N-G}{2G},\quad W=\frac{F}{2G},\quad
        B=\frac{RH}{\delta g}=\left(1+2E\right)(1+C),
                 \qquad C=\frac{1+TA}{\delta I}.
$$
The sphere gives
$$
      E^2+E=W^2+1/(4G^2),\qquad
      \bar E^2+\bar E=\bar W^2,\qquad
                        \bar W=c_0Y_1/X_1 .                  \tag{5}
$$
Here $v(W)=0$, $v(E)\ge0$ and $c_0\ne0$. In characteristic
two $K=\bar E+\bar W$ satisfies $K^2+K=\bar W$ and
$\bar E=K^2$. In particular $\bar W$ cannot have constant
numerator in lowest terms. Indeed $K=A_0/B_0$ gives
coprime numerator $A_0(A_0+B_0)$ and denominator $B_0^2$.
A nonzero constant numerator contradicts (4).

If $p>0$ the reduction $Y_1$ is constant by $Y\mid1+TA$.
This is impossible. For $p\le0$ we have
$v(C)=p-w=\lambda-1>0$. At $p=0$ this uses that
$TA$ reduces to a multiple of the nonconstant $X_1^2$.
A useful feature of $B-1$ is that **after any scaling
that makes it integral, its reduction is polynomial**.
Its only variable denominator in (2) is $g$, with constant
normalized reduction.

* If $\lambda>2$ then $\bar E$ is polynomial by reducing
  $(B-1)/2$. By (5) so is $\bar W$, contrary to (4).
* If $1<\lambda<2$, the normalized reduction of $C$ is
  polynomial by the same observation at weight $\lambda-1$.
  For $p<0$ it is proportional to $X_1/Y_1$, again making
  the numerator of $\bar W$ constant. For $p=0$ it is
  proportional to $(1+c_1 X_1^2)/(X_1 Y_1)$ with $c_1\ne0$,
  which has a pole.
* If $\lambda=2$ and $p<0$, then $\bar E$ differs from
  a nonzero multiple of $X_1/Y_1$ by a polynomial. A
  finite pole of that ratio would be a zero of $\bar W$,
  impossible by (5). Thus $X_1/Y_1$ is again polynomial.

<a id="descent"></a>

## 4. The simultaneous equalities

It remains that $\lambda=2,p=0$. Then $w=-1$.
Rescale $X_1,Y_1$ over the algebraic closure so that
$TA$ reduces to $X_1^2$ and $2\delta I$ to $X_1Y_1$.
By the divisibility of $1+TA$ by $Y$,
$$
                 Y_1\mid1+X_1^2,\qquad (X_1,Y_1)=1 .
$$
Retaining $C/2$ in the word now gives
$$
             \bar E=Q+\frac{1+X_1^2}{X_1Y_1}
                         \qquad(Q\text{ polynomial}).
$$
Choose $K$ or $K+1$ vanishing at infinity, possible by
(4) and $K^2+K=\bar W$. The change adds at most a constant
to $Q$. Write this choice as $A_0/B_0$ in lowest terms
with $\deg A_0<\deg B_0$. Rescaling the pair gives
$X_1=B_0^2$, $Y_1=c A_0(A_0+B_0)$ for some $c\ne0$.
Using $\bar E=K^2$ up to the constant just allowed yields
$$
     1+B_0^4=c A_0(A_0+B_0)(A_0^2+Q B_0^2).                 \tag{6}
$$

At any root of $B_0$ of order $b>0$, reduction modulo $B_0^2$
gives
$$
                  1+c A_0^4\equiv c A_0^3 B_0 \pmod{B_0^2}.
$$
The left side has order exactly $b$ and is a fourth power.
Thus $B_0$ is a fourth power up to scalar. Differentiate
(6) in characteristic two and divide by $c B_0$. This gives
$$
       A_0'(A_0^2+Q B_0^2)+ A_0(A_0+B_0) Q' B_0=0 .
$$
Hence $B_0\mid A_0'$ by coprimality. The degree inequality
forces $A_0'=0$ and then $Q'=0$. All three polynomials
are squares. Taking square roots gives (6) again with
the same coprimality and degree conditions but half the
positive degree of $B_0$. This infinite descent proves
the claimed overlap.

<a id="orders"></a>

## 5. Keeping track of multiplicity

Suppose $d_0-g_0>2y_0$. Starting with this direction,
follow nested discs on which the numbers of roots satisfy
$$
                         i_D-i_g>2i_Y .                       \tag{8}
$$
This can be done all the way to a root of $D$. Factor
$D,g,Y$ into linear factors, counting multiplicity. At
each separation into smaller residue discs the three
counts add, so some child retains (8). There are finitely
many separations. The final centre is a root of $D$,
and $g$ cannot vanish there by the coprimality of $g,I$.

Now $v(G)$ strictly decreases along the path since
$i_g-i_D-i_Y<0$. As before $\mu$ starts above one and ends
at zero. While $\mu>0$ we have $i_D+i_H=i_X+i_g$,
hence $i_X>2i_Y$. This again forces $w<0$ up to and
including the first passage through one. Near that passage
we have $p-w=\lambda-\mu$ and $RH$ has the initial form
of $TLf$ by (2). Also $P$ has initial form that of
$\delta D Y$. Hence on the disc of passage the normalized
reductions satisfy $R H\sim f$, $X R\sim D$, $D H\sim X g$,
where $\sim$ denotes proportionality after reduction.
In particular the reductions of $f$ and $g$ are proportional.

Thus (5) still gives $K^2+K=c_0Y_1/X_1$ but now
$\deg X_1>2\deg Y_1$ by the left slopes in (8).
After cancellation write the fraction as $A(A+B)/B^2$
with $(A,B)=1$ and $\deg A<\deg B$, choosing $K$ to
vanish at infinity. Its numerator has degree at least
half the degree of its denominator. Reinserting any
common factor preserves this weak inequality. This is
the desired contradiction, proving (7).
