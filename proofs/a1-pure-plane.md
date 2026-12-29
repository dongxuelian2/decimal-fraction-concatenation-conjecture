# A1. A common plane for two pure depths

<a id="result"></a>

## 1. Results

Take the [balanced pure family](a1-balanced-windows.md#pure)
$b_1=b_2=E=10^e$, $b_3=10^{e+\delta}j$, $e\ge1$, $(10,j)=1$.
Use $L=e+\mathrm{digits}(j)$, $Q_0=10E+1$, $h=Q_0/j$,
$G=10^g$ and $Z=10^k$. Here $j>1$ divides $Q_0$,
$g=m_3-n_3\ge0$ and $k=s_2+s_3\ge1$.
The following tests are unconditional.

* Fix $e,j,g,k$. For $\delta\le g$ there are **at most two**
  projective numerator directions **in total**, including both
  $\delta=g$ and $\delta=L-g$ when available. One reduction of
  a rank-three lattice and one binary quadratic suffice.
* For $\delta>g$ write $s=\delta-g$. At most
  $2+240\cdot10^{2s-2k/3}$ directions need testing. In particular
  there are fewer than $5200$ at $s=1$. If $k\ge3s+3$ there
  are again at most two.
* Neither test needs a factorization once $j$ is given.
  For **odd $e$** this gives a search over the whole family in
  $\tau(Q_0)\operatorname{poly}(e)$ bit operations after factoring
  $Q_0$. Here $\tau$ counts positive divisors and the output
  represents multiples by an interval with a coprimality condition.
* At arbitrary $s>0$, a [local refinement](#local) using
  factorization gives **one** possible direction per lattice
  with an explicit count for every input.

The tests list rational lines through the origin. Each is checked
in the original digit intervals. No upper bound for $e$ follows.
See the [finite calculation](a1-pure-scan.md#result) for an
implementation with integer coefficient bounds.

<a id="common"></a>

## 2. Common coordinates

By the [depth table](a1.md#a1-k06), $2g=L$ is impossible.
For $2g>L$ put $r_0=g$. Then $\delta=g$ or $\delta=L-g>0$.
For $2g<L$ one needs $\delta=r_0=L/2$ integral. Thus
$s=r_0-g\ge0$ in both cases. Write
$$
\begin{gathered}
 M=10^{r_0},\qquad d=Mj,\qquad X=EGd,\qquad
 A=10^{L+s},\qquad B=10EGZ,\qquad F=1+h10^L,\\
 x=a_1,\qquad y=a_2,\qquad z=10^{r_0-\delta}a_3,\qquad
 H=Ed\,\mathcal R,\qquad Y_1=dx,\quad Y_2=dy .
\end{gathered}
$$
Here $H$ is the original integral radius multiplied by
$10^{r_0-\delta}$. Multiplying the numerator and denominator
words by the same power gives
$$
        FH=A(Bx+y)+z,\qquad Y_1^2+Y_2^2+z^2=H^2.             \tag{1}
$$
The projected word lattice in $(x,y,z)$ has index $F$, since
the coefficient of $z$ is 1. By the
[carrier estimate](a1-balanced-windows.md#pure),
$$
     X\le Y_1<11X,\qquad B/10\le y<B,\qquad A/10\le z<A.
                                                                  \tag{2}
$$
Each rational line recovers at most one depth, since
$v_2(z/x)=r_0-\delta$ by reduction. For that depth take the
primitive positive integral representative of
$(x,y,10^{\delta-r_0}z)$. Check each numerator against its own
denominator for coprimality. Intersect the three multiplier
intervals from (2), requiring the multiplier coprime to $10j$.
Equation (1) is homogeneous, so this procedure loses no lifts.

<a id="box"></a>

## 3. A narrow box and its determinant

Put
$$
 T=AB,\quad \beta=dF,\quad S_0=\beta^2-A^2,\quad
 J=T^2-S_0,\qquad D_0=\beta Y_2-AH .
$$
We have $A/X\le10/G^2$ and
$$
 \frac T\beta=\frac{10E^2 Z}{E Q_0+b_3/10^{m_3}}>0.989Z,
 \qquad 0<\frac A\beta=\frac{T/\beta}{B}<\frac1{10EG}.
$$
In particular $J>0.98^2 Z^2\beta^2>96\beta^2$.
We have $D_0>0$ at a lift because $Y_2/H>1/2$ by (1), (2)
and $Y_2\ge ZX$. Define $N=JY_1+Td z$.
On the entire word lattice the identity
$$
 N^2-JD_0^2-S_0(J+d^2)z^2
              =-JS_0(Y_1^2+Y_2^2+z^2-H^2)                   \tag{3}
$$
follows from $\beta H=TY_1+AY_2+dz$.

At a lift, dividing by $N+\sqrt J D_0>JX$ yields
$0<N-\sqrt J D_0<1.02 S_0 A^2/X$.
When $g\ge1$,
$$
 \frac{S_0(J+d^2)z^2}{N^2}
      <\frac1{96}\left(1+\frac1{96}\right)0.1^2<0.001 ,
$$
so $N+\sqrt J D_0>1.99JX$ and we can replace $1.02$ by $0.52$.

Use integers
$$
 K=1+\left\lfloor\frac{100 X\beta d B}{S_0 A^2}\right\rfloor,\qquad
 r=\lfloor\sqrt{K^2 J}\rfloor,\qquad
 \Lambda=KN-rD_0,\qquad
 C=\begin{cases}11/20&g\ge1,\\2&g=0.\end{cases}
$$
Since $D_0<\beta dB$ at a lift, each of the three coordinates
$$
       \frac{Y_1}{11X},\qquad \frac zA,\qquad
                    \frac{X\Lambda}{C K S_0 A^2}               \tag{4}
$$
lies strictly between 0 and 1.

At fixed $x,z$ the coefficient of $y$ in $D_0$ is $S_0/F$.
Thus the covolume of the word lattice in (4) is
$$
 \mathscr D=\frac{r d}{11 C K A^3}
      >\frac{0.97 Z d^2 F}{11 C A^3}
      >\frac{0.97 Z}{11 C}\,10^{3g-L-r_0}.                    \tag{5}
$$
Here $r/K>0.97 Z\beta$ and
$d^2 F>10 E j\,10^{2r_0+L}\ge10^{2r_0+2L}$.

<a id="plane"></a>

## 4. Extracting the directions

Take an LLL basis with parameter $3/4$ and size reduction to
$1/2$ after clearing the denominators in (4). Measure its
Gram–Schmidt lengths $l_1,l_2,l_3$ in the original scale.
Then $l_i\le\sqrt2\,l_{i+1}$ and
$l_1l_2l_3=\mathscr D$. Any lift has length below $\sqrt3$.

For $s=0$, $3g-L-r_0=2g-L\ge1$ and $g\ge1$. Thus
$\mathscr D>97/(11\cdot 0.55)>6\sqrt6$.
This forces $l_3>\sqrt3$, since
$\mathscr D\le2\sqrt2\,l_3^3$. Every lift therefore belongs to
the plane of the first two basis vectors. Equation (1) on the
word space is nonsingular. In $(x,y,H)$ its sphere form
$Y_1^2+Y_2^2+z^2-H^2$ has determinant $-d^2(J+d^2)$.
No two-dimensional subspace can be totally isotropic. Hence a
binary quadratic on the plane gives at most two directions.

For $s>0$, $3g-L-r_0=-3s$, so $k\ge3s+3$ also gives
$\mathscr D>6\sqrt6$. Otherwise the same plane contributes at
most two directions. For any lift outside it we may take the
third coefficient $u$ positive up to overall sign. There are at
most $\sqrt3/l_3$ choices. For each, projection onto the second
Gram–Schmidt vector restricts the second coefficient to an
interval of length $2\sqrt3/l_2$. For every such pair we use the
plane spanned by its combination of the last two basis vectors
and the first basis vector. If any such lift exists,
$l_3\le\sqrt3$ and $l_2\le\sqrt6$. The additional count is at most
$$
 \frac{2\sqrt3(2\sqrt3+\sqrt6)}{l_2 l_3}
 \le 2\sqrt6(2\sqrt3+\sqrt6)\mathscr D^{-2/3}
 <240\cdot10^{2s-2k/3}.
$$
We used $l_1\le\sqrt2\,\mathscr D^{1/3}$ and (5).

Finally, for odd $e$ every divisor $j$ of $Q_0$ is $1\bmod4$
because $Q_0$ is one plus a square. Thus
[the residue condition](a1.md#a1-k05) leaves only $s=1$ when
$s>0$. For each divisor the [length bounds](a1-balanced-windows.md#pure)
give $O(e^2)$ pairs $g,k$. The lattice entries after clearing
denominators have $O(e)$ bits. Fixed-dimensional LLL, projection
with rational Gram–Schmidt data and the binary quadratic tests
all take polynomial time here.

<a id="local"></a>

## 5. One direction per local choice at positive difference

Suppose $s>0$, so $M^2=10^L$ and $A=M^2 10^s$. Put
$$
 \begin{aligned}
 \Delta_*&=\frac{J+d^2}{M^4}
   =(10EMZ)^2-(M Q_0)^2+10^{2s}-2jQ_0,\\
 \Phi&=\frac{Y_1^2+Y_2^2+z^2-H^2}{M^2}.
 \end{aligned}
$$
The integer $\Delta_*$ has dyadic depth 1 and is a unit at 5.
The form $\Phi$ is integral on the word lattice because
$z=FH-A(Bx+y)\equiv H\bmod M^2$. In the free coordinates
$(x,y,H)$ its determinant is $-j^2\Delta_*$.

We give at most
$$
                  2^{\omega(j)}\tau(\Delta_*/2)                \tag{6}
$$
sublattices covering every lift. Here $\omega$ counts distinct
prime divisors. On **every** vector of each lattice,
$$
                       j^2\Delta_*/2\mid\Phi .                 \tag{7}
$$
The construction uses ordinary prime-power linear congruences.
In particular the primes common to $j$ and $\Delta_*$ need not
be discarded.

### Obtaining the divisibility

Work at each odd prime $p\mid j\Delta_*$. Write $a=v_p(j)$,
$b=v_p(\Delta_*)$. When $a>0$, $p\nmid z$ by reduction.
Thus one of $z-H,z+H$ is a unit and the other vanishes
modulo $p^{2a}$ at a lift. Use both choices. On such a lattice
take local coordinates $x,H,W$ with $z=\pm H+p^{2a}W$.
The word recovers $y$ since $A$ is a unit at $p$. Now
$\Phi/p^{2a}$ is integral. Its determinant has depth $b$
because the coordinate change has determinant of depth $2a$.
Modulo $p$ it has a unit $HW$ coefficient and zero $W^2$
coefficient, so its rank is at least two.

For $a=0$ the rank is again at least two. The original sphere
in $(x,y,H)$ is a nonsingular diagonal form plus a rank-one
form, and division by $M^2$ is by a unit. If $b>0$ use two
unit pivots over the local integers, completing squares, to
put the resulting form up to a unit into
$$
                 U^2-\eta V^2+p^b c W'^2
$$
with $\eta,c$ units. A pivot of unit norm exists whenever
the reduced symmetric form is nonzero, by polarization at odd
$p$. Only the coordinate changes modulo $p^b$ are needed.

If $\eta$ is a square modulo $p$, lift a square root $t$ modulo
$p^b$ and take the $b+1$ choices
$$
              p^i\mid U+tV,\qquad p^{b-i}\mid U-tV .
$$
They cover all zeros and give divisibility by $p^b$ throughout
each choice. If $\eta$ is a nonsquare, the valuation of
$U^2-\eta V^2$ is twice the smaller coordinate valuation,
with infinity allowed. Impose $p^{\lceil b/2\rceil}\mid U,V$.
Combining the local conditions proves (6) and (7).

### Why one reduced vector suffices

On the word space, suppose the three coordinates in (4) have
absolute values at most 1. We give a bound without assuming
the sphere. First
$$
 |N|<13 JX,\qquad \sqrt J\,|D_0|<16 JX .
$$
Indeed $T/J<0.11/\beta$ and $A/X\le10$ give the first.
For the second use $rD_0=KN-\Lambda$,
$K\sqrt J/r<1.02$ and $S_0 A^2/(JX^2)<100/96$.
Consequently $|D_0|<16 T X<1.6\beta dB$, since
$AEG/\beta<1/10$. Rounding in (4) then gives
$$
              |N-\sqrt J D_0|<2.02 S_0 A^2/X .
$$
Equation (3) bounds $|\Phi|$ by
$(2.02\cdot29+1+1/96)A^2/M^2<60 A^2/M^2$.
In contrast, $J>0.96 Z^2\beta^2$ and
$\beta>M^3 Q_0$ give
$$
 \frac{j^2\Delta_*}{2}\frac{M^2}{A^2}
         >48 Z^2 G^2(Ej/M)^2\ge4800 .
$$
Here $Ej\ge M^2/10$ and $M\ge10$.

If there is a lift, the first vector of a reduced basis of
its lattice in (4) has length at most $2\sqrt3$ by the LLL
bound. Discard a lattice if that length is larger.
By homogeneity the bound on $|\Phi|$ in the box enlarged
by a factor of 5 is below $1500 A^2/M^2$. The first vector
and its difference from the lift lie in this larger box.
By (7) both are zeros. The first vector and the lift are
therefore orthogonal isotropic vectors of a nonsingular ternary
form. They are proportional. This proves the one-direction test.
