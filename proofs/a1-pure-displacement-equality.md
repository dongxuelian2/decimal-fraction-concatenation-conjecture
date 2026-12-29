# A1. Equality of the two displacement slopes

<a id="result"></a>

## 1. A single equation

For $b_1=b_2=10^e$, $b_3=10^{e+\delta}j$,
$(j,10)=1$, use the [pure reduction](a1-pure-five.md#setup)
with $\delta\le g$ and convergent length ratios.
Write $L=e+\mathrm{digits}(j)$ and
$$
 R=L-\ell(e+1),\quad Y=g-\gamma(e+1),\quad
 Z_0=k-\kappa(e+1),\qquad \ell=l/d,\quad\gamma=f/d,\quad\kappa=p/d .
$$
On the coefficient specializations one must have
$$
       \boxed{\qquad 2Z_0=\kappa R,\qquad R\in\{0,1,2\}.
                     \qquad}                                  \tag{1}
$$
In particular $2k=\kappa(2e+2+R)$ holds **exactly** there.
These conclusions use [(V)](window-torus.md#scope) for
the reduction on arbitrary sequences, and apply unconditionally
to the identities on [prescribed rays](a1-pure-rays.md#conclusion)
in the stated range. They give no effective cutoff.

We have $R\ge0$ integral and $2Z_0\le\kappa R$ by
[the comparisons at 5](a1-pure-five.md#result) and the
[overlap argument](a1-pure-overlap.md#result).
For $R=0$ use the [parity of the small indices](a1-pure-second-equality.md#parity).
For $R>0$ and $\lambda_b=-(Y+Z_0)/(1+\gamma+\kappa)>0$ the
[second reflection](a1-pure-second-reflection.md#result)
gives equality. It remains to treat
$$
                R>0,\quad\lambda_b\le0,\quad 2Z_0<\kappa R .  \tag{2}
$$
We exclude (2) at 5, including the possibility that the two
numerator terms have equal weight at zero.

<a id="first"></a>

## 2. The approach to the balanced weight

The [real comparison](a1-pure-overlap.md#real) in (2)
gives $R=1$, $Z_0>0$, $0.3<\kappa<0.5$, $f+p+h\le d$.
In the [notation of the two weights](a1-pure-overlap.md#weights)
put
$$
 \begin{gathered}
   t=l-d,\quad A=t+p,\quad B=l-f-h,\quad n=2d+A,\\
   X=jx,\quad D=jy,\quad P=z/m,\quad V=(H-z)/m,\\
   KX+TD=(1+C)V+CP,\qquad X^2+D^2=V(V+2P).
 \end{gathered}
$$
We have $0<A\le B\le u<d$, $u=f$ or $l-f$,
$\deg V=l+f+p-h<n$, $\operatorname{ord}_0 V\ge u$,
and $\operatorname{supp}P\subseteq[-u,B]$.
At 5 give $M$ weight $\lambda$ and write $v=\nu V$,
$b_*=\nu P$, $w=\nu C$, $q=\nu(MZ/Q)$.
For $\lambda\le0$,
$$
   w=1+2\lambda,\quad q=Z_0+\kappa\lambda,\quad
   \nu K=w+q,\quad\nu T=w-\nu(GQ),\quad
             \nu(GQ)=Y+(1+\gamma)\lambda .
$$
Let $\lambda_0=-1/2$. Then $\lambda_0<\lambda_b$ by
$w(\lambda_b)>0$. At and below $\lambda_0$ we have $q<0$,
$\nu(GQ)<0$, $\nu K<\nu T$.
We claim $b_*=v$ at $\lambda_0$.

First $b_*\le v$ there by the
[first comparison](a1-pure-overlap.md#weights), which only
uses these inequalities and $\deg V<n$ at this point.
If $b_*<v$, take the **last** earlier weight of equality using
$\deg V>\deg P$. At that earlier weight $\nu X>v$ and
$\nu D\ge v$ by the word and sphere. For the initial forms
at $v$ the sphere gives
$$
                        D_*^2=V_*(V_*+2P_*) .                \tag{3}
$$
The [degree argument](a1-pure-overlap.md#early) up to (7)
therefore applies unchanged. In detail $V_*+P_*$ has
no exponent below $A$ since $C$ has monomial initial form
of degree $2d$ and $KX$ has order at least $n$.
Then $\operatorname{ord}_0 P_*\ge A$ and the two factors
$V_*+P_*\pm D_*$ of $P_*^2$ give
$$
                  \deg V_*\le 2B-A<d .
$$
All least indices of $V$ at larger weights are now below $d$.

Put $E=b_*+w-v$. It is negative at $\lambda_0$.
Up to and including $\lambda_b$ we have $\nu(GQ)<0$.
Before $\lambda_b$ and while $E\le0$ we have
$\nu(TD)>b_*+w$. Otherwise $\nu D<b_*\le v$
would force $\nu X=\nu D$ and $KX$ would be strictly lowest.
At any first zero of $E$ strictly before $\lambda_b$,
$V$ would contribute below degree $d$, whereas $CP$ and
$KX$ have initial orders at least $2d-u>d$ and $n$.
Thus $E<0$ up to $\lambda_b$ from the left.
Immediately to its left $CP$ must match $KX$, giving
$$
  \nu X=b_*-q,\qquad
         \nu D=\nu X,\qquad i_D=i_X=i_P-p .                   \tag{4}
$$
Indeed $q>0$ near $\lambda_b$ since $\nu(MGZ)=0$ and
$\nu(GQ)<0$ there. The indices apply at irrational weights.

<a id="change"></a>

## 3. Following the higher of the two conjugates

Fix a square root $\mathrm i$ of $-1$ at 5 and put
$F_\pm=D\pm\mathrm i X$. Both are nonzero since $X,D$
are nonzero over $\mathbb Q$. Return to the last earlier
weight of equality $v=b_*$ used in (3).
Write $i=\operatorname{ord}_0 P_*$, $j_1=\operatorname{ord}_0 V_*$.
Then $j_1>i$, since immediately to the right $v>b_*$
and the slopes there are $j_1/d$ and $i/d$.
Hence the right side of (3) is nonzero, both $F_\pm$
reduce to $D_*$ at that weight, and
$$
          \operatorname{ord}_0 D_*=\frac{j_1+i}{2}\le B .
$$
For the last inequality we use the full bound
$\deg V_*\le 2B-i$ from the product of the two factors in
Section 2. Thus **both** $F_\pm$ have least indices at most
$B$ at every larger weight.

Now take an open piece immediately to the left of $\lambda_b$
where (4) holds. One of $F_\pm$ has the weight $b_*-q$
of $D$ and $X$, since their sum recovers $2D$.
Their product is $V(V+2P)$, of weight $v+b_*$ because
$v>b_*$. Thus the other has weight $v+q$.
Its index is $i_V+p\ge u+p>B$, a contradiction.
This proves $b_*=v$ at $\lambda_0$.

<a id="parity"></a>

## 4. Returning to the copies

At $\lambda_0$ equation (3) again holds, since $\nu K<0<\nu T$.
Let $-r_0=\operatorname{ord}_0 P_*$. The word below degree $n$
and the two-factor bound give
$$
        \operatorname{ord}_0 V_*=2d-r_0\le 2B+r_0,\qquad
                        0<d-B\le r_0\le u<d .
$$
Indeed the initial form of $C$ is $cS^{2d}$ with $c\ne0$,
and the lowest term of $V_*$ must cancel against $cS^{2d} P_*$
since $\deg V_*<n$. Here $2d-r_0>d>A$.
Thus all coefficients of $V_*$ are given by
$-cS^{2d}(P_*)_{<A}$, with the subscript denoting truncation.
After multiplication by $S^{r_0}$ the hypotheses of the
[two-copy lemma](a1-pure-copies.md#copies) hold, since
$B+r_0<2d$. In particular $P_*$ has terms at $-r_0,d-r_0$.
Their equal weights in a Laurent polynomial over $\mathbb Q$
make $d\,\nu(s)=\lambda_0-a$ integral, impossible at
$\lambda_0=-1/2$. This excludes (2).

<a id="end"></a>

## 5. The remaining values of $R$

With equality established, $R>0$ implies $Z_0>0$.
If $\lambda_b<0$, the [negative balanced weight](a1-pure-negative.md#odd)
gives $R=1$ or 2. Otherwise $Y<0$.
If $R\ge3$, the [parity test](a1-pure-norm.md#result)
requires even $e$, and then [the inert prime test](a1-pure-inert.md#result)
requires $R=1$. This proves (1).

The [finite checks](../checks/a1/pure_equality.py) cover
the coefficient and index inequalities, the reciprocal
factors, the reflected bilinear identity and the root counts.
