### A one-row matching test at the original short odd heights

For $k=3$ use the clipped doubled lift at an odd height $h$, with physical rows $2A$ and $2B+h$ (dilation notation), where $A,B$ are triple-free. Delete from consideration every triple whose source support contains a pair in the shared purchase $P$. Let $\tau_h(P)$ be the remaining minimum **physical** deletion cost. No residue separation is needed.

Retain exactly $S\subseteq A$ in the first row. Let $F_h(S)$ consist of the sites $y\in B$ for which a remaining triple has midpoint $2y+h$ and both endpoint sources in $S$. Equivalently the endpoint sources satisfy $x+z=2y+h$. On $B\setminus F_h(S)$ join distinct $u,v$ when $u+v+h=2x$ for some $x\in S$ and the corresponding triple remains. Write $G_h(S)$ for this graph. Then
$$
 \tau_h(P)=\min_{S\subseteq A}
 (|A\setminus S|+|F_h(S)|+\nu(G_h(S))).
$$
Indeed the physical endpoints have the same parity, and every triple uses both rows by freeness. The first kind forces a singleton deletion. The second kind requires a vertex cover after those deletions, and $u+v$ is odd, so bipartite matching duality applies. This proves equality for arbitrary clipping and arbitrary prior pair purchases. Fixing the other row gives the symmetric test with the opposite shift. One can enumerate the smaller row. Unlike the middle-site formula, the number of binary choices is at most half the physical site count even for tiny $h$.

**Source payments in (259).** Denote the minimum residual source cover by $c_h(P)$. Then
$$
 \tau_h(P)/2\le c_h(P)\le\tau_h(P).
$$
Deleting both copies proves the first inequality and projecting a physical cover proves the second. In fact for the minimizing row choices, write $D=A\setminus S$ and choose any minimum vertex cover $C$ of $G_h(S)$. The projected cost is exactly
$$
 |D|+|F_h(S)|+\nu(G_h(S))-|D\cap(F_h(S)\cup C)|.
$$
This is an upper bound on $c_h(P)$ even for nonminimizing $S$. To minimize the projected bill at fixed $S$, one may instead take a minimum **weighted** cover with weights zero on $D$ and one elsewhere. Its cost is $\nu(G_h(S)-D)$ since every zero-weight vertex may be included. The resulting projected bill is
$$
 J_h(S)=|D|+|F_h(S)\setminus D|+\nu(G_h(S)-D).
$$
In fact $\min_S J_h(S)=c_h(P)$. Given an optimal source cover $T$, take $D=T\cap A$. Every forced site lies in $T$ and each edge left after removing $D$ and forced vertices meets $T$ outside both sets. Hence the bill is at most $|T|$, proving the reverse bound. In particular **all choices of the first row alone** suffice for an exact test of (259) after replacing its local summand by $\min(s,J_h(S_h))$. This does not require a separate search over projections. If $A=B$, the minimizing source deletion itself is among the choices for $D$, so the identity does not by itself shrink that source search space.

**Single-height consequence.** With $P$ empty and physical loss at least $R$ at a height, every $D\subseteq A$ satisfies
$$
 \nu(G_h(A\setminus D))\ge R-|D|-|F_h(A\setminus D)|.
$$
Thus whenever the forced set becomes small after a cheap first-row deletion, a matching of the remaining opposite-sign equations is necessary. The formula gives no optimizer-independent estimate making this inequality impossible.

[Seeded comparison](../erdos142-binary-join/row_matching_exact.py) · [Output](../erdos142-binary-join/row_matching_exact.log) verify both minima against direct cover recursion on 3,000 cases.
