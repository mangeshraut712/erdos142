# Simultaneous displacement tests

MIXED_ANCHORS.tex is a standalone short section, labels prefixed `ph:`. It needs amsmath and amssymb. The Varnavides step uses an arbitrary shorter interval comparison, with the implied finite coefficient stated explicitly. The physical law in this version is uniform on the whole group. It gives an averaged lower bound on integers after excluding wraparound, but does not transfer that lower bound to zero displacement.

Reproduction from this directory uses the following commands.

```sh
umask 077
python3 -B mixed_anchors_check.py >tmp/anchor-check.json
cmp mixed_anchors.json tmp/anchor-check.json
sh lean_check.sh MixedAnchors.lean >tmp/anchor-lean.log 2>&1
cmp mixedanchors.log tmp/anchor-lean.log
tectonic --untrusted --only-cached --keep-logs -o tmp mixanchordoc.tex
```

The exact tests compute posterior identities and pairwise displacement counts, the two-strategy game and convex quadratic minimum, and integer lifting in small cases. MixedAnchors.lean proves the finite matrix implication via Sion's minimax theorem on the full simplex with arbitrary nonempty finite index set. It also verifies four supporting arithmetic statements. It does not formalize the probabilistic reduction to that matrix inequality. All five axioms listings contain only the three usual foundational axioms or a subset thereof. The initial Lean draft used a deprecated simplex name and an incorrect argument order. Both were replaced before the passing run. The rendered two-page preview was inspected.
