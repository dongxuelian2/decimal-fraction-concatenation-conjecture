# DD and A1. Four triangular supports on the discriminant conic

<a id="coordinates"></a>

## 1. A polynomial square root

Use the variables and [sphere tests](word-branch-triangles.md#specialize)
of the triple point argument. In particular $-f$ is a square on
$\Delta=0$. On that conic
$$
 \begin{gathered}
       x^2=R x-S_0,\quad t=1+z,\quad R=q t,\quad
       S_0=d-qz,\quad q=2/H>0,\quad d=I/H,\\
                  1+q+d=(L^2+N^2)/H>0 .
 \end{gathered}                                               \tag{1}
$$
The affine ring $F[z,x]/(x^2-Rx+S_0)$ is integrally closed.
Indeed $R^2-4S_0$ has discriminant $16q^2(1+q+d)\ne0$
as a polynomial in $z$, so the affine curve is smooth.
Thus a rational root of a polynomial square on the conic
has the form $Ax+B$ with $A,B\in F[z]$.
At infinity the two branches have $x\sim qz$ and $x\sim-1$.
If the root has respective growth at most $z^{k+1}$ and
$z^k$, subtracting the two values gives $\deg A\le k$,
then $\deg B\le k$.

<a id="triangles"></a>

## 2. The triangles of double area four

Consider first the triangle with vertices $(0,0),(2,2k-2)$,
$(2,2k)$, $k\ge2$, and $J_1$ the only positive shared weight.
The right column is a negative square by the sphere tests.
The value of $-f$ at $x=0$ is a nonzero square by setting
$z=I/2$ on the conic. After scaling,
$$
   -f=1-bx+w^2x^2,\qquad
   w=z^{k-1}(a+cz),\quad b=z^{k-1}(b_0+b_1 z),\quad ac\ne0.
$$
The opposite triangle has this same form with $x,z$
interchanged, using the negative square at $V_3$. Its
constant also normalizes to one at $x=0,z=I/2$.

For that opposite triangle put $P=x^{k-1}D(x)$, with
$D(x)=Hx^2-2x+I$. Multiplying the square on the conic
by $4(x+1)^2$ gives the polynomial square
$$
     P^2(a+cx)^2-2(x+1)P(b_0+b_1x)+4(x+1)^2.
$$
Choose the leading sign of its root to agree with $P(a+cx)$.
The difference is of degree at most one. Its square is
$4(x+1)^2$ modulo $P$, hence identically since $\deg P\ge3$.
Comparing the middle term would make $-f$ a square already
on the plane, impossible.

### The right column

For the first triangle take the norm from (1) to $F(z)$.
Since the input is a square we get
$$
 \begin{gathered}
        Q^2=T^2+(R^2-4S_0)(w^2-b^2/4),\\
        T=1+S_0 w^2-Rb/2 .
 \end{gathered}
$$
Choose the leading sign of $Q$ to match $T$. Then
$C=Q-T$ has degree at most one. For $k\ge3$ we have
$z^{2k-2}\mid C(2T+C)$. If $C(0)=0$ then $C=0$,
giving $b=\pm2w$, again a square on the plane.
Otherwise $C(0)=-2$ and $2T+C$ is divisible by $z^{2k-2}$.
This forces $C=-2$ and then $b=0$ by its degree. But
$1+w^2x^2$ is positive at the sequence, whereas $-f<0$.

For $k=2$ write the root as $Ax+B$ as in Section 1,
with both degrees at most two. Choose the root sign to
give $A_2=c$, using subscripts for coefficients. Indeed
the two branches at infinity give $A_2=\pm c$ and then
$B_2=0$ or $2c$. Put $W=w^2-A^2$. The two equations are
$$
            B^2+S_0 W=1,\qquad b=R W-2AB .                  \tag{2}
$$
If $B_2=0$ the first equation forces $\deg W\le1$,
so $A=w$, and (2) makes $-f$ a square.
If $B_2=2c$, compare degrees four and three in the first
equation and degree three in the second. They give
$$
 a=A_1+2c/q,\qquad
 A_1=B_1/2+c(1+d/q),\qquad B_1=2c(1+1/q)-q A_0 .
$$
For instance $W_3=4c^2/q$ and $q W_2=4c B_1+dW_3$.
If $A_0=0$ then $B_0^2=1$ and $B_1=0$ by (2),
a contradiction. Otherwise $B_0=-q A_0/2$ since $b(0)=0$.
With $U=A_0 q^2-2c(d+q)$, the coefficients of degrees
one and two in $B^2+S_0 W$ now read
$$
            \frac{A_0(1+q+d)}q\,U,\qquad
          -\frac{2c(1+q+d)}{q^2}(U-2c) .
$$
They cannot both vanish.

<a id="first"></a>

## 3. A short triangle at the first side

In the [first contact calculation](word-branch-contacts.md#first)
with $p=2$ and $T=3$ or $4$, the support and double contact
give, on scaling the negative top square,
$$
        -f=x^2 z^4-t x z^2 b(z)-t^2 a(z),\qquad
                 \deg b\le1,\quad\deg a\le2 .
$$
The root $Ax+B$ on the conic again has both degrees at most
two, with $A_2=\pm1$. At $z=-1$ we have $x^2=-S_0<0$
since $S_0=(N^2+1)/H$ there. Thus $B(-1)=0$ and
$A(-1)=\pm1$. Equating constants gives
$$
         B^2+S_0(z^4-A^2)=-t^2 a .
$$
Consequently $A^2-z^4$ is divisible by $t^2$. Choose
$A(-1)=1$. Then $A=z^2$ or $A=z^2-2t^2$. The first
would give $b=-2B/t$, $a=-(B/t)^2$ and a square on the
plane. In the second put $M=B/t$. Equating $x$ gives
$$
                 2A M=q(z^4-A^2)-z^2 b .
$$
Hence $A\mid q z^2-b$ since $A(0)\ne0$. The leading
coefficient gives $qz^2-b=-q A$ and therefore
$$
         b=-2q(2z+1),\quad M=q(2z+1),\quad
         a=-M^2+4 S_0(2z+1).
$$
In particular $b^2+4a=16S_0(2z+1)$ has nonzero quadratic
coefficient. This is impossible since the coefficient
of $z^4$ in $-f$ must be a square in $x$ at $V_3$.

<a id="third"></a>

## 4. A short triangle at the third side

In the [third contact calculation](word-branch-contacts.md#third)
with $K=4$ we have $J_1=J$. On scaling the coefficient
of $x^4z^2$ to $-1$ the form is
$$
         f=(1+x)^2 A(x)+x^2(1+x)B(x)z-x^4 z^2,
           \qquad \deg A\le2,\quad B=b+m x .
$$
Put $T=x^2D(x)/(2(x+1)^2)$. On the conic $T^2-BT-A$
is a square. Choose its root to have the principal part
of $T$ at $-1$. The root is $T+C$ with $C$ a polynomial
of degree at most two. Thus
$$
             A=-C^2-(2C+B)T,\qquad
                        C=-B/2+l(x+1)^2 .
$$
If $l=0$ the plane equation is a square up to sign.
Otherwise the degrees four and three in
$A=-C^2-lx^2D(x)$ give $l=-H$, $m=-4H-2$.
The $x^4$ coefficient in $f$ is a negative square by
the first vertex test for $J_1=J$, so $A_2=-m^2/4$.
This yields $b=I+2H+4$. But then
$$
           B^2+4A=-4H\big((4H+2I+6)x+3H+I+4\big)<0
$$
for positive $x$. This precludes $f>0$ as required.
