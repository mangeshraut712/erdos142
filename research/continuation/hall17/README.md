# Private checkpoint hall17

Base 61362eb1fac09d59f0da5765848fceede614be73. No external review, publication, submission or priority claim.

Read note.pdf or note.tex. The argument compares near-extremal row sizes with the largest matching in a bipartite graph after arbitrary choices of one cross pair per conflict. It gives a strict four-scale gap for families with sufficiently few disjoint designated pairs and an obstruction at isolated lengths subject to the hypotheses of joint17. The general theorem is open. The new examples pass the stated marginal tests and the parity conflict tests in two distinct regimes. The dispersed examples are provably too small relative to the true rank.

Two internal reviewers checked the written proof. This is not a full formalization. Run sh verify.sh here for hashes, four Lean arithmetic replays and exact Python tests. Use tectonic -C note.tex and sh diagnostics/preview.sh to build and review the private PDF. Prior notes in the manifest remain unchanged.

The finite tests compare free union ranks with matching computations on all pairs of free subsets in seven sites for k=3,4. They exhaust designations when there are at most four conflicts, and verify constructions attaining the exact minimum more generally. They test the four-row bound at lengths 4,8,12,16 for triples, and the neighborhood inequalities at six sites for k=3,4. Tag separation and projected conflicts are checked on representative small blocks. The unbounded example depends on the earlier survive17 construction. These tests do not generate its huge instances. Lean checks scalar arithmetic after combinatorial inputs, not the graph, density, rank or asymptotic claims.
