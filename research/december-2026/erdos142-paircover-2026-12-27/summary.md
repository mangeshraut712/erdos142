## Can genuine optimizers support the rounds in (243)?

**Partial result.** [BB, (244)–(248)](ERDOS_142.md#bb-pair-covers-and-the-cost-of-stopping-the-rounds) gives a finite upper bound and an inverse statement. [BC, (249)–(252)](ERDOS_142.md#bc-what-optimality-alone-forces-for-three-terms) shows why the prescribed odd height matters. We follow the method described in BA of separating exact constraints from quantitative losses.

Let $s=\lceil\delta g/(16k)\rceil$ and let $\tau_h$ count the fewest source sites meeting every remaining mixed word at height $h$. A round chooses $s$ disjoint supports. If $I$ is the set of heights in any maximal collection of rounds with no repeated pair, then
$$
 \sum_{h\notin I}(\tau_h-k(s-1))_+
 \le \binom{k}{2}s|I|\big(2k(k-1)r_k(M)-1\big).
$$
Indeed at each unused height discard words containing an already used pair. The union of a maximal disjoint family of remaining words meets all of them and costs at most $k(s-1)$ sites. For discarded words add one endpoint per active used pair. Each such pair is active at most $2k(k-1)r_k(M)-1$ times outside the selected heights by BA.5.

Consequently if even one maximal collection stops at $o(M/r_k(M))$ rounds, then almost every good height has $\tau_h\le k(s-1)+o(s)$. Delete this cover from both rows. Counting the two source deletion allowances of $\delta g/8$ each and the clipping loss gives
$$
 2g-r_k(N)\le(5/8+o(1))\delta g,
$$
contradicting the B1 lower bound $2\delta g$. **Early termination is the unproved premise.** The bound in (244) can certify it using site prices at each height and pair prices shared by all heights.

For triples, even without B1, a genuine maximum $A$ forces $\gg M/r_3(M)$ rounds of $\lceil g/100\rceil$ disjoint triples with one fixed multiplier $j\in\{1,2\}$ and $|x+z-2y|=jh$ under BC.1's size conditions. Indeed after small deletions the two translates $Y_h,Y_h+h$ are disjoint in $[n]$. A cover of both defect families must cost at least $|Y_h|-g/2$, since deleting it from both rows leaves a free set. At least half the good heights therefore have the same multiplier with cover size at least $g/5$. Apply the preceding pair count. Only $j=1$ gives the prescribed odd lift. If odd rounds are scarce at sublinear demand, (252) forces at least $(1-o(1))g$ midpoint incidences in the two directions combined.

**Finite witness.** On $[15]=\{0,\ldots,14\}$ the set $\{0,1,3,4,9,10,12,13\}$ is maximum triple-free. At $N=30$ the following supports give actual mixed triples of $2A$ and $2A+h$ after clipping. Entries in a support are listed in numerical order, with no prescribed midpoint role.

| Odd height | First support | Second support |
|---|---|---|
| 3 | 1, 4, 10 | 0, 3, 9 |
| 5 | 0, 4, 13 | 1, 9, 12 |
| 7 | 9, 10, 13 | 3, 4, 12 |

All 18 pairs are distinct. The [enumeration](../erdos142-paircover-2026-12-27/check.py) verifies maximal size and the lifts. This example concerns the finite incidence requirements alone. It supplies no B1 sequence and no asymptotic upper bound.
