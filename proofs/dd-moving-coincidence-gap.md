# DD. A missing term of degree three halves of the denominator degree

<a id="result"></a>

## 1. The last slope at coincidence

Use the [coincidence calculation](dd-moving-coincidence.md#result),
so $h=1$, $\alpha=\beta<1$, $\deg D>0$. It gives
$\alpha=0$, $d=m$, $I=D$, $Y=1$, $\deg f=\deg(DX)$,
and, for a sign $\epsilon$,
$$
 H=XN,\qquad K=DH-\epsilon Xg,\qquad
         \deg K=\deg X=x\le d .
$$
We show that at weight zero the word requires a coefficient
which is absent by the degree of a reduction at weight $-1$.
Together these arguments rule out $\alpha=\beta<1$.
As in the [crossing theorem](dd-moving-crossings.md#result),
passing from sequences to identities has extra hypotheses.

<a id="minus"></a>

## 2. The sign at weight minus one

For $q<0$ we have $\nu_q(D)=q$, $\nu_q(g)=2q$ and both
polynomials lead at their top terms alone by the
[initial forms](dd-moving-coincidence.md#comparison).
Thus $\nu_q(G)=\nu_q(L)=q$ and $\nu_q(F)=0$ by the
[outer word](dd-moving-outer-touch.md#result).
In particular $LF\sim G$, and the normalized initial form
of $F$ is 1. All roots of $X$ have weight $q=-1$, since
$X\mid1+\delta D$ and this last polynomial has just its
constant and top terms leading there. Consequently the
initial form $X'$ at $-1$ has constant term 1 and degree $x$.

We claim
$$
                       \nu_{-1}(K-X)>0 .                     \tag{1}
$$
For $q\le-1$ the valuation of $(N/G)^2-1=(1+F^2)/G^2$
is strictly greater than two. Exactly one of $N/G\pm1$
has valuation greater than one. The choice is constant by
continuity and is $N/G-\epsilon$ by the limit at infinity.
At $q=-1$ put $v=\nu_{-1}$. We have
$$
      v(DH+\epsilon Xg)=-1,\qquad
          v(K)=v(1+F^2)-1>-1 .
$$
Also $v(K)\le0$ since its constant term is a unit by
[the constant terms](dd-moving-crossings.md#data).
The normalized initial form of $DH+\epsilon Xg$ is
$S^{2d}X'$ by subtracting $K$.

The initial form of $1+F^2$ at this weight is a Laurent
polynomial. Indeed in the word
$$
       F=\frac G L\frac N G\left(1+\frac{1+\delta D}{TDX}\right)
                         -\frac{1+\delta Zg}{TL DX}
$$
the two corrections involving $1+\delta D$ and $1+\delta Zg$
have weights at least two and three, respectively.
Thus $v(F-G/L)\ge1$. If $v(F-1)\le1/2$, its normalized
initial form is the one of $G/L-1$ with monomial denominator.
Use $1+F^2=(F-1)^2+2F$ and $v(1+F^2)\le1$ to get the assertion
also in the equality case. If $v(F-1)>1/2$ only $2F$ leads.

Reducing $K(DH+\epsilon Xg)=(DX)^2(1+F^2)$ now shows that
$K'$ is divisible by $X'$ in Laurent polynomials, hence also
in polynomials since $X'(0)=1$. The degree bound gives $K'=X'$.
In particular $K'$ has nonzero constant term, so $v(K)=0$.
This proves (1).

<a id="half"></a>

## 3. The first perturbation at zero

Use $s=2^{\theta_0}S$ again at $q=0$ and put $u=S^d$.
The scaled monomials $T,L$ both differ from $u$ by terms
of valuation at least one. Set
$$
      \Theta=K/X,\qquad U=f/X,\qquad J=U-D-\Theta .
$$
By the [initial forms at zero](dd-moving-coincidence.md#comparison)
we have $\bar\Theta=1$ and $\bar U=u$. From
$U^2+D^2=\Theta^2+2\epsilon\Theta g$ we obtain
$$
           J^2/2=\epsilon\Theta g-D^2-D\Theta-(D+\Theta)J .
$$
The right side reduces to $u^2+(1+u)^2+(1+u)=u$. Therefore
$$
                \nu_0(J)=1/2,\qquad J'=S^{d/2}.              \tag{2}
$$

Let $\eta$ be the minimum of $1/2$ and the four positive
valuations at zero of
$$
                 D-1-u,\qquad \Theta-1,\qquad X-1,\qquad g-u^2 .
$$
Write $B,C,A,W$ for their reductions at weight $\eta$, with
zero allowed when a term has higher valuation. Let $J_*$ be the
reduction of $J$ at this same weight. These are polynomials since
$X$ reduces to 1. We have
$$
                 \deg B\le d,\qquad \deg C<\eta d,\qquad
                             \deg A\le\eta d .                \tag{3}
$$
Indeed the two latter bounds follow coefficientwise from
$\nu_{-1}(K-X)>0$ and $\nu_{-1}(X)=0$ by raising $q$ by one.
Division by $X$ in $\Theta-1$ does not affect the reduction.

Use the word in the form
$$
    (1+\delta D+TDX)(\Theta+\epsilon g)
                         =D(1+TL XU+\delta Zg).
$$
Substitute $U=D+\Theta+J$ and compare at weight $\eta$.
Products of two perturbations disappear, and $\delta$,
$\epsilon-1$, $T-u$, $L-u$ all have valuation at least one.
Writing $P_0=1+u+u^2$ gives
$$
  P_0 W+(1+u+u^3)C+(1+u+u^2+u^3)B
               +(u+u^2)A+(u^2+u^3)J_*=0 .                   \tag{4}
$$
Modulo $P_0$ this becomes
$$
                     B+uC+A+uJ_*=0 .                        \tag{5}
$$
Here (5) is an **identity**, since the left side has degree
at most $3d/2<\deg P_0$ by (2) and (3).

If $\eta<1/2$, then $J_*=0$. The constant coefficient of
$C$ vanishes since $K(0)-X(0)$ has positive integral
valuation or is zero. Thus (5) gives $C=0$ and $B=A$.
Equation (4) then gives $W=(1+u)A$. But every index $i\le\eta d$
in $g$ has coefficient of weight at least $1-i/d>\eta$
at zero by [the bound at one](dd-moving-coincidence.md#indices).
So all coefficients of $A$ vanish, hence $W=0$ as well,
contradicting the definition of $\eta$.

Finally $\eta=1/2$ gives $J_*=S^{d/2}$ by (2). This
contributes the term $S^{3d/2}$ in (5), impossible since
$\deg C<d/2$. This excludes the last slope.

The [finite checks](../checks/dd/coincidence.py) compare
the linearization with the word, including both signs, and
test the degree obstruction in (5).
