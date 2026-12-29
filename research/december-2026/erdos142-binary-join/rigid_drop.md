### Which repetitions can carry a block loss?

In the signed vector test below take an admissible $t$ and $D>2k^2$. Every tuple with second differences $qt$ has distinct secant slopes
$$
 (x_j-x_i)/(j-i),\qquad 0\le i<j<k .
$$
Indeed write $x_l=x_0+l(x_1-x_0)+q\sum_{s=0}^{l-2}(l-1-s)t_s$. Equating two slopes and clearing denominators gives an integer relation with coefficients bounded by $2k^2$, since each coefficient difference before division by a slot distance has magnitude at most that distance. It is nontrivial: distinct ordered intervals define different linear functionals on arbitrary tuples, and their difference already vanishes on the affine part. Thus at most one pair of slots can repeat a value. Fixing such a pair determines the first gap and leaves only translation free.

**Increasing the offset range to rule out all short relations.** There is also a different regime of the same block test. Keep its $n,D,g,\eta$, take $q=1$, and allow any integer $B\ge D^{k+3}$ with $r_k(B)=o(g)$. The proof below of the vector mass bound uses only these inequalities on $B$, so it still applies. Given $R\ge1$, call a tuple rigid here if
$$
 \sum_{i=0}^{k-1} a_i x_i\ne0
 \quad\text{for every nonzero integer vector with }
 \sum_i a_i=0,\quad |a_i|\le R.
$$
In particular all sites are distinct. If
$$
 (2R+1)^{k-1}(g/B)^{k-2}=o(1/D),
$$
then even after restricting to these tuples the sum of the individual minimum covers over admissible vectors outside any allowed exceptional family $F$ is at least $\eta B^{k-2}g/(3kD)$.

To see this, there are at most $(2R+1)^{k-1}$ possible relations, since the last coefficient is determined by the others. Fixing all but one site with nonzero coefficient determines the omitted site. Hence at most $(2R+1)^{k-1}g^{k-1}$ ordered tuples are lost over **all** vectors together, since each tuple has a unique second difference vector. Restoring them to the cover costs at most one site per tuple. The size assumption makes this loss negligible. In fact a **single** realization of the random rows forces at least $\eta g/(2k)$ disjoint rigid supports in the union of the admissible families outside $F$. The expected cost of deleting one physical site for each nonrigid tuple at each matching label sequence is at most $D^2 B^{-(k-2)}(2R+1)^{k-1}g^{k-1}=o(Dg)$. Together with the excluded-sequence payments below this is at most $(\eta/8+o(1))Dg$ in expectation. Choose a realization no more expensive. A maximal disjoint family of remaining rigid supports can clear every remaining physical progression by removing all copies of its sites at cost at most $kD$ per support. The physical deletion demand is at least $(\eta-o(1))Dg$, giving the claim.

**A density dichotomy.** For example suppose A1 fails with fixed margin along lengths $N$ with $r_k(N)/N\le(\log N)^{-c}$ for some fixed $c>0$. The shorter mesh argument can take $D\le(\log n)^{c/4}$ and $B=\lfloor n/\log\log n\rfloor$. To justify the density transfer, the selected starting exponent differs from $\log_2 N$ by $O_k(\log\log N)$, so the length ratio in either direction is at most a fixed power of $\log N$. When $n\ge N$ subdivision gives $g/n\le2r_k(N)/N$. When $N/4<n<N$ monotonicity gives the same comparison with factor four. Otherwise the separated product gives $r_k(N)\ge g r_3(\lfloor N/(2n)\rfloor)$, losing only $\exp(O_k(\sqrt{\log\log N}))=(\log N)^{o(1)}$ in density by the digit bound. Thus $g/n\le(\log n)^{-c+o(1)}$. The trim is negligible by the separated product, and $R=\lfloor(\log n)^{c/(4k)}\rfloor$ satisfies the condition for all $k\ge3$.

Consequently either the rigid conclusion occurs on a failing subsequence, or along the given fixed-margin failures the density exceeds every fixed inverse power of $\log N$ eventually. The triple density estimate used in BF.3 excludes the latter case for triples. The larger range $B$ sacrifices the polylogarithmic restriction on defects. Neither case yields a contradiction by itself.

[Secant check](../erdos142-binary-join/rigid_drop.py) · [Output](../erdos142-binary-join/rigid_drop.log) compare 2,552,004 pairs of slot intervals through k=40.
