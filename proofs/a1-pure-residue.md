# A1. A conic over the residue field at zero displacement

<a id="result"></a>

## 1. Degree of the variable in the residue field

Use the [pure equal-prefix identities](a1-pure-five.md#setup)
for $\delta\le g$. By the [exact lengths](a1-pure-exact.md#result)
we have $W=M^\ell$, $Z=M^\kappa$ at positive arguments,
$1<\ell<2$, and $Y=g-\gamma(e+1)<0$. In the parameter $s$ write
$$
  M=10^a s^d,\qquad \deg W=l,\quad \deg Z=p,\quad \deg G=f,
       \qquad l/2<f\le l .
$$
The [reduction of general sequences](a1-pure-torus.md#rank)
uses [(V)](window-torus.md#scope). As before, the calculations
on the polynomial identities are unconditional.

Change variables to $s=10^{-a/d}S$ over an algebraic closure
of $\mathbb Q_5$. Write $J$ for the reduction of $j(s)/j(0)$.
Then $J$ is a reciprocal polynomial in $\mathbb F_5[S]$ with
constant and leading coefficients one, of degree $l-d$.
Put
$$
     g_0=\gcd\big(d,l,p,\{i:[S^i]J\ne0\}\big),\qquad
                  r=d/g_0 .                                  \tag{1}
$$
We will show that the projective reduction of the three
numerator coordinates, in the normalization below, is defined
over
$$
   \boxed{\quad
      \mathbb F_5(S^{g_0})\quad\text{or, if }2\mid g_0,\quad
                        \mathbb F_5(S^{g_0/2}) .\quad}        \tag{2}
$$
Thus the new degree of $M$ can be taken to be $r$ or $2r$,
including when $5\mid g_0$. The
[finite coefficient test](a1-pure-residue-test.md#result) uses this
reduction. In particular the test can exclude a given pair of
slopes and a given divisor shape **simultaneously for every
degree of the original parameter**. The displacement and the
slope of $G$ do not occur in the conic.

<a id="reduction"></a>

## 2. All four coordinates occur

Let $\nu$ denote the ordinary 5-adic Gauss valuation in $S$.
Use the [word and sphere](a1-pure-five.md#setup)
$$
 \begin{aligned}
 KX+TD&=(1+C)V+CP,& X^2+D^2&=V(V+2P),\\
 X&=jx,\quad D=jy,& P&=z/m,\quad V=(H-z)/m,\\
 C&=WQ/j,\quad Q=1+M,& K&=WMZ/j,\quad T=W/(Gj).
 \end{aligned}                                                \tag{3}
$$
Here $M=S^d$, $W=S^l$ and $Z=S^p$. The unit constant term
$j(0)$ has residue $c\in\mathbb F_5^\times$.
Indeed $j(10^b)$ is prime to 5 and its nonconstant terms
there have positive valuations by the small coefficient heights.
The normalized factors of $Q$ have integral coefficients in
the valuation ring since their roots are units. In the new
variable all complex roots of the normalized divisor are on
the unit circle and the coefficients are real. Its two endpoint
coefficients are one by the [leading coefficient formula](a1-pure-norm.md#norm).
This proves reciprocity also after reduction.
For any Laurent polynomial with rational coefficients before
the substitution, dividing by $10^{\nu(\cdot)}$ and reducing
gives coefficients in $\mathbb F_5$. In fact at a surviving
monomial the total exponent of 10 used to scale its rational
coefficient is exactly the negative of that coefficient's
integral valuation.

We have $\nu K=\nu C=0<\nu T=-Y$, with
$\overline C=S^l H_0/c$ where $H_0=Q/J$.
Write $v=\nu V$, $b_0=\nu P$. Then
$\nu X,\nu D\ge\min(v,b_0)$. If one were lower, the sphere
would require both to have that lower value and $KX$ would be
strictly lowest in the word.

If $b_0<v$, the initial form of $CP$ must match that of $KX$.
The former starts at degree at most $l+(l-f-h)<l+d+p$,
using the degree loss $h\ge0$ of the primitive point.
The latter starts at degree at least $l+d+p$ since $KX=WMZx$.
If $b_0>v$, reducing (3) after division by $V$ gives
$$
       F=\overline{X/V}=\frac{Q+cJ/S^l}{S^{d+p}},\qquad
                       \overline{D/V}^{\,2}=1-F^2.
$$
This is impossible. The rational square root would be Laurent,
and its sum and difference with $2F$ would have product one
since $2^2=-1$ in $\mathbb F_5$. Hence both would be Laurent
monomials of opposite degrees. Their difference cannot give
$4F$, whose exponents are all strictly negative.

Therefore $v=b_0$. Reduce all four coordinates at this value,
using stars. Put $i=\operatorname{ord}_0 P_*$. By the same
low-degree comparison in the word,
$$
     \operatorname{ord}_0 V_*=l+i,\qquad
     i\ge\max(-u,u-l)=f-l,\qquad u=\deg m\in\{f,l-f\}.
$$
Here we used $\operatorname{ord}_0 V\ge u$. Divide the four
reductions by $S^i$ and a common scalar, writing
$$
      V_0=S^l a_0,\qquad P_0=z_0,\qquad X_0=J x_0,\qquad D_0=J y_0 .
$$
The first two are polynomials, $a_0(0)=1$, $z_0(0)\ne0$.
The last two use Laurent polynomials $x_0,y_0$. The identities are
$$
 \begin{aligned}
      S^{d+p}x_0&=(c+S^l H_0)a_0+H_0 z_0,\\
      X_0^2+D_0^2&=V_0(V_0+2z_0).
 \end{aligned}                                                \tag{4}
$$
The degree bounds are
$$
 \begin{aligned}
   A=\deg a_0&\le f+p-h-i,& B=\deg z_0&\le l-f-h-i<l,\\
   \operatorname{ord}_0 x_0,\operatorname{ord}_0 y_0&\ge-i .
 \end{aligned}                                                \tag{5}
$$
In particular $\deg V_0=l+A>B$, so at infinity the word gives
$\deg X_0=\deg V_0-p$ and the sphere gives $\deg D_0=\deg V_0$.
Thus all coordinates occur. Negating $y_0$ if necessary,
take $D_0/V_0$ to have limit one there.

<a id="ends"></a>

## 3. Linear conditions at opposite ends

Use the functions
$$
      F=\frac{Q+cJ/S^l}{S^{d+p}},\quad T_0=\frac Q{S^{d+p}},
      \quad R_0=\sqrt{1-F^2},\qquad R_1=\frac{1-FT_0}{R_0},
$$
choosing the square root of constant coefficient one at infinity.
The word is $X_0=F V_0+T_0z_0$. Expanding the sphere at infinity gives
$$
            \deg(D_0-R_0 V_0-R_1 z_0)\le 2B-l-A .             \tag{6}
$$
For example divide the difference of the squares by
$D_0+R_0 V_0+R_1 z_0$ of degree $l+A$, since the squared
error before that division is a bounded series times $z_0^2$.
Degrees of Laurent series at infinity refer to the largest exponent.

At zero the two orders of $y_0\pm2x_0$ sum to $l$ by (4),
since $a_0,z_0,J$ are units at zero. If $s_1$ is the smaller
order, these two orders are $s_1,l-s_1$ in some order and
$s_1=\min(\operatorname{ord}_0 x_0,\operatorname{ord}_0 y_0)$.

Fix $A,B$ and the two ordered lower bounds at zero. Consider
any three vectors satisfying the **linear** word, the degree
upper bounds $\deg a_0\le A,\deg z_0\le B$, (6), and these
lower bounds. In each column put one such vector in coordinates
$(V_0,z_0,D_0)$. The determinant has degree at most $3B$
by subtracting $R_0$ times the first row and $R_1$ times the
second from the last row. By the word it equals
$$
             \frac{S^{l+d+p}J}{H_0}\det(a_0,x_0,y_0)           \tag{7}
$$
in the same column convention, up to sign.
Replacing the last two rows inside this last determinant by
$y_0\pm2x_0$ costs a nonzero scalar. Its order is at least $l$.
The original determinant has no poles away from zero and is
divisible by $J$ in the Laurent ring. If nonzero, its degree
is therefore at least
$$
                 2l+d+p+\deg J=3l+p>3B .
$$
This proves the dimension bound of two over $\mathbb F_5(S)$.

<a id="powers"></a>

## 4. Keeping a smaller variable

Split each polynomial or Laurent series into its components
according to the exponent modulo $g_0$. All coefficients of
the linear conditions use only powers of $S^{g_0}$, including
$R_0,R_1$ at infinity by uniqueness of the series with the
chosen sign. Thus **each component separately** satisfies all
the linear conditions of Section 3. Remove its common monomial
$S^j$ for a component of residue $j$ after applying (7).
The resulting vectors are over $K_0=\mathbb F_5(S^{g_0})$
and span a space of dimension at most two there by minors.

On this space use the quadratic equation
$$
           D_0^2+(F V_0+T_0z_0)^2-V_0(V_0+2z_0)=0 .
$$
The determinant is $(F^2-1)T_0^2-(FT_0-1)^2$, with limit
$-1$ at infinity. Hence the form cannot vanish identically
on a plane. The projective point has degree at most two over
$K_0$ by the resulting binary quadratic. The same holds for
the projective ratios of $(a_0,z_0,x_0,y_0)$ by the word.

For clarity the only possible quadratic subextension is the
one in (2). A quadratic extension in characteristic five is
generated by a square root. If a rational function of $S$
has square in $K_0$, then under multiplication of $S$ by any
root of unity of order the prime-to-5 part of $g_0$, it changes
at most by a sign. Also it belongs to $\mathbb F_5(S^{5^v})$
for $v=v_5(g_0)$ by pure inseparability, since the polynomial
defining its square is separable for a nonzero element.
Expanding at zero now gives (2), or use the basis of powers
of $S$ over $K_0$.

Divide the four coordinates by their common factors away from
zero and scale back to $a_0(0)=1$. These operations only improve
(5) and preserve the orders at zero. Now the Laurent polynomials
themselves use the powers stated in (2). Indeed one can take a
primitive Laurent representative over the smaller variable with
the same normalization. It remains primitive after substitution
by a Bézout identity, so the two representatives differ by a
Laurent unit fixed by the normalization. This completes the proof.
