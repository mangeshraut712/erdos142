### Simultaneous ranks of small unions of balanced random layers

Fix $k\ge3$. At every sufficiently large $n$ choose the prices of the isometry argument, now for this $k$, with $L=\log\log n$,
$$
 H(n)\le v<w\le H(n)^2,\quad w/v=\exp(L^{1/3}),\qquad
 C_w(n)=(1+o(1))C_v(n).
$$
The log price averaging proof applies by the all-length price bound in the column argument. Write $C=C_v(n)$, $G=w^{1/(k-1)}$, $D=(w/v)^{1/(4(k-1))}$ and $m=\lceil D^2 v^{1/(k-1)}\rceil$. Partition $[0,n)$ arbitrarily into blocks of at most $m$ sites. Independently in each block assign distinct labels from $[m]$ by a uniform injection. Blocks can be chosen after fixing a price-$v$ winner $A$, before drawing labels. Write $S_J$ for the sites with labels in $J$, $p=|J|/m$, and $r(S)$ for the maximum size of a progression-free subset of $S$.

With probability $1-o(1)$ the following hold simultaneously for all nonempty $J$:
$$
 r(S_J)\le(1+o(1))pC,\qquad
 r(S_J\cap A)=(1+o(1))pC\quad (|J|\le D).
$$
The error is uniform in the fixed partition. In particular one can use blocks given by residues modulo $\lceil n/m\rceil$. Each layer then has at most one point per column. In these random layers and their small unions, even an unrestricted coordinated choice of a free subset gains only $o(pC)$ over repairing the sampled part of a single winner.

**Expectation bounds.** For any fixed set of $j$ sites, the chance that they lie in $S_J$ is at most $p^j$. Indeed within a block the probability for $b$ fixed sites is $(|J|)_b/(m)_b\le p^b$ in falling factorials, and blocks are independent. Put $z=D^{-1/2}$. If $a_j$ counts free $j$-sets in the whole interval, Jensen's inequality and the weighted record estimate in “Small-set counts and the penalized optimum” give
$$
 \mathbb E r(S_J)\log(1+z)
 \le\log\mathbb E (1+z)^{r(S_J)}
 \le\log\sum_j a_j(pz)^j
 \le(1+o(1))pz C_w(n).
$$
The record parameter $1/(pz)$ tends to infinity, is polylogarithmic and is $o(G)$ even at $p=1/m$, since $G/m\sim D^2$. Uniformity follows by taking a worst sequence of $p$. Thus the expected upper bound is $(1+o(1))pC$. For $|J|\le D$, deleting one point per retained progression gives
$$
 \mathbb E r(S_J\cap A)\ge p|A|-p^k e_k(A)\ge pC
$$
because $p^{k-1}v\le D^{-(k-1)}$. In fact $|A|=(1+o(1))C$ by comparing its score at $w$ to $C_w(n)$.

**Simultaneity.** Changing one block changes either rank by at most its size, and the sum of squared block sizes is at most $mn$. The bounded differences inequality with tolerance $C/(m\log n)$ gives total failure probability at most
$$
 4\cdot2^m\exp\big(-2C^2/(m^3 n\log^2 n)\big)=o(1)
$$
since $C\ge r_3(n)=n^{1-o(1)}$ and $m$ is polylogarithmic. This proves both bounds.

**Exact loss identity.** For a successful labeling let $A_i$ be any largest free subset of layer $i$. Define
$$
 E_n=\sum_i |A_i|-\max_{F\text{ free}}\sum_i|F\cap S_{\{i\}}|.
$$
Then $E_n=C-r_k(n)+o(C)$. More informatively, for every $|J|\le D$ the analogous loss when jointly optimizing those layers is $o(\sum_{i\in J}|A_i|)$ uniformly, because the singleton ranks add to $(1+o(1))pC$. The joint maximum can reoptimize each layer. No statement about the union of arbitrarily preselected $A_i$ is needed. A1 failure would thus force a positive relative loss on the full list despite vanishing relative losses for every small sublist. The identity alone restates the unresolved rank gap. A quantitative extension from small to large unions is missing.

**Distance for coordinated repairs.** In particular take any $g=|A|$ disjoint blocks of exactly $m$ sites each, each containing a different member of $A$, and partition the rest into singletons. This is possible since $mg\le n$ eventually by the score density estimate when $k=3$. For general $k$ this corollary assumes $mg\le n$ and requires no additional hypothesis for the main theorem. Pick one uniform site independently per full block. With high probability the maximum number of these $g$ choices one can keep in any free repair is $(1+o(1))g/m$. Indeed the choices have the first-label law on the full blocks, and all the sampled sites from $A$ are among them. The same holds for every label simultaneously. The upper bound remains valid if one allows arbitrary additions. This concerns free repairs, a stricter requirement than bounded internal degree.

**Compression of possible repairs.** For a fixed list of $b$ disjoint full blocks and uniform representatives, the number of assignments agreeing on at least $j$ blocks with some free set (meaning those $j$ representatives lie in it) is at most
$$
 m^b\exp\big((1+o(1))z C_w(n)/m-j\log(1+z)\big).
$$
This follows from the same exponential moment at $p=1/m$ by Markov's inequality. It controls coordinated choices by counting them all, without forcing the count to be zero.

The [finite check](../erdos142-binary-join/layer_rank.py) exhausts label permutations on three blocks of size three for the containment and moment inequalities at $k=3,4$. See [output](../erdos142-binary-join/layer_rank.log). The asymptotic record and concentration estimates are separate.
