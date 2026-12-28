# A1. The intermediate weight at relative index three

<a id="result"></a>

## 1. The list to be excluded

We exclude (8) of the [crossing calculation](a1-third-crossing.md#fourth)
for every $k'\ge2$. Use
$$
 \begin{gathered}
 H_0=1+2^{k'},\qquad \omega=1/H_0,\qquad
 t=H_0 t_0,\quad n=2^{k'} z_0 t_0,\quad
                        t_0,z_0\text{ odd},\quad z_0\ge7,\\
 U=T^r,\quad M=U^3,\quad Q=1+U^3,\quad
 m=10^{-1}U^2,\quad W=m^2,\quad P=10^v,\quad B=MGZ,\quad G=m/P .
 \end{gathered}
$$
Put $Y=U/2$, $V=PB/2$. We use the weight
$\alpha_z$ of [the first crossing proof](a1-pure-first-crossing.md#interval),
where $MZ$ has weight zero. Put
$$
 c=\frac{2t\omega}{n-2t}=\frac{1}{2^{k'-1}(z_0-2)-1},
 \qquad a=\frac{1+c}{4},\qquad
 \epsilon=\frac{1+c}{2^{k'-1}}=(z_0-2)c .
$$
Thus $0<c\le1/9$, $\epsilon\ge5c$ and $a\ge\epsilon/2$.
The weights of $U,Y,V$ are $1-a,-a,-2a$ respectively.
In fact $W$ has weight $1-c$ and $PB=mMZ$.
The norm $F=\mathcal D/2$ has weight $-c$ since $2V^2$
and $W/2$ contribute distinct degrees.

<a id="bookkeeping"></a>

## 2. Keeping just the terms below weight $1-c$

We describe the arithmetic used here. Replace each rational
monomial of coefficient valuation $i$ and degree $j$ by
$\lambda^i s^j$ over $\mathbb F_2$, with $\lambda$ a formal
symbol of weight one. We retain terms strictly below weight
$1-c$. All terms before summing will have weight at least $-c$.
Consequently carries and changes of odd units have weight
at least $1-c$ and can be discarded. Only sums of **whole**
terms, with their displayed powers of $\lambda$, are compared.

A Gaussian polynomial factor of $F$ has the form
$A+(1+\mathrm i)C$ with rational polynomials $A,C$.
As in the [intermediate cross term](a1-pure-first-crossing.md#interval),
$A$ has weight at least $-c/2$ and $C$ at least
$-(1+c)/2=-2a$. Reusing the letters for the formal
polynomials, we therefore need
$$
     A^2+\lambda C^2+\lambda AC
          \equiv 1+\lambda(Y^4+Y+V^2) .                      \tag{1}
$$
Here $\equiv$ discards terms of weight at least $1-c$.
Indeed $j_0$ is a dyadic unit, $W/2$ gives $\lambda Y^4$,
the omitted $U^3$ term has weight $3(1-a)>1$, and higher
terms from $Q^2$ do not contribute.

The following rule makes the low terms of (1) forced.
Given approximations to $A,C$ respecting the same lower
bounds, let the least weight of their residual error be
$e<1-c$. If corrections $A',C'$ solve the equation to this
precision, then $A'^2+\lambda C'^2$ starts at weight $e$
and its terms at that weight give exactly the initial error.
Indeed the two squares have disjoint supports by parity
of the exponent of $\lambda$. If their minimum weight is
$e'$, all new cross terms have weight at least
$(1-c+e')/2$, strictly greater than $e'$ if $e'<1-c$.
For $e'\ge1-c$ there could be no correction to the error.
Thus $e'=e$. In particular an initial term of odd degree
in $s$ is impossible. At every even degree the necessary
square root goes into $A'$ for even coefficient valuation,
or into $C'$ after division by $\lambda$ for odd valuation.

We describe a weight $e$ by its distance $1-e$ below one.
Only distances greater than $c$ matter, and the leading
error has the largest distance.

<a id="stages"></a>

## 3. The first three corrections

In the formal monomial notation $V$ has a $2^{k'-2}$-th
root $R_0$, of degree $4z_0 t_0$ and odd coefficient valuation.
To verify the latter assertion let $a_U$ be the coefficient
valuation of $U$ before formal replacement. Then
$$
 \begin{aligned}
    \nu(V)&=(n/t)a_U+Z_0-2,\\
    H_0\nu(V)&=2^{k'}z_0(a_U-1)+2^{k'-2}(z_0-2),
 \end{aligned}
$$
by $\omega=2Z_0+3(n-2t)/(2t)$. Here $\nu$ refers to
the coefficient alone. The weight of $R_0$ is $-\epsilon$.

Start with
$$
    A_0=1,\qquad
    C_0=Y^2+Y+\sum_{i=0}^{k'-2}V^{1/2^i}.
$$
By cancellation of successive squares the error in (1)
is $\lambda R_0$ at distance $\epsilon$. We must add
$A_1=\sqrt{\lambda R_0}$ to $A_0$. Its weight is
$(1-\epsilon)/2>0$ and its degree is $2z_0t_0$.

The new error is $\lambda A_1 C_0$. Its only relevant terms
are
$$
                \lambda A_1(Y^2+V)
                \quad\text{at distance}\quad
                d_1=(\epsilon+c)/2 .                         \tag{2}
$$
Indeed every other term loses at least $a$ in distance,
and $d_1-a\le c/2$. The two forced corrections have degrees,
in units of $t_0$,
$$
                z_0+H_0,\qquad (1+2^{k'-1})z_0 .              \tag{3}
$$
The first is even and the second odd. Since $t_0$ is odd,
these are the actual parities.

A correction in $A$ at (2) creates cross terms with $Y^2,V$
at distance $d_2=(d_1+c)/2$. A correction in $C$ creates
its first cross term with 1 at distance $d_1/2<d_2$.
All other terms occur later, since $A_1$ and the new
corrections in $A$ have positive weight and the other
terms of $C_0$ have weight at least $-a$.
Consequently the odd degree in (3) cannot go into $A$.
Its two cross terms at $d_2$ would have distinct odd degrees
and could not cancel with those from the even degree.

If both corrections go into $C$, there is an unmatched odd
degree at $d_1/2>c$ from the cross term with 1.
Thus only the first correction goes into $A$, the second
into $C$. This requires $k'=2$. In fact the two coefficient
valuations in (2) have the same parity for $k'\ge3$ since
$\nu(V)$ is then even.

<a id="last"></a>

## 4. The last two distances

Now $H_0=5$. Write $A_2,C_1$ for the corrections from
(2). The next initial error is
$\lambda A_2(Y^2+V)$ at distance $d_2$.
Terms with any other factor in $C_0$ have distance at most
$d_2-a<c$. Correcting this error can create new terms
only at distance at most
$$
                         d_3=(d_2+c)/2 .
$$
This follows from the weight bounds on the two factors,
as in Section 2. The cross term $\lambda C_1$ at
$d_1/2$ has odd degree. It cannot cancel unless
$d_3\ge d_1/2$, that is, $d_1\le3c$.
Since $d_1=(z_0-1)c/2$, we require $z_0=7$.

At this endpoint $d_3=d_1/2>c$. In units of $t_0$ the
degrees of $Y^2,V,A_2,C_1$ are $10,28,12,21$.
The next two corrections have degrees 11 and 20.
Only the degree 11 correction, and only if it enters $A$,
can contribute odd degrees at $d_3$. Then it gives both
$11+10=21$ and $11+28=39$. The latter is unmatched.
Without that correction the original degree 21 is unmatched.
Both alternatives violate the rule of Section 2.
This completes the exclusion of (8).
