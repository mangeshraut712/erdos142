### Unique maximum rows can lose an arbitrarily large factor as k varies

Let $a\ge2$, $k>2a$ and $\gcd(k,(2a)!)=1$. Put $n=ak-1$ and $N=2n$, with zero-based sites. Each parity row has a unique maximum free set in source coordinates. If $P$ is the union of these two physical maxima, then
$$
 g=r_k(n)=n-a+1,\qquad r_k(N)=2g-1,\qquad \tau(P)=a.
$$
Here $\tau(P)$ counts physical deletions needed for freeness. More precisely for every integer $j\ge0$,
$$
 \max\{|F|:F\subset[0,N),\ F\text{ free},\ |F\setminus P|\le j\}
 =2g-a+\min(j,a-1).
$$
Thus any globally maximum join requires at least $a-1$ insertions outside the unique pair. One can attain it keeping one row maximum and the other only one site below rank. This distinguishes a small cardinality deficit from a small number of site changes.

**Proof.** In an interval of length $ak-1$ at least $a-1$ holes are needed to hit consecutive $k$-blocks. With exactly that many holes the $a$ occupied runs must all have length $k-1$, forcing the holes $jk-1$ for $1\le j<a$. These form the entire residue class $-1\bmod k$ in the interval. Every possible progression stride is at most $2a$ even in the larger interval, since $(2ak-3)/(k-1)<2a+1$. Each such stride is a unit modulo $k$, so the holes suffice. This proves uniqueness.

At length $2ak-2$ the consecutive blocks require at least $2a-1$ holes. The set
$$
 H=\{jk-2:1\le j<2a\}
$$
attains this by the same residue argument. The holes of $P$ are $2ik-2,2ik-1$ for $1\le i<a$. Thus $P$ contains the $a$ disjoint consecutive progressions starting at $2ik$ for $0\le i<a$. Every free $F$ must lose at least $a$ members of $P$. Conversely deleting the $a$ sites of $H\cap P$ leaves a subset of the free complement of $H$. One can then restore any number up to $a-1$ of the missing sites $2ik-1$. This proves the formula. All restored sites are odd and all the new holes in $P$ are odd because $k$ is odd. Taking primes $k>2a$ allows unbounded $a$. For fixed $k$ the permitted $a$ are bounded, so this does not disprove the desired fixed-length asymptotic.

**Two finite distinctions at fixed length.** With $k=3,n=10$, the following ordered pairs of source rows both minimize crossings among all pairs of maxima. The first needs two deletions and the second one, although each contains exactly two physical progressions.
$$
 (\{0,5,6,8,9\},\{0,1,3,7,9\}),\qquad
 (\{0,3,4,7,9\},\{0,2,6,8,9\}).
$$
Thus the fixed-pair profiles coincide through penalty $1/2$ even among genuine minimizing pairs. At $k=5,n=12$ there are four maximum rows of size ten. The minimum crossing count is four and every minimizing pair requires four deletions. A pair with nine crossings requires only three deletions, attaining the global rank seventeen. In source coordinates take the complements in $[0,12)$ of $\{4,7\}$ and $\{4,9\}$. Thus even optimizing the tie rule among crossing-count minimizers can fail.

[Family check](../erdos142-binary-join/rigid_rows.py) · [Output](../erdos142-binary-join/rigid_rows.log) checks 554 parameter pairs. [Maximum-row search](../erdos142-binary-join/row_switch.py) · [Output](../erdos142-binary-join/row_switch.log) enumerates free rows by branching on the next site, pruning only when the remaining sites cannot tie the best size. It computes deletion numbers by branching on the members of an uncovered progression. Row masks in the log place source bit $i$ at physical bit $2i$ before the odd shift.

