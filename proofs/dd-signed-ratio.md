# DD. The first and third signed differences

<a id="result"></a>

## 1. All three ratios

Assume [(V)](window-torus.md#scope). With the
[signed differences](word-signed-ratio.md#result)
$$
 D_i=\beta X_i a_i-\alpha Y_i b_i,\qquad
 (X_1,X_2,X_3)=(10^{n_2+n_3},10^{n_3},1),\quad
 (Y_1,Y_2,Y_3)=(10^{m_2+m_3},10^{m_3},1),
$$
we prove in all DD that
$$
 \boxed{\qquad m_1+m_2\ll 1+
     \sum_{\substack{p\ne2,5\\ v_p(D_i)\ne v_p(D_j)}}\log_{10}p
                 \qquad(i\ne j).\qquad}                      \tag{1}
$$
It remains to treat $D_1/D_3$. The sum counts the primes
of the reduced ratio just once.

If (1) fails for this pair, the
[fixed-ratio argument](word-signed-ratio.md#support)
and the [one-variable reduction](word-specialization.md#one)
apply. We have ordinary polynomials in a single positive
divided decimal character $t$ over the small field.
Write $(B,b,c)=(b_1,b_2,b_3)$, $(x,y,z)=(a_1,a_2,a_3)$,
and
$$
 U=10^{m_3},\quad M=10^{m_2},\quad L=X_1/Y_1,\quad N=X_2/Y_2,
 \qquad \gamma=c/U,\quad r_3=z/c .
$$
Here $c,z,U$ and the positive power of ten $N\ge10$ are
constant in $t$. The monomials $M,L$ have positive degrees
$s,k$ and coefficients integral powers of ten, possibly
with negative exponents. Degrees in this note are **integer
polynomial degrees**. We have
$$
 \begin{gathered}
 \deg b=s,\quad \deg B=r>0,\quad \deg x=r,\quad \deg y=s+k,\\
 (B,x)=(b,y)=1,\qquad B(0),b(0)>0 .
 \end{gathered}
$$
These are precisely the length and order comparisons of
the one-variable reduction, since $r_1$ has size exponent
zero. The sphere and word identities hold for
$$
 \mathcal R=\alpha/\beta,\qquad w_i=(a_i/b_i)/\mathcal R .
$$
At infinity $w_2\to1$, $w_1,w_3$ have order $k$ in $1/t$,
and $1-w_2$ has order $2k$. Thus $D_2/D_3$ grows with
degree $s$ and negative leading coefficient. Since
$D_1/D_3=-1-D_2/D_3$ is a monomial, necessarily
$$
                          D_1/D_3=C M,\qquad C>0 .            \tag{2}
$$
All further arguments are about rational polynomial identities.
Specialize the finitely many small coefficients to their
rational values on a set in the ultrafilter, retaining the
identities, coprimalities, degrees and signs. We use no height
hypothesis in excluding (2) from these data.

<a id="factors"></a>

## 2. Two divisibilities forced by the word

Set $A=B/(\gamma C)$ and $Z=C M=\zeta t^s$. The equation
for the first difference and the sum of the three give
$$
       A(1-Lw_1)=1-w_3,\qquad
       (b/\gamma)(Nw_2-1)=(1+Z)(1-w_3).                       \tag{3}
$$
We first prove $B\mid b$. At a zero of $B$ alone the
sphere forces $\mathcal R$ to have a pole of the same
order as $x/B$. Thus $w_1$ is finite and $w_3=0$,
contradicting (3). At a common zero of $B,b$ the
denominator word equals $c\ne0$. Hence $\mathcal R$ is
regular and the two pole orders must be equal, by the
sphere. Define
$$
          Y=\frac{b}{\gamma A},\quad h=\deg Y=s-r,\qquad
          H=Y\mathcal R/r_3,\qquad F=H-Y .
$$
The remaining possible finite poles of $\mathcal R$
are exactly the roots of $Y$, with their full orders.
This follows from the sphere since only $y/b$ has a pole
there. Consequently $H$ is a polynomial coprime to $Y$,
$w_3=Y/H$, and $H,F$ have degree $k+h$.
Also $F(0)>0$. Indeed the word and sphere give positive
$\mathcal R$ on the positive ray by continuity from
infinity, since the denominators stay positive there and
$\mathcal R^2\ge r_3^2$. At zero $w_3=1$ would force
$w_1=w_2=0$, impossible since $b(0)>0$ in the word.

At a root of $Y$ we have $w_1=w_3=0$ and $w_2=\pm1$.
By (3) the polynomial $Y$ divides $1+Z$, including
multiplicities. Put
$$
           V=\frac{1+Z}{Y},\qquad
           Nw_2-1=V(1-Lw_1),\qquad
           A H(Nw_2-1)=V F.                                  \tag{4}
$$
In particular
$$
                V=N-1\quad\text{or}\quad V=-N-1
                      \quad\text{at every root of }Y.        \tag{5}
$$
Moreover $\deg V=r\ge k$. Indeed
$V/A=(Nw_2-1)/(1-w_3)$ differs from $N-1$ by a term
of exact order $k$ at infinity, since $w_3$ has order
$k$ and $1-w_2$ order $2k$. Thus $V-(N-1)A$ is a
nonzero polynomial of degree $r-k$.

The second divisibility is
$$
                            F\mid 1+(L/N)^2 .                 \tag{6}
$$
No root of $F$ is a root of $A$. Otherwise
$AH-F=LxY/(\gamma C r_3)$ from (3) contradicts
coprimality, since $F(0)\ne0$ and $(F,Y)=1$.
Modulo $F$, all sphere coordinates are regular and
$w_3=1$, $Lw_1=Nw_2=1$ by (3), (4). Inserting these
values in the sphere modulo $F$ proves (6).
In particular $h\le k$.

### The degree cannot be $k$

We have $h>0$. In fact write $L/N=10^a t^k$ with
$a\in\mathbb Z$ and $k=2^j k_0$, $k_0$ odd. Every
irreducible rational factor of $1+(L/N)^2$ has degree
divisible by $2^{j+1}$. For any root $\theta$,
$\theta^k=\pm\mathrm i\,10^{-a}$. Its field contains
$\mathbb Q(\mathrm i)$, and the right side is a nonsquare
in this field. For odd $a$ use the valuation at $2+\mathrm i$
over 5, and for even $a$ use that neither sign of
$\mathrm i$ is a square in $\mathbb Q(\mathrm i)$.
Starting with this nonsquare, successive square roots
give extensions of degree two at every step. Indeed the
norm of each new square root is the negative of the
previous nonsquare and $-1$ is a square. Apply this tower
to $\theta^{k_0}$. The assertion on degrees follows,
so (6) rules out $\deg F=k$.

<a id="roots"></a>

## 3. Recovering a whole factor from its root values

Use the real rescaling $T=\zeta^{1/s}t$. Normalize $Y,V$
by their positive constant terms $Y_0,V_0$.
They are real polynomial factors with constant 1 of
$1+T^s$. Each is reciprocal, since its roots have modulus
one and occur with their conjugates (the only possible
real root is $-1$).
At every root $\theta$ of $Y$ in this coordinate,
$V(\theta)$ is real and nonzero by (5), so
$$
             V(\theta)=\theta^r\overline{V(\theta)}
              \quad\Longrightarrow\quad\theta^r=1 .
$$
Thus the $h$ distinct roots of $Y$ exhaust the roots
of $\theta^h=-1$. In particular $\theta^r=1$ for a
primitive $2h$-th root, so $l=r/h$ is an even integer.
This gives
$$
       Y=Y_0(1+T^h),\qquad
       V=V_0(1-T^h+T^{2h}-\cdots+T^{lh}).
$$
At $T^h=-1$ the latter takes the positive value
$(l+1)V_0$, hence
$$
             V_0=(N-1)/(l+1),\qquad Y_0=1/V_0 .              \tag{7}
$$
Both are dyadic units. Also $\zeta^{h/s}$ is rational
by the formula for $Y$. In the sequel all dyadic
calculations take place in $\mathbb Q(t)$.

<a id="weight"></a>

## 4. Comparing the orders of the three sphere coordinates

Give $T$ the formal weight $q$, meaning that the
Gauss valuation $v$ on $\mathbb Q(t)$ gives
$t$ weight $q-v_2(\zeta)/s$ and rational coefficients
their dyadic valuations. For initial forms write $\xi$
for the formal variable. A polynomial gives the sum in
$\mathbb F_2[\xi]$ of the monomials of least weight,
with their original exponents in $t$. For a quotient use
the quotient of these sums. We keep the least weight
separately. This rule is multiplicative, and terms of
equal weight add by this rule unless all initial terms
cancel. It follows directly by multiplying polynomials
and using their nonzero initial forms. Thus even for a
nonintegral weight we may make the comparisons in
$\mathbb F_2(\xi)$.

We use two elementary sphere facts.

* Every $w_i$ has nonnegative valuation at every weight.
  At irrational weights exactly one has valuation zero.
  Indeed for an irrational weight any ratio of equal
  valuation terms has initial form 1. If the minimum
  among $1,w_1,w_2,w_3$ were negative, precisely two
  of the $w_i$ would attain it by the sphere. For
  minimum zero, the only alternative to exactly one
  unit among the $w_i$ is three units. In both forbidden
  cases
  $$
     (1+w_1+w_2+w_3)^2
      =2(1+w_1+w_2+w_3+w_1w_2+w_2w_3+w_3w_1)
  $$
  has right side of valuation $1+2m$ with $m$ the
  minimum, since the sum in parentheses has one or
  seven minimal terms. This would require $1/2$ in
  $\mathbb Z+\mathbb Z(q-v_2(\zeta)/s)$. Continuity of
  Gauss valuations gives nonnegativity at all weights.
* If $v(w_1),v(w_3)\ge1$ and only one has valuation 1,
  write $f$ for the initial form of that coordinate
  divided by 2, of weight zero. Then
  $$
            R^2+R=f^2\quad\text{for some }R\in\mathbb F_2(\xi).
                                                                    \tag{8}
  $$
  Indeed $(1-w_2)(1+w_2)=w_1^2+w_3^2$ has valuation two.
  Since the two factors sum to 2, both have valuation one.
  Use $(1-w_2)/2$ in the identity $R-R^2=(w_1^2+w_3^2)/4$
  before reduction. In particular $f$ cannot be a nonconstant
  monomial. A rational solution would have poles only at zero
  or infinity, and a single Laurent monomial of nonzero
  exponent cannot be $R^2+R$. After any possible repeated
  halving of its exponent by subtracting terms of this form,
  the pole order becomes odd.

Write
$$
       a=v_2(N)\ge1,\quad v(L)=kq-e,\quad
       q_G=(a+e)/k .
$$
Here $e$ is rational. By (7),
$v(Y)=h\min(q,0)$ and $v(V)=r\min(q,0)$.
For $q<0$, $v(V)<0$, while $Nw_2-1$ is a unit.
Thus (4) gives $v(1-Lw_1)>0$, so
$$
                  v(w_1)=e-kq,\qquad e\ge0                   \tag{9}
$$
by nonnegativity as $q$ increases to zero.

By (6) and multiplicativity,
$$
   v(F)=d_0+(k+h)\min(q-q_G,0),\qquad d_0=v_2(F(0)).
$$
In fact the two terms of $1+(L/N)^2$ exchange dominance
at $q_G$, so a factor must use its constant term above
that weight and its highest term below. The value $d_0=0$
is impossible: $H(0)=F(0)+Y_0$ would have positive
valuation, contradicting $v(w_3)\ge0$ for large $q$.
Put $b_0=d_0-(k+h)q_G$.

The identity $H=F+Y$ and $v(Y/H)\ge0$ give
$v(H)=\min(v(F),v(Y))$ even at ties. Hence (4) implies
$$
              v(A)=v(V)+\max(0,v(F)-v(Y)).                  \tag{10}
$$
This is a concave function of $q$ because $A$ is a polynomial.
For $q<0$ the difference $v(F)-v(Y)$ is $b_0+kq$.
For $0<q<q_G$ it is $b_0+(k+h)q$.
Consequently $b_0>0$ is impossible, since the right side
of (10) would have an increase of slope at a negative
weight. If $d_0>0$ and $b_0<0$, the same increase occurs
at a positive weight below $q_G$. This leaves two cases:
$$
       d_0>0,\ b_0=0\qquad\text{or}\qquad
       d_0<0,\ b_0< -e .
$$
The last strict inequality follows from $q_G=(a+e)/k$.
In both cases for $q<0$ we have
$$
        v(w_3)=-b_0-kq,\qquad v(w_1)=e-kq .                  \tag{11}
$$
Both initial forms here are monomials of exponent $-k$.
For $w_3$ use $H$ dominated by $F$ and the highest term
of $Y$. For $w_1$ use $v(1-Lw_1)>0$.

<a id="finish"></a>

## 5. The two cases

Suppose $b_0=0$. If $e>0$, take $q=-1/k$ in (11).
Then $v(w_3)=1<v(w_1)$ and (8) is impossible. So $e=0$.
For small positive irrational $q$ we now have
$v(w_3)=0$ and $v(L)=kq$.
From $V(0)=V_0$ odd in the dyadic sense and the alternating
sum in Section 3, $v(1+V)=hq$ at these weights.
Equation (4) gives
$$
          LVw_1=1+V-Nw_2,\qquad v(w_1)=(h-k)q .
$$
As $h\le k$, this either violates nonnegativity or gives
two units at an irrational weight. This excludes $d_0>0$.

Suppose $d_0<0$. If $e<1$, take $q=(e-1)/k$.
Then (11) gives $v(w_1)=1<v(w_3)$, again impossible
by (8). Hence $e\ge1$.

Use the single weight $q=0$ from here on. We have
$$
 v(w_3)=-b_0>e,\qquad v(w_1)=e,\qquad
 f=\operatorname{in}(w_1)=
         \frac{1+\bar V}{\xi^k\bar V}
       = \xi^{h-k}\frac{1+\xi^r}{1+\xi^s},\qquad
 \bar V=\sum_{j=0}^{l}\xi^{hj}.
$$
Here $\operatorname{in}$ drops the weight as above.
The formula follows from $LVw_1=1+V-Nw_2$, since the
last term has positive valuation and $1+\bar V\ne0$.

If $e=1$, (8) requires $R^2+R=f^2$. For $h=k$ the
right side is regular at zero with value 1, impossible
over $\mathbb F_2$. For $h<k$ the negative part of the
Laurent expansion of $f$ at zero has just one term,
$\xi^{h-k}$, since $r\ge k$. Thus the negative part of
$f^2$ is also a single monomial. The same odd-pole
argument used for (8), now just at zero, excludes this.

Finally let $e>1$. Of $1-w_2,1+w_2$ one has valuation
one and the other $2e-1>1$, by their sum and product.
The first has initial form 1 because their sum is 2.
The second must therefore have initial form $f^2$.
But by (4) both can be written with polynomial denominator
$N A H$. At this weight $H$ has monomial initial form
from $F$, and (4) gives $\operatorname{in}(A)=\bar V$
since $Nw_2-1$ has initial form 1. Away from zero the
initial denominator thus divides $\bar V$ after cancellation.
The denominator of $f^2$ there is exactly $\bar V^2$,
since $1+\bar V$ and $\bar V$ are coprime and $\bar V$
has positive degree and constant term 1. This contradiction
eliminates the last case and proves (1).
