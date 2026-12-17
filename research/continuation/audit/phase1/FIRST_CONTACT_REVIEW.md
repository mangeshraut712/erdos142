# Independent review of the first contact argument

Reviewed 14 December 2026 at 18:27 UTC. The encodings in this note use the interval starting at zero unless marked otherwise.

## Scope and verdict

The reviewed manuscript is CRITICAL_SCORE.tex at SHA-256 331f2d5db258444701d8ecaf9d3a47c3becc37a321e8db071b80e863a0911110. The Lean entry point is FlatBridge.lean at b7a3b9ad89f304a8c2d8e7d3dd38e625bd792ab0f293b863e210e6d8920d558e. The other exact input hashes are in first_contact_inputs.sha256.

I found no invalid inference in the manuscript at these hashes. The reduction to a first contact, its size bounds, the matching count with rounding in both places, the projection estimate, and the use of the paired spectral bound check out. The first contact may have bounded t even as N goes to infinity. The current reductions are compatible with that case. The assertion that such contacts cannot occur on an infinite sequence is still missing. No finite example here certifies a failure of the limiting lower profile.

## Finite comparisons and Lean

For nonnegative z, min(1,2z) dominates z+z(1−z). The difference equals z² on z≤1/2 and (1−z)² otherwise. This requires no upper bound on z. For the reverse comparison at H, if u=e(B)/(Hm) is in [0,1), the slack of (1−u)1_B is mu(1−u) and the edge polynomial is (1−u)^k e(B). This proves feasibility at H. When u≥1 the score is nonpositive and an empty indicator suffices. The squeeze for Z uses only the uniform accuracy part of the sample optimizer theorem, with g=b⁴ and D_G between r and C_H. The other complexity statements of that theorem do not enter this implication.

The proof of the equivalence chooses a single fixed excess after passing to a subsequence. Rounding upward is harmless since r tends to infinity. For finite y the factor (y−1−ε)/y^k is strictly smaller than (y−1)/y^k even at y=1+ε. At y=k/(k−1) one must choose η just below y−1 because the sample may otherwise be too large. The text does so. For unbounded y the normalized expectation tends to zero. The term with 2^k belongs outside the limit.

I rebuilt LocalCuts, FractionalRounding, QuadraticBudget and FlatBridge from fresh copies of their source in first_contact/. No parent object was used. The proof tools were Lean 4.34.1, a single thread, autoImplicit=false and warningAsError=true. The newly built declarations of FlatBridge report only propext, Classical.choice and Quot.sound. I read the fully printed signature of flat_bridge and the definitions of LargeUpper and edges. Its assumption is an all-subsets score bound on an arbitrary finite simple uniform hypergraph, with every edge contained in V. The conclusion quantifies over every nonnegative feasible vector, including coordinates above one. Substituting U=C_H in that conditional implication proves the middle finite comparison in the manuscript. The Lean result does not prove the score hypothesis for U=(1+o(1))r, the first-contact theorem, any algorithmic claim, or an asymptotic estimate.

## The contact and its matching bound

At t=1 deletion gives C_1=r. At H the witness bound is strictly above the contact barrier because W(H)<2 for finite H. Left limits suffice at a change of the maximizing set. Holding the chosen maximizer fixed gives the difference quotient δ(W(t)−W(u))/(t/u−1), which tends to δtW′(t)=δ/A(t). Inclusion minimality makes the inside degree bound strict. It follows that ke<tm and h e/t<C_t, consistent with both upper bounds in the window. The exchange inequality is exactly the global score comparison, after isolating the edges entirely in B minus S.

A maximal matching covers every edge. This gives more than δr/k members in one matching. In the repeated rounds put c=binom(k,2)² and q=ceil(kt/(2c)). Immediately before any indicated round at most q−1 rounds have been played. Since q−1<kt/(2c), the total deletions are strictly below (kt/(2c))c·e/(kt)=e/2 once e/(2kt)≥1. This last condition follows uniformly from r/A(H)→∞. In particular there is no hidden assumption t→∞. For any pair of integer sites, the two positions in an increasing word determine the step and all other sites when they exist. Thus the stated bound on the number of edges removed by one selected member is valid. A shared vertex in two different rounds remains allowed.

## Dispersion and spectral dependencies

The weight w charges every edge equally among its k sites. For a retained set T, crossing edges only lower its weight sum relative to its own score. The circle projection deletes marked middle sites and resolves bin collisions. An ordered progression of distinct surviving bins lifts to an original progression by the second-difference argument. Its source may be in descending order. The underlying edge is then counted once, and injectivity on the retained sets prevents multiple charging. The complete product with a free high digit in base 2a does multiply both cardinality and edge count by exactly r_k(b′). The result for cyclic groups means the same sumset of the embedded T. It uses no optimizer on the larger cyclic group.

