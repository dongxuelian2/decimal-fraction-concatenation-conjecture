# DD. A multiple leading term of the second numerator

<a id="result"></a>

## 1. The outer weight

Use the [opposite order](dd-moving-descent.md#result) with
$\nu_\alpha(G)\ge0$. The latter follows from the
[last disc](dd-moving-last-disc.md#result).
Write $\lambda(q)=-u-\kappa q$ and $M=d+m$. For $q<\alpha$,
$$
 \nu_q(F)=\lambda(q)+\min(0,\nu_q(G)),\qquad
                        \lambda(q)>0 .                       \tag{1}
$$
Indeed $\lambda(\alpha)\ge0$ by the
[displacement estimate](dd-moving-crossings.md#first).
Since $p=\nu_q(TA)<\min(0,\nu_q(\delta I))$, only $TLf$
can match $PN$. The minimum rule gives (1).

Let $\sigma<\alpha$ be any weight at which $\nu_\sigma(G)=-1$.
Write $\sigma_0$ for the **smallest** such weight, which
exists since the numerator degree exceeds the denominator
degree. We prove
$$
 \boxed{\begin{gathered}
         \lambda(\sigma_0)\ge1,\\
         \lambda(\sigma)>1\quad\Longrightarrow\quad
            g\text{ has at least two least terms at }\sigma .
 \end{gathered}}                                              \tag{2}
$$
Multiple crossings are allowed.

<a id="strict"></a>

## 2. The strict case and a degree count

Assume $\lambda(\sigma)>1$. Then $\nu_\sigma(F)>0$.
Using $E=(N-G)/(2G)$ in the sphere gives
$$
          E^2+E=(F/(2G))^2+(1/(2G))^2 .
$$
Thus for $W=\overline{1/(2G)}$ we have $K^2+K=W$,
with $K=\bar E+W$ over the residue field. Use the scaled
variable $S_0$ of the [root count](dd-moving-roots.md#roots).
In particular $W$ is a scalar times the ratio of the
initial forms of $I,g$. By scaling with powers of 2, all
initial forms and $K,W$ are over $\mathbb F_2$.

At this weight $R Y$ has initial form proportional to
$S_0^d$ times the initial form of $D$, since $P$ is
dominated by $TA$. Thus every nonzero root of the initial
form of $I=DY$ is a root of that of $D$, hence also of
that of $g$ by the [descent](dd-moving-descent.md#result).
If $g$ had one least term, $W$ would be a single
monomial. This is impossible
for $K^2+K$. Indeed after inverting the variable if necessary
the only possible pole is at zero. Thus $K$ is a
polynomial in $1/S_0$, and after removing the
constant in $\mathbb F_2$ its lowest and highest positive
degrees contribute two distinct terms to $K^2+K$.
The constant monomial 1 is also impossible over $\mathbb F_2$.

Here is a further degree restriction. Suppose the smallest
least index of $g$ at $\sigma$ is at least $d$. Write
$g_-,g_+$ for its smallest and largest least indices, and
$I_-,I_+$ for the corresponding indices of $I$. If $K$
is separable as a map in $S_0$, then
$$
                   g_+-g_-\ \ge\ \deg K\ \ge\ g_+-I_+ .      \tag{3}
$$
The right inequality uses the order of $W$ at infinity,
since $g_+\ge I_+$. For the left, all inverse images
of $0,1,\infty$ under $K$ lie in the union of $0,\infty$
and the nonzero roots of the initial form of $g$.
There are at most $2+g_+-g_-$ such points. A separable
map of degree $n$ has at least $n+2$ distinct points in
these three fibres, since total ramification is at most
$2n-2$ by Riemann–Hurwitz. In particular if $g_->d$
then $K$ is inseparable. Even if $g_-=d$, separability
requires $I_+=d$ and simple nonzero roots in the initial
form of $g$.

In fact **separability is impossible also in the equality
case**. Every finite nonzero pole of $K^2+K$ has even order,
so the simple roots of the initial form of $g$ cannot give
poles. Thus $K$ is a polynomial in $1/S_0$. Put
$n=g_+-d>0$. The degree of $K$ is $n$ and $W$ has a zero
of order $n$ at infinity. After adding 1 if necessary we
must have $K=S_0^{-n}$, where $n$ is odd by separability.
Every nonzero root of $W$ is therefore simple, and all $n$
of them account for the $n$ nonzero roots of the initial
form of $g$. At each the initial form of $I$ has order two.

The reduction of $D$ is a square up to a monomial. Indeed
at every factor of $D$ the identity
$(Yf)^2+(Xg)^2=0$ modulo that factor gives a square root
of $-1$ since $Xg$ is a unit there. Each rational
irreducible factor therefore splits over $\mathbb Q(\mathrm i)$
into a conjugate pair. The two monic factors have identical
initial forms up to scalar over the dyadic residue field,
since conjugation preserves coefficient weights and acts
trivially on the residue of $\mathbb Q_2(\mathrm i)$.
Alternatively a Gaussian polynomial and its conjugate
give the two proportional initial forms after scaling
by a leading coefficient and the variable weight.
As the initial form of $Y$ divides that of $D$ away from
zero, the only orders summing to two are $d_0=2,y_0=0$.
But $g_0=1$, contrary to
[the multiplicity bound](dd-moving-descent.md#orders).
Thus $K$ and $W$ are both squares for $g_-\ge d$.

<a id="weak"></a>

## 3. The other inequality

At any weight $q<\alpha$ with $\lambda(q)=1$ we cannot
have $\nu_q(G)<-1$. Otherwise (1) and the word give
$\overline{F/(2G)}$ proportional to $S_0^{-m}$,
using $\overline{N/G}=1$. As in Section 2 the sphere
would make this monomial $K^2+K$, impossible.
If $\lambda(\sigma_0)<1$, the unique weight with
$\lambda(q)=1$ is strictly smaller than $\sigma_0$.
Then $\nu_q(G)<-1$ by the definition of $\sigma_0$,
giving the contradiction.
