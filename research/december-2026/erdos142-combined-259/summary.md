## The combined cost in (259)

**Partial result.** [BF](ERDOS_142.md#bf-eliminating-internal-words-with-one-common-deletion) removes all internal words for a large family of heights. [BG](ERDOS_142.md#bg-simultaneous-saturation-on-a-whole-arithmetic-progression) strengthens the necessary packing. [BH](ERDOS_142.md#bh-the-exact-saving-from-sharing-deletions) computes exactly how much two separate covers can save by sharing sites and pairs. We use the research plan’s separation of finite identities, external estimates and the asymptotic claim.

**One common deletion.** Put $L=\log\log N$, $n=\lceil N/2\rceil$, $g=r_k(n)$ and $s=\lceil\delta g/(16k)\rceil$. Under AG.2, or the triple estimate in AY.4, fix $m=\lceil\exp(L^\gamma)\rceil$ for sufficiently large fixed $\gamma$ and $Q=\lfloor n/(4mL^{1+\zeta})\rfloor$. For any maximum free $A\subseteq[n]$ we can choose an odd $q\in[Q,2Q)$ coprime to $(k-1)!$ and delete $o(\delta g)$ sites so that the survivors have distinct residues modulo $q$. Indeed, averaging over such $q$, at most $O_k(g^2n/Q^2)$ sites participate in collisions, by counting the possible quotients $|x-z|/q$. The strengthened deletion (265) also enforces (240).

At heights $q,3q,\ldots,(2m-1)q$ only crossing words survive. Fix two sites and orient a word to put the first chosen site before the second. Their index distance fixes the modular step. For distance at least two, three consecutive sites between them are fixed by injectivity and determine the height. For distance one, extension to the left or right gives at most two heights. **A pair can therefore occur at at most $k$ heights.**

Write $\tau_h$ for the minimum site cover at height $h$ and $U_s$ for the minimum combined left side of (259). Replace each paid pair by an endpoint at each height where it occurs. With $\epsilon=1$ and $D=k$ the target is $U_s<ms$, and
$$
 \sum_h\min(s,\tau_h/k)\ \le U_s\le\ \sum_h\min(s,\tau_h).
$$
If any $\tau_h<ks$, we can additionally delete that cover from the common source within the budget, making one height empty and proving the strict bound on the resulting instance. Conversely $U_s<ms$ already forces some $\tau_h<ks$ on the tested source. Under the B1 gap, however, deletion from both rows gives $\tau_h\ge(1-o(1))\delta g$ and hence $U_s=ms$. This is a necessary consequence of the assumed failure. To reach a contradiction we still need an independent upper estimate on the realized crossing words.

**Stronger packing requirement.** On a suitable subprogression of $\lfloor m^{1/4}\rfloor$ heights a hypothetical B1 exception has $s$ disjoint words at **every height**, without reusing a pair anywhere. Starting from $2s$ words per height, count conflicts by (266). A random subprogression from the family in BG.1 has only $o(s)$ conflicts in expectation. Remove one word per conflict on a suitable choice.

**When both kinds of words occur.** At fixed retained heights $J$, let $b_I,b_X$ be the costs of covering the internal and crossing words separately. Let $e_I(T),e_X(T)$ be the additional costs of requiring both covers to include the same set $T$ of shared resources, each charged in full on both sides. Taking unions and then intersections gives the exact identity
$$
 B(J)=b_I+b_X-\max_T(|T|-e_I(T)-e_X(T)).
$$
A maximum triple-free set on 19 sites, $\{0,1,4,5,11,12,15,16\}$, has separate costs four and five at heights $3,9,15$ in $[38]$. The combined optimum is eight. Fixing either side at its separate minimum costs nine. At **test demand three**, only all three heights together beat the cap. At demand one the bound is saturated. The [integer verification](../erdos142-combined-259/witness.py) checks maximal size and every one of the 1,024 choices of shared resources. This finite example does not prove (259) at the B1 scale.

The [second exact calculation](../erdos142-combined-259/exact.log) gives a maximum set of length 35 for which the first unit of saving requires eight shared choices. Testing only smaller exchanges misses the saving there.

**Which pairs can be shared?** [BI](ERDOS_142.md#bi-which-crossing-words-can-share-a-pair) proves that the index distances of a common pair at different heights must be coprime. Otherwise the modular subdivisions coincide, and an odd index stride recovers the height on at least one side. With the stronger modulus choice in BI, three shared sites would give proportional index triples by a small determinant. The common reduced denominator would contradict coprimality. Thus different heights can share at most two sites. Equation (278) tests the remaining words after site deletions by charging each global pair at most $\binom{k}{2}$ labelled supports.
