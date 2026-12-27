# DD and A1. The surface forced by small amplifications

<a id="result"></a>

## 1. No curve over the small field

Assume [(V)](window-torus.md#scope). Let $S=m_1+m_2\to\infty$
on a sequence of lifts with
$$
                    |s_2|+|s_3|=o(S) .                       \tag{1}
$$
Use the [weighted coordinates](word-amplifications.md#result)
$A_i=Y_i b_i,\ C_i=X_i a_i,\ L_i=X_i/Y_i$ and the small
field $F$. Then
$$
 \boxed{\quad
      \operatorname{trdeg}_F F(\mathcal B,\mathcal A,W)=2 .
       \quad}                                                 \tag{2}
$$
In particular **each** of the following pairs is algebraically
independent over $F$:
$$
     (A_1/A_3,A_2/A_3),\qquad (C_1/C_3,C_2/C_3),\qquad
     (w_i,w_j),\qquad (A_i/A_j,C_i/C_j)\qquad(i\ne j).
$$
For instance this applies when the two excesses are fixed.
The base field here contains all rational sequences of height
$o(S)$. It need not contain the positional powers.

By (1) the amplification field is $F$, so the
[projection theorem](word-amplifications.md#result) gives
the upper bound two and the independence assertions once
(2) is proved. The sphere is a quadric finite over any
two of its affine coordinates. We have
$$
 \begin{gathered}
 r=\lim m_1/S,\quad s=\lim m_2/S,\quad m=\lim m_3/S,
           \qquad r+s=1,\\
 \lim n_i/S=\lim m_i/S,\qquad
 \lim S^{-1}\log_{10}(A_i/A_3)
     =\lim S^{-1}\log_{10}(C_i/C_3)=(1,s,0)_i .
 \end{gathered}                                               \tag{3}
$$
This follows from [the word lengths](word-curve.md#cost)
since both excesses have limiting ratio zero.
The first ratio has exponent 1, excluding degree zero.

Assume then the joint field is a curve field over $F$.
On the smooth projective curve $X$ take the three projective
maps and remove the points with $A_i=C_i=0$ for any $i$,
using local representatives of the two triples separately.
Reduction of the fractions keeps the sequence away from
this locus outside 2 and 5. We may also remove all zeros
of any $A_i$ for which the part of $b_i$ away from 2 and
5 has logarithm $o(S)$. The same applies to $C_i,a_i$.
Indeed these extra contacts cost at most this logarithm.
Hence the [logarithmic dimension bound](word-fibre.md#models)
gives at most two missing geometric points, including
any such extra removals.

<a id="ends"></a>

## 2. The real place determines both missing points

Use the orders
$$
       \nu_\infty(f)=-\lim S^{-1}\log_{10}|f|,
       \qquad \nu_p(f)=\lim v_p(f)/S\quad(p=2,5).
$$
These are valuations trivial on $F$, by the height bounds
and the ultrafilter. On a curve a nontrivial one has a
closed point as centre and is a positive multiple of its
order there. In particular the projective reduction keeps
just the entries of minimum order. The real valuation
is nontrivial by (3).

At this real centre $P$ both $A_3$ and $C_3$ vanish,
so $P$ is missing. Also $A_1,C_1$ are nonzero there.

**If $r=0$**, the hyperplane $A_1=0$ can be removed as well,
since $b_1$ is small. It has a zero on $X$ because the
denominator point is nonconstant. Thus there are exactly
two missing geometric points, both rational over $F$ as
they are distinguished by $A_1$. This is impossible by
[the split curve theorem](word-parameter.md#result).
Here is the base change in this invocation. Adjoin the
full decimal powers to $F$, obtaining $K$. The two
projective points cannot become algebraic over $K$:
in DD [the one-variable result](word-specialization.md#one)
would require $k>0$, and in A1
[the gap field proof](a1-gap-field.md#full) would require
$G>0$. Thus the curve remains a curve over $K$. Its field
is that of the base change of $X$, since $X$ is geometrically
integral and the joint point remains generic. The two
deleted points are still rational, and the positions
are units on the torus. We can take the product with
the torus and use the same removals. Their outside count
is unchanged. The split curve is excluded in DD and
would require $r>0$ in A1.

**If $r>0$**, the denominator image of $P$ is
$[1:0:0]$. It cannot be rational on $X$ over $F$.
Indeed at a rational point of the projective sphere
$H$ is nonzero by the ordering of $F$, and (1) of the
[weighted equations](word-amplifications.md#result)
would give $L_1 w_1=1$. Thus $L_1^2-1$ would be a sum
of two squares over $F$, impossible by the
[modulo 4 argument](word-sphere.md#result) on rational
evaluation. We conclude that the missing points are
exactly a conjugate pair, and **both** have denominator
image $[1:0:0]$. In particular we can make all the extra
removals allowed in Section 1 without adding a point.

<a id="finite"></a>

## 3. The two decimal primes

For $p=2$ or $5$ let $e_i=\nu_p(b_i)$. The orders of the
three terms of the denominator word are
$$
                   s+m+e_1,\qquad m+e_2,\qquad e_3 .         \tag{4}
$$
We claim that $e_3\ge m$. Suppose instead $e_3<m$.
The valuation is nontrivial, with denominator image
$[0:0:1]$. It must have centre in the open curve by
Section 2. If $s=0$, the zeros of $A_2$ could be removed
since $b_2$ is small, an immediate contradiction.

If $s>0$, use the [open order rule](word-sphere.md#contacts)
with the coefficients $L_i$ and weighted triples.
The two vanishing entries $A_1,A_2$ have equal orders,
and the corresponding sphere coordinates $p_1,p_2$
are both units in a local projective lift. Thus
$$
              e_2=s+e_1,\qquad \nu_p(p_1/p_2)=0 .
$$
But $e_2>0$ forces $\nu_p(a_2)=0$ by reduction.
As $p_1/p_2=a_1 b_2/(a_2 b_1)$, its order is at least
$s>0$. This proves the claim.

Now the size of $b_3$ gives
$$
        m\ge \sum_{p=2,5}\nu_p(b_3)\log_{10}p\ge m .
$$
Thus $e_3=m$ at both primes, and the zeros of $A_3$
can all be removed.

For $s>0$, (4) now forces $A_1$ to vanish in the
projective reduction at 2. Also $\nu_2(a_3)=0$, by
reduction if $m>0$ and by (3) if $m=0$. Since
$\nu_2(C_1)\ge s+m$, the numerator reduction has
$C_1=0$ as well. This would be a missing point with
$A_1=0$, which is impossible.

Finally if $s=0$, all zeros of both $A_2,A_3$ lie
at the two conjugate points, whereas $A_1$ is nonzero
at both. Each of $A_2,A_3$ is a section of the same
line bundle and has equal multiplicities at conjugate
points. Their divisors therefore agree and $A_2/A_3$
is constant, necessarily positive. A zero of $A_1$
exists on the open curve and is a single denominator
zero. By the same open order rule it forces
$A_2+A_3=0$, a contradiction. This proves (2).
