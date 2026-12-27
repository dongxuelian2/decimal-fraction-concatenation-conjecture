# A1. A quadratic for the third sphere coordinate

<a id="result"></a>

## 1. All three ratios

Assume [(V)](window-torus.md#scope). In A1, for every pair
of different indices the
[signed differences](word-signed-ratio.md#result)
$D_i=\beta X_i a_i-\alpha Y_i b_i$ satisfy
$$
 \boxed{\qquad m_1+m_2\ll 1+
     \sum_{\substack{p\ne2,5\\ v_p(D_i)\ne v_p(D_j)}}\log_{10}p .
                    \qquad}                                  \tag{1}
$$
The [DD result](dd-signed-ratio.md#result) is identical,
with a different proof.

Suppose (1) fails. By the
[small support result](word-signed-ratio.md#support),
on the resulting sequence at scale $S=m_1+m_2$ the two
projective triples are algebraic over the decimal field.
The ratio in question is a constant times a monomial
over the divided powers. We need only treat $D_1/D_3$
and $D_2/D_3$, with
$$
        m_1=o(S),\qquad s_2+s_3=o(S),\qquad
        g=m_3-n_3,\qquad \lim g/S>0 .
$$
Write $(B,b,c)=(b_1,b_2,b_3)$ and
$$
 M=10^{m_2},\quad U=10^{m_3},\quad G=10^g,\quad
 L=10^{s_2+s_3},\quad \gamma=c/U,\qquad w_i=(a_i/b_i)/\mathcal R .
$$
Here $L>1$ and $B$ belong to the small field.
We work on the full divided decimal torus until the
quadratic itself forces a reduction to one variable.

<a id="zero"></a>

## 2. The small end forces a constant last block after scaling

The actual $B,b,c$ are Laurent polynomials, since $B$ is
small and we have [Laurent divisibility](window-torus.md#division).
Their largest weights for $B,b,\gamma$ are $0,1,0$.
At the original sequence $1/G$ has negative weight and
$w_3$ has negative size exponent, by the lengths of the
second and third fractions. Hence
$$
 \frac{D_2}{D_3}=\frac{b(1-w_2/G)}{\gamma(1-w_3)}
$$
has positive sign and size exponent 1. As $D_1/D_3=-1-D_2/D_3$,
the monomial conclusion gives one of
$$
       D_2/D_3=C M,\qquad D_1/D_3=-C M,\qquad C>0              \tag{2}
$$
with $C$ in the small field. Indeed equal weights of two
monomials imply their ratio is small.

In both cases $D_1/D_3<0$ throughout a generic positive ray
towards zero as in [the sign argument](word-specialization.md#zero).
The reason is that it is either $-1-CM$ or $-CM$.
The third coordinate cannot be 1 there by the word.
Thus $w_1>1/L$, so $1-w_3$ is bounded below by a positive
constant of the ordered coefficient field by the sphere.
We have
$$
          B(Lw_1-1)=
          \begin{cases}
            (C+1/M)\gamma(1-w_3)& D_2/D_3=CM,\\
             C\gamma(1-w_3)&D_1/D_3=-CM .
          \end{cases}                                        \tag{3}
$$
The left side is bounded. Since the least weight of
$\gamma$ is nonpositive, the first case is impossible.
In the second the least weight must be zero. This makes
$\gamma$ constant, since its largest weight is also zero.
As usual the ray can be chosen with integral exponents
preserving these comparisons of the finite lists of weights.

The Laurent polynomial $b$ must now be a monomial. Indeed
at any nonunit irreducible factor of $b$, the other two
denominators are units. In the primitive numerator triple
the second entry is a unit by
[corresponding coprimality](word-specialization.md#zero).
Thus the second fraction alone has a pole in this
representative, giving $w_1=w_3=0$ in the residue field.
This contradicts the second identity of (3), which would
give $-B=C\gamma$. Comparison at infinity in
$D_2/D_3=CM-1$ now gives $b=C\gamma M$ exactly, since
$b/(\gamma M)$ is constant and the terms $w_2/G,w_3,1/M$
tend to zero in the size comparison.

<a id="quadratic"></a>

## 3. The square condition and its sign

Put
$$
  e=C\gamma/B,\quad a=(1+e)/L,\quad d=e/L,\quad
  q=G/(CM),\qquad z=w_3 .
$$
The two remaining equations are
$$
                    w_1=a-dz,\qquad w_2=q+(G-q)z .
$$
Since $e=b/(BM)<1/B\le1$ and $L\ge10$, we have
$A=1-a^2>0$. Put
$$
          K=A+d^2,\qquad P=A+ad=1-(1+e)/L^2>0 .
$$
The sphere is a quadratic in $z$,
$$
  \big(1+d^2+(G-q)^2\big)z^2
        +2\big(q(G-q)-ad\big)z+q^2-A=0 .
$$
Consequently the following function must be a square:
$$
      \Delta=A G^2-2P G q+K-q^2/L^2,\qquad
                         P^2+A/L^2=K .                       \tag{4}
$$
This is one quarter of the discriminant.

If $G,M$ were independent as characters, so would be
$G,q$. Over a geometric torus we could assign a fixed
positive value to $G$ and make $q$ arbitrarily large.
This makes $\Delta$ negative, impossible for a square
of a rational function in the torus coordinates.
Here the torus can be taken over a real closure and the
negative region is open, so a denominator can be avoided.
Thus write
$$
                G=g_0 t^u,\qquad M=m_0 t^v
$$
for a primitive character $t$ with $u,v$ positive integers
and $g_0,m_0$ positive small constants. Any square root
of (4) in the torus field belongs to the one-variable
field by extending this character to a lattice basis.

If $u<v$, the lowest term $-q^2/L^2$ is negative near
zero. If $u>v$, the square root must be a polynomial since
(4) is polynomial. At infinity divide $\Delta$ by $A G^2$
and take the formal square root of constant term 1.
It has the form
$$
      (1-c_1t^{-v}-c_2t^{-2v}+c_3t^{-2u})^{1/2},
                   \qquad c_1,c_2,c_3>0 .
$$
For every $j\ge1$ with $jv<2u$ the coefficient of
$t^{-jv}$ is strictly negative. This follows from the
binomial expansion of $(1-x)^{1/2}$ with
$x=c_1t^{-v}+c_2t^{-2v}$. Take $j=\lfloor u/v\rfloor+1$,
so $u<jv<2u$. Multiplying back by $G$ and a nonzero
constant leaves a negative power, impossible.

Finally let $u=v$. Then $q$ is a positive constant.
As a quadratic in $G$, (4) must have a repeated root.
Otherwise at least one simple root is nonzero and stays
simple on substituting $g_0t^u$ over the algebraic closure.
The repeated-root condition is
$$
          P^2 q^2=A(K-q^2/L^2),\qquad\text{hence}\quad q^2=A .
$$
The sphere quadratic now has root zero. Its only other
root is
$$
             z=\frac{2(ad-q(G-q))}{1+d^2+(G-q)^2}.
$$
This is negative on the original sequence since $G$ has
positive exponent and $q,a,d$ are positive small constants.
Both roots contradict $w_3>0$, proving (1).
