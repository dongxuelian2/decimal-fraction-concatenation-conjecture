# DD and A1. The two parallelograms of double area eight

Use the [sphere tests](word-branch-triangles.md#specialize) and
[conic coordinates](word-branch-conic.md#coordinates). In both
cases the face of length two at the double contact has a double
root at $-1$. The middle row or column vanishes there as well.
The opposite length-two face is a negative square, at $V_1$
by $J_1=J$ in the first case and at $V_3$ in the second.
The point $x=0,z=I/2$ on $\Delta=0$ lets us normalize the
constant coefficient of $-f$ to one. In particular $1+I/2>0$.

<a id="first"></a>

## 1. Vertical sides

In [Section 3 of the contact argument](word-branch-contacts.md#first)
we have $p\ge1$ and
$$
 \begin{gathered}
       -f=t^2-t b x+w^2x^2,\qquad t=1+z,\\
       w=z^p(a+cz),\qquad b=z^p(b_0+b_1 z),\qquad ac\ne0 .
 \end{gathered}
$$
Here $w(-1)\ne0$, since otherwise $Y+Z=0$ would be a
line factor through $V_1$, forbidden by the
[vertex argument](word-quartic-vertices.md#result).
Take the root $Ax+B$ of $-f$ on the conic. Both degrees
are at most $p+1$. At $z=-1$, $x^2=-S_0<0$ gives $B(-1)=0$
and $A(-1)=\pm w(-1)$. Set $B=tM$. Choosing the sign
at $-1$ to agree with $w$, we get
$$
 \begin{aligned}
   t^2(M^2-1)&=S_0(A^2-w^2),&
        b&=q(w^2-A^2)-2AM,\\
   A&=w+t^2 l,&  \deg l&\le p-1 .
 \end{aligned}                                                \tag{1}
$$
Indeed the first equation gives divisibility by $t^2$
since $S_0(-1)\ne0$. If $l=0$ the plane polynomial
is a square up to sign. If $A(0)=0$ then $M(0)^2=1$
and the equation for $b$ forces $z^p\mid A$, hence $l=0$.
We may therefore write $A_0=A(0)\ne0$, and
$$
             M(0)=-q A_0/2,\qquad (q^2-4d)A_0^2=4 .           \tag{2}
$$

### Exponents at least two

Assume $p\ge2$. Taking norms in (1) gives
$$
 \begin{gathered}
     Q^2=T^2+t^2(R^2-4S_0)(w^2-b^2/4),\\
     T=t^2+S_0 w^2-Rt b/2,\qquad R=qt,\quad S_0=d-qz .
 \end{gathered}
$$
Choose $Q$ with the leading sign of $T$. Then $C=Q-T$
has degree at most three, and $z^{2p}\mid C(2T+C)$.
If $C(0)=0$ this forces $C=0$ and $b=\pm2w$, impossible.
Thus $C(0)=-2$. For $p\ge3$ we have
$$
                    C\equiv -2t^2+q t^2 b\pmod {z^{2p}} .
$$
For $p\ge4$ this first gives $C=-2t^2$, then $b=0$.
For $p=3$ the coefficients of degrees four and five give
$2b_0+b_1=b_0+2b_1=0$. In either case $-f$ is positive at
the sequence, a contradiction.

For $p=2$ the polynomial $Q$ is the actual norm
$B^2+RAB+S_0 A^2$ of the root, since this norm has
constant coefficient $-1$ by (2), equal to $Q(0)$.
On the two branches at infinity we have $A_3=\pm c$
and $B_3=0$ or $2A_3$. The latter nonzero choice gives
the opposite leading sign of the norm from $T$, so
$B_3=0$ and $\deg M\le1$. By (1), $\deg(A^2-w^2)\le3$.
Thus $A$ differs from $w$ or $-w$ by a constant.
The first choice would give $l=0$. The second requires
$w'(-1)=0$ and $A=2w(-1)-w$, so $2a=3c$ and $A=c-w$.
Now
$$
                         M^2=1+c^2 S_0(1-2z).
$$
But the equation for $b$ in (1) has zero linear term
and gives $M'(0)=0$. This contradicts the nonzero
quadratic coefficient $2qc^2$ in $M^2$.

### Exponent one

Here $l$ is constant and $M=m+nz$. In
$M^2=1+S_0 l(2w+t^2 l)$ the cubic term requires $l=-2c$.
Write $j=a-2c$. Then
$$
             M^2=1-4c(d-qz)(jz-c).
$$
The constant and cubic terms in the equation for $b$ give
$m=qc$ and $n=-2qj$. Comparing the other coefficients in
$M^2$ gives
$$
                   (q^2-d)j=qc,\qquad qj^2=cj .
$$
Thus $j=c/q$, $d=0$ and substitution into (1) gives
$b_0=-2c^2(2q+3)<0$. In this case $s=J>0$ by the area
equality with $J_1=J$. Hence $z$ is positive of exponentially
small size relative to every nonzero element of $F$.
It follows that $b<0$, again impossible for $f>0$.

<a id="third"></a>

## 2. Horizontal sides

In [Section 4 of the contact argument](word-branch-contacts.md#third)
put $p=l/2\ge1$. We have
$$
     -f=(1+x)^2-(1+x) x^p B(x)z+x^{2p}W(x)^2z^2,
        \quad W=a+cx,\quad B=b_0+b_1x,\quad ac\ne0 .
$$
Since $J_3=J$ we have $r=J>0$. Thus $x$ is positive
of exponentially large size relative to $F$, and the
positive variable $x^p z/(1+x)$ requires
$$
                            b_1\ge2|c| .                      \tag{3}
$$
Indeed $f>0$ gives $B(x)>2|W(x)|$.

Put $P=x^p D(x)$ and $U=2(1+x)^2$. On the conic multiply
$-f$ by $4(1+x)^2$. The result is a polynomial square
$$
                     (P W)^2-U P B+U^2=(PW+R_0)^2 .
$$
After choosing the leading sign, $\deg R_0\le2$.
Hence
$$
                     R_0^2-U^2=-P(2W R_0+U B).               \tag{4}
$$
We cannot have $R_0=\pm U$, which would give a square
on the plane. Reversing both $W$ and the root if necessary,
take $R_0(0)=U(0)$. Thus $x^p$ divides $R_0-U$.
Only $p=1,2$ remain. For $p=2$ write $R_0=U+l x^2$.
Then $D\mid 2U+l x^2$, which is impossible since comparing
the linear and constant coefficients would give $I=-1$.

Take $p=1$, $R_0=U+x(k+l x)$, and set $V=2U+x(k+l x)$.
We have $D\mid (k+l x)V$. The coefficient of degree three
in the right-hand bracket of (4) gives
$$
                            b_1=-(2+l)c .                     \tag{5}
$$

* If $D\mid V$ then $I\ne0$ and $V=(4/I)D$, so
  $l=4H/I-4$. Here $k+l x$ is a unit modulo $U$, by
  $D(-1)\ne0$. Equation (4) gives $2xW+4/I\equiv0\bmod U$,
  hence $W=2(x+2)/I$. Thus $b_1=(2-4H/I)c<2|c|$ for
  either sign of $I$, contradicting (3).
* Otherwise $D=H(x-r_0)(x-s_0)$, $k+l x=l(x-r_0)$
  and $x-s_0\mid V$. Neither root is $-1$ and $l\ne0$.
  Divide (4) by $P$ and reduce modulo $U$ to get
  $$
                  W\equiv-\frac{l}{2H(x-s_0)}\pmod U .
  $$
  Indeed $V\equiv x l(x-r_0)$ there. The linear
  representative has $c=l/(2H(1+s_0)^2)$. Hence
  $b_1=-2c-lc<2|c|$, the last contradiction.
