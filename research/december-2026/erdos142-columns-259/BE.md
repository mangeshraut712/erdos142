### BE. Testing (259) by residue classes

We separate two questions. Can a common set of pairs reduce the cost in (259) on many heights? Can the optimizer be reduced to independent residue classes with little loss? The first admits a finite decomposition. The second faces a quantitative obstruction even when the modulus is chosen after seeing the optimizer.

#### BE.1 · Paying for a height or covering its words

Use the actual families $\mathcal W_h$ from BD, including any prescribed deletions. For $J\subseteq H$ write
$$
 B(J)=\min_P\left(|P|+\sum_{h\in J}\tau(\mathcal F_h(P))\right),
 \qquad U_s=s\Phi_{s,0}.
$$
Thus $U_s$ is the minimum left side of (259). Empty families have cost zero. Exactly
$$
 U_s=\min_{J\subseteq H}\{s(m-|J|)+B(J)\}. \tag{260}
$$
Indeed for fixed $P$ we can choose independently whether to pay $s$ or cover the residual family at each height, by (253)–(254). Interchange the two finite minima. In $B(J)$ it suffices to use pairs active at two or more heights of $J$. If a selected pair is active only once, replace it by one endpoint in that local cover at no extra cost. Inactive pairs can be dropped.

Put $\theta=\min(1,(12k-\epsilon)/D)$. A witness for (259) must therefore cover some $J$ with $|J|>(1-\theta)m$ at cost strictly below $s(|J|-(1-\theta)m)$. This condition is also sufficient. Dropping most heights when $\theta$ is small cannot work.

#### BE.2 · Separating the columns without changing the height

Fix an odd modulus $q$ and take $H$ consisting of odd heights $h=qt$. Write $A_i=\{x:i+qx\in A\}$ for $0\le i<q$. In a mixed word the source coordinates modulo $q$ form a modular arithmetic progression, by their second differences. Split the family into constant-residue words for each $i$ and the remaining words, denoted by a star. The constant-residue family is exactly the mixed family of
$$
 2A_i,\quad 2A_i+t,\qquad
 \text{clipped to }\{u\in\mathbb Z_{\ge0}:2i+qu<N\}.
$$
Indeed the target map is $u\mapsto 2i+qu$, with positive slope, and both rows pull back with the same origin. Apply the original deletions in the corresponding columns. In particular using $\lceil N/q\rceil$ indiscriminately can introduce spurious words.

Let $B_i(J)$ and $B_*(J)$ be the costs of BE.1 on these separate families, using the same height indices. Then
$$
 \sum_i B_i(J)\le B(J)\le\sum_i B_i(J)+B_*(J). \tag{261}
$$
For the lower bound restrict any solution to each column, retaining only internal pairs and the local sites there. These resources are disjoint. For the upper bound take unions of the separate solutions. If there are no crossing words the two bounds agree. One may also bound $B_*(J)$ by the number of distinct pairs chosen by taking a single pair from different columns in each crossing word, counted once over all $J$.

Consequently (259) holds whenever, for one such $J$,
$$
 \sum_i B_i(J)+B_*(J)<s(|J|-(1-\theta)m). \tag{262}
$$
This is a sufficient test with shorter instances and an explicit crossing cost. No assumption of independent choices of $t$ in different columns is allowed. If a common deletion leaves only residues in a set $T$ containing no modular $k$-term progression with nonzero step, the crossing cost vanishes. Here a progression with repeated residues and nonzero step is forbidden too.

**Finite example.** At $n=10,N=19,q=3$, the genuine maximum $A=\{0,1,3,4,9\}$ has the supports $\{1,4\},\{0,3,9\},\{0,3\}$ at height 3 and $\{0,9\}$ at height 9. All are internal. At demand two the cost is three, since height 3 requires two sites and the pair $\{0,9\}$ cannot cover either of its two disjoint two-site supports. This beats four, the capped cost with $\theta=1$. This is a finite test with chosen demand, not a B1 length. On the same parameters $A=\{0,1,3,7,8\}$ gives $B(H)=2$ versus separate costs one and two. Sharing can make the upper bound strict.

#### BE.3 · A necessary spread of every genuine optimizer

Return to the original $A$ before deletions. This argument uses full interval optimality at both lengths. Define
$$
 e_q(A)=g-\max_T\sum_{i\in T}|A_i|,
 \qquad \ell_q=\lceil n/q\rceil,\qquad p_q=\lfloor N/q\rfloor,
