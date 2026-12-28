# A1. An odd-degree descent and a linear test modulo three

<a id="result"></a>

## 1. The two degree ratios

We finish the [relative index three proof](a1-third-crossing.md#result).
Use its notation with $R=-2$. The remaining pairs of
degrees in lowest terms are
$$
         (n,t)=e_0(N_0,T_0),\qquad
              (N_0,T_0)=(8,1)\ \text{or}\ (16,3) .
$$
Here $e_0$ is odd. In either case the discriminant
$\mathcal D$ is a polynomial in $s^{e_0}$ since
$U=T^r$ and $B$ are monomials of degrees $t,n$.
We will need to descend the **numerators** as well in the
second case. We retain the notation $U$ for $T^r$ only
in Section 1.

The rational coefficient $j_0$ is a unit at 3.
Indeed its numerator and denominator in lowest terms divide
$1-u+u^2$ and $1+u$ respectively at $u=10^{(e+1)/3}$,
and neither of these is divisible by 3.
In the variable $w=s^{e_0}$ the reduction is
$$
  D_0=1+w^{2N_0}-w^{4T_0}(1+w^{T_0})^6
                         +\bar j_0(1+w^{T_0})^4 .             \tag{1}
$$
It must be a Gaussian norm after substitution.
An irreducible factor of odd degree and odd multiplicity
is impossible by the [inert reduction test](a1-pure-displacements.md#short).
Indeed even after the substitution $w=s^{e_0}$ that factor
has odd total degree with odd multiplicity, so some odd-degree
irreducible appears to odd order. Coprime factors remain
coprime under substitution.

Here are the required factorizations, listing only an
obstruction when one suffices. The
[finite calculation](../checks/a1/third_index.py) also
checks the linear systems in Section 3.
$$
 \begin{array}{c|c|l}
 (N_0,T_0)&\bar j_0 &\text{factor information over }\mathbb F_3\\ \hline
 (8,1)&1 & w^3-w^2-w-1\text{ irreducible and simple}\\
 (8,1)&2 & w-1\text{ simple}\\
 (16,3)&2 & w-1\text{ simple}\\
 (16,3)&1 & \text{three simple irreducibles of degrees }4,4,24
 \end{array}
$$
We are left with the last row. In particular $\mathcal D$
as a polynomial of $w$ over $\mathbb Q$ has 32 simple
nonzero roots, by its reduction. All $32e_0$ roots in $s$
are simple. None has $Qj=0$, since $Q=0$ would imply
$B^2=-1$ there, but the dyadic order of $B^2$ at $Q=0$
is $R-2v+2Z_0<0$.

<a id="rotation"></a>

## 2. Comparing rotated points

Take the [primitive polynomials](a1-pure-displacements.md#reflection)
$x,y,z,H_1$ and write $U=(H_1-z)/W$.
Let $\zeta^{e_0}=1$, and use a prime for evaluation at
$\zeta s$. The monomials $M,m,G,Z$ and polynomials $Q,j$
are unchanged, since
$$
           (d,f,p,n)=(9,6,1,16)e_0 .
$$
With $h$ the common degree loss define
$$
        I_\zeta=\frac{H_1 H_1'-zz'}{W}
                           -j^2(xx'+yy') .
$$
This is polynomial since $H_1-z=WU$. We have
$$
         \deg I_\zeta\le2(f-h)\le12e_0                         \tag{2}
$$
if nonzero. Indeed, in the
[difference calculation at infinity](a1-pure-reflection.md#reflection)
all four monomials are invariant. After division by $y,y'$
the differences of $z/(mjy)$ and $z'/(mjy')$ are
$O(s^{-2f-p})$. The word makes the difference in $x/y$
equal to $O(s^{-p})$ times the difference in $H_1/(mjy)$,
up to $O(s^{-2f-p})$. The sphere gives the reverse estimate
with the same small coefficient, since $H_1/(mjy)$ tends to
one on both sides. Hence all differences are $O(s^{-2f-p})$.
Taking their squared lengths as in that calculation gives
$$
    \deg I_\zeta\le2\deg j+2\deg y-2(2f+p)
                      =2(f-h).
$$
The estimates are Laurent expansions and do not require
$\zeta$ to be real.

Use
$$
       R_1=Qjx-PBU,\qquad R_2=Qjy-PU .
$$
At each root of $\mathcal D$ assign a sign for which
$R_1\pm\mathrm i R_2=0$, using
$R_1^2+R_2^2=\mathcal D U^2$. If both vanish either sign
may be used. At any root with the same sign at $s,\zeta s$,
the identity
$$
       R_1 R_1'+R_2R_2'=-Q^2 I_\zeta+\mathcal D UU'
$$
gives $I_\zeta(s)=0$.

Suppose $e_0>1$. Each orbit of $e_0$ roots has at least
$(e_0-1)^2/2$ ordered pairs of distinct members of the same
sign, by balancing the two counts. Thus some $\zeta\ne1$
gives at least $16(e_0-1)$ such zeros, using all 32 orbits.
For $e_0\ge5$ this exceeds (2).

For $e_0=3$, $j^2$ divides $I_\zeta$ as well.
Indeed $t=9=rD$, and $p=t/3$, $Z_0=-8/3$ since
$n/t=16/3$ requires $k'=5$, $4\eta=3+1/8$ and $\omega=0$
in the [first crossing calculation](a1-third-crossing.md#fourth).
Equivalently $k=((e+1)/3-8)/3$ is integral, so
$3\nmid(e+1)/3$. Since $3r=q\mid e+1$, this gives $3\nmid r$
and $3\mid D$. All rational irreducible factors of $j$ are
then unchanged under $\zeta$ by the [odd factorization](a1-pure-inert.md#factor).
At each such factor, $z$ is a unit and one of $H_1\pm z$
is divisible by the square of the factor, by the sphere.
The same sign works at the rotated point. This proves the
extra divisibility, and the 32 matched zeros exceed the
degree bound $12e_0-2\deg j=6e_0$ after its removal.

Therefore $I_\zeta=0$ for some nontrivial rotation.
The two vectors $(H_1,mjx,mjy,z)$ and its rotation are
orthogonal null vectors for $\operatorname{diag}(1,-1,-1,-1)$
over $\mathbb Q(\zeta)(s)$. They must be proportional.
Otherwise they span a totally isotropic plane, forcing the
determinant of the form to be a square by extending a basis
of the plane and taking the determinant in block form.
But $-1$ is not a square here. An odd-order root of unity
lies in an unramified extension of $\mathbb Q_2$, which
does not contain $\mathrm i$, and adjoining $s$ preserves
that obstruction. Primitivity makes the multiplier constant,
and evaluation at zero makes it one.

We can now divide all degrees by the order of $\zeta$,
replacing $s$ by the corresponding power. The data and
the degree loss descend, and the arithmetic argument for
$e_0=3$ still uses the original $e,k$. Repetition gives
$e_0=1$.

<a id="linear"></a>

## 3. A rank test with 60 unknowns

Scale $x,y,z,U$ simultaneously to be integral at 3 with
some unit coefficient. Reduce modulo 3, now writing $w=s$.
The degree bounds are respectively $15,16,12,13$.
In the last row of Section 1 we have
$$
  B=w^{16},\qquad P=1,\qquad Qj=(1+w)^{12},\qquad
  Q/j=(1+w)^6,\qquad W=w^{12}.
$$
Thus the word gives the 32 coefficient equations
$$
   w^{16}x+y-(1+w)^6 z-\big(1+w^{12}(1+w)^6\big)U=0.          \tag{3}
$$
For each irreducible $g_i$ of (1) fix either square root
$a_i$ of $-1$ in its residue field. Such roots exist since
the degrees are even. By the norm identity for $R_1,R_2$,
some signs $\sigma_i\in\{1,-1\}$ give
$$
   (1+w)^{12}x-w^{16}U
       -\sigma_i a_i\big((1+w)^{12}y-U\big)
                          \equiv0\pmod {g_i}.                \tag{4}
$$
These give $4+4+24=32$ more linear equations.

For reproducibility form each column by setting one of the
60 coefficients equal to one and the rest to zero. Take the
coefficients starting at degree zero of (3), followed by those
of the three remainders in (4), padding each to its indicated
length. The [rank check](../checks/a1/third_index.py) gives
$$
 \begin{array}{c|rrrrrrrr}
 (\sigma_1,\sigma_2,\sigma_3)& +++ & ++- & +-+ & +-- & -++ & -+- & --+ & ---\\\hline
 \operatorname{rank}_{\mathbb F_3}&60&60&60&60&60&60&60&60
 \end{array}
$$
Thus no nonzero reduction is possible. This finishes the
last row and proves the exclusion.
