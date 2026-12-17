# Private checkpoint repeat17

Read proof.md. This is a conditional improvement on the joint17 isolated cutoff at k=3, with additional results for integer sets with few four-term progressions. No proof of a uniform gap, no count of all exceptional lengths and no independent review or machine verification of the asymptotics. No public distribution.

For triples the list bound improves from 5/3 to 12/7 in units of T/log N. This statement assumes the cutoff and concerns any list covering all but a vanishing fraction of the optimizer's triples. It does not apply to a generic induced matching. The next gap is forcing common directions to cover three sites at once, or exploiting near-maximal rank to forbid many unrelated directions covering them separately. The last example shows the danger of dropping the rank hypothesis.

Run sh verify.sh in this directory with Python 3. test.py checks the role table, integer moves with a greedy disjoint choice on subsets through 14 sites and five tensor constructions. audit.py independently enumerates disjoint choices within subsets of 12 sites and checks the finite Cauchy bound and removal on those subsets. Both scripts are from this session. They do not verify the limiting proof. The pinned prior papers supply conditional hypotheses, previously used standard theorems and comparisons. No novelty claim.
