# A gap for a divisor of a short binomial in characteristic two

<a id="result"></a>

## 1. Statement

Work in $\mathbb F_2[S]$. Let $P(0)=1$, $\deg P=k<N$.
If
$$
             S^N+P\mid1+S^L,\qquad
             0<L<8N-k,\qquad 9k<2N ,
$$
then either $P=1$ and $N\mid L$, or
$$
                P=1+S^k,\qquad N=5k,\qquad L=21k .            \tag{1}
$$
This is used at the [second DD crossing](dd-moving-gap.md#two).
The bound on $L$ includes the contribution to the first
denominator from its quotient by the common divisor.

### Conventions

The odd part of a polynomial is the sum of its odd-degree
terms. A polynomial with zero odd part is a square here.
A product of two polynomials each supported on a single
parity uses the sum of those parities.

Suppose $k>0$. Except for (1) we will show $N,L$ are
even and $P$ is a square. Taking square roots of the
divisibility gives the same conditions at half the degrees.
This proves the assertion by descent since (1) is preserved
under squaring. For $P=1$ just reduce $L$ modulo $N$.

Set $a=\lceil L/N\rceil$, $r=aN-L$. Since $k>0$ we must
have $L>N$. Thus $2\le a\le8$ and $0\le r<N$.
Reduction modulo $S^N+P$ gives
$$
                   P^a+S^r=(S^N+P)B .                        \tag{2}
$$
The left side is nonzero by the constant term for $r>0$,
and by the degree of $P$ otherwise. Since $r<N$, we have
$ak\ge N$ and $\deg B=ak-N$. Thus $a\ge5$. In particular
$$
                           \deg(PB)<N .                       \tag{3}
$$

<a id="even"></a>

## 2. Even $a$

In (2) the part of degree at least $N$ has only even
exponents. By (3) this is $S^N B$, so $B$ has only
indices of the parity of $N$.

If $r$ is even the entire left side is a square, as is
$PB$. Since $P(0)=1$, this forces $N$ even and $P$ a
square. Thus $L$ is even as well.

If $r$ is odd, $B(0)=1$, so $N$ is even and $B$ a square.
The odd part of $PB$ equals $S^r$, hence $B=1$ and the
odd part of $P$ is $S^r$. In particular $r\le k$.
For $a=8$ this already contradicts $L<8N-k$. Thus $a=6$
and $P^6=S^N+P+S^r$. Let $i<k$ be the next largest index
in $P$. In $P^6=P^4P^2$ the next largest index is
$4k+2i>k$, impossible.

<a id="odd"></a>

## 3. Odd $a$

Here $a=5$ or $7$, so $\deg(P^2 B)=(a+2)k-N<N$.
First suppose $r+k<N$. Multiplying (2) by $P$ gives
$$
                  P^{a+1}+S^rP=S^N P B+P^2 B .
$$
Its terms of degree at least $N$ give the square $S^N P B$.
In lower degrees the odd part of $S^rP$ equals $P^2$ times
the odd part of $B$. If nonzero the latter odd part would
have order at least $r$ since $P(0)=1$, but degree at most
$r-k$ since $\deg(S^rP)=r+k$. Thus $B$ is a square.
It follows that $S^N P$ is a square, so $N$ is even
and $P$ is a square. The vanishing odd part of $S^rP$
gives even $r$, as needed.

Finally suppose $r+k\ge N$ and put $t=N-r$, so
$1\le t\le k$. Substitution using $L=(a-1)N+t$ gives
$$
                   1+S^t P^{a-1}=(S^N+P)C .
$$
We have $C(0)=1$ and $\deg(PC)=t+ak-N<N$.
Thus all indices in $S^N C$ have parity $t$. Consequently
$C$ is a square and $N\equiv t\bmod2$. For even $t$,
$PC$ is a square as well, giving the desired conclusion.
For odd $t$ the even part of $PC$ must be 1, so $C=1$.
For $a=7$ the second largest index in $S^tP^6$ is at
least $t+4k>k$ as in Section 2, impossible in $S^N+P+1$.
For $a=5$ we instead have
$$
           S^tP^4=S^N+P+1,\qquad N=t+4k .
$$
Since $9k<2N$, we get $t>k/2$. The lowest positive
index in $P$ is $t$. Hence its second positive index
if present would have to be $5t>k$. We conclude that
$P=1+S^k$ and $t=k$, giving (1).

The exception occurs. With $N=5k$ the identity
$$
          1+S^k(1+S^k)^4=1+S^k+S^{5k}
$$
gives the divisibility for $L=21k$ by reducing $S^{5k}$
modulo the right side.
