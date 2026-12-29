### Half the list in one move and fixed deletion cost per additional move

Use the triple setting, prime $q$, $I$, $m$, $g$, $L$ and $1\le s=o(g)$ of the dense pivot argument below. Let $c=3$ for integral combined cost and $c=9$ for simultaneous fractional and integral cost. Call an index cheap on the current set if its full site cover number is below $cs$.

**One move.** A triple-free set of size at least $g-cs-o(g/L)$ has full cost on at least $(1/2-o(1))m$ heights. In fact, after the usual cleanup and margin trim, let $U$ be the cheap indices. The original trimmed set works on $m-|U|$ heights by the cover replacement argument below. If $U$ is nonempty put $j=\max U$. For every $l\in U$ use the target
$$
 a_l=|2l-j|.
$$
It is odd and lies between one and $j$. The targets are distinct, since a collision with different inputs would imply $l+l'=j$, impossible by parity. Delete a minimum cover at $j$ and use the common phase move with displacement $jq$. For each $l\in U$ the two-translate argument below gives at least $g/13$ disjoint witnesses of one sign at $2lq$. Carry of that sign gives absolute defect $a_l q$, even when $2l-j<0$. With $u=\max(L^{-2},200s/g)$ the common carry estimate loses at most $200um=o(m)$ requests for one choice of the move. Every other target has at least $9s$ disjoint witnesses. The better set therefore supplies at least $\max(m-|U|,|U|-o(m))$ heights.

At $s=\lceil\delta g/48\rceil$ with $\delta\gg1/L$ and $\delta=o(1)$ the integral version loses at most $(1/16+o(1))\delta g$, strictly below $\delta g/8$. This is a cardinality comparison only. The move changes positions and cannot be treated as an allowed deletion from the optimizer.

**Fixed cost per round.** Fix $0<\epsilon<1$, let $\rho$ be the positive constant in the dense pivot argument and take $r=\lceil2/\rho\rceil+1$. There is a triple-free set of size at least
$$
 g-crs-o_\epsilon(g/L)
$$
with full cost on at least $(1-\epsilon)m$ heights. This conclusion concerns costs. It does not require a matching of size $3s$ at every final noncheap index.

Trim for $r$ moves. At stage $i$ maintain a designated list of indices with disjoint matchings **within each index** of size at least $b_i g$, where $b_0=1/13$, $u=\rho/1000$, $b_{i+1}=ub_i/2$. Begin with an empty list. For all $i\le r$ these thresholds exceed $2cs$ eventually because $r$ is fixed. If fewer than $\epsilon m$ indices are cheap, stop and take the noncheap indices. Otherwise use the dense pivot lemma on the cheap indices to obtain a cheap $j$ and at least $\rho m$ cheap targets $a=2l-j$ with cheap $l$. None is designated. Delete a minimum cover at $j$, costing less than $cs$. Old designated matchings retain at least $b_i g/2$ entries. On the remaining set the $2lq$ cover lower bound is at least
$$
 g-(i+2)cs-o_\epsilon(g/L)-r_3(n+lq)/2=(1/2-o_\epsilon(1))g.
$$
Thus the same sign requests as above and zero carry for old matchings give, for some map, at most $200um$ failed requests in total. Designate all successes. The count grows by at least $\rho m/2$, and all new matchings meet the next threshold. Thus stopping occurs by $r$ rounds, with the claimed loss. This replaces the geometric loss constant for the cost conclusion by one linear in the number of rounds.

**Remaining issue.** The number of rounds still depends on coverage. These estimates neither give almost full coverage within the $\delta g/8$ size allowance at the original demand nor prove an upper bound on genuine optimizers in (259).

The [finite check](../erdos142-binary-join/fixed_pivot.py) verifies the largest-pivot injection and half-list count for every nonempty subset through $m=16$. It does not verify the transfer estimates. See [output](../erdos142-binary-join/fixed_pivot.log).
