# DD and A1. Counting denominators by planes through the origin

<a id="result"></a>

## 1. The half exponent

Set $M=m_1+m_2+m_3$. In the two branches $s_2+s_3\ge1$,
the number of denominator triples admitting a lift and the number
of pairs $(b,[a_1:a_2:a_3])$ of denominators and primitive
numerator directions both satisfy the unconditional bound
$$
                         \boxed{10^{M/2+o(M)}} .                \tag{1}
$$
The earlier [quotient bound](word-quotient-count.md#result) had
exponent $4/7$. We count the denominators directly. The second
conclusion then follows from [separation](word-separation.md#result)
and the polynomial number of length profiles by [C11](common.md#c11).
Neither argument bounds $M$. See [the gap divisors](word-gap-divisors.md#result)
for the count with multiples and [the small checks](../checks/word/denominator_planes.py)
for examples of covering and factor recovery.

Use the [factorization](word-spacing.md#denominators)
$$
 \begin{gathered}
 b_i=C B_i u_i v_j v_k,\qquad
 A_i=Y_i B_i,\quad Y=(10^{m_2+m_3},10^{m_3},1),\\
 \sum_i A_i u_i v_j v_k=\rho u_1u_2u_3,\qquad
          \rho\in\mathbb Z_{>0},\quad\{i,j,k\}=\{1,2,3\}.
 \end{gathered}                                                 \tag{2}
$$
Here $C$ is the common gcd, the $B_i$ have prime factors only
in $\{2,5\}$, and the six private and shared factors $u_i,v_i$
are pairwise coprime and prime to 10. Use base-ten logarithms
$$
 c=\log C,\quad \sigma_i=\log B_i,\quad
 U_i=\log u_i,\quad V_i=\log v_i,\quad
 \sigma=\sum\sigma_i,\quad u=\sum U_i,\quad v=\sum V_i .
$$
Thus $M=3c+\sigma+u+2v+O(1)$. Fix the lengths and $B_i$ and
group the remaining log sizes in unit intervals. There are only
polynomially many groups. Write $D$ for the log count within one
group, suppressing $O(1)$ in sizes and $o(M)$ in counts, including
divisor choices on positive integers of size $10^{O(M)}$.

We prove the sharper group bound
$$
                      D\le (M-c-\sigma)/2 .                    \tag{3}
$$

<a id="cover"></a>

## 2. Covering a box by homogeneous planes

For $W_i\ge1$ let $T=10\sqrt{W_1W_2W_3}$. All integer points in
$|d_i|\le W_i$ lie on $O(T)$ planes through the origin with
nonzero integral normals of size $O(T)$.

In fact the symmetric box with half-widths $T/W_i$ contains at
least $T^3/(W_1W_2W_3)=100T$ integer vectors. Shrink the box by
successive factors of two, retaining the last box $\mathcal B$
with more than $6T+1$ such vectors. For each $d$ as above, the
integers $n\cdot d$ for $n\in\mathcal B\cap\mathbb Z^3$ lie in
$[-3T,3T]$. Thus some nonzero difference of two vectors in this
list is normal to $d$. All differences lie in $2\mathcal B$,
which contains only $O(T)$ integer vectors. Indeed it can be
covered by $8^3$ smaller boxes whose internal differences lie
in $\frac12\mathcal B$, with at most $6T+1$ such differences
per box by comparison with one fixed vector in it.

<a id="planes"></a>

## 3. Recovering factors on a plane

If some $V_i\ge U_j+U_k$, the
[two private factors bound](word-quotient-count.md#two)
already gives $D\le c+v\le (M-c-\sigma)/2$. In detail, choose
$C,u_j,u_k,v_j,v_k$. By (2) we have
$u_i\mid A_j u_j v_k+A_k u_k v_j$. This sum is a unit at every
prime of $u_j u_k$. Thus after divisor choices for $u_i$,
(2) determines $v_i$ modulo $u_j u_k$. Counting the progression
gives the claimed bound.

Otherwise $V_i\le U_j+U_k$ for each $i$. Keep $C$ fixed and put
$$
 d_i=u_i v_j v_k,\qquad A\cdot d=\rho u_1u_2u_3 .
$$
Take one of the planes $P\cdot d=0$ of Section 2, with
$W_i=10^{m_i}/(C B_i)$. We have the divisibilities
$$
       \boxed{\quad v_i\mid P_i,\qquad
           u_i\mid A_j P_k-A_k P_j .\quad}                    \tag{4}
$$
Indeed $v_i$ divides both $d_j,d_k$ and is coprime to $d_i$.
Modulo $u_i$ both linear forms vanish, as does $d_i$.
Since $d_j,d_k$ are units there, elimination gives (4).

If all $P_i$ are nonzero, choose the three $v_i$ as divisors.
At most one of the three minors in (4) vanishes. Otherwise
$P$ is proportional to the strictly positive $A$, impossible
at a positive point of the plane. Choose at least two of the
$u_i$ as divisors. The plane determines the last one.

If $P_i=0$, positivity requires the two remaining coefficients
to be nonzero. All three minors in (4) are then nonzero.
This determines the $u_s,v_j,v_k$ up to divisor choices.
As above, $v_i$ is fixed modulo $u_j u_k$. There are now
only $O(1)$ choices because $V_i\le U_j+U_k$. This also
covers modulus one.

<a id="sum"></a>

## 4. Summation

Each plane thus contributes $10^{o(M)}$ choices since every
nonzero integer used in (4) has size $10^{O(M)}$. The log cost
of choosing $C$ and then a plane is at most
$$
        c+\tfrac12\log(W_1W_2W_3)
           =c+\tfrac12(M-3c-\sigma)=(M-c-\sigma)/2 .
$$
This proves (3) and hence (1).

<a id="ends"></a>

## 5. A second quotient for the count with multiples

For later use we record an independent refinement in some groups,
$$
                 D\le M-c-\sigma_i-2U_i\qquad(i=1,3).         \tag{5}
$$
For $i=1$ this is [the suffix count](word-gap-count.md#basic).
For $i=3$ choose $C,v_1,v_2,v_3$ and
$$
                Q=\frac{10^{m_2} B_1 u_1 v_2+B_2 u_2 v_1}{u_3}.
$$
This quotient is a positive integer by (2), since $u_3$ is
coprime to $10v_3$. Its log is at most $m_1+m_2-c-V_3-U_3$.
The identity
$$
                  10^{m_3} v_3 Q+B_3 v_1 v_2=\rho u_1u_2
$$
determines $u_1,u_2$ up to divisor choices, then $Q$ determines
$u_3$. Adding $c+v$ to the cost of $Q$ proves (5).