$$
where $T$ ranges over the modular free sets just described. For $q\le n$,
$$
 r_k(N)\ge (g-e_q(A))\,\frac{r_k(p_q)}{r_k(\ell_q)}. \tag{263}
$$
Indeed each source column is free and contributes at most $r_k(\ell_q)$. In the parent put a maximum free set of length $p_q$ in each class of a maximizing $T$, independently. Every possible progression must have step divisible by $q$, and so cannot occur within the chosen columns. This comparison is a new parent construction, not the clipped lift of BE.2.

Let $L=\log\log N$. Along an original B1 sequence $\delta\asymp 1/L$. For each fixed $0<\eta<1$ call an odd modulus bad if **some** maximum free half-set has $e_q(A)<(1-\eta)\delta g$. Consider any $W$ consecutive dyadic levels $[2^j,2^{j+1})$ contained in $[L^6,n/L^6]$. Let $f_j$ be the fraction of odd moduli on level $j$ that are bad. Then
$$
 \boxed{\displaystyle \sum_j f_j\ll_{k,\eta} \sqrt W/\delta.} \tag{264}
$$
In particular if $W/L^2\to\infty$, the average bad fraction tends to zero. The good moduli work simultaneously for **all** maximum half-sets. The conclusion concerns averages over levels, with equal weight on each level.

**Proof.** Put $r=r_k$ and $a(q)=r(\ell_q)$. In the specified range $\ell_q$ and $q$ are both at least $L^6$. Follow a random path starting uniformly at the first level and choosing $q'=2q-1$ or $2q+1$ with equal probability to pass to the next level. Every odd integer on the next level has exactly one parent, so the distributions remain uniform. For each transition
$$
 |p_{q'}-\ell_q|=O(\ell_q/L^6+1),\qquad
 p_{q'}\le2\ell_{q'}.
$$
Write $v=\min(q,\ell_q)$. More precisely the first difference is $O(\ell_q/v)$ by $N=2n+O(1)$ and $q'=2q\pm1$. Subadditivity bounds the rank difference by $r(\lfloor\ell_q/Q\rfloor)$ for $Q=\lfloor\sqrt v\rfloor$ eventually. Copy that shorter optimum into $Q^{1-o(1)}$ modular midpoint-free residues as in AH.3 or AZ.4. Its rank is therefore $O(v^{-1/3})a(q)$. Hence $a(q)\le(1+O(v^{-1/3}))r(p_{q'})$. If $q'$ is bad, (263) and the B1 gap give
$$
 \frac{r(p_{q'})}{2a(q')}\le
 \frac{1-\delta}{1-(1-\eta)\delta}\le1-\eta\delta.
$$
It follows on every transition that
$$
 \log\frac{2a(q')}{a(q)}
 \ge \eta\delta\,{\bf1}_{q'\ {\rm bad}}-O(v^{-1/3}).
$$
For a path of $w$ steps the sum telescopes to $\log(2^w a(q_{\rm end})/a(q_{\rm start}))$. It is $O(\sqrt{w+1})$ by (152). Explicitly, the starting length divided by the final length is between constant multiples of $2^w$ by the level ranges and rounding. Round the starting length down and the final length up to powers of two. When the former still exceeds the latter the quotient of the two dyadic densities is bounded by (152), with a constant factor for rounding. For bounded $w$ use monotonicity.

The sum of these errors on any path is $O(1)$, since $q\ge2^j$ and $\ell_q\ge n/2^{j+1}$ give two geometric sums. Summing the last logarithmic inequality along the path, taking expectations and adding at most one for the first level proves (264).

**A packing consequence.** At each good modulus and for each maximum $A$ one can choose at least $(1-\eta)\delta g/k$ site-disjoint supports whose residues realize nonzero-step modular progressions. Indeed choose one representative per distinct residue in each progression, reusing that representative for repeated residues within the word. A maximal disjoint collection leaves only modular free residues, so its union costs at least $e_q(A)$. These are modular witnesses only.

**Consequence for (262).** On the good moduli take $\eta=1/2$. Even the combined budgets $|S|+|Z_h|\le\delta g/4$ leave a cost of at least $\delta g/4$ to restrict the remaining set to modular free residues. Thus a proof based solely on that restriction cannot give low local cost on those moduli. This does not lower-bound the cost of the actual crossing words. A modular progression may have no ordinary lift at the prescribed height. Controlling the realized crossings and the column costs together in (262), or proving (259) by another argument, remains open.
