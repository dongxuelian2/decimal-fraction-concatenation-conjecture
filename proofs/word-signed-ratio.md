# DD and A1. Fixing one ratio of signed differences

<a id="result"></a>

## 1. A criterion and a prime bound

Use the [decimal torus field](window-torus.md#scale) $K$ at
scale $S=m_1+m_2$ along an unbounded sequence in either
branch. Put
$$
 \begin{gathered}
 X=(10^{n_2+n_3},10^{n_3},1),\quad
 Y=(10^{m_2+m_3},10^{m_3},1),\\
 L_i=X_i/Y_i,\qquad L=L_1>1,\qquad N=L_2,\qquad L_3=1,\\
 w_i=\frac{a_i/b_i}{\mathcal R},\qquad
 D_i=\beta X_i a_i-\alpha Y_i b_i
        =\alpha Y_i b_i (L_i w_i-1).
 \end{gathered}
$$
In particular
$$
            D_1+D_2+D_3=0,\qquad D_3<0 .
$$
All three differences are nonzero by the
[modulo 4 observation](word-sphere.md#result).
For a rational $t\ne0$ let
$\mathfrak r(t)=\sum_{p\ne2,5,\ v_p(t)\ne0}\log_{10}p$,
counting distinct primes **after cancellation**.

Assume [(V)](window-torus.md#scope). For **any** $i\ne j$
and $t=D_i/D_j$ we have the following.

* $t$ is algebraic over $K$ if and only if both projective
  triples $[a_1:a_2:a_3]$ and $[b_1:b_2:b_3]$ are algebraic
  over $K$. This is also equivalent to algebraicity of the
  [shared integer](word-shares.md#result) $J$.
* $\mathfrak r(t)=o(S)$ suffices for that algebraicity.

For the first two differences we prove the stronger bound
$$
          \boxed{\qquad S\ll 1+\mathfrak r(D_1/D_2)
                     \qquad\text{in both DD and A1}.\qquad}   \tag{1}
$$
In DD the same bound holds for $D_2/D_3$. In A1 it holds
for **every** ratio if $s_2+s_3\ge\epsilon S$ or
$m_1\ge\epsilon S$, for any fixed $\epsilon>0$ with the
constant allowed to depend on $\epsilon$.
These bounds are ineffective.

The main step is geometric. Fixing $t$ fixes the line
point $[D_1:D_2:D_3]$. The equation can then be read
backwards, using three ordinary rational functions of
the sphere point. On a curve their poles would have to fit
into two points.

<a id="regular"></a>

## 2. Three regular functions on a fibre

Write $W=[p_1:p_2:p_3:H]$ for the sphere point
$[w_1:w_2:w_3:1]$ on the smooth quadric $\sum p_i^2=H^2$.
Let
$$
              G_i=X_i p_i-Y_i H,\qquad \xi_i=H/G_i .
$$
On the locus with the line point fixed and all its entries
nonzero,
$$
 [D_1:D_2:D_3]=[G_1b_1:G_2b_2:G_3b_3],\qquad
 [a_1:a_2:a_3]=[p_1b_1:p_2b_2:p_3b_3].                     \tag{2}
$$
Hence the $\xi_i$ generate the whole field of the fibre.
In fact they give $w_i=(Y_i+1/\xi_i)/X_i$, and (2) then
gives both projective triples.

Take the [open graph](word-fibre.md#models) with both
triples and $W$, removing simultaneous zeros in each
corresponding pair $a_i,b_i$. We may use this open since
the integral pairs are reduced. Work on a smooth resolution
on the generic fibre over the fixed data. Each $\xi_i$ is
regular there.

To verify this, at an open divisor normalize each tuple to
minimum order zero. The $G_i$ have no common zero, since
$\sum L_i^{-2}>1$ in the ordered field. Write $v$ for
the order and $d=\max_i v(b_i)$. If $d=0$, (2) makes
all $G_i$ units. Otherwise the three products $G_i b_i$
have the same order. It is at least $d$ by looking at a
deepest $b_j$, and at most $d$ where $G_i$ is a unit.
Any index with $v(b_i)=0$ therefore has $v(G_i)=d$.
At an index of maximum denominator order $a_i$ is a unit,
so the sphere coordinates satisfy
$v(p_j)=d+v(a_j)-v(b_j)$ by (2) and the quadric.
In particular $v(p_i)\ge d$ at the index with $v(b_i)=0$,
hence $v(H)\ge d$. This proves $v(G_j)\le v(H)$ for
all $j$ and gives regularity by normality.

<a id="curve"></a>

## 3. The curve obstruction

Use an ordered field of constants with the ordering induced
by the sequence. This argument works also after fixing a
transcendental ratio $t$, taking relative constants in the
field of the sequence. Suppose a geometrically integral
curve remains on which (2) holds and the $\xi_i$ are regular
on the open part. The ordering gives a point with positive
denominator ratios and with the original sphere and word,
over an ordered extension. We prove that the open curve
has log general type.

Work on the smooth projective completion. At least one
$w_i$ varies, and thus at least one $\xi_i$ has a pole.
If the curve does not have log general type, its genus
is zero and there are at most two missing geometric points.

First suppose some $w_i=c_0$ is constant. We have
$0<c_0<1$. The sphere image is the whole conic
$$
                  p_j^2+p_k^2=(1-c_0^2)H^2 .
$$
Each of $G_j,G_k$ has two distinct zeros there with
$H\ne0$. Indeed tangency would give $1-c_0^2=L_j^{-2}$
or $1-c_0^2=L_k^{-2}$. For $L_j\le1$ this is impossible.
For $L_j>1$ it would give $(L_j c_0)^2=L_j^2-1$,
impossible on evaluation in the rational sequence
modulo 4. The same holds for $k$. The zero sets have
at most one point in common. Thus there are at least
three pole points on the conic, and pulling back cannot
reduce their number.

Now all $w_i$ vary. Each $\xi_i$ has at least one pole,
and no point can serve all three since the $G_i$ have
no common zero. The two missing points must therefore
both be rational over the constants. If conjugate, their
sets of pole indices would be identical and have to contain
all three. One of the two rational points serves a pair
$i,j$, so at this point
$$
                    w_i=1/L_i,\qquad w_j=1/L_j .
$$
Indeed $H$ has no zero at a real point of the quadric.
By the sphere the only possible pair is $1,2$ with $N>1$.
At the other point $G_3=0$, so $w_3=1$ and $w_1=w_2=0$.

Over a real closure the curve is a projective line.
On its real points with the first point removed, neither
$Lw_1-1$ nor $Nw_2-1$ vanishes, since any such zero is a pole
of the corresponding $\xi_i$. Both expressions are negative
at the second point. They are consequently negative on this
whole affine line by the polynomial intermediate value
property. The same argument works over a real closure of the
ordered extension giving the original point. As $w_3\le1$,
this contradicts the positive weighted word. This last
sign check rules out the only possible arrangement with
two real poles.

<a id="surface"></a>

## 4. The surface obstruction

If the sphere image is dense in the quadric, use the three
regular functions from Section 2. Over the torus they can be
multiplied by nonzero Laurent polynomials to clear vertical
poles as in [the affine construction](word-fibre.md#affine).
Here the line point is algebraic over the decimal powers,
and we first take a fixed division of those powers to
include the relative constants. The geometric generic
surface of the affine model has log Kodaira dimension at
most zero. On a resolution retain its map to the quadric,
which is birational by (2). The $\xi_i$ are still regular.

On the geometric quadric let $D$ be the sum of the three
sections $G_i=0$. It is a reduced normal crossings divisor.
A section for $L_i=1$ consists of two ruling lines meeting
at the corresponding axis point. For $L_i\ne1$ it is smooth.
Pairwise intersections are transverse since
$1-L_i^{-2}-L_j^{-2}\ne0$. Indeed the two powers are either
both at least ten or one is at most one. No third section
passes through such an intersection.
For the hyperplane class $H_0$ we have
$$
                     K_{\rm quadric}+D\sim H_0 .
$$
All log pluricanonical forms for this pair pull back to
log pluricanonical forms on the open surface. Along the
boundary this follows from the log frame on the quadric.
Over the open, a point mapping to $G_i=0$ must map to
$G_i=H=0$ since $H/G_i$ is regular. In an affine
trivialization these two functions are local parameters
there, by the quadric equation. The other $G_j$ are units.
The log frame then pulls back regularly by
$$
           d\log G_i\wedge dH=dG_i\wedge d(H/G_i).
$$
As $H_0$ is ample, this contradicts the dimension bound.

<a id="criterion"></a>

## 5. Fixing the ratio absolutely or relatively

Let $E$ be generated over $K$ by both projective triples
and $W$. Its transcendence degree is at most two by the
[three projections](word-sphere.md#result).
If $t$ is algebraic over $K$, take the
[fixed division of the powers](word-fibre.md#models)
there to include the relative constants. Then Section 4
rules out transcendence degree two. In degree one,
[the generic fibre bound](word-fibre.md#models) and
Section 3 give a contradiction. This proves the first
criterion since the converse follows from the formula for
$D_i/D_j$ and the assertion about $J$ is
[the reciprocal share criterion](word-shares.md#result).

Now suppose $\mathfrak r(t)=o(S)$ but $t$ is transcendental
over $K$. Include $t$ as one more torus coordinate, taking
a graph of its map to the projective line and deleting
its zeros and poles. This still gives truncated boundary
count $o(S)$ outside 2 and 5. The field $E$ has transcendence
degree at most one over this larger torus.
If it has degree of transcendence one, Section 3 again
gives log general type on the geometric generic curve,
contrary to [curve subadditivity](window-torus.md#covers).
In detail, first normalize the larger torus in the
relative constants. It has log Kodaira dimension at least
zero by pullback of torus volume. Over it the generic
fibre is geometrically integral, so subadditivity applies
on resolving. The total log Kodaira dimension is at most
zero by [the truncated count](window-torus.md#dimension).
The normalization and the curve have the ordering used in
Section 3 by their function fields inside the sequence field.

Thus $E$ has transcendence degree one over the original $K$.
Over this original torus take the graph just used with $t$
a nonconstant unit on the generic curve.
It is a [split twice-punctured line](word-parameter.md#result)
over the relative constants. The zero and pole of $t$ are
distinct missing points and no more can be missing.
DD is excluded by that result. In A1 use its two
specializations, keeping the free parameter $w$ positive.
On this curve $t=c_1 w^a$, $a\ne0$, with $c_1$ a nonzero
rational function of the divided powers.

At the original powers $L>1,\ N\le1$, the first difference
must balance the other two. Along the entire positive
parameter ray the denominator entries have the same sign,
so the absolute value of the ratio of the first difference
to either of the other two is at least one where defined.
This follows also directly from
$$
             \sum Y_i b_i(L_iw_i-1)=0,\qquad |w_i|\le1 .
$$
For indices $2,3$ use the
[second choice of the powers](word-parameter.md#a1)
where $L<1,\ N>1$ and the second difference must balance
the other two. The powers may be chosen generic, hence
$c_1$ stays nonzero and finite. In each case one of
$t,1/t$ has absolute value at least one for all positive
$w$ outside finitely many points. This contradicts the
nonzero monomial exponent, proving the second criterion.

<a id="support"></a>

## 6. From small prime support to a monomial

Under $\mathfrak r(t)=o(S)$, we now know that the two
projective triples are rational over divided decimal
powers. Also $t$ is a constant times a monomial there.
Indeed a multiplicatively independent additional generator
with small prime support would be algebraically independent
by [the enlarged torus argument](word-radical.md#torus).
A fixed positive power of $t$ is therefore a monomial times
a small coefficient, giving the assertion by unique
factorization. We can take positive torus coordinates.
For real specialization along any generic ray, the
denominator signs agree by
[the first-zero argument](word-specialization.md#zero).
The identity for $t$ remains true on the whole ray wherever
its two differences do not both vanish.

### A1 with a nonconstant first power

Write $k=\lim(s_2+s_3)/S$. In A1, algebraicity gives
$G=\lim(m_3-n_3)/S>0$, and $k=0$ requires $r=\lim m_1/S=0$
by [the gap field argument](a1-gap-field.md#full).
For $k>0$ take a ray from $L>1,\ N\le1$ to $L<1,\ N>1$
as above. The third normalized difference
$Y_3 b_3(w_3-1)$ cannot vanish, since $w_3=1$ would require
$w_1=w_2=0$, contrary to the word with positive denominators.
At generic points in the two regions the sign of each of
the first two differences relative to the third is reversed.
A monomial on a positive ray has constant sign. For the
ratio of the first two, one can instead use
$$
       \frac{D_1}{D_2}<-1\quad\text{in the first region},
       \qquad -1<\frac{D_1}{D_2}<0\quad\text{in the second}.
$$
A monomial taking both ranges would take the value $-1$
somewhere on the ray, forcing the third difference to vanish.
For this argument the unit sphere map extends across any
indeterminacy on the parameter curve by properness, and
$H\ne0$ at a real point. Thus the word and the cross-multiplied
ratio identities hold there too.

### DD and the remaining A1 possibility

In DD we have $m=n=0$ and $r,s,k>0$ by
[the DD specialization](word-specialization.md#one).
Here $r,s$ are the limiting fractions of $S$ occupied by
$m_1,m_2$, and $m,n$ are the limits of $m_3/S,n_3/S$.
The exponent of $a_2/b_2$ is $k$, and that of $a_1/b_1$
is zero from the word. Hence $w_2\to1$ and $w_3\to0$
along the sequence. As $N=10^{s_3}\ge10$ and $b_2/b_3$
has positive exponent, $D_3/D_2$ tends to zero with
strictly negative size exponent. In A1 with $k=0$ we have
$r=0,\ s=1,\ G>0$. Now $N$ has negative exponent and
$Y_2 b_2/b_3$ has exponent 1. Thus $D_3/D_2$ again has
strictly negative size exponent.

In either case $D_1/D_2$ has exponent zero, so if it
were a monomial in divided powers it would belong to $F$.
This contradicts the strictly negative exponent of
$-1-D_1/D_2=D_3/D_2$. This proves (1) by taking a sequence
violating any proposed constant.

Finally in DD, $D_2/D_3$ has positive exponent $s$ at
infinity. It has order zero at the small end.
In fact $c=b_3$ and $z=a_3$ are small and one may use the
[one-variable polynomials](word-specialization.md#one).
We have $L\to0$, $Y_1 b_1/c\to0$ and $Y_2 b_2/c$ with
positive finite limit since the two vanishing together
are excluded by Cauchy–Schwarz. Also $N$ is constant.
Thus at the small end $w_3=1$ is impossible by the word,
and the second and third differences divided by $\alpha c$
have nonzero opposite limits. A monomial of positive
exponent cannot have this order at zero. This gives the
additional DD bound and completes the proof.
