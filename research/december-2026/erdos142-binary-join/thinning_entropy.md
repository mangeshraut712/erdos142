### A1 failure forces separated near-maximal families in a sampled interval

Fix $k\ge3$, write $L=\log\log n$, and let $S_p$ include each site of $[0,n)$ independently with probability $p$. Put $M(p)=\mathbb E r(S_p)$ where $r$ is the free rank at this $k$. Suppose $C_H(n)\ge(1+\delta)r([0,n))$ along a sequence for fixed $\delta>0$. Let $0<\lambda\le1/2$ be fixed or vary with $n$, with $\lambda\ge L^{-A}$ for any fixed $A>0$.

There exists a deterministic $p\in[H^{-1/(k-1)},1]$ at each such length such that with probability tending to one, the parent $S_p$ of rank $R$ contains a family of at least
$$
 \exp(c\lambda R/L^2)
$$
inclusion-maximal free sets, each of size at least $(1-\lambda)R$, with each ordered pair of distinct members satisfying
$$
 |F\setminus F'|\ge c\lambda R/L.
$$
Here $c>0$ depends only on $k,\delta$. The families need not consist of exact maximizers. For example $\lambda=1/L$ forces log cardinality of order at least $R/L^3$ and directed separation of order at least $R/L^2$.

**Selecting a step.** The normalized mean $M(p)/p$ is nonincreasing in $p$ by restricting one maximum under independent thinning. At $p_*=H^{-1/(k-1)}$ this ratio is at least $C_H(n)$ by sampling a winner and deleting one point per sampled edge. Start at one and multiply by $1-\lambda$ until first reaching or passing $p_*$ downwards. This takes at most $K_k L/\lambda$ steps for a constant $K_k$, by the definition of $H$. Telescoping log ratios gives a parent probability $p\ge p_*$ with
$$
 M((1-\lambda)p)\ge (1-\lambda)(1+a\lambda/L)M(p)
$$
for a fixed $0<a<1$ depending only on $k,\delta$.

**Conditional thinning.** Given $S_p$, obtain $S'$ by deleting each present site independently with probability $\lambda$. Both ranks differ from their means by at most $a\lambda M(p)/(100L)$ with joint probability $1-o(1)$. Indeed changing one site changes rank by at most one, and $M(p)\ge p r_3(n)=n^{1-o(1)}$. The bounded differences bound is uniform for the indicated $\lambda$. Thus with probability $1-o(1)$ over the parent, the conditional probability is at least $1/2$ that
$$
 r(S')\ge (1-\lambda)R+4b,\qquad b=a\lambda R/(20L).
$$
This follows by averaging the conditional failure probability and applying Markov's inequality. Here $R$ is also $n^{1-o(1)}$ with high probability.

**Forcing separation.** Fix such a parent. Any collection of sets $W_i$ in it with $|W_i|\le R+b$ that covers every free set of size at least $(1-\lambda)R$ up to $b$ omissions (some $i$ has $|F\setminus W_i|\le b$) must have exponential size. Indeed, on the conditional success event some $W_i$ retains at least $(1-\lambda)R+3b$ sites. For a fixed $W_i$ this is at least $2b$ above its mean. The number removed is binomial of mean at most $\lambda(R+b)$, so the lower-tail Chernoff bound gives probability at most $\exp(-b^2/(\lambda R))$ (zero if the required deviation exceeds the mean). Hence there are at least $\tfrac12\exp(b^2/(\lambda R))$ sets in the collection.

To obtain directed separation, greedily list inclusion-maximal free sets of size at least $(1-\lambda)R$ in decreasing size, retaining one if it has more than $b$ sites outside every earlier retained set. Every eligible free set extends to an inclusion-maximal one, so the retained list is a cover as above. By the size order, reverse differences are at least as large as forward differences. Decreasing $c$ absorbs the factor one half. The argument also shows that arbitrary pools slightly larger than rank cannot yield a smaller cover at this scale.

**Sufficient test.** For any one allowed choice of $\lambda$, it would suffice for A1 to show, uniformly over deterministic choices of $p$ on this grid, that with probability at least a fixed positive constant the parent admits $\exp(o(\lambda R/L^2))$ pools of size $R+o(\lambda R/L)$ covering all such free sets with $o(\lambda R/L)$ omissions. The general score containers are controlled by a higher-price optimum rather than this sampled rank to the required precision. The test is unproved. This argument is a necessary consequence of failure, not a proof of A1.

The [finite check](../erdos142-binary-join/thinning_entropy.py) tests directed separation and the implication from a successful child to a large retained intersection on all nonempty parents in nine sites for $k=3,4$. See [output](../erdos142-binary-join/thinning_entropy.log). It does not verify the asymptotic probability estimates.
