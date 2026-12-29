### A polynomial list of residue assignments fixed before seeing the optimizer

For the triple BF.3 instance below put $P=\lceil(m\log n)^{3/2}\rceil$. There is an explicit list of at most $O(P^{30})$ assignments including their periods, specified by $n,m$ alone. If the B1 failure assumptions hold, some entry supports integral simultaneous rounds of size at least
$$
 (7/288-o(1))\delta g=(7/6-o(1))s
$$
on **every** height. Here $s=\lceil\delta g/48\rceil$. This trades part of the path bound's surplus for a list of size $n^{o(1)}$ instead of enumerating exponentially many bit strings in the period. The list is independent of the source, the height modulus, and the chosen local matchings. The successful entry may depend on all of them.

**List.** For each prime power $P/16\le Q\le P$ use binary vectors of dimension $d$ with $2^d$ the smallest power of two strictly greater than $\sum_{i=0}^{29}\binom Qi$. Choose $Q$ vectors in order, each the lexicographically first vector not a sum of at most 29 distinct earlier vectors (including the empty sum). The count guarantees existence. Every collection of at most 30 vectors is linearly independent by considering its last member. For every binary seed of length $d$, assign each residue the dot product modulo two with its vector. A uniform seed makes any 30 distinct bits independent and fair. The list size follows by summing $O(Q^{29})$ over at most $P$ moduli.

**A local selection rule.** Use the compatible conflict graph on the previously fixed local matchings as constructed in the next section. Each vertex has at most two neighbors. A word and its neighbors together use at most five sources, with distinct sites along the sliding sequence by BF.1. Call a vertex good if all these different sites are distinct modulo $Q$. As in the path proof, choose one listed period for which at every height all but $o(v_h)$ vertices are good: the expected sum of bad fractions is $O(m\log n/P)=o(1)$ before restricting to $Q\ge P/16$, an event of probability bounded below. Drop bad vertices and keep the induced graph.

Give each remaining vertex an independent continuous uniform priority, independent of the seed. Admit a vertex when its three required bits occur and its priority is least among itself and its surviving neighbors. This produces a pair-disjoint selection, since every surviving conflict is an edge. Conditional on its own survival, each neighbor needs exactly one additional bit. If there are two neighbors these fresh bits are distinct. Thus with $d'\in\{0,1,2\}$ neighbors its admission probability is
$$
 \frac18\,\mathbb E\frac{1}{1+\mathrm{Bin}(d',1/2)}
 \in\{1/8,3/32,7/96\}.
$$
The priorities only witness existence of a packing. They are not required as part of an assignment.

**Why 30 bits of independence suffice.** Fix a height, with $t=(1-o(1))v_h$ remaining vertices. Write $X$ for the admission count. Each indicator uses at most five residue bits and three priorities. Connect indicators using a common variable, and count each indicator itself in its closed neighborhood. The maximum closed neighborhood size is
$$
 D=O(1+mg Q^{-1+o(1)}).
$$
Indeed a residue has at most $gQ^{-1+o(1)}$ source sites by the product estimate below, each site belongs to at most $m$ selected local words, and each word influences at most three indicators. A priority also influences at most three.

Expand $\mathbb E(X-\mathbb E X)^6$ over ordered six-tuples. In any term all involved bits are jointly independent since there are at most 30 of them. A position sharing no variable with any other position thus gives zero by centering. Otherwise the graph on the six positions has at most three connected components. For each possible spanning forest with $c\le3$ components there are at most $t^c D^{6-c}$ choices, by choosing roots and then children. One may take $D\le t$. All terms have magnitude at most one, so the moment is $O(t^3D^3)$. Since $t\gg\delta g$, $D/t\le m^{-1/2+o(1)}$ by the stated period range and BF.3 growth. The probability of a deviation above $t/\log\log n$ at any of the $m$ heights is therefore at most $m^{-1/2+o(1)}$. The local bound $v_h\ge(1-o(1))\delta g/3$ proves the claim.

[Marginal calculation](../erdos142-binary-join/seeds.py) · [Output](../erdos142-binary-join/seeds.log) checks the three conditional averages. [Six-tuple illustration](../erdos142-binary-join/moment.py) · [Output](../erdos142-binary-join/moment.log) counts the surviving component patterns on short paths only. The proof above handles arbitrary variable-sharing graphs. No bound excluding all successful entries for a genuine optimizer is established.
