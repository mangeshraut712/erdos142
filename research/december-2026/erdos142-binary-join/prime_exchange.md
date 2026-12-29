### Prime moduli give a larger simultaneous budget for the two-exchange proof

**Comparison with earlier work in this notebook.** “Nearly quadratic counts survive adaptive payments” already proved the exponent $2-o(1)$ by iteration, and “Only a linear conflict cost for adaptive site payments” already established the reweighting method. The two-exchange proof gives a finite polynomial bound without iteration. The point here is its explicit budget for one common mask (including the empty mask), not a new exponent.

Use the triple B1 setting below and the same trimmed source. Fix a single set of at most $s$ forbidden sites before choosing the modulus, common to all indices. Put
$$
 J_*=\lceil Q/(\log Q)^2\rceil,\quad
 H_*=\lfloor J_*b^2/(100n^2)\rfloor,\quad
 B_*=\lfloor J_*b^4/(2000n^3)\rfloor,\quad
 D=r_3(\lceil n/Q\rceil).
$$
For all but $o(Q/\log Q)$ primes in $[Q,2Q)$ there is a single BF representative selection such that, at every listed height, even after $mg$ arbitrary global pairs and any further local sites $E$ with
$$
 \sum_{x\in E} d_x\le H_*/100,
$$
at least $B_*/(3D^3)$ supports survive. Here $d_x$ is the size of the source class modulo the prime before selection. In particular $\lfloor H_*/(100D)\rfloor$ arbitrary further sites are permitted.

**Distinct bad heights.** There are $\asymp Q/\log Q$ candidate primes by the prime number theorem. The bound (265) and the triple density estimate used in (267) show that only $o(Q/\log Q)$ have more than $g/L^2$ conflict sites, since the exceptional fraction among all moduli beats every inverse logarithm. For the remaining primes the disjoint lists exist after the fixed mask and any further $H_*$ sites by BF.4, as $H_*=o(\delta g)$. If $J_*$ primes each fail the preselection test at some index, choose one offending height and one additional mask per prime leaving at most $2B_*$ supports. The heights $tq$ are distinct since $t<2m<Q$ and $q$ is prime. Apply the adaptive finite lemma below to these lists together. The directed mask differences are at most $H_*$ and
$$
 2B_*+n<J_*b^4/(384n^3),
$$
a contradiction. Thus the test holds at all indices with no union loss in $m$. The common-mask hypothesis matters for this argument.

**Class loads.** Since $R<q$, conflicts are exactly equality of residues. Each class has size at most $D$ by rescaling the free source. Discard supports using any class twice, at most $6gD=o(B_*)$ per height by the pair bound. As in the greedy proof below choose $B_*$ compatible supports per height with degree at most $K=\lceil6B_*/H_*\rceil$. Choose one uniform representative independently per class, the same choices at every height. This deletes at most $g/L^2$ sites.

For completeness give every surviving chosen support weight equal to the product of its three class sizes. Total expected weight at each height is $B_*$. For a site $x$ ignore its own indicator and factor in its incident weights. The resulting sum has mean at most $K$. Changing one class choice alters at most $6D$ incident terms by at most $D^2$ each. The sum of these change bounds over classes is at most $2KD^2$ by counting terms. Thus the sum of squared bounds is at most $12KD^5$. For total weight the corresponding maximum change bound is $KD^4$ and their sum is at most $3B_*D^3$. The bounded-difference argument in “Only a linear conflict cost” therefore gives failure probabilities at most
$$
 \exp(-K/(24D^5)),\qquad \exp(-B_*/(96KD^7))
$$
for exceeding $2K$ in the first test or falling below $3B_*/4$ in the second. Both exponents in magnitude are $n^{1-o(1)}$ since $K,H_*=n^{1-o(1)}$ and $D=n^{o(1)}$. A union bound supplies one selection for all sites and heights.

Local payments remove weight at most $2KH_*/100\le0.14B_*$ eventually. Global pairs remove at most $6mgD^3=o(B_*)$. Each support weighs at most $D^3$, proving the assertion.

**Scale.** Before the class factor this gains $J_*/J_0\sim m^2/(\log Q)^2$ over the all-modulus two-exchange choice. The conclusion concerns almost all primes, not almost all integers. Even the unweighted $H_*/s$ tends to zero. This does not give the upper bound (259).
