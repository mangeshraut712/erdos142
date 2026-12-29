### An extrapolation criterion for every fixed progression length

Let $r_k(N)=g>r_k(N-1)$, so every maximum contains zero. Fix integers $1\le T\le L<N$ and $P>0$. For one maximum $A$ count the pairs $(t,u)$ with $1\le t\le L$, $u>0$ integral and
$$
 ju-t\in A\cap[0,N-L)\quad(1\le j<k).
$$
Write $W$ for their count, $d=r_k(T)$ and $b$ for the largest number of shifts $h\in[1,T]$ of a single maximum whose clipped translate requires at least $P$ deletions to fit inside any maximum. Then
$$
 b\ge\min\left\{\lceil T/2\rceil,\,
 \frac{W-(k-1)P[L+(2L/T)r_k(L)]}{\lceil 2L/T\rceil g}\right\}.
$$

Indeed each site belongs to at most $(k-1)r_k(L)$ witnesses. For a fixed position $j$ and site $x$, the possible $u$ satisfy $1\le ju-x\le L$, hence run through at most $L$ consecutive integers. An adjacent position, chosen once for this $j$, must have value $x+u$ or $x-u$ in $A$, giving the rank bound. For fixed $t$ the degree is at most $k-1$ since $j,x$ determine $u$.

Suppose $b<\lceil T/2\rceil$. Starting from $A$, take a shift between $\lceil T/2\rceil$ and $T$ admitting repair with fewer than $P$ deletions. Use its length as a block of successive offsets, shortening the last block at $L$. After each nonfinal block repair to a maximum and repeat. There are at most $\lceil 2L/T\rceil$ blocks. Original witnesses survive clipping through offset $L$ unless previously deleted. Charge those lost to repairs at most $(2L/T)P(k-1)r_k(L)$ in total.

For offset $t$ in a block starting after offset $s$, try shift $t-s$ from that block's initial maximum. Every surviving witness at $t$ becomes $u,2u,\ldots,(k-1)u$. Each must lose a site in any repair because zero is compulsory. A cheap trial thus accounts for at most $(k-1)P$ witnesses by the fixed-offset degree bound. Each other trial accounts for at most $g$ by its first site, and there are at most $b$ such trials per block. Summing proves the inequality.

For example use the simultaneous scales of the full-interval proof below with $r_k$ throughout. The scale selection uses only subadditivity and the digit lower bound. Take $L=3w$, so $r_k(L)\le 3.03g/D$ and $T\ge g/D$. If $W\ge a g^2/D$ for fixed $0<a\le1$, take $P=a g^2/[100(k-1)M]$. The subtracted term is at most $21.18(k-1)Pw$, hence $b\ge aTg/(10M)$ using $\lceil 6w/T\rceil\le7w/T$.

Applying the penalization proof below with $\lambda=2d/P$ gives the same strict improvement conclusion for these lengths with overlap at most $(1-1/(k-1)+o(1))g$. Indeed at a fixed positive difference the sites split into runs of at most $k-1$ sites, each contributing one fewer adjacent pair than sites. The scale estimate $d\ll_k g^2/(MD)$ makes $\lambda\ll_{k,a}1/D$.

For $k\ge4$ the count hypothesis requires actual shorter progressions with prescribed extrapolation. The two-cell argument for triples supplies only pairs. This criterion alone gives neither that lower bound nor the upper bound in (259).
