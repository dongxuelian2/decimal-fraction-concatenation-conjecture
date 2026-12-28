# DD and A1. The remaining quartic branch equations

<a id="result"></a>

## 1. Reduction to one equation

Assume [(V)](window-torus.md#scope), $S=m_1+m_2\to\infty$
and $|s_2|+|s_3|=o(S)$. Use the
[vertex conditions](word-quartic-vertices.md#result) and the
[square-value inequality (3)](word-square-values.md#test).
In particular $K_0=F$ and we write $X,Y,Z$ for the three
weighted denominator entries, $L,N,1$ for their multipliers.
The denominator point is generic in the plane. Suppose that
the joint field $E$ has degree two over its field and the
reduced branch equation $f$ has degree four.

We prove that the only candidate, up to multiplying $f$
by a square in $F^\times$, has $N=1$ and
$$
 \boxed{\quad f=-X^2Z^2+2L^2XY^2Z-2(L^2+1)Y^3Z-Y^4 .\quad}   \tag{1}
$$
It too will be [excluded](word-quartic-plane.md#result).
We retain the notation $ijk$ for $X^iY^jZ^k$.
We already know $v_1=2$. All point multiplicities are at
most two, since a line factor over $F$ through $V_1$ is
impossible. In particular $v_3\le2$.

The following observations will be used repeatedly.

* If $220$ is absent, the only term on $Z=0$ is $040$.
  Indeed $130$ would give odd order with
  $X=1,Y=t,Z=t^5 z$ at $t=0$ with $z$ independent.
  Ramification would specialize the sphere over $F(z)$
  at $V_1$, impossible by the
  [vertex test](word-quadratic-cover.md#vertices). There is
  no coordinate factor. If $202$ is absent the symmetric
  assertion on $Y=0$ gives just $004$.
  If $220$ is absent then $211$ is absent too. Otherwise
  weights $2,3$ for $Y,Z$ give unique lowest term $211$
  of order five. For example take $Y=t^2 z,Z=t^3 z^2$,
  a monomial change of determinant one. Thus at least
  one of $220,202$ occurs.
* In (3) we may use $h=2$ except possibly for the face
  $X=0$. All other edges have lattice length at most two,
  since the $X$-exponents range from zero to two, and
  the edge at $X$-exponent two has length at most two.
  In the **open** estimates $h=2$ always suffices, by the
  point multiplicities, including the bounds at the vertices.
  We count a single depth at cost zero if $u_i\le1$ by
  [parity](word-square-values.md#sharper).
* When (3) is an equality, $x$ has maximum real size
  exponent and $y$ has minimum order at both decimal
  primes. Any better monomial at just one place would
  strictly improve the lower bound in the proof. More
  generally every local inequality used there must be
  sharp. We can include any fixed finite set of logarithmic
  expressions for the volume in making this comparison.
* The prefix $10^{m_2}b_1+b_2$ gives
  $U_3+J_3+A\le1$. Away from 2 and 5 the common minimum
  divides this prefix, as does the additional depth at
  primes shared by the first two entries. At a single
  third depth use [complement divisibility](common.md#c04)
  after the common minimum.

<a id="conic"></a>

## 2. A test on a conic over a ratio field

Suppose $U_j=U_k=J_j=J_k=0$ with remaining index $i$,
$v_i=2$ and $m_i=o(S)$. Put $\lambda=A_j/A_k,t=A_i/A_k$
and write the equation of the cover in this chart as
$$
         y^2=a(\lambda)t^2+b(\lambda)t+c(\lambda).
$$
Use $L_i,L_j,L_k$ in the same order. Set
$$
        J=(\lambda L_j)^2+L_k^2,\qquad D'=J-(\lambda+1)^2 .
$$
If $D'$ is not a square in $F(\lambda)(\sqrt c)$, then
$$
 \boxed{\quad
 R=\frac{b}{2a(\lambda+1)},\qquad
 \frac ca=(\lambda+1)^2R^2-J\left(R^2-\frac{(R-1)^2}{L_i^2}\right).
 \quad}                                                       \tag{2}
$$

Indeed by the [ratio argument](word-quartic-vertices.md#ratio)
the only missing points on the geometric generic conic
are the two above $t=0$. We can also remove $C_i=0$,
since $n_i=o(S)$ by the
[length comparison](word-small-amplifications.md#result).
At each point above zero one has $p_i\ne0$ in homogeneous
sphere coordinates. Otherwise
$$
          \lambda L_j p_j+L_k p_k=(\lambda+1)H,\qquad
                         p_j^2+p_k^2=H^2
$$
would give a square root of $D'$ in the indicated field,
using $(L_k p_j-\lambda L_j p_k)/H$. Here $H=0$ would
force both coordinates zero since $J\ne0$.

At the two simple poles of $t$ the open double contact
forces $p_i,H$ to have order at least one. The order
of $p_i$ is exactly one since $C_i\ne0$. At all remaining
points $p_i$ is a unit by the same removal. Thus
$\chi=H/p_i$ has no poles and belongs to $F(\lambda)$.
We have $\chi^2\ne1$ by positivity on the sphere and
$\chi\ne L_i$ by the
[carrier obstruction](word-sphere.md#result). Now
$$
 \left(\frac{L_k p_j-\lambda L_j p_k}{p_i}\right)^2
    =J(\chi^2-1)-\big((\lambda+1)\chi+(\chi-L_i)t\big)^2 .
$$
The right side is a separable quadratic, so its square
root generates the double cover. Its two zeros must be
the zeros of $at^2+bt+c$. Comparing the linear and constant
terms after division by the leading term gives
$R=\chi/(\chi-L_i)$ and (2).

<a id="220"></a>

## 3. The term $220$ occurs

Use $x=220$. The following rows cover $v_3<2$ and the
case $v_3=2$ with $022$ present. If $v_3=1$, recall the
[tangent condition](word-quadratic-cover.md#vertices).
The indicated $h$ bounds the face $X=0$.
$$
 \begin{array}{c|cc|ccc|ccc}
    v_3&y&h&a&b&c&J_1&J_2&J_3\\ \hline
    0&004&4&2&4&4&2&2-v_2&2\\
    1&013&3&2&4&3&2&2-v_2&2\\
    2&022&2&2&4&2&2&2-v_2&2
 \end{array}
$$
All unlisted coefficients are nonnegative. Since $J_*>0$,
we need $v_2=2$. Then the $Y$-degree is at most two,
so $h=2$ works throughout, leaving just the last row.
In that row $E_1=E_2=A=J_1=J_3=0$. Every variable
has exponent at most two, so each coordinate restriction
is a single monomial and all $u_i=0$. Hence $U_i=0$ and
$s=0$. Use Section 2 with $(i,j,k)=(2,1,3)$.
Here $c$ is a nonzero constant times $\lambda^2$ and
$D'=(L^2-1)\lambda^2-2\lambda$ has a simple zero at
zero even after extending constants. We have
$a(0)\ne0$ by $022$ and $b(0)=c(0)=0$ by the degree
bounds. At zero (2) gives $0=L_k^2/L_i^2$, impossible.

### The term $022$ is absent and $v_3=2$

The initial form at $V_3$ is a negative square, so the
only term in $Z^2$ is $202$ with negative coefficient.
There must be a term $031$ or $040$, hence $v_2\le1$.
Take $y=202,h=2$. We have $(a,b,c)=(2,2,2)$ and the
inequality reads
$$
    0\ge 2E_2+2A+(2-u_1)U_1+(2-u_2)U_2+(2-u_3)U_3
                                                  +(2-v_2)J_2 .
$$
Here $u_1\le1$ by the terms on $X=0$, and $u_2=0$.
Consequently
$$
          r=E_1+J_3,\qquad s=J_1+J_3>0,\qquad m-E_3=U_3+J_1 .
$$
Comparing the minimum term $202$ at the decimal primes
with $031$ or $040$ gives respectively
$$
       U_3\ge J_1+2J_3+2E_1\quad(031),\qquad
       U_3\ge J_3+E_1\quad(040).                              \tag{3}
$$

We show $U_3=0$. Otherwise $u_3=2$, so the equation has
the form
$$
   f=-d^2 X^2Z^2+(X+Y)(bX+cY)YZ+eY^2(X+Y)^2,\qquad de\ne0 .
$$
Indeed the restriction at $Z=0$ has a double root, and
its normal derivative vanishes there. Here $e>0$ by
positivity at the sequence, since $Y/Z$ has strictly
positive real exponent $s$ and all entries are positive.
Thus at $V_1$ the tangent quadratic has opposite signs
on the axes, so it has distinct roots and is not a
negative square.

In this situation $J_1$ has a strictly better cost than
four. At double depth $t\ge2$ the cost is at most $2+2t$.
At depth one we have $k\ge1$ by the
[residue criterion](word-square-values.md#sharper).
Also $\nu(q)\le2+k$ since the degree-two initial form
has only simple torus roots, using the face derivative
there. Thus the pole costs at most three per depth in
both cases. This forces $J_1=0$. If $031$ occurs, (3)
gives $U_3\ge2r\ge1$ since $r=E_1+J_3\ge s=J_3>0$.
This violates $U_3+J_3\le1$.

If $031$ is absent, $c=0$ and $f$ is binary in $XZ$
and $Y(X+Y)$. Over the field of their ratio
$\rho=XZ/(Y(X+Y))$ and the root of the resulting binary
equation divided by $Y^2(X+Y)^2$, the coordinate $X/Y$
is a free parameter. As it tends to infinity,
$Z/Y=\rho(1+Y/X)$ stays finite, giving a sphere point
at $V_1$ over a subfield of the rational sequence field.
This is the same contradiction as in the
[free parameter argument](word-quadratic-cover.md#vertices).

Thus $U_3=0$. Now (3) excludes $031$ and gives $r=0$.
Apply Section 2 with $(i,j,k)=(1,2,3)$.
We have $c(\lambda)$ proportional to $\lambda^4$,
$D'=(N^2-1)\lambda^2-2\lambda$,
$a(0)\ne0$ by $202$ and $b(0)=c(0)=0$. Again (2) at
zero is impossible.

<a id="jet"></a>

## 4. A long face without $220$

We now have $040,202$ and no $211$. Suppose $v_3=0$ or
$1$. Take $x=202$ and use
$$
 \begin{array}{c|cc|ccc|ccc}
    v_3&y&h&a&b&c&J_1&J_2&J_3\\ \hline
    0&004&4&2&2&4&0&2&0\\
    1&013&3&2&2&3&0&2&0
 \end{array}
$$
Here $v_2=0$. We obtain
$$
      E_1=E_2=A=U_3=J_2=0,\qquad r=U_1+J_3,\qquad
                      s=U_2+J_1+J_3>0 .
$$
We will improve $h$ by one. If no root of multiplicity
$h$ on the face $X=0$ is used at a distinguished place,
this is immediate by the face argument because the open
estimates already work with two. It would increase each
shared coefficient by one, impossible. Hence that face
has a root of order $h$.

We claim $U_2=0$. For $v_3=1$ the restriction to $Y=0$
contains $202,103$ alone, so $u_2\le1$. If $v_3=0$ and
$U_2>0$, we need $u_2=2$. By the fourth-order root and
the negative-square condition at $V_3$, after scaling,
$$
         f(0,Y,Z)=-(Z+dY)^4,\qquad
         f(X,0,Z)=-Z^2(X+Z)^2,\qquad d\ne0 .
$$
The second equality uses $u_2=2$. Thus the coefficients
of $040,202$ are both negative. At infinity these terms
have size exponents $4s,2$ after scaling $Z$ to one,
with only $121$ possibly tying the larger exponent
when $s>0$. More precisely $121$ has exponent $1+2s$,
the average, and all terms divisible by $X$ other than
$202,121$ have smaller exponent than the maximum.
Positivity forces $r=s$. Hence $U_1=U_2+J_1>0$, so
$u_1=2$ and $d=1$. Now
$$
             f=-(XZ+(Y+Z)^2)^2+XZ(bY^2+cYZ).
$$
The derivative in $Y$ at $P_2$ forces $c=0$ and the
derivative in $X$ at $P_1$ forces $b=0$, violating
reducedness. This proves the claim, so $J_*=s$.

### The cost of lowering $h$

At infinity the long face cannot be used, since $Y,Z$
have unequal orders. At a decimal prime using its multiple
root we have $\nu_p(Z/Y)=0$ and $\nu_p(X/Y)=s$. Put
$t=X/Y$, $w=Z/Y$, $q=f/Y^4$. We have
$$
      q=d(w-w_0)^h+t G(w)+t^2 e w^2,\qquad de w_0\ne0 .
$$
The multiple root $w_0$ belongs to $F$ since it is unique.
Let $k$ be the maximum gain for the logarithmic volume
in the [local comparison](word-square-values.md#test),
including the expressions below. Since the row is tight,
$\nu_p(q)=hk$. Put $l=\nu_p(w-w_0)>0$, so $k\ge l$.
For $D_t=t\partial_t$ we have the better bound
$$
                   \nu_p(g)-\nu_p(D_tg)\le k-l .
$$
Indeed replace the two logarithmic factors by
$d\log g,d\log(w-w_0)$ together. Take $g=q,D_tq$.
Applying $(1-D_t)(1-D_t/2)$ to $q$ gives
$$
                       hl\ge hk-2(k-l) .
$$
Thus $k=l$ since $h>2$. Isolating $t^2 e w^2$ by
$D_t(D_t-1)/2$ now gives $hk\le2s$.

With power $h-1$ we can therefore lose at most
$2s/h$ at this prime before its logarithmic weight.
The two weights sum to one. At all other distinguished
places the usual bound works with $h-1$ by the face
argument. On the open graph the cost falls by $J_*=s$,
and there is no increase at the singles. This gives
$0\ge s-2s/h>0$, the required contradiction.

<a id="short"></a>

## 5. Both $220$ and the long face are absent

It remains that $v_3=2$ without $220$. With $x=X/Y$,
$t=Z/Y$, write
$$
       f/Y^4=-P^2t^2+C t+e,\qquad
       P=ax+b,\qquad C=cx+d,\qquad ae\ne0 .                 \tag{4}
$$
Here the negative square is forced at $V_3$, and we used
the absent terms from Section 1. If $b=0$ then $d\ne0$.
Otherwise $f/Y^4$ would depend just on $xt$. Over the
field of $xt$ and its indicated square root, $x$ would
be a free parameter giving $V_1$ at infinity as before.

We have $u_2=u_3=0$ by restriction. Also $u_1\le1$.
Indeed if $b=0$ the restriction at $x=0$ is linear.
If $b\ne0$ and $u_1=2$ then $d=-2b^2,e=-b^2$ and
$c=-2ab$ by the derivative in $x$, giving a square up
to sign. Thus the single-depth costs are all zero.

If $b\ne0$ use $x_{\rm term}=202,y_{\rm term}=022,h=2$.
The coefficients in the order $E_1,E_2,A,U_1,U_2,U_3,J_1,J_2,J_3$
are
$$
                        (2,0,2,2,2,2,0,2,0).
$$
We get $r=J_3,\ s=E_2+J_1+J_3$. Comparing the maximum
term $202$ with $040$ gives $2\ge4s$, hence $r=s=1/2$
and $E_2=J_1=J_2=0$.

If $b=0$ use the two rows with $y_{\rm term}=031,h=2$:
$$
 \begin{array}{c|ccc|ccc|ccc}
  x_{\rm term}&E_1&E_2&A&U_1&U_2&U_3&J_1&J_2&J_3\\ \hline
 202&2&-1&1&2&2&1&-1&1&0\\
 040&0& 1&1&0&4&1& 1&-1&0
 \end{array}
$$
Adding and then using both equalities gives
$$
      E_1=A=U_1=U_2=U_3=0,\qquad
      J_2=J_1+E_2,\qquad r=s=1/2 .                           \tag{5}
$$
If $J_2>0$, the
[residue improvement](word-square-values.md#sharper)
at $V_2$ forces $e$ to be a negative square in $F$.

### When $J_2=0$

For either value of $b$ this gives $J_1=E_2=0$ and
$m=E_3$. At each decimal prime the minimum term $022$
or $031$ compared with $040$ gives $\nu_p(b_3)\le m$,
hence equality at both primes. If $m=0$, apply (2)
with $(i,j,k)=(3,1,2)$. The end field extends only
constants since the constant term is $e$. The polynomial
$$
             D=(L^2-1)x^2-2x+N^2-1
$$
has distinct roots since $L\ge10$ and either $N\ge10$
or $0<N\le1$, so it remains nonsquare. But $R$ in (2)
is $O(x^{-2})$ at infinity, whereas the right side of
(2) has leading term $L^2x^2$ and $e/(-P^2)$ tends to
zero. This is impossible.

Suppose $m>0$. At the normalized dyadic order $x$ has
order $1/2$, $t$ order zero. In affine sphere coordinates
$w_i=p_i/H$ we have $w_1/w_3,w_2/w_3$ of strictly positive
order since $a_3$ is a unit and both first denominator
orders are zero. The sphere gives $w_3$ with residue
$1$ or $-1$. The word gives
$$
                    1+\bar t=\bar t\,\bar w_3,
                    \qquad \bar t=-1/2 .
$$
Changing to $d\log(t+1/2)$ in the volume therefore gives
strictly positive gain. For equality at $h=2$ the face
at $x=0$ must have a double root there. Indeed otherwise
the order of (4) is at most the gain by the face derivative,
instead of twice the gain. Thus $b\ne0$ and
$$
                       d=-b^2,\qquad e=-b^2/4 .              \tag{6}
$$

<a id="norm"></a>

## 6. Restriction to the norm conic

In all remaining cases $e$ is a negative square. Put
$B=x+1$. On $\Delta=0$ we have $t=D/(2B)$, using the
polynomial $D$ above. The restriction of $f/Y^4$ is zero
or a negative square in $F(x)$. Indeed if nonzero the
cover is unramified at this order, so the
[norm property](word-quartic-vertices.md#result) requires
$\mathrm i$ in the residue extension. Therefore
$$
           H_0^2=P^2D^2-2CDB+T^2 B^2,\qquad T^2=-4e,        \tag{7}
$$
with $H_0\in F[x]$ of degree three by factorization.

We first verify that $D$ is irreducible unless $N=1$.
For $N\ge10$ its discriminant is negative. If
$N=10^{-g}$, $g>0$, and $L=10^k$, splitting at evaluation
would require an integer $u>1$ with
$$
                u^2=10^{2(k+g)}-10^{2k}+1 .
$$
Then $u\equiv\pm1\bmod 5^{2k}$. If $g\le k/3$, we have
$k\ge3$ and $u<10^{4k/3}<5^{2k}-1$, impossible.
For $g\ge k$, $0<10^{k+g}-u<10^{k-g}\le1$. Otherwise
$k/3<g<k$, and this positive difference is less than
$10^{k-g}<5^{k+g}-1$ and congruent to $\pm1\bmod 5^{k+g}$.
It would have to equal one, giving $2\cdot10^{k+g}=10^{2k}$,
impossible. This proves irreducibility over the small field.

If $D$ is irreducible, changing the sign of $T$ if needed
gives $H_0=R_0D+TB$ with $R_0$ linear. Hence
$$
                   (P^2-R_0^2)D=2B(C+TR_0).
$$
Since $D$ is coprime to $B$ it divides $C+TR_0$ of
degree at most one. Thus $R_0=\pm P$ and (4) is a
negative square, impossible.

Now $N=1$. Choose the sign of $H_0$ with $H_0=PD-R_0$
and $\deg R_0\le1$, possible by (7) since $H_0^2-P^2D^2$
has degree at most four. Then
$$
                2QD=R_0^2-T^2 B^2,\qquad Q=PR_0-CB .
$$
So $Q$ is constant, nonzero since otherwise (4) is again
a negative square. At $0,2/(L^2-1)$ the signs in
$R_0=\pm TB$ must be opposite. Choosing $T$ accordingly,
$$
          R_0=T(1-L^2x),\qquad Q=T^2(L^2+1)/2=bT-d .
$$
This excludes (6), where $T^2=b^2$ and $bT-d\le2b^2$.
We are left with $b=0,J_2>0$. Comparing coefficients in
$PR_0-CB=Q$ gives $c=-aL^2T$, $aT=c+d$, $d=-Q$, hence
$T=-2a$. Dividing (4) by $a^2$ gives (1), with (5) and
both equalities used there. This completes the reduction.
