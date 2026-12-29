### Nearly quadratic counts survive adaptive payments

Under the triple B1 assumptions of DV, fix $0\le\rho<1$. Prescribe at most $n^\rho$ masks per index of size at most $s$, before seeing the modulus. For all but $o(Q)$ admissible moduli, one common representative-preserving BF deletion leaves the following property simultaneously for every index and prescribed mask. Even after seeing the modulus and deletion, one may remove **any** $H_*$ further sites and pay any $mg$ global pairs. At least $n^{2-\rho-o(1)}$ distinct supports still avoid all payments, including a disjoint family of size $n^{1-o(1)}$. In particular the empty mask gives nearly quadratic counts after adaptive payments throughout the list.

Use the notation of DT and DW and set
$$
 b=\lfloor\delta g/4\rfloor,\quad r=\lceil\log_2\sqrt{\log n}\rceil,\quad
 K=1000rn/b,\quad \eta=[3(1+D_0)]^{-3},\qquad
 H_*=\left\lfloor\frac{\eta b}{32K^r}\right\rfloor .
$$
Here $K^{O(r)}=n^{o(1)}$ by the digit lower bound and $D_0=n^{o(1)}$. This improves the support exponent and range of simultaneous tests in the preceding exchange argument, at a smaller adaptive budget than DW. In particular $H_*/s=o(1)$.

**An unnormalized exchange.** Fix one test and any $J$ good moduli with $J\ge n^\gamma$ for some fixed $\gamma>0$. Use the disjoint lists of DV.2. Run the endpoint exchange described below for $r$ rounds without renormalizing. Let $U_i$ bound mass at a fixed modulus and site and $B_i$ mass at a fixed ordered row after round $i$. The total mass incident to any site over *all* moduli never exceeds $1/b$. Indeed recombining within a group preserves the moved marginal and the stationary pair marginal, and discarding rows only decreases total occurrence weights. Initially $U_0=B_0=1/(Jb)$.

Use heavy threshold $32r\sqrt{B_i/b}$ and drop groups below mass $1/(48rn)$. The heavy-pair calculation below with global center mass $1/b$ loses at most $1/(16r)$, and small groups cost at most $1/(16r)$. The moved endpoint keeps its marginal. At a given target modulus each group supplies at most $2U_i$ target mass. Summing stationary occurrences over groups gives at most $1/b$ for any site. Consequently
$$
 U_{i+1}\le U_i(1+96rn/b),\qquad
 B_{i+1}\le 1536 r^2 n U_i\sqrt{B_i/b}.
$$
These inequalities before repeated-site removal imply by induction
$$
 U_i\le K^i/(Jb),\qquad B_i\le K^{2i+4}J^{-1+2^{-i}}/(Jb).
$$
Indeed $1536r^2 n/b\le K^2$. At most $6Jn$ repeated-site rows occur per round, so their combined loss over positive rounds is at most $6rnK^{2r+4}/(b\sqrt J)=o(1)$. Thus at least half the mass survives.

Some modulus has mass at least $1/(2J)$. Restrict to it, aggregate orders into supports and multiply by $2J$. We obtain weight at least one with site load at most $u=2K^r/b$ and individual support weight at most
$$
 w=12K^{2r+4}/(bJ^{1-2^{-r}}).
$$
For the simultaneous assertion choose $J=\lfloor Q/(mn^\rho\log n)\rfloor=n^{1-\rho-o(1)}$. Fewer than $J$ good moduli can lack such weights for this test, by applying the argument to the exceptions. Union over all tests costs $o(Q)$. At each remaining modulus truncate each weight system to total one.

**One deletion for all tests.** Remove incompatible supports from each system. Their weight is $O(gD_0w)=o(1)$ by DV.2. The DT.3 random priority rule retains expected weight at least $\eta(1-o(1))$ per test. Its variance is at most $3(1+D_0)^2u$, since for each support only supports meeting the distance-two neighborhoods of its three sites can have dependent indicators. Thus failure to retain $\eta/2$ has probability $n^{-1+o(1)}$. Since $\rho<1$, a single ordering works for all tests.

Additional sites cost at most $H_*u\le\eta/16$ in weight. Global pairs cost at most $3mgw=o(\eta)$ by BF.2 at each tested height. The remaining weight exceeds $\eta/4$, giving at least $\eta/(4w)$ supports and, by greedy disjoint selection, at least $\eta/(12u)$ disjoint ones. This last step is uniform over all adaptive choices.

[Exact rational check](../erdos142-binary-join/adaptive.py) · [Output](../erdos142-binary-join/adaptive.log) verifies nonincrease of global site loads and the local marginal inequality through three rounds using the fixed thresholds of the next section. The growing-round estimates above are analytic. Closing (259) still requires control at the original cap or a separate upper-bound argument.

