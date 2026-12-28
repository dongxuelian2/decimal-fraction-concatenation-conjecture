# DD. A single least index at the first crossing

<a id="result"></a>

## 1. Exact indices without the endpoint assumption

Keep the [two DD crossings](dd-moving-crossings.md#result)
with $h>0$ and $\nu_h(D)<-h$. This includes the same
assumptions on the reduction of arbitrary sequences.
We do not assume $\kappa=1/3$. With
$$
       M=d+m,\qquad J=M/2,\qquad
       \theta_q=(q-a)/d,\qquad \nu_q(s)=\theta_q ,
$$
the first crossing satisfies
$$
   \boxed{\begin{gathered}
       \overline{\delta I}=\bar G=S_0^J,\qquad
       \overline{\delta g}=S_0^{2J},\\
       J\text{ even},\qquad J\theta_\alpha
                       \text{ an odd integer}.
   \end{gathered}}                                             \tag{1}
$$
Thus $D$ has a single least index $J$ at $\alpha$, as does
$I$, since $Y$ has only the constant term there.
The equality concerns the initial form and does not set the
degree of $D$. The [disc argument](dd-moving-discs.md#result)
subsequently proves $\deg D=J$ for every slope.

The key is a local polynomial divisibility argument. This
also gives a reason to keep the full square of the common
divisor in the sphere identity.

<a id="lemma"></a>

## 2. A remainder at a group of roots

Let $P,Q,C$ be polynomials with coefficients in an algebraic
closure of $\mathbb Q_2$, using the ordinary Gauss valuation
$v$ with variable of weight zero. Suppose
$$
       v(P)=v(C)=0,\qquad v(Q)=b>1,\qquad
                          C^2\mid P^2+Q^2 .                   \tag{2}
$$
Consider a point $\xi$ in the residue field where $\bar C$
has a zero of order $j>0$. Suppose the reduction of $Q$
after removing its weight is nonzero there. We claim
$$
                        \operatorname{ord}_\xi\bar P>j .      \tag{3}
$$

Let $C_1$ be the monic factor formed from the roots of $C$
reducing to $\xi$, with multiplicities. It has degree $j$,
integral coefficients and reduction $(S_0-\xi)^j$, by
factoring and reducing the normalized linear factors.
Division by the monic polynomial $C_1^2$ preserves
integrality, so its reduction divides $\bar P^2$.
Suppose $\bar P$ has order exactly $j$. Write
$$
                 P=C_1 H+R,\qquad\deg R<j .
$$
Then $\bar H(\xi)\ne0$ and $t=v(R)>0$. The case $R=0$
would imply $C_1\mid Q$, impossible by the hypothesis at
$\xi$. Now
$$
             C_1^2\mid R^2+2C_1HR+Q^2 .                     \tag{4}
$$
The weights on the right are $2t,1+t,2b$. Divide the
right side by a scalar of the minimum weight and reduce.
Divisibility by $(S_0-\xi)^{2j}$ persists by monic division.
Let $i<j$ be the order at $\xi$ of the nonzero reduction of
$R$ after removing weight $t$.

* For $t<1$ only the first term contributes, of order $2i$.
  For $t=1$ the middle term also contributes, but has order
  $j+i>2i$.
* For $t>1$ the first term has weight strictly above the
  middle term. If the last term attains the minimum then
  the order is zero, since the middle term vanishes at
  $\xi$. Otherwise the order is $j+i$.

In every case the order is too small. This proves (3).

<a id="first"></a>

## 3. Applying the remainder to the sphere

In the [polynomial notation](dd-moving-crossings.md#data)
we have
$$
     D^2\mid (Xg)^2+(Yf)^2,\qquad
        (Xg)^2+(Yf)^2=(DXY)^2(N^2-1).                        \tag{5}
$$
Indeed $N$ has no pole at any root of $D$ since
$1+TA+\delta I=1$ there. At $\alpha$ the weights of
$D,g$ equal $-h$, those of $X,Y$ are zero, and $f$ has
only its constant term of weight $\ell\ge1$.
Let $U=\overline{\delta I}$, $V=\bar G$. By the
[first crossing identity](dd-moving-crossings.md#degree)
these are nonzero polynomials with zero constant term,
$$
                  (1+U)(1+V)=1+S_0^M ,
$$
and $\overline{\delta g}=UV$.

Suppose $U$ has a nonzero root $\xi$. Here $V(\xi)=\xi^M\ne0$.
The initial form of $X$ is also nonzero at this root by
$X\mid1+\delta I$, and that of $Y$ is 1. Apply Section 2
after substituting $s=2^{\theta_\alpha}S_0$, with
$$
        C=\delta D,\qquad P=\delta Xg,\qquad Q=\delta Y f .
$$
Then $v(Q)=h+\ell>1$ and its normalized reduction is 1.
But $\bar C=U$ and $\bar P$ has the same order as $U$
at $\xi$, contrary to (3). Thus $U=S_0^j$ for some $j>0$.

The divisibility $1+S_0^j\mid1+S_0^M$ gives $j\mid M$
by division of exponents. Hence
$$
                V=S_0^j+S_0^{2j}+\cdots+S_0^{M-j}.
$$
At this crossing $V$ uses only odd powers of $S_0^{b_*}$,
where $b_*$ is the even reduced denominator of
$\theta_\alpha$. It cannot have both the terms at $j,2j$.
Therefore $M=2j$, proving (1).

<a id="evaluation"></a>

## 4. A necessary condition for further roots of $D$

For $q<\alpha$ write
$$
       x_q=\nu_q(X),\qquad y_q=\nu_q(Y),\qquad
       v_q=\nu_q(G),\qquad w_q=h+\nu_q(I)<0 .
$$
If $D$ has a root of weight $q$ (that is, of valuation
$\theta_q$), then
$$
                         x_q-y_q\ge\ell+h-v_q .               \tag{6}
$$
The argument uses the word as well as the sphere at the root.

Put $H=XYN$. This is polynomial. At every root of $D$ the
word makes $N$ regular. Away from those roots the sphere
bounds its pole order by the larger of the two pole orders
of $F,G$, covered by $XY$. Let $\xi$ be a root of $D$ of
weight $q<\alpha$, and abbreviate $\nu_q$ to $\nu$.
Both $X(\xi),Y(\xi)$ are nonzero by the
[two divisibilities](dd-moving-crossings.md#data).
Write
$$
           x'=v_2(X(\xi)),\qquad y'=v_2(Y(\xi)).
$$
Then $x'\le x_q-w_q$ from $X\mid1+\delta I$ by evaluating
the quotient at $\xi$, and $y'\ge y_q$. The polynomial $g$
has its highest term alone leading. By (5) we have
$$
          v_2(g(\xi))=\nu(g),\qquad
          v_2(f(\xi))=\nu(g)+x'-y'.
$$
The weights of $TL$ and $g$ vary with the same slope,
and [equation (6) of the crossing calculation](dd-moving-crossings.md#first)
at $\alpha$ gives
$$
               \nu(TL)=h+\nu(g)-\ell=w_q+v_q-\ell .
$$

Suppose (6) fails. We get
$$
                 \nu(TL)+x'-y'\le v_q-\ell+x_q-y_q<h .
$$
Therefore at $\xi$ the term $TL f$ strictly dominates
$\delta Z g$ and also 1, since $\nu(g)=w_q+v_q-h<-h$.
Using $P(\xi)=1$ for the word denominator, we obtain
$$
 \begin{aligned}
 v_2(H(\xi))&=\nu(TL)+\nu(g)+2x'\\
             &\le \nu(TL)+\nu(g)+2x_q-2w_q
              < x_q+y_q+v_q=\nu(H).
 \end{aligned}
$$
For the last equality use $\nu(N)=v_q$ since the
[second numerator leads](dd-moving-crossings.md#second)
for $q<\alpha$. More explicitly, $v_q<0$ by the top
index of $g$. At irrational weights the term $\delta I$
leading in $P$ forces $G$ to lead in the sphere by (6)
of the preceding calculation. If $TA$ leads, $\nu(L)<0$
excludes $F$ from giving the minimum. Continuity gives
the equality everywhere. The strict inequality above is
exactly the assumed failure of (6). This contradicts the
Gauss lower bound at evaluation.

<a id="interval"></a>

## 5. Between the crossings

Assume $\kappa\ge1/7$. At the second crossing $\sigma$ the
[Laurent equation](dd-moving-crossings.md#second)
requires the smallest least index of $I$ to be at most
$M-2m=d-m$. Indeed the largest pole order in that equation
is at least twice the smallest, which is at least $m$.
Therefore on $\sigma<q<\alpha$ the least indices satisfy
$$
          J\le i_I\le d-m,\qquad i_D\ge J,\qquad
          i_Y\le d-m-J .
$$
The slope of $v_q$ with respect to $\theta_q$ is at least
$2m$. Hence
$$
           \alpha-\sigma\le d/(2m),\qquad
           \frac{d}{d\theta_q}(x_q-y_q+v_q)
                     \ge 2m-(d-m-J)=(7m-d)/2\ge0
$$
on each linear piece. The function is zero at $\alpha$.
This rules out (6) on $[\sigma,\alpha)$. Thus **$D$ has
no root at any weight in this interval**.

We describe the possible roots of $X$ and $Y$ below
$\alpha$ in any interval free of roots of $D$. Write
$$
        p_q=\nu_q(TA),\qquad r_q=p_q-w_q=q-h+x_q-y_q .
$$
Both are strictly increasing. There are only two possible
weights of roots of $Y$ in such an interval:
$$
       p_q=0\quad\text{or}\quad r_q=0 .                      \tag{7}
$$
At the first weight $X$ has no roots. At the second $X$
and $Y$ have equal root counts, with identical initial
forms up to monomial factors. There are no other roots of
$X$ in the interval.

For the proof set $XU_1=1+\delta I$ and $YV_1=1+TA$.
The first product has initial form that of $\delta I$
since $w_q<0$. As $D$ has monomial initial form, every
nonzero root in the initial form of $X$ is therefore one
of $Y$ with at least the same multiplicity. A root of $Y$
requires $p_q\le0$ by the second product. At $p_q=0$
its initial form is relatively prime to that of $X$,
so $X$ has no roots of this weight. At $p_q<0$ the second
product gives the reverse divisibility, so $U_1$ has
monomial initial form. At a root of $Y$ of this weight
the valuation of $X$ rises by $-w_q$ since $XU_1=1$
there. The valuation of $D$ is unchanged, and $TA=-1$.
Hence $p_q-w_q=0$, proving (7). We used the
[root count](dd-moving-roots.md#roots) for the initial
forms throughout.

In particular (7) applies at $\sigma$, since the Laurent
equation there precludes a monomial initial form of $I$.
The [slope gap](dd-moving-gap.md#result) will use these
two orders of the roots.
