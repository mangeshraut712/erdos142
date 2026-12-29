### Iterating DV gives nearly quadratic support counts simultaneously

Assume the triple B1 gap at the first halving, with the common trim and parameters of DV. For any fixed $0\le\rho<1/2$, prescribe at most $n^\rho$ masks of size at most $s$ per odd index $t<2m$, independently of the output modulus. For all but $o(Q)$ admissible moduli one common representative-preserving BF deletion of $o(\delta g)$ sites leaves, at every index and outside each prescribed mask, at least
$$
 n^{2-\rho-o(1)}
$$
distinct supports. This holds also with $n^{o(1)}$ masks and exponent $2-o(1)$. In particular the empty-mask result applies to the entire list at once. This strengthens (568) for the stated mask counts. It does not apply to arbitrary masks chosen after the modulus.

**Exchange lemma.** Fix one index and mask. Take any $J\ge n^\gamma$ good base moduli of DV.2, for fixed $\gamma>0$. Each has $b=n^{1-o(1)}$ site-disjoint triples avoiding the common mask. Count outputs before imposing separation, in the common trimmed source outside that mask. We claim that some modulus has at least $n^{1+\gamma-\epsilon}$ supports for every fixed $\epsilon>0$ and sufficiently large $n$.

Start with the uniform distribution on these $Jb$ entries $(q,x,y,z)$ of distinct sites with $|x+z-2y|=tq$. Maintain bounds $U$ on the probability of any fixed modulus and incident site, and $B$ on the probability of any ordered entry. Initially $U=B=1/(Jb)$. We will keep $U\le n^{-1+o(1)}/J$ and improve $B\le n^{-1-\alpha+o(1)}/J$ from $\alpha=0$ to $(\gamma+\alpha)/2$ in one round.

Call a center-endpoint pair heavy if its total probability across all moduli exceeds $T=16\sqrt{JUB}$, counting either endpoint. With $d_y$ heavy partners at center $y$ we have $\sum_y d_y\le2/T$. The mass with both partners heavy is at most
$$
 \sum_y\min(JU,d_y^2 B)\le\sqrt{JUB}\sum_y d_y\le1/8,
$$
since ordered sites determine the modulus. Discard this mass and orient each remaining row so $(y,z)$ is light. Group by $a=2y-z$, discarding groups of mass below $1/(24n)$, costing at most $1/8$ across at most $3n$ groups.

Inside each surviving group of mass $w_a$ combine two entries independently with product mass divided by $w_a$. Keep $(q,x)$ from the first and $(y,z)$ from the second. The defect is preserved because $|x-a|=tq$. The total mass before removing repetitions is at least $3/4$. Each ordered output has mass at most $24nUT$ since the first marginal is at most $U$ and the second at most $T$. This is at most $n^{-1-(\gamma+\alpha)/2+o(1)}/J$. There are $O(Jn)$ repeated-site outputs by the defect equation, so discarding these loses $o(1)$.

For the new site bound the first endpoint retains marginal at most $U$ before normalization. For a stationary site in either position the second input mass summed over groups is at most $JU$. Within each group the first input at prescribed $q$ has at most two choices of $x=a\pm tq$, hence mass at most $2U$. Thus the new incident-site marginal is at most $U+48nJU^2$ before normalization. Renormalizing by at most two preserves the required scale for any fixed number of rounds. No new sites enter the mask, and no uniformity of the modulus marginal is needed.

After $r$ rounds $\alpha=\gamma(1-2^{-r})$. Some modulus has mass at least $1/J$. Each support has at most six orders. Taking $r$ fixed sufficiently large proves the claim.

**Simultaneous conclusion.** For any small fixed $\epsilon>0$ take $\gamma=1-\rho-\epsilon$. Applied to the set of deficient moduli itself, the lemma shows that fewer than $n^\gamma$ good moduli per test have fewer than $n^{2-\rho-2\epsilon}$ supports. There are at most $n^{\rho+o(1)}$ tests, so the union costs $o(Q)$ since $Q=n^{1-o(1)}$. As in DV.2 discard incompatible supports, costing $O(gD_0)=n^{1+o(1)}$ per test. The DT.3 priority rule retains an expected $n^{-o(1)}$ fraction and has variance at most $18Wg(1+D_0)^2$ for $W$ compatible supports. Failure to retain half the expectation therefore has probability at most $n^{-1+\rho+2\epsilon+o(1)}$ per test. The union bound works for $2\rho+2\epsilon<1$. One ordering suffices, with deletions confined to the small conflict set. Letting $\epsilon$ tend to zero sufficiently slowly gives the stated exponents.

**Implication for the counting strategy.** For triples each support gives at least one distinct physical triple in the ordinary lift. Thus for these representative choices even one height exceeds the proposed small total $O(M\delta g)$ for $M=m=n^{o(1)}$. A uniform upper bound of that scale for every such remainder would already contradict B1. This does not preclude a specially chosen different remainder or a cheap adaptive cover. The count alone forces only $n^{1-o(1)}$ local sites after $mg$ global payments, without the constant needed at the cap.

[Finite exchange check](../erdos142-binary-join/exchange.py) · [Output](../erdos142-binary-join/exchange.log) exercises three rounds with rational masses on disjoint starting lists. It checks the defect and atom bound, independently of the asymptotic rank assumption.

