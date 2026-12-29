### A cut bound for inserting several attached holes at once

Take any subfamily of the localized records below. Form a graph $G$ on old sites by keeping the three designated pairs per record, labeling an edge $uv$ by $z=2\max(u,v)-\min(u,v)$. There are no repeated edges by global pair avoidance. Write $L$ for the maximum number of records through an old site, so the maximum degree is $2L$. In the cube construction $L\le 2^M D$. Each label class is a union of paths as below.

For a proposed set $S$ of new holes, put $h_e=1$ if the label of $e$ lies in $S$, zero otherwise. Put $T=\sum_e h_e=\sum_{z\in S}N_z$, with $N_z$ counting occurrences. For any set $U$ of old sites define $\partial U$ as its cut. Set
$$
 d(S)=\min_U |\{e:h_e=1\}\mathbin{\triangle}\partial U|.
$$
If deleting $X$ from the optimizer permits inserting $S$ then
$$
 2L|X|\ \ge\ T+d(S).
$$
Indeed $X$ must cover every selected edge. For each edge the slack $\mathbf1_X(u)+\mathbf1_X(v)-h_e$ is nonnegative and dominates the indicator that its cut bit disagrees with $h_e$. More precisely,
$$
 2L|X|-T=
 \sum_{x\in X}(2L-\deg_G x)
 +|\{e:h_e=1\}\mathbin{\triangle}\partial X|
 +2|\{uv:u,v\in X,\ h_{uv}=0\}|.
$$
This identity counts shared old sites just once on the left. It gives a necessary condition $T+d(S)\le 2L(|S|-1)$ for a strict gain using exactly these insertions.

**Certificates without searching cuts.** Each cycle with odd sum of its $h_e$ must contain a disagreement. A collection of such cycles with nonnegative weights totaling at most one through any edge therefore gives a lower bound on $d(S)$ by its total weight. In particular write $n_i$ for the number of records with $i$ selected holes. The original triangles are edge-disjoint and yield
$$
 L|X|\ge n_1+n_2+2n_3.
$$
The cut bound also detects obstructions crossing records. If every record has even parity, each triangle separately allows perfect agreement, but a cycle assembled from different records can still have odd parity. For a connected component, agreement is possible exactly when all cycles are even in this sense: assign bits by summing edge values along a spanning tree from a fixed root and check each remaining edge on its fundamental cycle.

**Local deletion capacity.** For each old site let $p_x$ be its number of incident selected edges. Then $T\le\sum_{x\in X}p_x$ and $p_x\le2|S|$ by the path description at each hole. Consequently the sum of the largest $|S|-1$ values must reach $T$ for a strict improvement. This condition and the cut bound are simultaneous. Neither accounts for all progressions using two or three new sites. No lower bound on the cut discrepancy for all candidate insertions in a genuine optimizer is established.

**Finite illustration.** Use sites $1,3,9,27,81,243$ in $[0,500)$ with records $(1,3,27),(3,9,81),(1,9,243)$. The sites are triple-free by ternary digits. All nine outward completions are distinct by their 3-adic valuations and larger endpoints. Selecting 5 and 53 marks two edges of the first triangle and none of the others, yet the cycle on $1,3,9$ has odd parity. This illustrates strict discrepancy improvement over the local parity count, without asserting maximality or membership in the cube selection.

[Cut check](../erdos142-binary-join/blocker_cut.py) · [Output](../erdos142-binary-join/blocker_cut.log) test 13,293 feasible deletion cases. A [separate search](../erdos142-binary-join/blocker_cut_example.py) found no such example through length 20 on maxima with this specific six-site ordering and nine distinct in-range completions.
