### Many popular integer midpoints after arbitrary positive-fraction retention

For triples there is a price $H(n)\le v\le H(n)^2$ and an absolute $c>0$ such that, writing $L=\log\log n$, $T=v\exp(c\sqrt L)$, the following holds for every price-$v$ maximizer $A$ of size $g$. For **every** $U\subseteq A$ with $|U|\ge\alpha g$, where
$$
 \exp(-c\sqrt L/2)\le\alpha\le1,
$$
at least
$$
 n\alpha\exp\big(-O(\sqrt{\log(2/\alpha)})\big)
$$
distinct integers outside $A$ are midpoints of at least $T$ unordered pairs of distinct elements of $U$. At each midpoint these pairs are automatically disjoint. In particular every fixed positive retained fraction gives a positive fraction of the ambient interval. This improves the deletion range of the isometry estimate at a different selected price.

**Parameters.** Use the price selection of the insertion gap argument below with $w/v=\exp(c_0\sqrt L)$ and $C_w(n)\le2C_v(n)$, and take $c=c_0/4$. Choose an integer $m\ge4$ with
$$
 R=r_3(\lfloor m/2\rfloor)\ge64/\alpha,\qquad
 m\le\alpha^{-1}\exp(O(\sqrt{\log(2/\alpha)})).
$$
This follows by taking the ceiling of the right side with a sufficiently large absolute exponent constant, by the elementary digit bound. Uniformly in the stated range $m\le\exp(c\sqrt L)$ eventually. Thus $(2m+1)T\le w/2$ and $m=o(\log n)$.

Take all integers $q\in[n/(2m),n/m]$ coprime to every prime through $2m$. Their number $Q$ is $\gg n/(m\log(2m))$. Indeed inclusion-exclusion has endpoint error at most $2^{2m+1}=n^{o(1)}$ and the density is $\prod_{p\le2m}(1-1/p)\gg1/\log(2m)$ by the elementary estimate below. For $1\le|t|\le2m$, the signed products $tq$ determine both factors uniquely by taking the full small-prime part of the magnitude.

**Projection.** Call a site spoiled at $q$ if it shares a residue with another site of $A$. The total number of spoiled incidences is at most $2mg^2$, since each difference has at most $2m$ quotients by candidate moduli. This is $o(\alpha gQ)$ by the density bound on $g$ below. In particular at least half the moduli have at most $\alpha g/8$ spoiled sites, independently of $U$.

Fix such a modulus and write $x=qz_x+y_x$, $0\le y_x<q$. Call an unspoiled $x\in U$ bad if **none** of the points $x+tq$ for $1\le|t|\le2m$ in the interval is a midpoint of at least $T$ pairs from $U$. Separate the bad sites by parity of $z_x$ and project each class to its distinct residues.

In either projection every ordinary triple $y_a,y_x,y_b$ centered at $y_x$ gives an integer midpoint
$$
 (a+b)/2=x+q((z_a+z_b)/2-z_x)
$$
inside the original interval. The shift index has magnitude at most $2m$. At index zero there are at most $v$ pairs by optimality of $A$. At each nonzero index there are fewer than $T$ by badness. In fact the index lies in $[-z_x,2m-z_x]$, so the total through the center is at most $(2m+1)T$. The score at price $w$ of each projected class is therefore at least half its size. Packing copies at spacing $2q$ with triple-free high digits gives $RC_w(q)\le C_w(n)\le2g$. Consequently at most $8g/R\le\alpha g/8$ sites are bad across both classes.

**Counting without multiplicity loss.** Each good modulus now has at least $3|U|/4$ successful roots. The mean over roots in $U$ is at least $3Q/8$ successes. For one root all successful moduli yield distinct midpoints by the small-prime factorization, and all are outside $A$ by the unspoiled condition. This gives at least $3Q/8$ distinct holes and the claimed bound after absorbing $\log(2m)$ into the exponential factor.

**Limit.** The conclusion concerns the support of large midpoint representation counts and allows the popular set to depend on $U$. It applies also on any A1 failure sequence by price monotonicity. It does not force an arbitrary repair to hit this support, nor does it exclude fixed score excess.

**Product estimate.** For $z=2m$ put $a=1/\log z$. The finite product $\prod_{p\le z}(1-p^{-1-a})^{-1}$ is at most $1+1/a$ by expanding and comparing to the integral of $x^{-1-a}$. The log of the ratio of $\prod_{p\le z}(1-1/p)^{-1}$ to that product is at most $2a\sum_{p\le z}(\log p)/p=O(1)$ by $1-p^{-a}\le a\log p$. Indeed on each dyadic range $(2^j,2^{j+1}]$ the primes divide the central binomial coefficient of order $2^{j+1}$, so the weighted sum on that range is bounded by $2\log 2$.

The [finite check](../erdos142-binary-join/midpoint_abundance.py) verifies signed-product uniqueness and the midpoint conversion for small parameters. See [output](../erdos142-binary-join/midpoint_abundance.log). It does not test asymptotic density or price selection.
