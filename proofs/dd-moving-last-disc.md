# DD. Excluding negative second valuation in the opposite order

<a id="result"></a>

## 1. Statement

In the [polynomial DD system](dd-moving-crossings.md#data), assume
$h>0$, $\deg D>0$ and $q_A\ge q_I$. Then
$$
                      \boxed{\nu_\alpha(G)\ge0.}             \tag{1}
$$
This excludes the whole [negative case](dd-moving-negative.md#result),
including arbitrarily small positive slopes. This is a statement
about identities. Its use on general sequences retains the
[algebraicity and height hypotheses](dd-moving-crossings.md#result)
of the reduction.

The proof takes a disc on which the difference of the two fraction
valuations passes through one. The sphere gives a rational function
of the form $K^2+K$ in characteristic two. We choose the disc so
that **after cancellation its numerator is constant**. This is
incompatible with its strictly larger denominator degree.

<a id="start"></a>

## 2. A strict inequality at the first root

Suppose $\nu_\alpha(G)=-\eta<0$. Use
[Sections 2–4 of the negative case](dd-moving-negative.md#first).
Write $q=-Q<0$ for the largest weight of a root of $D$,
and $r=d-e\ge\deg D>0$ as there. At this weight put
$$
 \begin{gathered}
 p_0=\nu_q(TA),\qquad w_0=\nu_q(\delta I),\qquad
 \lambda=-\nu_q(L)=1+\eta+mQ/d,\\
 \mu_0=\nu_q(Yf)-\nu_q(Xg)=\lambda.
 \end{gathered}
$$
By [the two estimates before that root](dd-moving-negative.md#degree),
$$
 p_0\le-Q,\qquad w_0=h-(d-r)Q/d,\qquad
                        (r+m)Q\le d(1-\eta).
$$
In particular
$$
                 1<\lambda<2,\qquad w_0-p_0>1 .             \tag{2}
$$
Here strictness uses $rQ>0$ in **both** comparisons. Also
$\nu_q(G)<0$ and the highest term of $g$ leads alone.

<a id="choice"></a>

## 3. The last passage through one

For each root $\xi$ of $D$ of valuation $\theta_q=(q-a)/d$,
give $s-\xi$ weight $\tau\ge\theta_q$ and denote the resulting
valuation by $v$. Use the [translated disc calculation](dd-moving-discs.md#zero)
with
$$
   p=v(TA),\quad w=v(\delta I),\quad
   \mu=v(Yf)-v(Xg),\quad H=XYN,\quad R=P/(XY).
$$
The calculation up to the first zero $\tau_*$ of $\mu$
requires just $\lambda>0$, $\mu_0>0$, $\nu_q(G)<0$ and the
single leading term of $g$, as in
[the local inequality](dd-moving-negative.md#disc).
In particular $w<0$ before $\tau_*$ and
$(p,w)=(\lambda,0)$ at $\tau_*$. On each open linear piece with
$0<\mu<\lambda$ before $\tau_*$ we have
$$
        p=w+\lambda-\mu>w,\qquad
        i_D=i_X>0,\qquad i_R=i_H=i_f=0 .                   \tag{3}
$$
Here $i$ denotes the slope as a function of $\tau$. For example,
$v(DH)=v(Xg)$ gives $i_D+i_H=i_X$, and $P=XYR$ with
$v(P)=w$ gives $i_D=i_X+i_R$.

For each centre take the **last** $\tau<\tau_*$ with $\mu=1$.
Such a value exists by (2) and continuity. These values are
rational by piecewise linearity, including at the end of a
constant interval. Choose a centre for which this last value
$\tau_1$ is largest. Immediately to its right $\mu<1$ and
$i_Y<i_X$, since $i_f=i_g=0$. This controls the orders at
the centre of the disc. To compare degrees, which are given
by the **left** slopes, we will need all residue points.

At $\tau_1$ we have $p<0$. Otherwise $p$ is positive immediately
to the right and stays so up to $\tau_*$, as $i_D\ge1$.
Then $Y\mid1+TA$ gives $i_Y=0$ there. By (3),
$p'=2i_X$ and $\mu'=-i_X$, giving $p+2\mu=\lambda$ from
the endpoint. At $\tau_1$ this contradicts $\lambda<2$.

We also have $v(G)<-1$ at $\tau_1$. Write $c_B$ for the increase
of the valuation of a polynomial $B$ from $\theta_q$ to $\tau_1$.
All these increases are nonnegative. As $w<0$, the identity
$XU_1=1+\delta I$ with polynomial $U_1$ gives $c_X\le w-w_0$.
Thus
$$
 w-w_0\ge c_X\ge c_X-c_Y=p-w-(p_0-w_0)>1 .
$$
Here $p-w=\lambda-1>0$ and we used (2). Since $g$ has
unchanged weight and $I$ has gained $w-w_0$, the claim follows.

<a id="roots"></a>

## 4. All multiplicities on the chosen disc

Substitute $s=\xi+2^{\tau_1}S$ over an algebraic closure
of $\mathbb Q_2$, normalizing each polynomial by a scalar of
its weight before reduction. Write $X_1,Y_1$ for the reductions
of $X,Y$. We claim
$$
               Y_1\mid X_1,\qquad \deg Y_1<\deg X_1 .        \tag{4}
$$
In a neighbourhood of $\tau_1$
we have $0<\mu<\lambda$. By the left slopes in (3), the reductions
of $H,R,f$ are nonzero constants, as are those of $g,T,L$.
Since $p>w$ and $w<0$, reducing $XYR=1+TA+\delta DY$
shows that the reductions of $D$ and $X$ are proportional.
As $p<0$, the divisibility $Y\mid1+TA$ gives
$$
                              Y_1\mid X_1^2 .                \tag{5}
$$

In fact $Y_1\mid X_1$. Suppose there were a residue root
$b$ of $Y_1$ of order strictly greater than its order in
$X_1$. By (5) it is a root of $X_1$ and hence of the reduction
of $D$. There is a root $\xi'$ of $D$ with
$(\xi'-\xi)/2^{\tau_1}$ reducing to $b$, by factoring into
linear factors. It has valuation $\theta_q$ since
$\tau_1>\theta_q$. For every $\tau\le\tau_1$ on our path
the two centres give identical valuations, by translation in
both directions. At $\tau_1$ the new variable translates
$S$ by a lift of $b$. Thus immediately to the right the
slopes for $X,Y$ are the orders at $b$ in $X_1,Y_1$.
The slopes for $f,g$ are zero. This gives $\mu>1$ there
on the new path. It must pass through one again before its
first zero, contradicting maximality of $\tau_1$.

This proves divisibility with multiplicities. At $b=0$
the inequality of orders is strict, since the right slopes
at the original centre satisfy $i_Y<i_X$. Summing over the
algebraically closed residue field gives (4).

<a id="finish"></a>

## 5. The sphere on that disc

Set
$$
       E=\frac{N-G}{2G},\qquad W=\frac{F}{2G}
                          =\frac{Yf}{2Xg}.
$$
The sphere gives
$$
                  E^2+E=W^2+\frac1{4G^2}.                  \tag{6}
$$
At $\tau_1$ we have $v(W)=0$ and $v(G)<-1$.
Thus $E$ is integral and
$$
     K^2+K=\bar W,\qquad K=\bar E+\bar W,\qquad
     \bar W=c\,Y_1/X_1
$$
for a nonzero residue constant $c$. By Section 4 the reduced
fraction on the right has a nonzero constant numerator and a
nonconstant denominator. This is impossible. Write $K=A_0/B_0$
in lowest terms over the residue field. The fraction
$A_0(A_0+B_0)/B_0^2$ is already reduced. Its numerator can be
a nonzero constant only if both $A_0$ and $A_0+B_0$ are
constants, which also makes $B_0$ constant. This proves (1).

The [finite checks](../checks/dd/moving_crossings.py) test the
strict inequalities in (2), the identity (6) and reduced fractions
over $\mathbb F_2$. They also exhibit why (5) alone would not do.
