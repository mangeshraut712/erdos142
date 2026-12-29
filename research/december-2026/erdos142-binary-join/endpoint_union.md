### Exact endpoint accounting and a penalty for repeated sites

Use $S,V,\tau$ from the midpoint calculation below. Let $k\ge4$ and take a prime $k/2<p\le k$. Group maximal physical runs of length at least $k$ by height and by $v=\nu_p(D)$ for physical stride $D$. Let $X$ be the sum of the sizes of the site unions in these groups. Put $J=\sum_R |R|-X$, counting repeated incidences in the groups. Write $\mu=2S/k$ and $\beta=1+\mu-\lceil\mu\rceil$, so $0<\beta\le1$. Then
$$
 2V\ge\mu X+\beta J,\qquad
 \tau\le X/p\le\frac{k}{pS}\left(V-\frac{\beta J}{2}\right).
$$
For $k$ a power of two one can instead use one group per height and replace $p$ in the denominator by $k$, since all physical strides are odd. Thus for prime lengths and powers of two the coefficient of $V$ is exactly $1/S$, sharp by the single-word example below. The prime case $k=3$ follows separately from $\tau\le V$. For other lengths this removes the loss from rounding the endpoint degree down to its minimum, but the ratio $k/p$ remains.

**Proof.** All triples from a group have physical stride $aD$ with $a$ odd and $2a<k$, hence valuation $v$. Distinct groups have disjoint triples. Within each group insert runs in decreasing order of stride. Equal-stride runs are disjoint. Consider a run of length $L\ge k$ and number its sites from zero. Let $b_i$ be the number of eligible triples in the run with outer endpoint $i$. Each fits in a length-$k$ window. With $A=|I|$,
$$
 b_i=\min(A,\lfloor(i+2)/4\rfloor)+
     \min(A,\lfloor(L+1-i)/4\rfloor),\qquad
 \sum_i b_i=2S+2A(L-k)\ge\mu L .
$$
We need $\sum_i\min(b_i,\lceil\mu\rceil)\ge\mu L$. Before truncation the floor sums differ by at most one, so clipping at $\lceil\mu\rceil$ preserves the required lower bound on their average. If $k\le4A$ then $\mu=2A(k-2A)/k\le A$ and truncation cannot affect this clipped sum.

For $k=4A+1,4A+2$ the ceiling is $A+1$. At $L=k$ no truncation is needed. For $L\ge4A+3$ the four extreme sites $0,1,L-2,L-1$ have degree $A$. Every interior site has both summands positive, so truncation there cannot reduce the clipped sum. At $L=4A+3$ the sites with $i\bmod4$ equal to $0,2,3$ have untruncated degree $A+1$, giving at least $2A+1$ interior sites of that degree (the indices $2,3,4,\ldots,4A$ excluding residue one). The same lower count persists at $L=4A+4$ by monotonicity. This suffices since $(4A+4)A/(2A+1)\le2A+1$ and $\mu-A\le A/(2A+1)$. For $L\ge4A+5$ every interior site reaches the ceiling and $L-4\ge L/2$. Finally at $L=4A+2$ the untruncated floor sums are already at most $A+1$ and no truncation occurs.

At a new site all $b_i$ endpoint incidences are new. At a previously used site at least one is new, since a gap-one triple with this endpoint exists for $k\ge4$ and its step $D$ is smaller than every step of triples previously seen there. Replacing the clipped degree by one at an old site costs at most $\lceil\mu\rceil-1=\mu-\beta$. Thus with $j$ old sites the increment in twice the triple count is at least $\mu(L-j)+\beta j$. Sum and apply the digit deletion below. In the power-of-two case each window visits all residues modulo $k$.

[Increment checks](../erdos142-binary-join/endpoint_union.py) · [Output](../erdos142-binary-join/endpoint_union.log) test 198 families with 81,711 repeated site incidences. At B1 this forces $V\ge (1-o_n(1))p\mu M\delta g+\beta J/2$. It does not give the needed upper bound for genuine optimizers.

