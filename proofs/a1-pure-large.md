# A1. Excluding all positive differences of the two depths

<a id="result"></a>

## 1. Finiteness for pure equal prefixes when $\delta>g$

Suppose
$$
 b_1=b_2=10^e,\qquad b_3=10^{e+\delta}j,\qquad
 e\ge1,\qquad (j,10)=1,\qquad L=e+\mathrm{digits}(j).
$$
With $g=-s_3$, $k=s_2+s_3$ in A1, we have the following result.

* Under [the truncated inequality (V)](window-torus.md#scope),
  there are **only finitely many lifts with $\delta>g$**.
  The difference $\delta-g$ may vary.
* On each [prescribed arithmetic ray](a1-pure-rays.md#result)
  with a fixed divisor polynomial in its strict range,
  finiteness for $\delta>g$ is **unconditional**. The strict
  inequality there is automatic for any fixed positive difference.

These conclusions are ineffective and allow isolated solutions.
The case $\delta=g+1$ follows from the
[one-step proof](a1-pure-next.md#result). For $v=\delta-g\ge2$
we will exclude every polynomial identity supplied by the
[one-variable reduction](a1-pure-torus.md#rank) or the
[unconditional ray argument](a1-pure-rays.md#conclusion).
The new step uses the word at a weight where a term involving
the first numerator has too high a degree to cancel.

<a id="data"></a>

## 2. The polynomial equations

Use the [first crossing](a1-pure-first-crossing.md#result)
after its descent to odd $D$. Work with a rational specialization
of the coefficients for which the identities, degrees and signs
hold. Write
$$
 \begin{gathered}
 T=10^A s^D,\quad M=T^q,\quad Q=1+M,\qquad
 j=j_0 J(T),\quad h_0=Q/j=H(T)/j_0,\\
 W=m^2=10^R T^l,\quad P=10^v,\quad G=m/P,\quad B=MGZ,\\
 d=\deg_s M=qD,\quad f=\deg_s m=lD/2,\quad
 p=\deg_s Z>0,\quad n=\deg_s B=d+f+p .
 \end{gathered}
$$
Here $q<l<2q$, so $f<d$. Also $J,H$ have integer coefficients
and constant terms one, and $j_0$ is a dyadic unit.

For the [primitive representatives](a1-pure-displacements.md#reflection)
$x,y,z,H_1$ set $U=(H_1-z)/W$. With the degree loss $h\ge0$,
we use
$$
 \begin{aligned}
 (1+h_0W)U+h_0 z&=PBx+Py,\\
 Qj(x^2+y^2)-2(PBx+Py)U+(h_0W+2)U^2&=0,                    \tag{1}\\
 \deg_s U&=2f+p-h<n,\qquad \deg_s z=2f-h .
 \end{aligned}
$$
All four polynomials $x,y,z,U$ are nonzero. In particular
$x$ has no negative powers of $s$.

<a id="equal"></a>

## 3. Equality of four Gauss valuations

Give $T$ a positive weight $\alpha$ for the dyadic Gauss
valuation $\nu$, so $\nu(s)=(\alpha-A)/D$. Suppose this
last weight is irrational and
$$
                        \nu(m),\ \nu(PB),\ \nu(P)>0 .
$$
Then
$$
                    \boxed{\nu(x)=\nu(y)=\nu(U)=\nu(z).}      \tag{2}
$$

In fact $\nu(Q)=\nu(j)=\nu(h_0)=0$. Put $a=\nu(U)$,
$c=\min(\nu(x),\nu(y))$, and $V=mU/j$. Divide the conic
in (1) by $Qj$ and complete the square to get
$$
 \frac{(x+y+V)^2}{2}
       =xy+V(x+y)+\frac{(PBx+Py)U-U^2}{Qj}.                 \tag{3}
$$
The value group $\mathbb Z+\mathbb Z\nu(s)$ does not
contain $1/2$. Thus the left side cannot have value twice
the value of a nonzero rational function.

If $c\le a$, the conic gives $\nu(x^2+y^2)>2c$, since
$\nu(V)>a$. This forces $\nu(x)=\nu(y)=c$. If $c<a$,
the unique least term on the right of (3) is $xy$ of
value $2c$. If $c>a$, the unique least term instead is
$-U^2/(Qj)$ of value $2a$. Both alternatives are impossible.
We have $c=a$ and both $x,y$ have that value.
The first equation of (1) now gives $\nu(z)=a$, proving (2).

<a id="weight"></a>

## 4. Choosing the weight

Let $r$ be the first odd index of $H$ with odd coefficient.
By the [odd-degree bound at the first crossing](a1-pure-first-crossing.md#index),
$$
      0<r\le (2q-l)/2=(d-f)/D,\qquad r\alpha_*\ge1/2 .
$$
We claim there is an irrational positive $\alpha$ such that
$$
   0<\nu(PB)<\min\big(\nu(P),\nu(W),(r+1)\alpha\big),
                   \qquad \nu(m)>0 .                         \tag{4}
$$
Recall that
$$
 \nu(W)=R+l\alpha,\qquad 2\nu(PB)=R+2Z_0+N\alpha,\qquad
 N=2n/D>2l,\qquad \nu(P)=v\ge2 .
$$

* If $\alpha_B\ge\alpha_W$, at $\alpha=\alpha_*$ we have
  $\nu(PB)=1/2$ and $\nu(W)\ge1$. All inequalities in (4)
  are strict there.
* If $\alpha_W>\alpha_B$, use
  [the intermediate weight](a1-pure-first-crossing.md#interval)
  $$
       \alpha_z=\alpha_*-\frac{\omega}{N-l},\qquad
       c_0=\frac{l\omega}{N-l}.
  $$
  In this case $R<0$ since $r\alpha_W\ge1/2$ and $r<l/2$.
  Thus $0<\omega\le1$, $0<c_0<1$ and $\alpha_z>0$.
  At $\alpha_z$ we have
  $$
       \nu(W)=1-c_0,\qquad
       \nu(PB)=\nu(m)=(1-c_0)/2,\qquad
       r\alpha_z\ge1/2-r c_0/l>(1-c_0)/2 .
  $$
  This gives (4) as well.

In either case the strict inequalities persist at an irrational
weight nearby.

<a id="finish"></a>

## 5. Comparing the high coefficients of the word

Take the weight from (4) and let $a$ be the common value (2).
The term $PBx$ has value $a+\nu(PB)$ and is supported entirely
in degrees at least $n$. In the word in (1) the two terms
$Py$ and $h_0WU$ have strictly larger value. The term $U$
is supported in degrees strictly below $n$.

It remains to test $h_0 z$. A term of $H(T)$ at index $i$
can contribute to degree at least $n$ in this product only if
$$
       iD\ge n-\deg_s z=d-f+p+h>d-f\ge rD .
$$
Such a term times $z/j_0$ has value at least
$a+(r+1)\alpha>a+\nu(PB)$ by integrality of $H$ and (4).
Thus no term can cancel the least term of $PBx$.
This contradicts the word, finishing the proof.

The [algebra checks](../checks/a1/pure_displacements.py)
include (3), the degree comparison and examples of both
weight choices. The argument uses no restriction on the spacing
of successive powers in a characteristic-two cancellation.
