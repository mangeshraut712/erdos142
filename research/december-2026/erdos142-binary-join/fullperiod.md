### One periodic assignment preserves the original capped cost for triples

Assume B1 failure for triples and take the BF.3 list of $m$ odd multiples of $q_0$ with the BF.1 common deletion, choosing its denominator cutoff at least $6^{10}$. Use only that deletion and ordinary clipping. Let $s=\lceil\delta g/48\rceil$ be the original demand. There is a prime power $Q\le\lceil(m\log n)^2\rceil$ and one bit per residue modulo $Q$, used unchanged at all $m$ heights, such that
$$
 U_s(b,Q)=ms.
$$
Here each source $x$ has just the copy $2x+h b_{x\bmod Q}$ at height $h$ if it fits. No height is dropped. This conditional result uses the notebook's computer-assisted two-site lemma and its uniform matching improvement.

**Local surplus.** By BF.4 the cover number at every height is at least $(1-o(1))\delta g$. The two-site lemma applies since its exceptional relation $D(x-y)=Jh$ would give $q_0\mid D(x-y)$ with $D\le6^{10}$, excluded by the common deletion. The source endpoints have opposite parity since the defect is odd, and the codegree is at most six. By “A uniform improvement on the factor three for residual triples” choose at each height a disjoint matching of size
$$
 v_h\ge(1-o(1))\delta g/(3-\epsilon_0),\qquad \epsilon_0=1/374755040.
$$
Take maximum matchings and fix one physical realization of each support. These matchings need not yet avoid pairs across heights.

**All heights at once.** Put $P=\lceil(m\log n)^2\rceil$. With the prime-power law below, the expected sum over heights of the fractions of incompatible matched words is $O(m\log n/P)=o(1)$. Also the probability of $Q<P/16$ is bounded away from one by the two elementary bounds on $\psi$. Thus some $P/16\le Q\le P$ has incompatible fraction $o(1)$ at every height. For independent bits, the mean survivor count at height $h$ is at least $(1/8-o(1))v_h$. By the variance argument below, its variance divided by $v_h^2$ is $O(L Q^{-1+o(1)})$ where $L=\log\log n$. The product with $m$ tends to zero since $Q\asymp(m\log n)^2$ and $m=\exp(O(L^\gamma))=n^{o(1)}$. Chebyshev and a union bound give a single assignment retaining at least $(1/8-o(1))v_h$ at **each** height. This exceeds $2s$ eventually because $1/(8(3-\epsilon_0))>1/24$ and $\delta g\to\infty$.

**Why two payments suffice per shared pair.** Modulo $q_0$ the three sources form an arithmetic progression since $q_0\mid h$ and two is invertible. Equal bits on a pair require it to be the endpoints. Their midpoint residue determines at most one third source by BF injectivity. Opposite bits require an adjacent pair, with at most two choices of the center and hence at most two third sources. For each role the absolute source defect determines the height. Thus every pair hits selected words at at most two heights, at most one per height by disjointness. Give exactly $2s$ surviving selections per height weight $1/2$ each. A local site or a global pair covers weight at most one and a height cap covers weight $s$. This proves the lower bound $ms$, attained by the caps.

**Consequence.** It would now suffice to rule out such simultaneous local matchings in all these periodic images of a genuine B1 source. The argument proves saturation conditional on failure. It does not provide the contradictory upper bound, and it does not claim a globally pair-disjoint integral packing after the periodic restriction.
