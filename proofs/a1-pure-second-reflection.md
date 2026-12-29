# A1. Excluding the second equality by reflection

<a id="result"></a>

## 1. The positive balanced weight

Use the [pure equal-prefix polynomial data](a1-pure-second-equality.md#notation)
for $\delta\le g$. We prove
$$
   \boxed{\quad R>0,\quad\lambda_b>0
                         \quad\Longrightarrow\quad 2Z_0=\kappa R .\quad}
$$
Here $\lambda_b=-(Y+Z_0)/(1+\gamma+\kappa)$.
The proof applies to the identities and has the same
[reduction hypotheses](a1-pure-five.md#result) for sequences.

Suppose there is strict inequality $2Z_0<\kappa R$.
The [second equality](a1-pure-second-equality.md#result) and the
[comparison at 5](a1-pure-copies.md#result) give
$$
       R\ge2,\qquad R,e\text{ even},\qquad
             Z_0=-R/2,\qquad Y<0,\qquad f+p+h\le d .          \tag{1}
$$
Keep $r=\gcd(d,e+1)$ odd and write $b=d/r$. By the
[odd factorization](a1-pure-inert.md#factor),
$$
    M=10^a s^d,\qquad T_0=10^{a/r}s^b,\qquad
    Q=1+M=J(T_0)H_0(T_0),\qquad j=j_0 J(T_0),
$$
where $J,H_0$ are monic integral with constant term one.
Here $b\mid l$, and $b\mid p$ since $Z_0$ is an integer.

<a id="five"></a>

## 2. The parity of $L$

Use the [precision comparison](a1-pure-copies.md#precision) at 5
with $\nu M=0$ and the same $V,P,X,D,C$ as in
[the normalized system](a1-pure-second-equality.md#notation).
For $b_*=\nu P$ it gives
$$
      \nu V=b_*+R,\qquad \nu(V+CP)>b_*+R,\qquad
                     \nu X\ge b_*-q_0+\eta>b_*+R/2
$$
since $\eta>0$ and $q_0=Z_0-\kappa R/2$.
Thus $D^2=V(V+2P)-X^2$ has initial form that of $-2CP^2$.
In particular $C$ has square initial form up to a scalar.
Substitute $s=10^{-a/d}S$ over the algebraic closure.
The normalized reduction of $C$ is proportional to
$$
                         S^l\overline H_0(S^b) .
$$
Every nonzero root of $\overline H_0$ therefore has even
multiplicity. Indeed taking the inverse image under $S^b$
multiplies each local order by a power of 5.
There is no zero root, so $\deg H_0=2r-l/b$ is even.
Consequently $l/b$ is even, and
$L=R+(l/b)(e+1)/r$ is even as well.

<a id="parity"></a>

## 3. Which degrees can be divided by two

We have $d$ even by [the two weights at 5](a1-pure-five.md#result).
Then $b$ is even, $4\mid l$ and $p$ is even. Also $f$ must
be even. Indeed
$$
                    v_2(2g-L)<v_2(2f-l)
$$
by [the positive zero of the second weight](a1-pure-zero-weight.md#right).
Here $2g-L>0$ is even. Finally $u\in\{f,l-f\}$ is even and
so is $h$, since $H$ has no real zero and has degree
$l+u+f+p-h$. Hence $m,G,W,Z,M,j$ are even polynomials.
Every rational irreducible factor of $Q$ is even by the
same odd factorization.

<a id="reflection"></a>

## 4. The two signs in a degenerate fibre

Use $\rho=H/(mj)$, $t=z/(mj)$, $U=\rho-t$, $B_0=MGZ$
and let primes mean evaluation at $-s$. Put
$$
   I=\rho\rho'-tt'-xx'-yy',\qquad
        \Delta=1+B_0^2-G^2Q^2-2G^2Qj/W .
$$
By [the pole and difference calculations](a1-pure-reflection.md#reflection),
$I$ is polynomial and if nonzero satisfies
$$
                          \deg I\le 2(d-f-h).                 \tag{2}
$$
For clarity these calculations in the even case only require
the parities and degrees just established, even when $f<d$.
The signs $H=\pm z$ agree at opposite roots of $j$ since
each irreducible factor is even. At zero $H-z$ is divisible
by $m^2$. At infinity normalize by $y$. Write
$P_1=\rho/y$, $X_1=x/y$, $V_1=t/y$, so $P_1\to1$,
$X_1=O(s^{-p})$ and $V_1=O(s^{-2f-p})$.
Subtracting the two words gives
$$
 X_1-X_1'=\frac{Q+j/W}{MZ}(P_1-P_1')
                       -\frac{j}{MWZ}(V_1-V_1').
$$
Subtraction of the spheres bounds $P_1-P_1'$ by
$O(s^{-p})$ times the first difference in absolute value
plus $O(s^{-4f-2p})$. Thus all three differences are
$O(s^{-2f-p})$. Squaring and multiplying by $yy'$ as in
(7) of the same calculation proves (2).

Put $R_1=GQx-B_0U$ and $R_2=GQy-U$. The word reads
$B_0x+y=GQ\rho+(Gj/W)U$. Expansion gives
$$
 R_1^2+R_2^2=\Delta U^2,\qquad
       R_1R_1'+R_2R_2'=\Delta U U'-(GQ)^2 I .                 \tag{3}
$$
This is the [common line test](a1-pure-displacements.md#reflection)
with the two allowed values of $u$.
At a nonzero root $s_0$ of $\Delta$ with $Q(s_0)\ne0$
suppose $s_0^2$ has odd integral order in
$K=\mathbb Q_2(s_0^2)$ with the uniformizer of order one.
Then $s_0^2$ remains nonsquare in $K(\mathrm i)$.
If $\mathrm i\notin K$, an element of $K$ which becomes a
square there is a square or the negative of a square in $K$,
both impossible by odd order.
The automorphism over $K(\mathrm i)$ taking $s_0$ to $-s_0$
preserves the sign in $R_1\pm\mathrm iR_2=0$ at that point.
Hence the left side of the second equation in (3) vanishes
and $I(s_0)=0$.

<a id="roots"></a>

## 5. The roots between the constant and leading terms

Give $M$ dyadic Gauss weight
$$
                     \lambda_+=\frac1{2+\ell+2\kappa}>0 .
$$
Then $Q,j$ have only constant terms leading. At this weight
the terms $B_0^2$ and $-2G^2Qj/W$ have equal weight,
since the difference is
$R+2Z_0-1+(2+\ell+2\kappa)\lambda_+=0$.
This weight is strictly negative, by
$$
  \nu(B_0)=Y-R/2+(1+\gamma+\kappa)\lambda_+<0
$$
using $\gamma<1$. Also $\nu(W)>1$, so $-G^2Q^2$ has
strictly higher weight. Thus the only two least terms
of $\Delta$ are at degrees
$$
         2f-l,\qquad 2(d+f+p),\qquad
                  \text{difference } N=2d+l+2p .             \tag{4}
$$
The coefficient at the first has odd dyadic valuation
since $L$ and $l$ are even and $j_0$ is a unit.
The coefficient at the second has even valuation.

For completeness, work in $w=s^2$ and let its weight be
$A/B$ in lowest terms, $B>0$. Then $A$ and $N/(2B)$
are odd by (4) and the coefficient valuations. There are
$N/2$ roots in $w$ of this valuation, counted with multiplicity.
Group them by the residue of $2^{-A}w^B$. After scaling $w$
to weight zero the nonzero part of the initial form is a
binomial with exponent difference $N/2$. Thus each of the
$N/(2B)$ groups contains $B$ roots counting multiplicity,
since the corresponding binomial in $2^{-A}w^B$ has odd degree
and simple nonzero roots. This count also follows by reducing
the individual linear factors.

As in the [root descent](a1-pure-displacements.md#descent),
each group is stable over a finite unramified extension
containing the residues. The denominator of the valuation
forces ramification index at least $B$, so the group must
be one orbit of simple roots of ramification index $B$.
Over $\mathbb Q_2$ the index is still $B$ by multiplicativity,
since the base extension was unramified. Thus each such $w$
has odd integral order $A$ in its own field.
Also $Q$ is a unit there. Section 4 supplies $N$ distinct
zeros of $I$, contradicting (2) unless $I=0$.

At ordinary real arguments the two normalized unit vectors
$(x,y,t)/\rho$ and $(x',y',t')/\rho'$ then coincide by equality
in the scalar product. Thus the two polynomial triples
$(x,y,z)$ and $(x',y',z')$ are proportional over $\mathbb Q(s)$,
and by primitivity the multiplier is constant. At zero it is
one by the nonzero constant terms. The word gives $H'=H$ as well.

Divide all degrees by two and replace the argument $10^c$ by
$10^{2c}$. The polynomials remain primitive, all values and
displacements stay the same, and the new degree loss is $h/2$.
The constant term conditions, polynomial identities and
coefficient height bounds are preserved. Also $r$ is unchanged
since $e+1$ is odd, so $l/b$ stays even and $b\mid p$ persists.
Whenever $d$ is even the argument from Section 3 applies again,
including the test on $v_2(2f-l)$ in the new parameter.
This reaches odd $d$, impossible by the
[odd degree exclusion](a1-pure-five.md#result).
