### Full-interval obstruction to upgrading a near-maximum by few changes

For triples there is an absolute $c>0$ and infinitely many lengths $N$ with the following property. Put $g=r_3(N)$. There is a free set $S\subset[0,N)$ with
$$
 1\le g-|S|\le g\exp(-c\sqrt{\log N}),\qquad
 |S\setminus B|\ge \frac{g^2}{100N}
 \quad\text{for every maximum free }B\subset[0,N).
$$
In particular $N^{1-o(1)}$ deletions can be necessary even when **all interval sites** are available for insertion. This is a distance bound for reaching exact rank. It does not exclude a cheaper strict improvement or show that the deletion count exceeds the size deficit.

**Lengths and cells.** Let $f(j)=\log(2^j/r_3(2^j))$. It is nondecreasing by subdivision and at most $C\sqrt j$ by the digit lower bound used in DS. Choose a small fixed $\epsilon>0$ and $l=\lfloor\epsilon\sqrt J\rfloor$. Partition the indices from $J$ to $2J$ into $\lfloor J/l\rfloor$ full steps of size $l$, ignoring the tail. One step ending at $j$ has $f(j)-f(j-l)\le\log(1.01)$ by averaging, since the average is at most $C\sqrt{2J}/\lfloor J/l\rfloor$. Put $M=2^j$, $w=2^{j-l}$, $D=M/w$ and $g=r_3(M)$. Then
$$
 r_3(w)\le1.01g/D.
$$
Take $N$ minimal with $r_3(N)=g$. Every maximum at $N$ contains zero since otherwise it translates inside length $N-1$. Partitioning $[0,N)$ into cells of length $w$ gives $N/M\ge 1/1.01-1/D$. In particular $N\ge0.98M$ eventually, and $D=\exp(\Theta(\sqrt{\log N}))$.

**Endpoint witnesses.** Take any maximum $A$ in length $N-3w$. It has size at least $g-3r_3(w)$ by subdivision. In the $D$ cells of length $w$ on $[0,M)$, padding by empty positions, call a cell good if it contains at least $g/(2D)$ members of $A$. At most $(0.01D+3.03)/0.51$ cells are bad by the upper bound on each cell. Hence at least $D/3$ indices $i$ have both cells $i$ and $2i+2$ good, since there are $D/2-O(1)$ possible indices and each bad cell rules out at most two.

For $x,y$ in these respective cells put $t=y-2x$. Then $1\le t\le3w$ and $y+t=2(x+t)$. There are at least $g^2/(12D)$ ordered pairs. For some $t$ at least $g^2/(36M)$ of them occur simultaneously. The translate $S=A+t$ fits and is free. Its pairs $(u,2u)$ from these witnesses form a graph of degree at most two since each site plays each role at most once. Every maximum contains zero and must therefore omit a vertex from each pair. This costs at least $g^2/(72M)\ge g^2/(100N)$ sites. The stated size estimate follows from $3r_3(w)\le3.03g/D$ and minimality of $N$.

The same proof gives at least $g/(24D)$ different such shifts with the weaker bound $g^2/(200N)$: discard shifts with fewer than $g^2/(72M)$ pairs and use at most $g$ pairs per remaining shift. These sets need not be pairwise far apart.

**Relevance to joining.** This rules out any uniform $O(N^{1-\eta})$ conversion bound for exact maxima under the displayed near-rank hypothesis, for fixed $\eta>0$. It does not obstruct a loss of order $o(g/\log\log N)$, since $g^2/N$ itself is below that scale by the triple density estimate in AY.4. The selected lengths arise from small density changes, with no B1 excess asserted.

[Finite check](../erdos142-binary-join/endpoint.py) · [Output](../erdos142-binary-join/endpoint.log) verifies the cell-to-endpoint conversion and the deletion bound against all maxima on 991 nonempty shift instances through length 28. The selection and asymptotic estimates are analytic.

