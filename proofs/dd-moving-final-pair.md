# DD. Excluding the two paired slopes at height one

<a id="result"></a>

## 1. Statement and notation

In the [normalized polynomial system](dd-moving-crossings.md#data)
with $\deg D>0$ we have
$$
        \boxed{\quad h=1\quad\Longrightarrow\quad
          q_A\ge q_I,\qquad \nu_\alpha(G)\ge0 .\quad}          \tag{1}
$$
In particular $\nu_1(D)\ge-1$. For odd one-digit tails in
[the one-variable reduction](dd-odd-one-parameter.md#result)
this excludes the entire crossing order $\nu_1(D)<-1$.
For sequences we retain [the height and algebraicity
hypotheses](dd-moving-crossings.md#result). The polynomial
argument uses neither hypothesis. The opposite order with
$\nu_\alpha(G)\ge0$ remains open.

Assume $h=1$, $q_I>q_A$. Use
[the intermediate crossing](dd-moving-intermediate.md#result)
throughout. In particular
$$
 \begin{gathered}
 n=J/2,\qquad N=N_0,\qquad l=b/2=n-N,\qquad
       k_0=N-m,\quad c=N+k_0,\\
 x=2^{-\theta_{q_P}}s,\quad z=2^{-\theta_\sigma}s=2^\Delta x,
       \qquad \gamma=\theta_\alpha-\theta_\sigma=\eta+\Delta,\\
 v=\nu_\sigma,\qquad v_P=\nu_{q_P}.
 \end{gathered}
$$
Here $N,c$ denote indices. We write $c_*$ for the rational
unit in the sign formula. The needed constants are
$$
\begin{array}{c|cc}
 d/m &20&44\\ \hline
 J/m &21/2&45/2\\
 l/m &17/4&37/4\\
 N/m &1&2\\
 c/m &1&3\\
 m\gamma &1/7&1/15\\
 m\Delta &1/17&1/37\\
 m\eta &10/119&22/555
\end{array}                                                     \tag{2}
$$
We will compare the **same** perturbation of the sign factor
$P$ on the circles with variables $z$ and $x$.
For weight $w$ write $O_w(a)$ for a polynomial, Laurent
polynomial or rational function of weight at least $a$.
In a polynomial congruence modulo a monic polynomial with
integral coefficients the bound applies to the remainder.
An integral unit leading coefficient is just as good after
normalizing. If the constant term is a unit, we can divide
Laurent polynomials as well, using the integral inverse of
the variable in the quotient.

<a id="outer"></a>

## 2. Fixing the outer factors to precision one

Over $\mathbb Q_2$ in the original variable, write
$$
 X=X_\alpha X_s,\qquad Y=Y_p Y_s .
$$
These factors take the roots at $\alpha,\sigma$ and
$q_P,\sigma$, respectively, and have constant terms 1.
They exist by invariance of valuations under conjugation.
The two outer factors $X_s,Y_s$ have degree $c$ and both
reduce at $\sigma$ to $C=1+z^c$. We claim
$$
                    X_s,Y_s=C+O_v(1).                         \tag{3}
$$

First,
$$
             B_*=1+\delta Zg=1+z^{2J}+O_v(1).                \tag{4}
$$
Indeed let $W=Q-P$ in the sign notation and write $c_*$ for
the rational unit in [the pole estimate](dd-moving-intermediate.md#poles).
That estimate at $\sigma$, (2) and (4) of the same proof give
$$
              R'-R=W^2/c_*+O_v(1/2) .
$$
Here the two squares $P^2,Q^2$ have weight $-1/2$,
$v_2(c_*^2-1)\ge3$ and $v_2(2)=1$.
As $\delta Zg=Z(\delta D)(R'-R)/2$, the error contributes
weight at least 1. At $\alpha$ use the notation of
[the first comparison](dd-moving-half-degree.md#degree)
with $z_\alpha=2^{-\theta_\alpha}s$,
$$
  \delta D=a z_\alpha^J+D_1,\qquad
     W^2/2=u_1^2 z_\alpha^J+S .
$$
The product agrees with $a u_1^2 z_\alpha^{2J}$ modulo
$O_{\nu_\alpha}(1)$ by [the bounds (7)](dd-moving-intermediate.md#half),
since $a,u_1$ are rational odd units. On going to $\sigma$
each term loses at most $2J\gamma=3$, recovered by $Z$.
The coefficient of $z^{2J}$ after multiplication by $Z/c_*$
is again a rational odd unit. This proves (4).

We use a multiplicity observation. The reduced denominator
of $\theta_\sigma$ has the full 2-part of $m$, since
$m\theta_\sigma$ is odd. Thus the exponents of terms of
one fixed weight in a polynomial over $\mathbb Q_2$ in $s$
are all congruent modulo $2^{v_2(m)}$. If the corresponding
initial form vanishes at **every distinct** root of $C$ it
must be divisible by $C$, since $c/m$ is odd and a monomial
times a polynomial in $z^{2^{v_2(m)}}$ has the required
multiplicities.

At each residue root of $C$ there is a root of $B_*$ where
$X_s$ has valuation greater than 2. Indeed take a translated
disc about a root of $X$ with $2<v_*(X)-v(X)<5/2$.
[The multiplicity argument on that disc](dd-moving-pairs.md#separate)
gives at least one root of $B_*$ inside. At such a point
$C$ has valuation at least 1 by (4), since $2J/c$ is odd
and the quotient of $1+z^{2J}$ by $1+z^c$ reduces to a unit
at these roots. If $v(X_s-C)<1$, its normalized reduction
therefore vanishes at all the distinct roots of $C$. It has
degree less than $c$ since $c\theta_\sigma$ is integral and
the leading coefficients agree in reduction. The multiplicity
observation gives a contradiction. For $Y_s$ use the roots
of $X$ themselves. There $1+\delta D Y=0$, so $Y$ has
valuation $3/2$ and $Y_p$ has valuation $-1/2$. Thus
$Y_s$ has valuation 2 and $C$ has valuation at least 1 by
the result for $X_s$. This proves (3).

For later use write $P_s,Q_s$ for the outer factors at
$\sigma$ in $P,Q$, with constant terms 1. In particular
$P_s Q_s=Y_s$. Put
$$
 p_0=1\ \text{or}\ 1+z^m,\qquad q_0=p_0+z^N
$$
in the two rows, with coefficients lifted to 0 and 1.
Then
$$
                   P_s=p_0+O_v(1),\qquad Q_s=q_0+O_v(1).     \tag{5}
$$
Indeed $p_0,q_0$ have coprime reductions, with product $C$
in reduction. The initial forms of $P_s,Q_s$ are these
factors by [the assignments](dd-moving-intermediate.md#two).
For instance divide $p_0 q_0$ by $P_s$ using (3) and then
invert $q_0$ modulo $P_s$, possible integrally by coprimality
in reduction. Equal degrees and constant terms give (5).

<a id="inner"></a>

## 3. The inner factor and the two signs

Write $\chi=X_\alpha/(\operatorname{lc}(X_\alpha)s^{e_0})$,
where the leading coefficient is taken in $s$. Thus
$\chi$ is a polynomial in $s^{-1}$ with constant term 1.
In $z_\alpha$ it is integral, and
$$
   \chi=1+\sum_{j\in\mathcal I} z_\alpha^{-j}
                        +O_{\nu_\alpha}(1/4),
   \qquad \mathcal I\subseteq\{1,\ldots,e_0\}.                 \tag{6}
$$
This gives precision beyond just the reduction.
Indeed $X_\alpha$ divides $1+\delta D Y$, which agrees
with $1+z_\alpha^J$ modulo weight at least $1/4$.
Use the bound on $D_1$ and $\nu_\alpha(Y-1)\ge1/4$ from
[the truncated comparison](dd-moving-intermediate.md#half).
Every exponent in the reduction of $X_\alpha$ is a multiple
of $2^{v_2(J)}$ since $J\theta_\alpha$ is odd. Hence it takes
each of its roots with the full multiplicity in $1+z_\alpha^J$.
It is coprime to its remaining quotient in this binomial.
The division and inversion argument for (5) now gives (6)
after leading coefficient normalization. Since all powers
are nonpositive the error keeps its bound at $q_P,\sigma$.

Put
$$
       \widehat P=2^{1/4}P,\quad \widehat Q=2^{1/4}Q,\quad
                       H=\widehat P-z^l p_0 .
$$
These are integral in $z$ and $v(H)>0$. Moreover
$$
                 \widehat Q=z^l q_0+H+O_v(1/4).               \tag{7}
$$
Indeed every term of $W$ below $n$ has weight at least $3/4$
at $\alpha$ by the bound for $S$ in (7) of
[the intermediate argument](dd-moving-intermediate.md#half).
The diagonal square of any term of smaller weight would
survive below weight $1/2$ in $S$, since all mixed terms
there have weight greater than one. Such lower terms in
$2^{1/4}W$ have weight at least $1-n\gamma=1/4$ at $\sigma$.
The top coefficient in $z$ is rational and odd because
$n\theta_\sigma+1/4=(t-1)/2$ is integral. This proves (7).

We work modulo $O_v(1/4)$, so signs can be interchanged
on integral expressions. By (5) and (7), $H$ is divisible
by $p_0$ and $q_0$, hence by $C$, to this precision. There
is also a second condition,
$$
          \boxed{\qquad H\equiv
             z^{l-N} C(\chi-1)\pmod{C^2,\ O_v(1/4)} .\qquad}   \tag{8}
$$

To prove it put $\widehat Y_p=2^{1/2}Y_p$, integral with
reduction $z^b$. First,
$$
                   \widehat Y_p\equiv z^b\chi
                          \pmod{C,\ O_v(1/4)} .               \tag{9}
$$
Recall $Y\mid U_1+TD$, $U_1=(1+\delta D Y)/X$,
by $Y\mid1+TA$, $X U_1=1+\delta D Y$ and coprimality.
Multiply the multiple of $Y$ by $2^{1/2}X_\alpha/(\delta D)$.
For Gauss weights the first term becomes
$$
        \widehat Y_p\,Y_s/X_s+2^{1/2}/(\delta D X_s)
                        =\widehat Y_p+O_v(1)
$$
by (3) and $v(\delta D)=-3/2$. The second term is
$2^{1/2}T X_\alpha/\delta$ and agrees with $z^{d+e_0}\chi$
to weight at least 1. Indeed its leading coefficient in $z$
is a rational unit, since
$(d+e_0)\theta_\sigma+1/2$ is integral and the weight is zero
by (2) of [the sign argument](dd-moving-intermediate.md#two).
For reduction modulo $Y_s$ one can first multiply this
calculation by $\delta D$ normalized to weight zero.
It is a polynomial with monomial reduction, hence invertible
modulo $Y_s$ with integral inverse. This clears the denominator
on the original multiple of $Y$ and justifies taking remainders.
Use (3) and $d+e_0=b+L_*$ with $L_*/c=15,11$ respectively
to obtain (9).

Finally from (7),
$$
     \widehat Y_p C\equiv\widehat P\widehat Q
                  \equiv z^{2l} C+z^n H+H^2
                   \pmod{O_v(1/4)} .
$$
Use (9), $C\mid H$ to this precision and $b=2l$, $n=l+N$.
Division by the unit $z^n$ modulo $C^2$ gives (8).

<a id="support"></a>

## 4. Which coefficients can be small at the intermediate weight?

Put
$$
                \tau=(N+c)\Delta=(2c-k_0)\Delta<1/4 .
$$
For $0<w<\tau$ keep just the terms of $H$ of weight $w$ at
$\sigma$ and reduce after dividing by $2^w$, denoting the
result by $H_w$. All coefficients here and in (6) are powers
of 2 times dyadic rationals or elements of $\mathbb Q_2$.
Thus a comparison modulo a bound at most one can be read
one weight at a time when using the lifts 0 and 1. More
explicitly, in reduction modulo $C^2$ and $O_v(1/4)$,
$z^{2c}=1$ since $C^2=1+2z^c+z^{2c}$. In each class of
indices modulo $2c$ sum the coefficients. After replacing
each by its leading power of 2, equal powers cancel in
pairs to this precision. Distinct powers below the bound
cannot cancel, by their least valuation. This applies also
to Laurent powers on the right of (8).

The support of $H_w$ is in
$$
                   l-N-c<i<l+k_0 .                           \tag{10}
$$
Indeed a term of $P$ at $i$ gives for $\widehat P$
weight at least $1/4-i\Delta=(l-i)\Delta$, by integrality
of $P$ at $q_P$. At $l$ and $l+k_0$ the leading terms of
$\widehat P$ are rational units in $z$, since
$l\theta_\sigma+1/4$ and $k_0\theta_\sigma$ are integers.
The corrections at these indices thus have weight at least 1.
The open interval (10) has length $2c$.

Now (6) and (8) give the **entire** answer at $w<\tau$.
Unless $w=j\gamma$ for $j\in\mathcal I$ we have $H_w=0$.
For each $j\in\mathcal I$ with $j\gamma<\tau$,
$$
                H_{j\gamma}=z^{l-N-j}(1+z^c).                 \tag{11}
$$
In fact $z_\alpha^{-j}=2^{j\gamma} z^{-j}$ and
$\tau/\gamma<c$ in both rows of (2), so both indices on
the right of (11) are strictly inside (10). No two indices
inside (10) coincide modulo $2c$. This proves (11) without
any assumption that the roots of $C$ are simple.

Return to $x$ at $q_P$ and put
$$
               E=P-(1+x^l),\qquad v_P(E)>0 .
$$
We claim that **if** $v_P(E)\le c\Delta/8$, then
$\mathcal I$ is nonempty and for $j=\min\mathcal I$,
$$
 \begin{gathered}
   v_P(E)=q=j\eta-N\Delta>0,\quad i=l-N-j,\\
            \overline{2^{-q}E}^{\,q_P}=x^i .                 \tag{12}
 \end{gathered}
$$

Indeed consider any term of $E$ of weight at most $c\Delta/8$.
Its degree $i$ exceeds $n/2$. Otherwise the term of $P$
at $\alpha$ has weight at most
$$
               c\Delta/8+n\eta/2<1/4
$$
by (2), contrary to the
[truncated support bound](dd-moving-intermediate.md#half).
There is no constant term in $E$, the correction at $l$ has
weight at least 1 since $l\theta_{q_P}$ is integral, and
the possible top term at $l+k_0>l$ has weight $k_0\Delta>c\Delta/8$.
Thus our term occurs in $H$ at weight
$$
        w\le c\Delta/8+(l-i)\Delta
             <(c/8+l-n/2)\Delta<\tau .
$$
These strict numerical inequalities follow in both rows of (2).
It must come from (11). The two terms of that pair have
weights in $P$ at $q_P$
$$
                    j\eta-N\Delta,\qquad
                    j\eta-N\Delta+c\Delta .
$$
The first is strictly positive because it occurs away from
$0,l$ in the intermediate reduction $1+x^l$. Thus the second
is too large. The first weight is strictly increasing in $j$,
and every smaller $j$ in $\mathcal I$ also gives (11).
This proves (12), including uniqueness of the least term.

<a id="eighth"></a>

## 5. An eighth power at the intermediate crossing

Let $P_p$ be the factor of $P$ with roots at $q_P$, normalized
to constant term 1. Its degree is $l$ and its reduction there
is $1+x^l$. Use $P_p\mid1+TA$. At this weight we have
$$
        TA=x^{8l}\left(1+\sum_{j\in\mathcal I}2^{j\eta}x^{-j}\right)
                     (1+2^{c\Delta}x^c)+O_{v_P}(1/4) .       \tag{13}
$$
Indeed $d+J+e_0=4b=8l$. The monomial coefficient from
$T$, the top terms of $D,X_\alpha$ and the constant term
of $X_s$ is a rational dyadic unit, since $l\theta_{q_P}$
is integral. The lower terms of $D$ are higher by at least
$1/2$ already at $\alpha$. Apply (6) for $X_\alpha$ and
(3) for $X_s$.

Let
$$
            \lambda=\min\big(\{c\Delta\}
                             \cup\{j\eta:j\in\mathcal I\}\big).
$$
The remainder of $TA-x^{8l}$ modulo $P_p$ has weight exactly
$\lambda$. In fact after division by $2^\lambda$ and reduction
the remainder is given modulo $1+x^l$ by
$$
                 x^c,\qquad x^{-j},\qquad
                      \text{or}\quad x^c+x^{-j}               \tag{14}
$$
according to which terms attain the minimum. They are nonzero
even at a tie, since $j\eta\le c\Delta$ implies $j+c<l$
by (2).

Since $1+x^{8l}=(1+x^l)^8+O_{v_P}(1)$ and
$1+x^l\equiv-E\bmod P_p$, we obtain
$8 v_P(E)\le\lambda$. Otherwise the remainder just found
could not cancel in $1+TA$. Thus (12) applies.
Its single leading term gives a nonzero monomial
$x^{8i}\bmod(1+x^l)$ for the normalized eighth power, so
$$
        8(j\eta-N\Delta)=\lambda=\min(c\Delta,j\eta),
                   \qquad i=l-N-j .                           \tag{15}
$$

In the first row $N=c=m$, so $j\eta>c\Delta$.
In the second $N=2m,c=3m$, hence
$j\eta\le(N+c/8)\Delta<c\Delta$. Equation (15) gives
$$
\begin{array}{c|c|c|c}
 d/m & j/m & \text{required index congruence from (14)}
             & \text{required integer}\\ \hline
 20 & 63/80 & 8i\equiv c\bmod l & (8N+8j+c)/l=18/5\\
 44 & 120/77& 8i\equiv-j\bmod l & (8N+7j)/l=32/11
\end{array}
$$
For the congruences, monomials are equal modulo $1+x^l$
precisely when their indices are congruent modulo $l$,
including even $l$. Neither required integer is integral.
This contradiction eliminates both paired cases.

Together with [the endpoint](dd-moving-endpoint.md#result)
and [the unpaired exclusion](dd-moving-half-degree.md#result)
this proves $q_A\ge q_I$. The [last disc](dd-moving-last-disc.md#result)
now gives $\nu_\alpha(G)\ge0$, proving (1).

The [finite checks](../checks/dd/final_pair.py) verify the
two tables, the power sum rule at the intermediate crossing,
the coefficient supports and the reduction modulo $C^2$.
