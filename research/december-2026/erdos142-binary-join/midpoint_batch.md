### Simultaneous transfers along progressions of indices

Use the triple setting and common phase map proved below. Let $J$ consist of $r\ge1$ distinct positive odd indices below $2m$, and let $R$ be the largest size of a subset of $J$ containing no nonconstant three-term progression. Put
$$
 B=10^4r,\qquad H=8R .
$$
If $B^H\le L^{1/4}$, the same full capped costs on $J$ can be attained by one free set of size
$$
 g-O(g B^H/L^{3/4})-o(g/L).
$$
For the first $r$ odd indices, $R=r_3(r)$ by affine equivalence. The point is that the number of stages depends on this smaller extremal number. The estimate is useful alongside the single-index bound, taking whichever gives less loss.

**Selection.** If $P\subset J$ has $v\ge2R$ members, retain each independently with probability $2R/v$. Deleting one vertex per surviving progression leaves at most $R$ vertices. Thus the original progression count is at least $v^3/(8R^2)$ by expectation. Some endpoint $j$ has at least $v^2/(4R^2)$ distinct opposite endpoints $t$, since each pair determines its midpoint $p$.

**Construction.** Start with the same separated and trimmed maximum as below, reserving room for $r$ moves. Here $r\le L^{1/32}$ so the same end loss is $o(g/L)$ by the separated product estimate. At stage $i$ maintain disjoint witnesses within each processed height numbering at least
$$
 D_i=g B^{H-i}/L^{3/4}.
$$
Initially no heights are processed. Among $b$ remaining indices let $P$ consist of those with maximum matching size below $D_i/100$ at absolute defect $pq$. If $|P|\le b/2$, mark the complement among the remaining indices processed and advance without moving. Otherwise select $j$ by the selection rule when applicable, or arbitrarily in $P$. Remove the sites of a maximal matching at $jq$, losing at most $3D_i/100$ sites. This clears both signs and leaves at least $0.97D_i$ witnesses per processed height.

For **each** $p\in P$ the remaining set has a matching of size at least $g/13$ of one sign at defect $2pq$. Indeed, temporarily discard the sites of a maximal matching at $pq$, at most $3D_i/100$ sites. On this temporary subset the two-translate bound below gives cover number at least $(1/2-o(1))g$ at $2pq$. A maximal matching covers by its sites and one sign accounts for at least half its edges. These matchings exist on the remaining set without paying any temporary deletions. They need not be disjoint across indices.

Apply $f_j$ once. For every opposite endpoint $t=2p-j$ selected above, request the carry of the same sign as its input defect $\pm2pq$, giving output defect $\pm tq$. Include $p=j$ to obtain $j$ itself. Request zero carry for old witnesses. Each input matching has size at least $g/(2L)$. With $u=1/(1000r)$ the common phase tail below and a union bound over at most $r$ requests give failure probability at most $1/5$. Each successful matching has size at least $D_i/B$. The image stays free because only the defect at $jq$ needed clearing. Mark these new targets processed and advance.

**Stage count.** For $b\ge4R$ either case removes at least $b^2/(16R^2)$ indices. For the halving case observe that when $r\ge2R$ the selection rule on $J$ gives $r^2/(4R^2)\le r-1$, hence $r\le4R^2$, which already suffices for the halving case. For $r<2R$ there is nothing to check. Each such stage with positive remainder increases $1/b$ by at least $1/(16R^2)$. There are at most $4R+1$ stages starting above or at $4R$, then fewer than $4R$ further stages. Thus $H$ suffices and each stage processes at least one index. The total permanent deletion cost after trimming is at most $0.03\sum_i D_i=O(D_0)$, justifying the near-maximum estimates throughout. The final matching sizes are at least $g/L^{3/4}$, so the same pair-load certificate below applies.

This construction changes the optimizer. It gives no lower bound on its original odd matchings and does not settle (259).
