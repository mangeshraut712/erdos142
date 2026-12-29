### Full lists of odd multiples for the duplicated block

Use the dyadic loss hypothesis, $a,w,t$ and maximum $A$ of the cut argument below. Let $m\ge1$ be integral and suppose
$$
 \frac{m g L^3\log n}{n}=o(1).
$$
For triples the quantitative density bound in BF.3 permits $m=\lceil\exp(L^\gamma)\rceil$ for each fixed $\gamma>1$. For other fixed $k$ this is a conditional scale statement. Write $K=\binom k2$, $D=K(K-1)$. For some prime $q$ there are $m$ consecutive odd multiples of $q$ in $[a,a+w]$ with at least
$$
 \left\lfloor\frac{\Delta}{6k(D+1)}\right\rfloor
$$
cut witnesses per height on the same maximum, disjoint in source sites within each height and without any repeated unordered pair across the list.

**Separation.** Set $Q=\lfloor w/(4m)\rfloor$. Since $g=n^{1-o(1)}$, the hypothesis implies $Q=n^{1-o(1)}$. For a prime $Q\le q\le2Q$ delete one site per colliding pair of residues of $A$, taking the union of the deletions. Each nonzero difference has at most one such prime divisor for large $n$ since $Q^2>t$. As $|A|\le2g$, the prime number theorem bounds average deletions by
$$
 O(g^2\log Q/Q)=o(g/L)=o(\Delta).
$$
Choose a prime attaining this bound. Since $2mq\le w$, the first $m$ odd multiples at or above $a$ fit. The cut construction loses at most twice the deletion count at each height, using the original heaviest block.

**One change of step.** For a crossing progression in increasing physical order, its source sequence modulo $q$ is affine since $q\mid h$. Its step cannot vanish modulo $q$ since injectivity would force all source entries equal, whereas one source site has at most two physical copies. Hence all $k$ entries are distinct for $q>k$. A maximal matching in source sites covers every physical progression by removing at most $2k$ copies per member. Thus each height admits at least $(3/7-o(1))\Delta/(2k)$ disjoint witnesses. Keep $b=\lfloor\Delta/(5k)\rfloor$ of them.

Fix an unordered source pair. Orient the sequence so the numerically smaller member comes first. Reversal negates and reverses the steps and preserves their range. For each of the $K$ choices of two positions, affine interpolation modulo $q$ determines all residues and thus all source sites. The original steps are all the physical step except one smaller by $h$, so their range is exactly $h$. Consequently this pair can occur at at most $K$ heights.

**Simultaneous selection.** Join retained witnesses sharing a pair. With the position count just proved use $D=K(K-1)$ as the maximum degree. The independent priority selection of (613) gives mean at least $b/(D+1)$ per height and variance at most $b(1+D^2)$ since only vertices at distance at most two can have dependent decisions. Chebyshev and a union bound give failure probability $O_k(m/b)=o(1)$ at the displayed target. This proves the assertion with this degree bound.

The list starts near half the original length. These are one-transition source sequences. For $k>3$ they need not be the alternating words of the doubled lift in (259).