For the spectral invocation, the parent section ps states a sufficient form of its inputs immediately after the theorem. The law here gives m(v)≤L+log a+2v by Parseval, and the atom restriction gives µ≤(ka/h)ν. Therefore its physical mass test at threshold exp(−v)/2 implies the inequality se:physical with J=1+log a. The proof of se:weighted directly uses this test, character orthogonality and Cauchy–Schwarz. The information comparison sb:info uses the same weighted bound, including when the other factor has no spectral restriction. The small-level recurrence sb:rec and the proof of ps then apply to this input without inserting a separate log of the edge degree. The prime-cycle arc argument gives a nontrivial gap exp(−O_k(J)) for log a=o(log N), since the +1 in the arc count is then negligible. Inversion uses the gap on a positive fraction of the slots and the paired moment bound on the rest. The hypotheses are for independent additive draws. They do not imply anything of the same form for the k correlated sites in one progression. The finite sampling proof in FINITE_PAIRED.tex supplies a separate route under the same atom and sumset hypotheses.

## Independent finite examples

The C program first_contact_bits.c visits all 2^26−1 nonempty bit masks once. At each step d it intersects the mask with its shifts by d and 2d. Further intersections of that triple mask with itself shifted by d or 2d count the length-four or length-five words. Each mask contributes to the table for its largest occupied site, followed by cumulative minima in the interval length. This uses neither zeta transforms nor incremental charging at the new endpoint. It matches all 1,131 cardinalities in the 78 input profiles. The companion script verifies every witness, including the sample with 23 edges and denominator 18,475,776.

There is an explicit finite first contact for k=3, N=26 and δ=1/32. Here r=11 and C_3=11+1/3<11(1+δ). Throughout [3,4] the maximizing score is 14−8/t, since this is true at both endpoints and each competitor is affine in 1/t. The difference from the barrier has positive derivative on [3,4] because 8>4δr. Rational upper and lower bounds for the two nested logarithms place the unique first contact strictly between 3.1 and 3.3. A 14-site minimizing mask in the input has all inside degrees at most three and all outside insertion costs at least four. The asymptotic rounding estimate for the number of matching rounds is not assumed at this small length.

Additional checks covered 2,333 feasible weight vectors including 358 with some entry greater than one, 1,022 degree tests, 42,616 exchanges, 17,720 weight shares and 95,880 rounded round counts. The finite projection test used 45,796 rational rotations/translations and checked 16,007 lifted edges. This last test checks the lifting logic and sample outcomes. The expectation proof still uses uniform circle variables.

## Optional refinements

1. For a weighted projection choose one survivor in each bin by independent continuous priorities, and also discard all marked sites. Each fixed site loses to a competitor with probability at most (|T|−1)/(2s) by a union bound over earlier priorities, where s is the bin count. Its marking probability is at most 2(D−1)/s. Since D≥2|T|−1, survival is at least 1−9(D−1)/(4s). At s=5D this improves 2/5 to 11/20. At s=floor(9D/2) the survival bound is strictly greater than 1/2. For T=B with u=1, taking high digits 0 and 1 in base 2s therefore forces 3s>N. In particular |B+B|>2N/27 for every such optimizer.
2. One can charge a selected member for itself once, then at most binom(k,2)−1 other edges for each of its pairs. Put c′=1+binom(k,2)(binom(k,2)−1). If e≥4(kt)², the same procedure supports at least floor(kt/c′) rounds. Indeed before the last round the cost is at most (kt−c′)(e/(2kt)+1)≤e/2, and the size condition holds eventually since t≤H is polylogarithmic. This refinement was checked at 24,981 parameter tuples. Neither refinement is essential to the main estimates.

## Reproduction

Run in the private phase1 directory with the same parent input hashes.

~~~sh
umask 077
shasum -a256 -c first_contact_inputs.sha256
sh first_contact_replay.sh > tmp/replay-first-contact.log 2>&1
cmp first_contact_lean.log tmp/replay-first-contact.log
export TMPDIR="$PWD/tmp"
cc -std=c11 -Wall -Wextra -Werror -O3 first_contact_bits.c -o tmp/first_contact_bits
tmp/first_contact_bits > tmp/first_contact_bits.txt
cmp first_contact_bits.txt tmp/first_contact_bits.txt
python3 -B first_contact_check.py > tmp/first_contact_checks.json
cmp first_contact_checks.json tmp/first_contact_checks.json
~~~
