# DD and A1. Eliminating shared factors from the count

<a id="result"></a>

## 1. A denominator bound

Let $M=m_1+m_2+m_3$. Among lifts in **both** branches,
the number of denominator triples and the number of pairs
of a denominator triple and a primitive numerator direction
are each at most
$$
                   \boxed{\quad 10^{4M/7+o(M)} .\quad}         \tag{1}
$$
For the latter we use [separation](word-separation.md#result).
The proof for denominators uses the integral radius and
word divisibility after
[factoring the denominators](word-spacing.md#denominators).
In one of the counts below, **two of the three shared
factors can be omitted simultaneously**.
For the stronger exponent $1/2$ see [the plane count](word-denominator-planes.md#result).
For a bound including all numerator multiples see
[the gap divisors](word-gap-divisors.md#result).

We use the [grouping and notation](word-gap-count.md#basic)
of the gap bound, including the convention of suppressing
$O(1)$ in log sizes and $o(M)$ in log counts. In particular
$D$ is the base-ten log count of pairs in the group and
$$
 \begin{gathered}
    b_s=C B_s u_s v_d v_e,\qquad
    A_s=Y_s B_s,\quad Y=(10^{m_2+m_3},10^{m_3},1),\\
    \beta'=\beta/C=\sum_s A_s u_s v_d v_e
                           =\rho u_1u_2u_3,\quad
                 \{s,d,e\}=\{1,2,3\},\\
    U_s=\log u_s,\quad V_s=\log v_s,\quad
    u=\sum U_s,\quad v=\sum V_s,\quad
    \sigma_s=\log B_s,\quad \sigma=\sum\sigma_s,\quad c=\log C,\\
    M=3c+\sigma+u+2v,\qquad \rho_0=\log\rho=2c+\sigma+2v .
 \end{gathered}                                                \tag{2}
$$
All six $u_s,v_s$ are pairwise coprime and prime to 10.
Each $A_s$ is supported on 2 and 5. Also $\rho$ is coprime
to every $v_s$, by reducing (2) at any prime dividing $v_s$.
The three $B_s$ take only polynomially many values.

<a id="two"></a>

## 2. Fixing two private parts

For each index $s$,
$$
     D\le c+v-V_s+\max(V_s,U_d+U_e) .                         \tag{3}
$$
Choose $C,v_d,v_e,u_d,u_e$. Then $u_s$ divides the positive
integer $A_d u_d v_e+A_e u_e v_d$, so has only divisor choices.
Now
$$
           v_s(A_d u_d v_e+A_e u_e v_d)
                     \equiv -A_s u_s v_d v_e\pmod{u_d u_e}.
$$
The coefficient of $v_s$ is a unit at every prime in the
modulus. Thus there are $O(1+10^{V_s-U_d-U_e})$ choices of
$v_s$, proving (3).

<a id="one"></a>

## 3. Fixing one private part and its opposite shared part

We claim, again for each $s$,
$$
                       D\le c+U_s+V_s+\rho_0 .                \tag{4}
$$
Choose $C,u_s,v_s,\rho$ and write
$$
  (x,y,z)=(u_s,u_d,u_e),\qquad (l,b,r)=(v_s,v_d,v_e).
$$
Define the positive integer
$$
            Q=\frac{A_s b x+A_d l y}{z}.
$$
It is integral by (2) and coprimality of $r,z$. Also
$$
                 Qr=\rho xy-A_e l b .
$$
Eliminating $y$ gives
$$
                 Q(\rho x z-A_d l r)
                       =b(A_s\rho x^2+A_d A_e l^2).
$$
Since $Qz$ is a unit at every prime in $b$, we get
$$
            Q\mid A_s\rho x^2+A_d A_e l^2 .                  \tag{5}
$$
Thus the chosen data determine $Q$ up to divisor choices.

Write $\rho^\circ$ for the part of $\rho$ prime to 10.
In $Qr+A_e l b\equiv0\bmod{\rho^\circ}$ the coefficient
of $b$ is a unit. Hence for any two choices
$(b,r),(b',r')$ the cross difference $br'-b'r$ is divisible by
$\rho^\circ$. We have
$$
                         \log\rho^\circ\ge 2c+2v .           \tag{6}
$$
Indeed the decimal part of $\rho$ divides
$B=\operatorname{lcm}(B_1,B_2,B_3)$. For $\pi=2,5$,
if $\pi\nmid B_3$ then $\beta'$ is a unit at $\pi$.
Otherwise $\alpha'=X\cdot a'$ is a unit there by reduction
of the third fraction, and the
[integral radius](word-gap-count.md#gap)
$H=B v_1v_2v_3\alpha'/\rho$ proves the divisibility.
Now use (2) and $\log B\le\sigma$.

In fact $V_d+V_e\le v$, so if $c+v$ is sufficiently large
then the cross difference must be zero. The pairs are
coprime, hence identical. If $c+v$ is bounded there are
only boundedly many pairs anyway. Equivalently the spacing
of the ratios gives $O(1+10^{V_d+V_e}/\rho^\circ)$ choices.
Once $b,r$ are known, $y,z$ follow from the two equations
for $Q$. This proves (4).

<a id="sum"></a>

## 4. Averaging

If any $V_s\ge U_d+U_e$, (3) gives
$D\le c+v\le M/2$. Otherwise summing (3) and then summing
(4) give respectively
$$
 \begin{aligned}
    3D&\le3c+2v+2u=2M-3c-2\sigma-2v,\\
    3D&\le3c+u+v+3\rho_0=M+6c+2\sigma+5v .
 \end{aligned}
$$
Take five copies of the first and two of the second to get
$21D\le12M-3c-6\sigma$. This proves (1) after summing over
the polynomially many groups.


<a id="decimal"></a>

## 5. Decimal factors in the two quotient counts

For the count with multiples we need two refinements.
In (4) we may subtract $\sigma_3-\sigma_1$ on the right.
Indeed
$$
             \log(\rho/\rho^\circ)\ge\sigma_3-\sigma_1 .       \tag{7}
$$
To see this take $\pi=2,5$ with
$v_\pi(B_3)>v_\pi(B_1)$. If $B_2,B_3$ have different
depths, the unique maximum yields
$v_\pi(\beta')\ge\max_s v_\pi(B_s)$ by [C04](common.md#c04).
If they tie, $\pi=2$ is impossible. Exactly two $Z_s$ in
[the integral sphere](word-gap-count.md#gap) would be odd.
For a tie at 5 the last two terms of $\beta'$ both have
depth at least $v_5(B_3)$ and so does the first, since
$m_2+m_3\ge2v_5(B_3)\log_{10}5$. This proves (7) by (2).
One may therefore enumerate just $\rho^\circ$, choosing
the decimal part at polynomial cost.

In [the bound $\mathsf Q$](word-gap-count.md#basic), the
positive integer being enumerated is
$$
                   \frac{A_2 u_2 v_3+A_3 u_3 v_2}{u_1}.
$$
It is divisible by $\gcd(10^{m_3},B_3)$ since $u_1$ is
prime to 10. If $B_3$ divides $10^{m_3}$, the log saving
is $\sigma_3$. Otherwise a single prime gives a saving
at least $m_3\log_{10}2>3m_3/10$. Thus
$$
          D\le M-c-\sigma_1-2U_1-\min(\sigma_3,3m_3/10).        \tag{8}
$$
