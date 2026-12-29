### No bounded collective-saving search follows from separation alone

For every integer $s\ge2$ there is a triple-free source injective modulo an arbitrarily large prime $q$ on the full $m=2s$ odd heights $q,3q,\ldots,(2m-1)q$ for which the combined cost at cap $s$ equals $ms-s$. Every strict saving below $ms$ requires all heights uncapped and at least $2s(s-1)+1$ global pair purchases. This is an obstruction for general separated sets, with no maximality assertion.

**Realizing an arbitrary simple graph.** Label its vertices by distinct positive odd indices $u$ and use heights $uq$. For each edge $u<v$ assign a different integer $b$ from a finite triple-free set of nonnegative integers (powers of three suffice). Choose an odd prime $q>4(10\max b+4)$. Include four sites
$$
 x_i=10b+i+q c_i,\quad i=0,1,2,3,\qquad
 (c_0,c_1,c_2,c_3)=(0,0,u,2u+v).
$$
Choose the ambient interval large enough to avoid clipping in the doubled lift at every height. Residues are distinct. Any equation with defect divisible by $q$ gives exact equality of the second difference of the residues to zero by their range. Since the digit second difference has magnitude at most six, the three block indices have zero second difference, so are identical. Within a block only the consecutive triples of digits have zero second difference apart from constant triples. Their actual defects are $uq$ and $vq$. This proves freeness and shows that exactly the two intended supports occur per edge. Both occur physically since a positive defect puts the endpoints in the even row and the center in the odd row. The only shared pair within this block is $\{x_1,x_2\}$. No pair covers any support from another block.

If $S$ is the set of uncapped heights, the minimum bill with this choice is exactly
$$
 s(m-|S|)+|\{e:e\cap S\ne\varnothing\}|.
$$
Indeed each incident edge needs one payment in its own block and the shared pair suffices. For the complete graph on $2s$ vertices this equals $ms+|S|(2s-1-|S|)/2$. Only the full set saves anything. With all vertices uncapped the $2s(2s-1)$ supports must be paid individually except that a shared pair can discharge two. A strict saving therefore needs at least $2s(2s-1)-ms+1$ shared pairs. Buying exactly that many and paying the other supports locally suffices.

This construction allows arbitrarily large primes and arbitrarily small height-to-ambient-length ratios by padding the interval. It does not maintain extremal density or the B1 relation between size, length and cap. In particular it cannot rule out bounded savings for genuine optimizers.

**Separate finite search.** [Enumeration](../erdos142-binary-join/separated_saving.py) and [results](../erdos142-binary-join/separated_saving.log) found no collective-only strict saving below two full caps for the untrimmed, unclipped equation families of maxima at lengths 9 through 35, testing primes at least five with $3q<2n$ and injective residues. There were 70 eligible maximum and prime cases, 33 with both heights active. The test requires the local costs to reach both caps and no single pair plus optimal local completions to give a saving. Cap one cannot give a collective-only saving. This narrow search has no asymptotic implication.

[Construction check](../erdos142-binary-join/separated_clique.py) · [Output](../erdos142-binary-join/separated_clique.log) verify all modular supports and 5,456 choices of uncapped sets for caps two through six.
