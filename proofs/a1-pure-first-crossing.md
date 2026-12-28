# A1. The first crossing for every larger pure depth

<a id="result"></a>

## 1. Parity without a displacement restriction

In the [pure family](a1-pure-displacements.md#result) let
$b_1=b_2=10^e$, $b_3=10^{e+\delta}j$, $e\ge1$,
$(j,10)=1$, $L=e+\mathrm{digits}(j)$, $\delta=g+v$, $v\ge2$.
For the polynomial identities of the
[one-variable reduction](a1-pure-torus.md#rank) we prove
$$
 \boxed{\qquad
 R\ \text{even},\qquad v_2(\ell)>0,\qquad v_2(\kappa)\ge0,
 \qquad
 \ell=\lim L/e,\quad \kappa=\lim k/e,\quad
 R=L-\ell(e+1) .\qquad}                                     \tag{1}
$$
This includes **all nonpositive** $R$. The proof also gives a
lower bound for the first crossing and a parity test at a second
crossing. The [real comparison and coefficient gap](a1-pure-four.md#result)
will use both to exclude $v=2,3,4$.

For sequences of arbitrary lifts we assume
[(V)](window-torus.md#scope) for the reduction. The argument on
polynomial identities is unconditional, in particular for
[prescribed polynomial rays](a1-pure-rays.md#result)
in the range of the homogeneous reduction. All identities and
displacements are taken at rational coefficient specializations
on a set in the chosen ultrafilter.

### Notation

Use the [odd factorization](a1-pure-inert.md#factor) and
[displacement notation](a1-pure-displacements.md#positive).
Write
$$
 \begin{gathered}
 M=10^a s^d=T^q,\quad T=10^A s^D,\quad
 q=\gcd(a,d),\quad A=a/q,\quad D=d/q,\quad d=qD,\\
 Q=1+M=J(T)H(T),\quad j=j_0 J(T),\quad v_2(j_0)=0,\\
 W=10^R T^l=m^2=10^{2v}G^2,\qquad l=\ell q,\qquad
 B=MGZ,\quad Z_0=k-\kappa(e+1).
 \end{gathered}
$$
Here $m,G,Z$ are monomials with coefficients powers of 10
and values $10^\delta,10^g,10^k$ at the given decimal argument.
Write
$$
 \deg m=\deg G=f=lD/2,\quad \deg Z=p=\kappa d,\quad
 n=d+f+p,\quad b=d+p,\quad N=2n/D .
$$
The [two endpoint bounds](a1-pure-upper-crossing.md#result)
give $1<\ell<2$. Also $q$ and $(e+1)/q$ are odd,
$l\equiv R\bmod2$, $Z_0\le0$, $R\ne1$ and $0<\kappa\le2\ell$.
The factors $J,H$ are reciprocal of degrees $l-q,2q-l$,
with constant coefficients one. They are squarefree modulo two.
We will use the polynomial Gaussian norm
$$
 \mathcal D=10^{2v}(1+B^2)-WQ^2-2j_0QJ .
$$
For dyadic Gauss valuations give $T$ weight $\alpha$, hence $s$
weight $(\alpha-A)/D$. Put
$$
 \begin{gathered}
 \alpha_W=(1-R)/l,\qquad \alpha_B=(1-R-2Z_0)/N,\\
 \alpha_*=\max(\alpha_W,\alpha_B),\qquad X=q\alpha_*,\\
 \omega=R-1+2Z_0+N\alpha_* .
 \end{gathered}                                               \tag{2}
$$
Then $\alpha_*>0$. This follows from $R\le0$, or from
[the upper crossing](a1-pure-upper-crossing.md#result) for $R\ge2$.
At $\alpha_*$ the constant term of $\mathcal D$ has weight one.
The other terms of minimum weight are the single $10^{2v}B^2$
term if $\alpha_B>\alpha_W$, the single $-W$ term in $-WQ^2$
if $\alpha_W>\alpha_B$, and both if they tie.

<a id="interval"></a>

## 2. When the $W$ term comes first

Suppose $\alpha_W>\alpha_B$, so $R\le0$ and $\omega>0$.
For $R<0$ we have
$$
                          \omega\le1 .                        \tag{3}
$$
Indeed if $\omega>1$, give $T$ an irrational weight sufficiently
close to $\alpha_W$ from below. Divide the norm by
$10^{2v}(GQ)^2$ to obtain
$$
       -1-\frac{2j_0}{WH}
            +\left(\frac{MZ}{Q}\right)^2
            +\frac{1}{(GQ)^2}.
$$
The last two weights are greater than one, since at
$\alpha_W$ they are $\omega$ and $2v-1$.
The second term has positive weight. In its expansion at
$T=0$ every nonnegative power of $T$ has weight at least
$1-R>1$ by $H(0)=1$ and integrality. Only strictly negative
powers can remain through weight one. The
[one-sided norm test](window-dyadic-norm.md#split) now
contradicts the constant factor $-1$.

Consider next
$$
 \alpha_z=-\frac{2Z_0}{N-l}
           =\alpha_W-\frac{\omega}{N-l},\qquad
 c=1-R-l\alpha_z=\frac{l\omega}{N-l} .
$$
For $R<0$ we have $0<c<1$ by (3) and $N>2l$.
For $R=0$ this also holds if $Z_0<0$.
Thus $\alpha_z>0$ in both cases.
The exception $R=Z_0=0$ will be treated separately.

### A cross term of intermediate weight

Assume $0<c<1$. We claim
$$
                    f\ \text{and}\ b\ \text{are even}.        \tag{4}
$$
Use weight $\alpha_z$, at which $MZ$ has weight zero.
The norm
$$
       F=\mathcal D/W=(MZ)^2-Q^2-2j_0 QJ/W+1/G^2
$$
has weight zero. Its terms of weight zero are at degrees
$0,2b$. The least weight of a term whose coefficient has
**odd dyadic valuation** is $c$, attained only at degree $-2f$.
Indeed the pure square terms of $Q^2$ have coefficients of
even valuation, its mixed term has weight greater than one,
and $1/G^2$ has weight $2v-1+c$.
The leading term of $-2j_0QJ/W$ has coefficient of odd
valuation and negative degree.

No odd **degree** occurs through weight $(1+c)/2$.
For even $D$ this follows directly. If $D$ is odd let $r$
be the first odd index of $QJ$ with odd coefficient in $T$.
It is the first such index of $H$ since $QJ=HJ^2$.
The index exists by squarefreeness of $H$ and
$r\le(2q-l)/2<l/2$ by reciprocity, since $lD$ is even.
At $\alpha_W$ the coefficient at $rD$ in $\mathcal D$ has
weight $1+r\alpha_W$ and is unmatched, since $r<l$.
The [odd-degree bound](a1-pure-reflection.md#odd) gives
$r\alpha_W\ge1/2$. Hence at $\alpha_z$ the first possible
odd degree of weight at most one in $F$ has weight at least
$$
    c+r\alpha_z=c+r\alpha_W-rc/l>(1+c)/2 .
$$

Take a Laurent polynomial Gaussian factor as in the
[coefficient bound](a1-pure-reflection.md#odd). Writing it as
$A_1+(1+\mathrm i)B_1$ with rational Laurent polynomials gives
$$
                F=A_1^2+2B_1^2+2A_1B_1 .
$$
Write $u_1,w_1$ for the minimum weights of $A_1,B_1$.
The norm has weight $\min(2u_1,1+2w_1)$. Indeed the cross
term has strictly greater weight, and the two sets of diagonal
terms at a tie have different coefficient valuation parities.
Thus $u_1\ge0$ and $w_1\ge-1/2$.
For weights below one only the diagonal terms of each separate
square matter, since its internal mixed terms gain one.
If $w_1\ge0$, no coefficient of odd valuation could occur
below weight one. So $w_1<0$ and $1+2w_1<1+u_1+w_1$.
It follows that $1+2w_1=c$, the only initial degree of $B_1$
is $-f$, and the initial degrees of $A_1$ are $0,b$.

Now $2A_1B_1$ has precisely two initial degrees $-f,b-f$
at weight $(1+c)/2$. If either were odd, the two squares
could not remove it, contradicting the odd-degree comparison.
This proves (4).

<a id="descent"></a>

## 3. Counting roots and descending

Suppose $D$ is even. Then $\mathcal D$ is a polynomial
in $w=s^2$. We record a common root count at $\alpha_*$.
Set
$$
             m_*=\begin{cases}
                      n&\alpha_B\ge\alpha_W,\\
                      f&\alpha_B<\alpha_W .
                   \end{cases}
$$
Write the weight of $w$ as $a_1/d_1$ in lowest terms.
Then $a_1$ and $m_*/d_1$ are odd. Indeed the coefficient
of the term at degree $m_*$ in $w$ has even valuation,
whereas the constant coefficient has valuation one.
In a tie the same applies to $f/d_1$.

There are $m_*$ simple roots $w_0$ of this weight.
To check this, substitute $w=2^{a_1/d_1}z$, divide by 2
and reduce. In the variable $z^{d_1}$ we obtain
$$
        1+t^{m_*/d_1},\quad\text{or in a tie}\quad
        1+t^{f/d_1}+t^{n/d_1}.
$$
Both have only simple roots. In the second case $t$ times
the derivative equals one at a root. As in the
[constant-term descent](a1-pure-displacements.md#descent),
each nonzero residual root gives a group of $d_1$ roots
counted with multiplicities, grouped by the residue of
$2^{-a_1}w^{d_1}$. The group is stable over an unramified
extension containing those residues. The ramification index
of each member is at least $d_1$ by its valuation, so the
group is a single orbit of simple roots. The index is
exactly $d_1$ over $\mathbb Q_2$ as well. Thus $w_0$
has odd normalized integral order in $\mathbb Q_2(w_0)$.

If $m_*$ were odd, $d_1$ would be odd. Then $\mathbb Q_2(w_0)$
would not contain $\mathrm i$, since $v_2(1+\mathrm i)=1/2$.
Nor could adjoining a square root $s_0$ of $w_0$ supply
$\mathrm i$, since neither $w_0$ nor $-w_0$ is a square in
$\mathbb Q_2(w_0)$. This contradicts the norm at a simple
root $s_0$. Therefore $m_*$ is even.

Use the [reflection polynomial](a1-pure-displacements.md#reflection)
$I$ with degree loss $h$. Every root $s_0$ just counted
has $Q(s_0)j(s_0)\ne0$ since $\alpha_*>0$.

* If $\alpha_B\ge\alpha_W$, $n=m_*$ is even.
  Thus $I(0)=0$ and $I$ vanishes at the $2n$ simple
  roots just found. Its degree is at most $2(n-h)$ if
  nonzero, so $I=0$.
* If $\alpha_B<\alpha_W$, we have $f=m_*$ even.
  Also $p$ is even by (4), since $d$ is even.
  For the exception $R=Z_0=0$ the same parity follows from
  $\kappa(e+1),\kappa d\in\mathbb Z$, hence $\kappa q\in\mathbb Z$
  and $p=D(\kappa q)$.
  Now $n$ is even and the
  [sharper degree bound](a1-pure-upper-crossing.md#divide)
  gives $\deg I\le2(d-f-h)$ if $I\ne0$. It has $2f$ distinct
  zeros by reflection. This suffices since $2f>d$.

In both cases the same reflection argument makes the primitive
triple even. Then $p$ is even by the degree difference of
$y,x$, and so is $f=n-d-p$. We can divide all degrees
by two and repeat. This preserves $q,l,R,Z_0$ and the weights
in (2), since $q$ is odd. When $D$ becomes odd, $lD=2f$
gives even $l$, hence even $R$, and $\kappa=p/d$ has odd
reduced denominator. This proves (1).

<a id="index"></a>

## 4. The first odd index divides $q$

Use $D$ odd from now on. With $r$ the first odd index
of $H$ modulo 2, the same odd-degree bound as in Section 2
applies at $\alpha_*$ in all three cases. Thus
$$
          r\alpha_*\ge\tfrac12,\qquad
          r\le(2q-l)/2,\qquad r\le l-q .                     \tag{5}
$$
The last inequality holds because $J$ has odd degree $l-q$
and $QJ$ has its first odd index at $r$.
In particular $\alpha_W\ge\alpha_B$ is impossible for $R=0$
since $r<l/2$. Therefore in every case
$$
          0\le\omega\le1,\qquad R+\ell X\ge1 .               \tag{6}
$$

In fact $r\mid q$. The factor $H$ over $\mathbb Q$ is a
product of cyclotomic polynomials $\Phi_{2j'}$ for $j'\mid q$.
By the factorization of $1+T^{j'}$ for odd $j'$, its reduction
at zero can be written
$$
                H=\prod_{i\mid q}(1+T^i)^{c_i},
                     \qquad c_i\in\mathbb Z
                   \quad\text{in }\mathbb F_2[[T]] .
$$
All the even powers, including the negative even powers, have
only even indices. Removing these leaves a product over the
indices with odd $c_i$. The smallest such index is the first
odd index of the product, hence it is $r$.

Write $a_*=q/r$. This is an odd integer at least three, and
(5) gives
$$
 \boxed{\quad X\ge a_*/2,\qquad
       1+1/a_*\le\ell\le2-2/a_* .\quad}                      \tag{7}
$$
In particular $a_*=3$ requires $\ell=4/3$ and $l=4r$.
In this case $J$ reduces to $1+T^r$ by reciprocity and
$\deg J=r$. Indeed an internal nonzero even index would
give an earlier odd index. The same equality holds over
$\mathbb Z$ since $1+T^r$ divides $1+T^q$ and the latter
is squarefree modulo two. Distinct monic divisors over
$\mathbb Z$ have distinct reductions in this situation.
