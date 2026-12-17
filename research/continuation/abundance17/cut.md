# A finite test for the cost of eliminating completions

This note concerns triples in an interval of length \(3b\). Use the notation of transfer17. Fix a target residue \(i\) and a set \(X\) of sites of that residue outside the original union \(U\). Before any deletions form a bipartite graph on the original sites in the other two residues. Join two sites whenever they complete a triple with at least one member of \(X\). Every exterior witness uses exactly one site from each side. Multiple witnesses on a pair require just one edge.

Let \(c(X)\) be the minimum number of extra sites to erase to destroy all witnesses to \(X\), optimizing the initial choice of one deletion on each whole label outside the target row. Let \(d(C)\) count these labels touched by a vertex set \(C\).

## Two exact formulas

\[
 c(X)=\min_{C\text{ a vertex cover}}\big(|C|-d(C)\big)
     =\min_D\nu(G_X-D).
\]

Here \(D\) selects one site per whole label in the two retained rows. A crossing label supplies no free deletion in those rows. Any cover can be paid for by using one free deletion on each touched label and extending the initial choices arbitrarily. Conversely an initial deletion set together with extra erasures killing the witnesses covers all edges, at the displayed cost if erasures avoid the initial deletions. For fixed \(D\), the remaining cover cost equals maximum bipartite matching size by König's theorem.

Equivalently, fix the exterior universe \(W\) of all sites in the target row outside \(U\). For each real \(\lambda\ge0\),
\[
 \min_{D,S}\left(|S|+\lambda|F_{i,D}(S)|\right)
 =\min_{X\subseteq W}\left(c(X)+\lambda|W\setminus X|\right).
\]
Indeed for any erasures take \(X\) to be all sites with no surviving witness. Conversely, erasures realizing \(c(X)\) leave witnesses only outside \(X\). This formulation allows extra erasures on both retained rows.

## Implication at the hypothetical cutoff

Assume the cutoff inputs and matching saturation of transfer17 page 4. Put \(r=r_3(b)\). By transfer17 (3), uniformly in \(X\),
\[
 c(X)\ge r\,|X|/b-2t_i-o(r).
\]
Indeed take erasures attaining the minimum and use \(|F_{i,D}(S)|\le b-|X|\). Conversely use \(X=W\setminus F_{i,D}(S)\) and \(|W|=b-o(b)\) to recover (3). Thus the cost inequality has exactly the same strength in this regime.

For balanced internal labels, \(s\sim r\) and \(t_i=s/3\). For fixed \(0<\eta<1/3\), every exterior set of size at least \((2/3+\eta)b\) must cost at least \((\eta-o(1))r\). To contradict this necessary condition it suffices to exhibit even one such set with a fixed proportional shortfall in cost.

## A zero-cost test

Introduce a Boolean variable per site in the retained rows, true when selected for deletion. For each witness edge require at least one endpoint true. For each pair in the same internal label require at most one true. Force all sites from crossing labels false. This is a 2-SAT instance. It is satisfiable exactly when \(c(X)=0\), since unused free choices on whole labels can be filled after satisfying all clauses. More generally \(c(X)\) is the minimum number of site variables whose removal, dropping all clauses touching them, makes this instance satisfiable. Removed variables are paid erasures. If a whole label has no surviving site, one of its paid erasures can serve as its free deletion. Conversely an optimal deletion plan supplies a satisfying assignment after removing the paid sites. This does not assert polynomial time for the minimum removal problem.

This is a reformulation. It does not show that a low-cost set exists for a near-saturated matching.
