# DD. The roots at the one-third endpoint

<a id="result"></a>

## 1. The four length ratios

Keep the [moving common divisor setup](dd-moving-crossings.md#result).
In particular we are in DD with the polynomial reduction,
$h=m_3+v_2(b)-v_2(c)>0$ and $\nu_h(D)<-h$.
Suppose the limiting slope reaches the bound
$\kappa=\lim k/m_2=1/3$. We prove
$$
 \boxed{\qquad
    \lim\frac{\log_{10}\gcd(B,b)}{m_2}=\frac23,\qquad
    \lim\frac{m_1}{m_2}\in\left\{\frac23,1,\frac43,\frac53\right\}.
 \qquad}                                                     \tag{1}
$$
The polynomial statements below also distinguish all four
cases by their two crossings. The hypotheses on general
sequences, including [(V)](window-torus.md#scope) for the
polynomial reduction, are as in the preceding result.
The [endpoint coefficient](dd-moving-endpoint.md#result)
excludes all four cases when $h=1$. We do not infer existence
at greater heights.

Use the [normalization](dd-moving-crossings.md#data)
$A=DX=B/B(0)$, $I=DY=b/b(0)$ with $D(0)=X(0)=Y(0)=1$.
We have $d=3m$, $M=4m$, $\deg I=3m$. Write $e=\deg X$ and
$e_0$ for the largest least index of $X$ at $\alpha$.
The [first and second weights](dd-moving-crossings.md#second)
satisfy $\alpha=\sigma+3/2$. We obtain
$$
 \begin{array}{c|c|c|c|c}
 \lim m_1/m_2 & \deg D & e & e_0 & \sigma-h\\ \hline
 2/3 & 2m&0&0&1\\
 1   & 2m&m&0&0\\
 4/3 & 2m&2m&2m&2\\
 5/3 & 2m&3m&2m&1
 \end{array}                                                 \tag{2}
$$
Thus $\alpha-h\in\{3/2,5/2,7/2\}$ and the displacement
in that calculation is $u=-\ell-4\alpha/3$.

<a id="roots"></a>

## 2. No root of $D$ at the second weight

Use $P=1+TA+\delta I$, $F=f/A$, $G=g/I$ and
$N^2=1+F^2+G^2$. Recall
$$
         XU=1+\delta I,\qquad YV=1+TA                        \tag{3}
$$
with $U,V$ polynomials. These letters are local to this note.

At a weight $q$ write $\theta_q=(q-a)/d$. A root of that
weight means a root with dyadic valuation $\theta_q$ in
an algebraic closure. By the elementary root count, the number of such roots of a polynomial is the difference
between its largest and smallest least indices at $q$,
counting multiplicities. Indeed substitute $s=2^{\theta_q}S_0$,
normalize a scalar from each linear factor to make its
minimum coefficient valuation zero and reduce the product.
Each factor from a root of the specified weight contributes
a linear factor with nonzero constant term. The others
contribute only constants or powers of $S_0$. We call the
reduction of the scaled polynomial, after removing the
minimum valuation, its initial form. Each surviving
coefficient is 1 since the original coefficients are rational.

At the first crossing the initial form of $I$ is $S_0^{2m}$,
with only the constant term of $Y$ contributing. At the
second the initial form of $I$ is $S_0^{2m}(1+S_0^m)$
by the [endpoint formula for $W$](dd-moving-crossings.md#second).
Consequently the index $2m$ leads alone throughout the open
interval. At $\sigma$ put $\nu=\nu_\sigma$. The linear
change of the weights gives
$$
        \nu(I)=-h-1,\quad \nu(G)=-1,\quad
        \nu(g)=-h-2,\quad \nu(F)>0,\quad \nu(XU)=-1 .          \tag{4}
$$
In particular $g$ has only its top term at minimum weight.

Suppose $s_*$ is a root of $D$ at this weight.
We have $X(s_*)U(s_*)=1$, so both are nonzero and
$$
        v_2(X(s_*))\le-\nu(U)=1+\nu(X).
$$
Similarly $Y(s_*)\ne0$. At $s_*$ the word has $P(s_*)=1$,
so $N$ is regular. Multiplying the sphere by $(DXY)^2$
and evaluating gives
$$
              (Y f)^2+(Xg)^2=0 \quad\text{at }s_*.
$$
Since $v_2(g(s_*))=\nu(g)$ by the single least term, we get
$$
       \nu(Y)+\nu(f)
        \le v_2(Y(s_*)f(s_*))=v_2(X(s_*)g(s_*))
        \le1+\nu(X)+\nu(g).
$$
This says $\nu(F)\le1+\nu(G)=0$, contradicting (4).

There are no further changes of least index of $I$ below
$\sigma$, since its largest index there is its degree $3m$.
Root counts add in products. Thus the $m$ roots at $\sigma$
all come from $Y$ and $\deg D=2m$, $\deg Y=m$. More explicitly,
$D$ has index $2m$ and $Y$ has index zero at $\alpha$,
and the total of $m$ new indices in $I$ is exhausted at
$\sigma$. The initial forms of $D$ and $Y$ at $\sigma$ are respectively
$$
              S_0^{2m},\qquad 1+S_0^m .              \tag{5}
$$

<a id="choices"></a>

## 3. The roots of $X$

By (3), the roots of $X$ are among those of $1+\delta I$.
There are $2m$ roots of the latter at $\alpha$ and $m$ at
$\sigma$. Indeed its initial forms are $1+S_0^{2m}$ and
$S_0^{2m}(1+S_0^m)$, respectively. These account for its
full degree. Thus $0\le e_0\le2m$ and the index $e_0$
of $X$ leads between the two crossings. Since
$\nu_\alpha(X)=0$ and $\theta_\alpha-\theta_\sigma=1/(2m)$,
$$
     \nu(X)=-e_0/(2m),\qquad
     \nu(TA)=\sigma-h-1-e_0/(2m).
$$
The initial forms of $X,U$ at $\sigma$ are
$$
       S_0^{e_0}C,\qquad S_0^{2m-e_0}C',\qquad
                          CC'=1+S_0^m                         \tag{6}
$$
with $C,C'$ polynomials of constant term 1.

Since the initial form of $Y$ has positive degree,
(3) gives $\nu(TA)\le0$.

* If $\nu(TA)=0$, the divisibility by $Y$ in (3) requires
  $1+S_0^m$ to divide $1+S_0^{5m+e_0}C$.
  Thus $C$ is relatively prime to $1+S_0^m$, forcing $C=1$.
  We get $e=e_0$ and $\sigma-h=1+e_0/(2m)$.
* If $\nu(TA)<0$, the initial form of $TA$ is
  $S_0^{5m+e_0}C$, so the same divisibility forces
  $C=1+S_0^m$ and $C'=1$. Take any root of $Y$ at
  $\sigma$. The values of $D$ and $U$ there have exactly
  their respective Gauss valuations by (5) and (6).
  The values of $XU$ and $TA$ are 1 and $-1$ by (3).
  Thus the valuation of $X$ rises by exactly one there
  from $\nu(X)$, since $\nu(XU)=-1$. It follows that
  $\nu(TA)=-1$, $e=e_0+m$ and $\sigma-h=e_0/(2m)$.

Finally $\sigma$ is integral. Indeed
$m\theta_\alpha$ is a half-integer outside $\mathbb Z$
by the [first crossing](dd-moving-crossings.md#second),
so $m\theta_\sigma$ is integral, and $\sigma=a+3m\theta_\sigma$.
In both cases $e_0/(2m)$ is integral and $e_0=0$ or $2m$.
This proves the four polynomial alternatives.

### Lengths

The limiting ratio $m_1/m_2$ is $(2m+e)/(3m)$ by the
degrees of $A,I$. The numerical common divisor has logarithm
$\deg D$ times the logarithm of the decimal argument, up
to $o(S)$. This follows from the
[common divisor estimate](window-torus.md#division)
applied to $X,Y$ and the small factors $B(0),b(0)$.
At 2 and 5, $D(0)=1$ and the nonconstant terms have
valuation growing linearly in $S$, so there is no additional
positive proportion there. This proves (1) and (2).

The [finite checks](../checks/dd/moving_crossings.py)
enumerate the factorizations in (6) at small degrees,
including repeated factors.
