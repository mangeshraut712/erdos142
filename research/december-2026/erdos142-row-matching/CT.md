### CT. A bounded search for savings over a matching

This applies directly to (259) for every $k\ge3$. Fix the uncapped heights $J$ of (260). Use one vertex per labelled support $(h,W)$ and join two different vertices if one payment covers both. That means they share a site at the same height or share a pair at any heights. Write $G$ for this graph, $n_0$ for its order and $\nu$ for maximum matching size. Singleton rows can always be paid individually. Thus the best cost with at most two assigned rows per payment is
$$
                         B_2=n_0-\nu(G).                        \tag{472}
$$
An assignment specifies which payment takes responsibility for each row. If two groups use the same resource one can merge them in an unrestricted cover. Equation (472) counts separate groups separately.

A group of at least three rows is admissible if **one** actual payment covers them all. Being a clique alone need not suffice. For disjoint admissible groups $T_i$ put $R=G-\bigcup_i T_i$, $t=\#\{T_i\}$, and $w=\sum_i(|T_i|-2)$. Assigning every covered row to one payment, and conversely implementing each group and a residual matching, gives
$$
                   B(J)=\min_{(T_i)}\{t+|V(R)|-\nu(R)\}.        \tag{473}
$$
This includes local sites and both parities of global pairs simultaneously. It needs no injectivity assumption.

#### CT.1 · At most twice the desired saving

For any integer $b\ge1$, if $B(J)\le B_2-b$, there is a witness in (473) with
$$
                t\le w\le2b,\qquad \sum_i|T_i|\le6b.            \tag{474}
$$
Choose a witness of least $w$. Its cost is exactly $B_2-b$, since detaching one row as a singleton raises cost by at most one and reduces $w$ by one. A remaining group of size two becomes a matching candidate.

No vertex of any selected group has a neighbor exposed by **any** maximum matching of $R$. Otherwise detach the vertex and match it with that exposed neighbor. This preserves the cost bound with smaller $w$.

Take a maximum matching in $R$ and extend it by pairing vertices within each group, leaving one exposed vertex in each odd group. This is possible because each group is a clique. Compare this matching $M$ to a maximum matching of $G$ by symmetric difference. Any path augmenting $M$ must have both ends in odd groups. Indeed a path starting at an exposed residual vertex cannot stay in $R$ by maximal size there. Its first edge entering a group is outside $M$, so flipping the preceding even alternating prefix within $R$ exposes a neighbor of the group in a maximum matching of $R$, which was excluded. This includes a prefix of length zero.

If $o$ groups are odd, at most $\lfloor o/2\rfloor$ vertex-disjoint augmenting paths occur. Hence
$$
 \nu(G)\le\nu(R)+\sum_i\lfloor |T_i|/2\rfloor+\lfloor o/2\rfloor
         =\nu(R)+\left\lfloor \sum_i|T_i|/2\right\rfloor.
$$
Subtracting the witness cost from (472) gives $b\ge\lceil w/2\rceil$. Now $t\le w$ and $\sum_i|T_i|=w+2t$, proving (474).

For a first saving it suffices to try **one triple, one four-row group, or two disjoint triples**, with a maximum matching on the remainder. This is polynomial in the row count for fixed $b=1$. The baseline already allows arbitrary sharing between two rows, so the eight-resource example in BH concerns a different comparison.

#### CT.2 · The exact threshold for (259)

For fixed $J$ let $T=ms\theta-s(m-|J|)$ with $\theta$ from BE.1. The largest permitted integer cost is $\lceil T\rceil-1$. If $B_2<T$ the matching already suffices. Otherwise set
$$
                      b=B_2-\lceil T\rceil+1.                   \tag{475}
$$
Then (259) with this choice of uncapped heights holds exactly when one of the families in (474) achieves the threshold in (473). This bounds the search by $n_0^{O(b)}$ times polynomial work for fixed $J$, by enumerating ordered lists of at most $6b$ distinct vertices and group boundaries. It gives no uniform small bound on $b$ or the number of choices of $J$.

#### CT.3 · Sharpness on actual arithmetic words

For the following pair-only tests fix local payments to be empty and forbid further local payments. Take all distinct triple supports at the specified heights, without clipping, using $N=2\max A+\max H+1$. Both sources are triple-free and injective modulo the indicated prime. Each global pair covers at most three rows by BI.3. Thus $w=t$.

* Modulo seven take $A=\{0,1,23,33,34,39,52\}$ and $H=7\{1,3,5,7,9,11,13\}$. The twelve rows have $B_2=6$. With one three-row group the best cost is still six. With two it is five. Thus $w=2b$ is needed for the first saving.
* Modulo eleven take $A=\{8,21,45,50,57,58,70,73,77,86\}$ and $H=11\{1,3,5,7,9,11,15\}$. The twenty rows have optimum ten, attained by matching alone. Requiring two three-row groups, the maximum possible, raises the cost to eleven.

[Arithmetic check](../erdos142-row-matching/check.py) · [Output](../erdos142-row-matching/checks.log). The enumeration uses endpoints of opposite parity and tests the absolute second difference against $H$. It compares direct covering with (473) on 1,134 seeded instances. A [separate check](../erdos142-row-matching/combined.py) enumerates assignments with both local and global payments on 600 synthetic families and verifies (474) at all [741 positive attainable thresholds](../erdos142-row-matching/combined.log). The examples do not assert maximality of the sources. No estimate yet ensures the saving in (475) for a genuine exceptional optimizer.

### DE continued. Exact local payments after fixing global pairs

Use the [paths of DE](../erdos142-step-runs/CE.md#de-paths-of-usable-pairs-in-the-doubled-rows). Fix uncapped heights $J$ and paid pairs $P$ in (260). In each run retain only starts of windows not hit by $P$. Partition these starts in order into at most two consecutive groups, allowing gaps from removed starts. For each nonempty group with extreme starts $i,j$ let its set $C$ be the source labels of positions $j$ through $i+k-1$, inclusive. This intersection in physical positions has at least two sites. Their source labels need not be distinct.

Let $\tau_h$ be the minimum number of source sites meeting all chosen sets at height $h$. Then
$$
 U_s=\min_{J,P,\text{ splits}}
 \left[s(m-|J|)+|P|+\sum_{h\in J}\tau_h\right]. \tag{518}
$$
Any such payment works. Conversely mark all physical occurrences of paid local sites. In a run of length at most $2k-2$ each position belongs to the first or last full window. Among marks in the first take the rightmost. It covers every start covered by any mark in that window, a prefix. The leftmost mark in the last similarly covers a suffix. Ignore empty choices. Together they cover the retained starts. Assign the prefix first, then the remainder to the suffix. Each group has a common mark, so the original local payments meet all resulting sets even when a source occurs twice.

For any fixed split remove duplicate sets at each height. A computable upper bound is
$$
 \tau_h\le\sum_{x\in A}\int_0^1
 \left[1-\prod_{C\ni x}(1-u^{|C|-1})\right]\,du. \tag{519}
$$
Pay the least priority in each set using independent uniform site priorities. Given priority $1-u$ at $x$, the events that some other site beats $x$ in each incident set are increasing in independent indicators of beating $x$. Their intersection probability is at least the product. Indeed two increasing functions have nonnegative covariance by induction conditioning on the last bit, since the conditional means increase together. Iterate for the indicators. Summing the probabilities of paying $x$ proves (519), including singletons. This can only improve the one-payment-per-group bound by the union bound.

The [check](combined.py) verifies the prefix and suffix reduction for all 10,664 mark patterns over allowed long run lengths for $3\le k\le7$. No estimate here forces (518) below the demand in (259).
