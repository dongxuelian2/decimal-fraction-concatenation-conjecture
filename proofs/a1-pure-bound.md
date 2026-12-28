# A1. The other two pure depths

<a id="result"></a>

## 1. An upper bound for the depth of the third fraction

Consider $b_1=b_2=10^e$, $b_3=10^{e+\delta}j$, $e\ge1$,
$(j,10)=1$, $L=e+\mathrm{digits}(j)$ and $g=-s_3$.
Under [(V)](window-torus.md#scope), on every sequence of lifts
with $e\to\infty$ on which the ratios converge, write
$\gamma=\lim g/e$, $\ell=\lim L/e$. Then
$$
             \boxed{\delta\le g\ \text{eventually},\qquad
                      \ell/2<\gamma\le1+\ell/2<2.}            \tag{1}
$$
In particular $g\le(2-\epsilon)e$ outside a finite set for
some absolute $\epsilon>0$. These statements do not give
an effective cutoff. The first assertion uses the
[positive-difference theorem](a1-pure-large.md#result).
The strict bounds use [the sphere comparison](a1-pure-norm.md#result).

We prove the new upper bound $\gamma\le1+\ell/2$ and a
restriction on the range $\gamma>\ell$. The argument for
$\delta\le g$ applies unconditionally to each
[prescribed arithmetic ray with a fixed divisor polynomial](a1-pure-rays.md#result).
The uniform statement follows by taking convergent subsequences
using the [elementary bounds](a1-balanced-windows.md#pure).
Under (V) every such sequence admits the
[polynomial reduction](a1-pure-torus.md#rank). In this proof
we use rational coefficient specializations of the identities
on the set supplied by that reduction.

<a id="notations"></a>

## 2. A word with two Laurent polynomials

We take $\delta\le g$. By the [three regimes](a1.md#a1-k06)
either $\delta=g$ or $\delta=L-g<g$. Put
$$
 \begin{gathered}
 M=10^a s^d,\quad Q=1+M,\quad G=10^g,\quad Z=10^k,\quad
 m=10^\delta,\quad W=10^L,\quad B=MGZ,\quad h_0=Q/j,\\
 \deg_s G=f=\gamma d,\quad \deg_s Z=p=\kappa d>0,\quad
 \deg_s W=l=\ell d,\quad \deg_s m=u\in\{f,l-f\}.
 \end{gathered}
$$
The powers of 10 denote monomials in $s$ with these degrees
and the displayed values at the original argument $s=10^b$,
where $a=e+1-bd$. In particular $j=j_0 J$ with $J(0)=1$,
$J\mid Q$, $\deg_s J=l-d$, $v_2(j_0)=0$ and $j_0>0$.
Write
$$
 R=L-\ell(e+1),\quad Y=g-\gamma(e+1),\quad
 Z_0=k-\kappa(e+1),\qquad
 \lambda_b=-\frac{Y+Z_0}{1+\gamma+\kappa}.
$$
The number $R$ is integral by the
[cyclotomic degree bound](a1-pure-next.md#odd).

For the [primitive polynomials](a1-pure-reflection.md#primitive)
$x,y,z,H_1$ let
$$
 \rho=\frac{H_1}{mj},\qquad t=\frac{z}{mj},\qquad
 U=\rho-t,\qquad V=jU=\frac{H_1-z}{m}.
$$
Here $V$ is a polynomial of order at least $u$ at zero. For
$u>0$ this uses $H_1(0)=z(0)\ne0$ and the sphere, giving
$m^2\mid H_1-z$. For $u=0$ the order assertion is automatic.
With degree loss $h\ge0$ we have $\deg_s z=l+u-f-h$.
Set
$$
 A=1/(GQ),\qquad D_0=MZ/Q,\qquad C=j/(WQ).
$$
The word and the sphere give
$$
 \begin{aligned}
        (1+C)U+t&=D_0 x+Ay,\\
        x^2+y^2+U^2&=2U(D_0x+Ay-CU).                         \tag{2}
 \end{aligned}
$$
For the second line use $x^2+y^2=U(2t+U)$.

<a id="location"></a>

## 3. Locating the initial monomial of $V$

Give $M$ an irrational weight $\lambda$ in the dyadic
Gauss valuation $\nu$, so $\nu(s)=(\lambda-a)/d$.
Use the [endpoint rule for $j$](a1-pure-norm.md#norm) to write
$$
 \begin{aligned}
 w&=-\nu(C)=R+\ell\lambda+(2-\ell)\min(0,\lambda),\\
 \beta&=w/2+\nu(A)=w/2-Y-\gamma\lambda-\min(0,\lambda),\\
 \epsilon_0&=w/2+\nu(D_0)
       =w/2+Z_0+(1+\kappa)\lambda-\min(0,\lambda).
 \end{aligned}
$$
Suppose $w,\beta,\epsilon_0$ are all positive.
This holds near $\lambda_b$ by the
[balanced comparison](a1-pure-norm.md#comparison), since
$\nu(B)=0$ there, $\nu(GQ)<0$ and $w>0$.

Put $a_0=\nu(U)-w/2$, $c=\min(\nu(x),\nu(y))$. We have
$$
           c\ge a_0,\qquad \nu(t)=\nu(U)-w .                 \tag{3}
$$
Indeed if $c\le a_0$, equation (2) implies
$\nu(x^2+y^2)>2c$, so $\nu(x)=\nu(y)=c$.
If $c<a_0$, the identity
$$
  \frac{(x+y+U)^2}{2}=xy+U(x+y)+U(D_0x+Ay-CU)                \tag{4}
$$
has $xy$ as its unique least term on the right. Its value
$2c$ is impossible on the left because the group
$\Gamma=\mathbb Z+\mathbb Z\nu(s)$ does not contain $1/2$.
Now $D_0x$ and $Ay$ both have values strictly above
$\nu(U)-w$, and the first line of (2) gives (3).

We record two refinements.
If $c>a_0$, the unique least term on the right of (4) is
$-CU^2$, hence $1-w\in2\Gamma$. If $c=a_0$, then
$w\in2\Gamma$. In particular $w\in2\Gamma$ forces
$\nu(x)=\nu(y)=a_0$.

For a nonzero polynomial $F$ let $i_F$ denote the degree
of its unique least term. By (3),
$$
               \nu(z)=\nu(V)+\nu(m)-w .
$$
Equate coefficients of the irrational number $\nu(s)$.
This gives the following position of the term in $z$:
$$
            i_z=i_V+u-
                  \begin{cases}
                   l &\lambda>0,\\
                   2d&\lambda<0 .
                  \end{cases}                               \tag{5}
$$
When $\delta<g$, $f\le l$ already follows from $u=l-f\ge0$.
When $\delta=g$, $i_V\ge f$ and $i_z\le l-h$ give
$$
      2f+h\le
                 \begin{cases}
                  2l&\lambda>0,\\
                  2d+l&\lambda<0 .
                 \end{cases}                                \tag{6}
$$
This proves (1). If $\lambda_b\ge0$ we can always take
$\lambda>0$, including at the endpoint.

<a id="negative"></a>

## 4. The range above $\ell$

Suppose $\gamma>\ell$. Then $\delta=g$ and
$\lambda_b=-T<0$. By the balanced comparison,
$$
      R>2T,\qquad
      Z_0-\kappa T=(1+\gamma)T-Y>0 .
$$
If $Y<R/2$ the three inequalities of Section 3 would still
hold at small positive $\lambda$, contradicting (6).
Thus
$$
                     R\ge1,\qquad 2Y\ge R,\qquad Z_0>0 .     \tag{7}
$$
The [algebra checks](../checks/a1/pure_displacements.py)
verify the completed square and the degree comparisons.
The [second sphere difference and real comparison](a1-pure-negative.md#result)
rule out (7), improving the bound to $\gamma\le\ell$.
