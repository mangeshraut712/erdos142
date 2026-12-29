# Erdős #142 · Findings toward an asymptotic formula

**Mangesh Raut · Research through 29 December 2026 · Open · Resumed**

[Solution and proof status](FINAL_SOLUTIONS_AND_PROOFS.md) · [Research plan and public sources](RESEARCH_PLAN.md)

**Translation arrays, (381)–(384).** [CB](ERDOS_142.md#cb-many-translations-at-each-height) separates the defects of different tests. Under the BF density and B1 gap hypotheses, for fixed $0<\eta<1/2$ and $\rho=g/n$ this gives $M\sim\rho^{-1/2+\eta}$ tests with at least $(1-o(1))\delta g/3$ paths each and globally distinct marked pairs. The tests use separate switches. To contradict the gap, seek an upper bound below $M(b-|Z|)$ in (383) by counting only triples extending to active progressions. This bound and (259) remain open. [Checks](../erdos142-shift-grid/checks.log).

**One maximum and its translates.** [CA](#ca-switching-a-single-maximum-by-translation) gives a switch test for (259) with fixed boundary sites. In the trimmed network the rank gap forces paths with distinct marked pairs at every BF height.

**Optimizer conflicts in (259).** [BZ](#bz-paying-for-conflicts-between-two-rows-in-259) gives an exact resource cover for directed switches. It also exhibits three omissions that are pairwise feasible but jointly impossible without a common projection.

**Parity and odd cycles.** [BY](#by-splitting-the-new-sites-by-parity) gives disjoint witnesses using at most two progressions, then optimizes the splitting by deleting vertices to make a graph bipartite.

**Optimizer insertions.** [BX](#bx-insertion-obstructions-for-a-genuine-price-optimizer) tests simultaneous omissions on the original progressions and bounds the cost of hitting minimal obstructions involving both rows.

**Simultaneous packing.** [BW](#bw-leaving-one-site-of-each-mixed-progression-unmatched) forces disjoint mixed progressions with freely chosen unmatched representatives. For $k=3,4$ it reaches the original demand at every BF height under the gap and density assumptions.

**Restoring old sites.** [BV](#bv-restoring-old-sites-along-directed-paths) replaces the full overlap charge by a directed boundary and forces short conflicts on disjoint progression sites even for poor overlap.

**Replacing one row.** [BU](#bu-replacing-one-row-and-keeping-the-other-flexible) retains half the rank gap for repairs in the BS near-equality case. It gives an exact matching formula when a genuine maximum in the other row is held fixed.

**Shorter tests from a matching.** [BT](#bt-transferring-a-matching-to-many-first-halving-tests) transfers the BS matching into a sequence of halving tests with a new loss coefficient. It also separates uniform sparsity below price two from persistent excess at a fixed price.

**Transition near price one.** [BS](#bs-a-transition-near-price-one-at-the-first-halving) identifies a branch in which near equality forces a nearly saturated induced matching on the parent. Above the transition the shorter optimizer incurs nearly the entire halving deficit.

**Omissions and shared payments.** [BR](#br-using-ordinary-progressions-to-pay-for-mixed-words) gives an upper bound on the cost in (259) by matching mixed word groups to choices of omitted sites. It also quantifies the loss for a shorter optimizer at a price just above one.

**Across prices.** [BQ](#bq-one-length-for-the-original-cap-and-the-whole-price-interval) selects a steeper first-halving slope while retaining excess at the original cap. At near equality it produces a single price with excess and small row deficits for two partitions.

**One rank controls many strides.** [BP](#bp-testing-all-smaller-strides-at-one-rank) rules out the smallest BO slope above $(1+\epsilon)\log N$ subdivisions through $T$. Two partitions give an exact price reduction and a stronger loss at some halving in a chain.

**Sparse rows.** [BO](#bo-a-joint-selection-and-a-test-for-sparse-rows) selects a single interval with a halving gap and a supporting price. If the halving loss is of the smallest permitted order, each parity row and each consecutive half contains a positive share of the priced optimizer's edges.

**Restarting B1.** [BN](#bn-restarting-b1-at-a-short-row) selects lengths where every residue rank sum is at least a prescribed fraction of the score. Equations (289)–(296) separate small excess from a fixed halving loss.

**Switching optimizers.** [BM](#bm-a-directed-cut-bound-over-genuine-optimizers) gives a directed cut certificate for (259). The finite case succeeds after a switch between genuine maxima. The uniform B1 estimate remains open.

**Combined covers.** [BF](#bf-eliminating-internal-words-with-one-common-deletion) removes internal words using one common deletion under the density estimate. [BG](#bg-simultaneous-saturation-on-a-whole-arithmetic-progression) forces simultaneous rounds throughout a subprogression under B1. [BH](#bh-the-exact-saving-from-sharing-deletions) computes the exact saving from sharing. The crossing upper bound remains open.

**Testing (259).** [BE](#be-testing-259-by-residue-classes) separates the column costs from actual crossings. On a B1 sequence (264) forces modular progressions for all maximum half-sets on most levels and moduli in the stated sampling scheme. The cost of the realized words remains open.

**Odd heights.** [BD](#bd-odd-defects-and-bipartite-matchings) gives a matching upper bound for odd defects and sharpens the count of active heights per pair for triples. Equation (259) is a sufficient inequality still to be proved.

**Packing bounds.** [BB](#bb-pair-covers-and-the-cost-of-stopping-the-rounds) gives a finite upper bound and an inverse estimate for (243). [BC](#bc-what-optimality-alone-forces-for-three-terms) shows that maximum triple-free sets force many rounds at defect $h$ or $2h$. The upper bound needed at the prescribed odd heights remains open.

**27 December update.** [BA](#ba-removing-repeated-sites-and-extra-linear-relations-at-every-fixed-length) selects packings across different heights without using any pair of distinct sites twice. Under AG.2 it removes repeated entries and all additional bounded translation-invariant relations for every fixed progression length. The prime-weight contradiction remains open.

**Shared occupancy, 26 December.** [AR](#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) selects one length and price with a rank test for qualifying primes and a constraint on the steps of every optimizer there. AO excludes the earlier numerical assignment. AP and AT distinguish exact site data from availability of arbitrary competitors. AQ reduces the weight sufficient for contradiction. AS, AU and AV give further genuine interval tests. AW improves the mixed-prime constant to $4/3$. AX gives a further gain at positive penalty fraction. [AY](#ay-a-prime-weight-test-on-one-actual-shorter-optimizer) and [AZ](#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) give direct tests of the occupied sites and necessary packing conditions. The general lower bound is still missing.

**26 December review.** AG transfers a published quantitative upper bound to the score under an explicit hypothesis. A1 remains open. AH proves the two-piece rate outside a quantified exceptional set of dyadic blocks. AI sharpens the block count to $O_{k,\delta}(\sqrt J\log J)$ for genuine fixed score excess. The model in AI.2 attains this order numerically. AJ excludes its exact large-length ranks by shared-site counting. AK rules out the two-unit perturbation and all fixed additive errors on those plateaus. B1 need not have such plateaus. AL compares all prices on the same residue tests and excludes the earlier two-line score family. AM gives an exact individual-prime test for (166). AN bounds the qualifying weight from a single shorter score and tests the argument with integer step counts. The aggregate B1 exclusion remains open. AF can exclude candidate repairs but cannot supply the cheap grid needed by Y.6.

This is the working record for the interval problem. Keep future findings here. The original proofs, programs and logs are recoverable from the local snapshot described in [Evidence and recovery](#evidence-and-recovery). The labels A1–D5 retain their meanings from the earlier proof map.

**Target.** In $[N]=\{0,\ldots,N-1\}$ let $r_k(N)$ be the maximum size of a set containing no nonconstant arithmetic progression of length $k$. Such sets are called free. For each fixed $k\ge3$ seek an independently specified $f_k$ satisfying

$$
\frac{r_k(N)}{f_k(N)}\longrightarrow 1\qquad\text{as }N\to\infty\text{ through all integers}.
$$

Write $\rho_k(N)=r_k(N)/N$ and $E_k(N)=-\log\rho_k(N)$. Logs are natural unless marked. The equivalent precision requirement for predicting $E_k$ is additive $o(1)$. A constant additive error of one can change the predicted size by a factor of $e$.

## What would finish the proof

| Step | What we have | What is still needed |
|---|---|---|
| [A. An estimator](#a-the-estimator) | A finite comparison and an algorithm for approximating the optimum. | Prove A1, a uniform bound on the score of sets with progressions. A2 and A3 then give the desired formula. |
| [B. Exceptional lengths](#b-exceptional-lengths) | Failure of A1 forces a quantitative gain in density on every fixed subdivision of selected intervals. | B2 would contradict that gain. The rate and the choice of interval both matter. |
| [C. Rows for triples](#c-rows-for-triples) | At the original prime the desired rank comparison separates into two nonnegative errors. | Control both errors on the same primes. Then connect the comparison to a contradiction. This route treats $k=3$ only. |
| [D. Signed defects](#d-signed-defects) | One coordinated construction bounds one of those errors. Low cost forces rigid local behavior. | A useful pair must work at the required length and dilation. The failed-witness test (24) always gives zero. |
| [I. Arithmetic supersaturation](#i-arithmetic-supersaturation-without-smoothness) | At the original price, every optimizer supports large families of modular progressions for many shorter periods. | Use the excess above the free maximum to force ordinary progressions. The affine improvement test in I.3 fails below that maximum. |
| [J. Counting ordinary progressions](#j-what-25-implies-about-ordinary-progressions) | (29) converts the fold cost to a lower bound. For triples, (31) blocks the exact low-cost test except on at most $126m$ periods. | Use the full ordinary edge set of the true optimizer. Above-rank examples limit both the cut and rank arguments. |
| [K. Ordinary completions](#k-reconstructing-ordinary-completions-from-free-subsets) | Every original optimizer admits simultaneous tests on disjoint free samples in (34) and (37). A perturbed optimizer gives (35). | Prove (36) with the ordinary-count check. Linear tests alone can predict twice the true rank for triples. |
| [L. From hits to rank](#l-from-simultaneous-hits-to-a-rank-bound) | Coordinated lists on a genuine optimizer recover all edges. A fractional cover and a graph give (39). The rank gain (42) excludes a common-spacing obstruction for triples. | Obtain the cover with small total rounding cost, or exploit the residual matching in (41). The fractional cost alone fails. |
| [M. Joint deletion costs](#m-joint-deletion-costs-on-one-optimizer) | (46) and (51) combine a fractional price with weighted contradictions. M.8 forces disjoint progressions or repeated families of short odd cycles under a cheap cover. | Find the cheap cover and rule out both alternatives using global optimality. The isomorphic graphs in M.6 have different repair costs. |
| [N. Testing all sizes](#n-a-change-of-price-and-a-test-at-every-cardinality) | A1 failure would force (57), a lower bound at every size on the same interval, at a selected real price. Cheap fractional deletion then requires large exterior surplus. | Control the average degree in N.12. A subpolynomial price alone fails for triples by (75). |
| [O. Complementary exchanges](#o-complementary-exchanges-at-a-single-price) | Two optimizers yield a signed cut inequality. Most nearby translates give disjoint copies with a repair bound (79). | Find a cut that splits many old triples with few new triples after degree capping. The direct real quadratic bound fails. |
| [P. Counting optimizers](#p-counting-entire-families-at-a-supporting-price) | Under (57) the log count of genuine optimizers is $O_k(d)$. Formula (80) includes score slack. | P.6 and P.8 rule out using pair counts and vanishing density alone. The added edges in P.8 are artificial. |
| [Q. Residue rows](#q-ordinary-progressions-across-residue-rows) | Conditional residue counts at every position of an ordinary edge are nearly uniform for most coprime tests. | The marginals in (89) alone lose the total incidence count. |
| [R. Signed defects](#r-signed-defects-with-a-prescribed-spacing) | Moving many copies forces a large packing (94) even after imposing the spacing congruence (93). | Rule out these simultaneous packings for an optimizer in the N.12 range. |
| [S. Repair cost](#s-testing-the-slope-directly-by-quadratic-row-shifts) | The exact slack in a repaired image is (99). | Find one cheap repair at the original price. |
| [T. A single magnitude](#t-a-single-error-magnitude-at-the-original-price) | The exact average (100) reduces a sufficient test for triples to both signs at one magnitude. | A cheap magnitude must also pass the row enlargement test (102b). |
| [U. Simultaneous shifts](#u-compatibility-across-ordinary-progressions) | Breaking a fixed fraction of old triples changes quadratically many formerly empty residue equations for typical large primes. | Control how many of the changed equations actually produce triples. |
| [V. Price one](#v-a-separate-necessary-test-at-price-one) | A positive proportion of disjoint triples in a price-one optimizer would refute A1. At most two occur through 128. | No asymptotic bound or counterexample family follows. |
| [W. Arbitrary heights](#w-the-slope-test-at-almost-every-integer-height) | For almost every height, (108) credits every old progression removed and omits all signed words using an old pair. | Beat the cost threshold on a fixed positive fraction of heights. |
| [X. Choosing lengths](#x-selecting-lengths-that-resist-concentration-in-residue-classes) | A1 failure permits the simultaneous score gaps (110). Affordable repairs must retain the exterior mass in (112). | Use this restriction in the cost test on the same optimizer. |
| [Y. Short heights](#y-lowering-the-height-range-to-the-price-scale) | Every progression of heights satisfying (118) has a fixed fraction resisting cheap repairs. | Find just one progression on which every height admits a saving, or use the prime variant of Y.6. |
| [Z. Composite moduli](#z-simultaneous-residue-restrictions-for-composite-moduli) | At almost every modulus, (120) bounds the sites in any collection of at most $s_p$ classes. The lower bound survives deleting many such collections. | Control the signed words that remain after (123). |
| [AA. Constructing repairs](#aa-constructing-repairs-and-eliminating-grids-with-doubles) | For triples, (125) rules out a whole cheap grid with many doubles. (127)–(129) give constructive tests and genuine finite repairs. | Find a grid that avoids this obstruction. |
| [AB. Shortening](#ab-what-a-cheap-height-would-force-after-shortening-the-interval) | A cheap height forces the arc test (132) and, for eligible moduli, mass in every class. | Control the sites inside classes, on the same selected interval. |
| [AC. Matching ordinary data](#ac-equal-ordinary-progressions-with-opposite-repair-costs) | Actual integer sets with the same old edges and residue counts can have opposite bills throughout a grid. | Both fail outside insertion. Use full optimality. |
| [AD. Removing a row](#ad-constructing-a-repair-by-deleting-a-row) | A one-site repair works in a seven-term example before screening. Cheap heights force approximate uniformity at exact divisors by (137). | Find a repair inside the occupied rows. |
| [AE. Local degrees](#ae-local-degrees-at-twice-a-cheap-height) | For triples, (139) forces many screened incidences of each orientation at $2t$ near almost every site at a cheap height with small overlap. | Force a deficiency in one orientation on a positive fraction of sites. |
| [AF. All divisors](#af-a-row-construction-for-every-divisor) | (137) holds at every divisor. For triples, (142) forces the same partner pairs to work simultaneously for divisors up to any $Q=o(D)$. | Bound the number of these pairs in the same residue class on the original optimizer. |
| [AG. Absolute bounds](#ag-transferring-an-absolute-bound-to-the-score) | (146) transfers rank estimates to the score. The quantitative input in AG.2 yields (147). | Compare with the actual rank at the same length to relative error $o(1)$. |
| [AH. Joining two pieces](#ah-the-exact-cost-of-joining-two-free-pieces) | The exact minimum is (148). The construction in (151) achieves the target rate uniformly on most dyadic blocks. | Exclude concentration of B1 selected lengths in the exceptional blocks of AH.4. |
| [AI. Score excess by block](#ai-counting-blocks-with-genuine-score-excess) | (155) confines all fixed excesses to $O_{k,\delta}(\sqrt J\log J)$ blocks. This order is sharp for the stated numerical tests. | Find a constraint involving common site assignments that rules out the surviving clusters. |
| [AJ. Sliding windows](#aj-shared-sites-in-sliding-residue-windows) | (158) couples the same occupied sites across strides. Equation (159) excludes the exact AI rank plateaus. | Obtain a loss robust to the perturbation in AJ.3 and to B1 sequences without plateaus. |
| [AK. Squared deviations](#ak-squared-window-deviations-overcome-bounded-additive-errors) | (161) holds for ranks and scores. It excludes the two-site modification of AI. | Treat nonflat profiles without assuming an earlier plateau. |
| [AL. All prices](#al-one-set-of-residue-tests-for-the-entire-price-interval) | (163) bounds simultaneous shortfalls without assuming flat ranks. AL.3 excludes the AI and AK.4 two-line scores. | Force (166) on actual optimizers, accounting for the alternative numerical curve in AL.4. |
| [AM. Threshold for (166)](#am-an-exact-threshold-for-166) | (168) decides each prime. (169) is sufficient at the endpoint and (170) controls all tolerances together. | Force a contradiction from B1 using the total qualifying weight, or violate the necessary rank inequality (171). |
| [AN. Qualifying weight](#an-how-one-short-interval-can-supply-many-primes) | (173) counts disjoint prime ranges. The model (176) passes the step comparisons with only $O(t)$ qualifying weight. | Derive (172) at sufficient scale or exploit exact restrictions of a common set. |
| [AO. Shared runs](#ao-shared-occupied-runs-and-the-cost-of-a-qualifying-prime) | (181) excludes AN by exact site counts. (184) discounts repeated step charges. | Control the remaining charges. |
| [AP. Complete row restrictions](#ap-exact-row-restrictions-still-leave-a-gap) | Actual sets in restricted families realize the gains and only $O(t)$ qualifying weight. | Use competitors beyond these families. |
| [AQ. Every optimizer](#aq-testing-a-qualifying-prime-against-every-full-optimizer) | (188) and (AQ4) lower the sufficient threshold. (193) detects row savings. | Prove a lower bound on the optimized internal cost. |
| [AR. Joint selection](#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) | (195) certifies primes using only shorter ranks. (199) constrains all their divisors at once. | Force enough smaller ranks into the certified range. |
| [AS. All prices](#as-when-row-reoptimization-removes-a-prime-entirely) | (201) tests all prices. (202) handles triples with at most seven sites per row. | The smaller moduli in B1 remain. |
| [AT. All affine restrictions](#at-all-affine-restrictions-and-zero-qualifying-weight) | In a restricted family the B1 gains coexist with zero qualifying primes. | Use full interval optimality. |
| [AU. Exterior sites](#au-what-full-interval-optimality-forces-at-a-cluster-boundary) | (209) excludes certain separated block optimizers. (211) limits periodic replacements. | Treat irregular occupancies. |
| [AV. Initial price range](#av-the-initial-price-range-supplies-no-primes) | (213) excludes low scores from the prime test. | Force witnesses outside this range. |
| [AW. Mixed strides](#aw-a-sharp-partition-bound-for-mixed-prime-strides) | (219) improves the B1 constant to $4/3$. (221) gives a matching obstruction for full partitions. | Use additional properties of genuine optimizers. |
| [AX. Omitting the ends](#ax-an-improvement-using-the-end-occupancies-of-a-genuine-optimizer) | (223) beats that constant for a positive penalty fraction. | Force qualifying weight even at small penalty fractions. |
| [AY. One shorter optimizer](#ay-a-prime-weight-test-on-one-actual-shorter-optimizer) | (227) certifies a union of prime intervals. (229) forces many words at prescribed differences. | Prove a cheap deletion for some height. |
| [AZ. Two interleaved copies](#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) | (231) tests binary lifts. (233) forces mixed packings for every pair at one length. | Show some required packing cannot occur. |
| [BA. Different heights](#ba-removing-repeated-sites-and-extra-linear-relations-at-every-fixed-length) | (239) controls deletions and (243) prevents repeated pairs across heights. | Find an upper bound incompatible with the required packings. |
| [BB](#bb-pair-covers-and-the-cost-of-stopping-the-rounds) and [BC](#bc-what-optimality-alone-forces-for-three-terms). Pair covers | (246) controls unused heights. (251) forces one of two defect sizes for triples. | Establish a sufficiently cheap cover for the odd heights. |
| [BD. Odd heights](#bd-odd-defects-and-bipartite-matchings) | (253) optimizes the choice of opposite-parity pairs. (255) bounds the rounds. | Force a small cut or prove (259). |
| [BE. Testing (259)](#be-testing-259-by-residue-classes) | (260) gives the exact capped cost. (264) constrains all maximum sources simultaneously. | Bound the realized crossings together with the internal column costs. |
| [BF](#bf-eliminating-internal-words-with-one-common-deletion), [BG](#bg-simultaneous-saturation-on-a-whole-arithmetic-progression) and [BH](#bh-the-exact-saving-from-sharing-deletions). Combined cost | (266) bounds a pair by $k$ heights. (272) gives the exact saving. | Find an independent upper bound for a crossing cover or prove (273). |
| [BI. Index distances](#bi-which-crossing-words-can-share-a-pair) | (275) constrains shared pairs. (278) prices the residual words. | Bound the cost of thinning the crossing family at a single height. |
| [BJ. Low degrees](#bj-a-direct-upper-bound-by-removing-low-degree-sites) and [BK. Opposite costs](#bk-identical-joint-residues-can-give-opposite-combined-costs) | (279) upper-bounds the combined price. (284) separates sources with identical residues. | Use optimality to control the surviving rows. |
| [BL. Exchanges](#bl-exchanging-sites-while-preserving-genuine-optimality) and [BM. Directed cuts](#bm-a-directed-cut-bound-over-genuine-optimizers) | (287) and (288) allow a choice among genuine optima. | Prove a saving at the demand and lengths specified by B1. |
| [Other routes](#other-routes) | Counting, matching, separation, templates and analytic bounds offer different partial conclusions. | Each has a separate missing implication. None currently supplies the all-length estimate. |

**Direct route to the goal.** Prove B2 on the selected sequences of B1. This would give A1 without any assumption about prime-row optimizers. A proof for triples would settle this route only for triples. An example with persistent excess would refute A1 while leaving the original problem open.

**Reading the evidence.** A written result is a claim with a derivation in the notebook. A finite check covers its stated cases. A formal check covers the encoded statement under its stated assumptions. An obstruction rules out the specified inference only. No outside review or complete formal proof of #142 is claimed.

**Where the repair argument stops.** N.12 asks whether the average degree of a genuine optimizer is $o(v/\log H)$ under the supporting power (57). A failure would force costly repairs on a fixed fraction of **every sufficiently long arithmetic progression of heights** in (118). For triples, a height $t$ measures the error $|x+z-2y|=t$. Deleting $Z$ costs $v|Z|$ minus the number of ordinary triples it destroys. Add half the count of surviving signed triples, skipping any that use a pair lying on an original ordinary triple. Endpoints are unordered. On a failure sequence, (108) forces this total to be at least $(\log 2-o(1))e$ at almost every height, where $e$ counts the ordinary triples.

**Latest local test.** For triples at a cheap height with small overlap, AF.3 forces more than $v\exp(\sqrt D)$ incidences in each orientation at almost every retained site. For each site and orientation the same partner pairs work modulo all divisors of $t$ up to any $Q=o(D)$. The test also applies when $2t$ lies outside the proposed grid.

**Latest construction test.** For triples, (125) rules out grids containing a positive fraction of pairs $t,2t$. Almost every such pair costs at least $(1/2-o(1))vm$ in total. For general $k$, shortening the interval gives a necessary distribution test in (132) after a separate selection. At each cheap height, (137) controls the full residue law at all its divisors by AF.1. All 462 initially expensive cubic cases in AD.4 resist every screened repair in their price intervals. The limiting problem remains open.

**One sufficient next step.** On the same optimizer, find an arithmetic progression as in Y.6 where every height admits a repair saving a fixed fraction of $e$ below the threshold. The deletions may vary by height. The threshold for general $k$ is $e\log(k-1)$ with the weights in (108). Alternatively, save on a positive fraction of the prime multiples in Y.6. Z.4 allows deletion of many collections of residue classes at negligible cost. W.5 explains why a finite version can fail even for a unique optimizer. Neither saving has been proved.

## A. The estimator

### A1 · The missing score bound

Let $e_k(B)$ count increasing $k$-term progressions in $B$ once. Put

$$
b=\lceil\log_2(2N)\rceil,\quad g=b^4,\quad G=g^{k-1},\quad H=2^kG,\qquad
C_v(N)=\max_{B\subseteq[N]}\bigl(|B|-e_k(B)/v\bigr).
$$

Write $r=r_k(N)$ in this section. We always have $C_H\ge r$. The open target is to exclude $C_H\ge(1+\delta)r$ on any unbounded sequence for fixed $\delta>0$. Equivalently, the normalized minimum number of progressions must satisfy

$$
\liminf_{N\to\infty}
\min_{|B|=\lceil(1+\eta)r\rceil}\frac{e_k(B)}{rG}
\ \ge\ 2^k\eta \qquad (0<\eta\le1\text{ fixed}).
$$

The ceiling applies after multiplication. The forward implication follows from $e_k(B)\ge H(|B|-C_H)$. The reverse uses a fixed excess grid and sampling larger sets down to the required sizes. At $k=3$ the target coefficient is $8\eta$ at scale $r_3(N)b^8$. Divergence of the left side would be stronger than required. The equivalence of the criteria leaves their truth open.

### A2 · A finite comparison we can reuse

For $z_x\ge0$ put $s(z)=\sum_xz_x$, $Q(z)=\sum_x z_x(1-z_x)$ and $\mathcal P(z)=\sum_F\prod_{x\in F}z_x$, where $F$ runs over progressions. Define

$$
D_G=\max\{s(z):\mathcal P(z)\le GQ(z)\}.
$$

Coordinates may exceed one. A maximum free set gives a feasible indicator. Independently keep site $x$ with probability $\min(1,2z_x)$. Its probability is at least $2z_x-z_x^2$. Expected size is at least $s+Q$, while the expected progression penalty at price $H$ is at most $2^k\mathcal P/H\le Q$. Some outcome scores at least $s$. Hence

$$
r\le D_G\le C_H.
$$

This comparison also works on finite uniform hypergraphs. That generality applies to the comparison alone. The missing gain in A1 needs arithmetic information.

### A3 · From the comparison to a computable answer

The short-list algorithm enumerates sparse records, candidate supports and a rational derivative grid. For a trial $w$ set $R(w)=\sum w_x^2+\mathcal P(w)/G$. When $s(w)>0$ scale it by $\min(1,s(w)/R(w))$. The resulting vector is feasible by homogeneity. Retain the best feasible mass $Z_g$. The written approximation theorem gives, with $L=\lceil\log_2(2g)\rceil$,

$$
(1-L^{-1+o(1)})D_G\le Z_g\le D_G.
$$

The approximation uses no unknown rank as input. Its stated work bound, up to polynomial factors in input length, is $\exp(O_k(D_G L^{18}/g))$. The finite optimum $D_G$ already specifies a candidate independent of $r_k(N)$. Its computational version is $f_k(N)=Z_g([N])$. **If A1 holds**, A2 squeezes $D_G/r$ to one and A3 gives $Z_g/r\to1$. The construction and approximation theorem are written proofs. Finite Lean results cover parts of the comparison and reduction.

A second short-list statistic in `product17` approximates $C_H$ itself to relative error $o(1)$ in the written argument. For that statistic A1 is the exact remaining comparison. A small error in replacing a dependent distribution by a product optimum still leaves the size of that optimum unresolved.

**Proof sources.** `BRIDGE_LEDGER.md`, `CRITICAL_SCORE.tex`, `QUADRATIC_TEST.tex`, `SAMPLE_OPTIMIZER.tex`, `UNWEIGHTED_PROFILE.tex`, `lean/FlatBridge.lean`, `lean/FlatProfile.lean`, `product17/note.tex`. Source names without a project path are relative to `research/continuation/` in the snapshot.

## B. Exceptional lengths

### B1 · Consequences of persistent excess

Assume $C_{H(M_0)}(M_0)\ge a r_k(M_0)$ for fixed $a>1$ along unbounded $M_0$. The following is a written reduction with a separate calculation of the mixed-prime estimate.

1. **Mix prime strides.** With $c=21/13$, for $M_0/n\ge cH(M_0)\log M_0$ one has $C_{H(M_0)}(M_0)\le(1+o(1))(M_0/n)r_k(n)$. Partition the interval into slots with different prime strides. Charge an edge according to its first point. This avoids assuming that an average of shorter ranks is small.
2. **Choose one length for many tests.** Put $T=cH(M_0)\log M_0$. For $n\le M_0/T$ the density is at least $B\rho_k(M_0)$ with $B=a-o(1)$. Let $\sigma=\log B/(2\log T)$ and $K\sim\log\log M_0$. Minimize $\rho_k(l)l^\sigma$ over $M_0/T<l\le M_0$ with either $l\le M_0/K$ or $l=\lceil M_0/i\rceil$ for an integer $i\ge1$. Call the minimizer $N$. The rounded family is closed under further rounded subdivisions.
3. **Keep the excess.** The selection gives $C_{H(N)}(N)/r_k(N)\ge\sqrt a-o(1)$. Simultaneously $\rho_k(n)/\rho_k(N)\ge\min(N/n,T)^\sigma$ for $n\le N/K$ and every $n=\lceil N/j\rceil$. In particular for each fixed integer $j\ge2$,

$$
\liminf_{N\to\infty}(\log\log N)
\log\frac{\rho_k(\lceil N/j\rceil)}{\rho_k(N)}
\ \ge\ \frac{\log a\,\log j}{2(4k-3)}>0
$$

along these selected lengths. The factor for triples is $\log a\,\log j/18$. The selection can move the starting length.

### B2 · A precise sufficient contradiction

For example, show that every unbounded sequence retaining a fixed score excess contains a subsequence on which

$$
\log \frac{\rho_k(\lceil N/2\rceil)}{\rho_k(N)}
\le o(1/\log\log N).
$$

This contradicts B1 at $j=2$. One other fixed integer $j\ge2$ would also suffice. The stronger simultaneous estimate in step 3 even permits choosing a subdivision separately at each selected length. A qualitative statement that the loss tends to zero allows the rate in B1.

**Tests of the hypotheses.** Numerical rank profiles in `slope18/model.md` satisfy strong scalar comparisons while keeping exceptional losses. They do not realize actual progression-free sets. At $N=50$, actual triple-free ranks satisfy simultaneous gains at all shorter lengths with best exponent about $0.2435292$. They also have simultaneous gains infinitely often at a weaker order $(\log N)^{-8/9}$ in the recorded argument. Neither observation has both persistent score excess and the required asymptotic rate.

### B3 · Another selection with different quantifiers

Price transfer selects a length retaining excess with a simultaneous density gain bounded away from zero for every $n\le N/(\log N)^{1+\epsilon}$, for each fixed $\epsilon>0$. The shift in log length from $M_0$ is $O_k((\log\log M_0)^4)$. This can test an upper bound covering a range of shorter lengths. There is no proof that the first price contact and the minimizer in B1 occur at the same length.

**Proof sources.** `pair18/README.md`, `pair18/REVIEW.md`, `pair18/transport.md`, `slope18/README.md`, `slope18/model.md`, `rows19/README.md`, `SCALE_CONTACT.tex`.

## C. Rows for triples

Here and in D take $k=3$, $m=r_3(N)$, $X=\log N$, $U=\lfloor X^{10}\rfloor$ and a prime $X^{11}\le p\le X^{12}$. Put $n=\lfloor N/p\rfloor$, $r=r_3(n)$, $V=p/U$. For the residue rows $I_i$ of $[N]$ define

$$
R=R(p)=\sum_{i=0}^{p-1}r_3(|I_i|),\qquad
pr\le R\le pr+p,\qquad m\le R\le mX^{o(1)}.
$$

Use “typical primes” to mean all but a vanishing fraction of the primes in this range. When applying B1 at a selected length, choose a fixed excess factor strictly below the guaranteed limiting factor.

### C1 · Exactly what the rank comparison requires

Assume $C_H(N)\ge a m$ with fixed $a>1$. Let $t$ be the first integer price reaching $am$, $s$ the size of a chosen optimizer there, and $y$ the largest unrestricted optimizer size at $U$. Then $am\le s<3am$ and $s\le y$. Write $D_p(v)$ for the maximum score at price $v$ subject to every residue row being free. Cross-row triples are still charged.

Take $v_j=2^j U$, stopping at the first $J$ with $v_J\ge Xm^2/N$. For any row-free maximizers $B_j$ set $F_j=D_p(v_j)$, $E_j=e_3(B_j)/v_j$ and $P=\sum_{j=0}^J E_j$. Comparing each pair of neighboring optimizers at both prices gives

$$
E_j/2\le F_{j+1}-F_j\le E_{j+1},\qquad
F_J-F_0\le P\le2(R-F_0).
$$

Thinning and independently shifting actual row maxima bounds the late-price deficit. At this endpoint $R-F_J=o(m)$. On typical primes the original rank question is equivalent to

$$
R=s+o(m)\quad\Longleftrightarrow\quad (y-s)+P=o(m).
$$

For the shorter schedule ending at $v_J\ge f m^2/N$, $f\to\infty$, $f\le X$, the recorded comparison uses $\min(R,\lceil4a\rceil m)$. This suffices to detect a fixed gap since $s<3am$. The two terms are nonnegative. A stable optimizer size or a cheap single price alone is insufficient. Even the full comparison would still need a further implication to B2 or A1.

**Switches without nesting.** At length 16, maximizing sets at arbitrarily close prices need not nest. For optimizers $A,B$ at $u\le v$, designate one opposing pair in each edge of $A\cup B$ meeting both differences. Switch any union of components of this pair graph to get $A',B'$. With $h=|A'|-|A|$,

$$
uh\le e_k(A')-e_k(A)\le e_k(B)-e_k(B')\le vh.
$$

The middle slack counts split edges. At a tie the hybrids are optimal. The ten-site example prevents discarding the split term at distinct prices.

### C2 · A coordinated construction that would control the penalty

Let $M$ be the square of the least power of five at least $X^3$. Take a positive integer $q\le X^C$ for fixed $C$, coprime to $p$. For a free row $A\subseteq[n-6qM]$ put $u_i=i^2\bmod M$ and form

$$
B=\{px+q(i+5pu_i):x\in A,\ 0\le i<p\}.
$$

The row labels are distinct modulo $p$. For $i<l$ let $j$ be their midpoint modulo $p$. Count the pairs at offset $h$ by $w_h$, where

$$
h=(i+l-2j)/p+5(u_i+u_l-2u_j).
$$

Use ordered triples, **including repeated sources**, in $T_A(d)=\#\{(x,y,z)\in A^3:x+z-2y=d\}$. For $d>0$ set $S_A(d)=T_A(d)+T_A(-d)$. The integer identity and the cost are

$$
e_3(B)=\sum_h w_h T_A(-qh),\qquad W_p(A,q)=\sum_{h\ne0}w_h T_A(-qh).
$$

The zero offset contributes $w_0|A|$ with $w_0\le p^2/\sqrt M$. Every row-free trial gives $P\le2(R-|B|)+2e_3(B)/U$. Thus when $R-p|A|=o(m)$,

$$
P\le 2W_p(A,q)/U+o(m).
$$

**Direction matters.** A pair with $W_p(A,q)=o(Um)$ on typical primes would settle the penalty term of C1. High cost for every such pair would exclude this particular construction. It cannot lower-bound the optimum penalty. A relative deficit $o(r)$ may also be too large when the required deficit is $o(m/p)$.

### C3 · A different way to control the same penalty

At the longer endpoint in C1, $P=o(m)$ is equivalent to the existence of jointly sampled free rows of common distribution on $[n]$ with expected total deficit $o(m)$ from $R$ and expected cross-row count $o(Um)$. A single random translation followed by clipping equalizes the full row distributions with score loss at most $R/Z+pZ=o(m)$ for $Z=\lceil X\rceil$.

Independently resampling identically distributed rows gives expected score at most $o(m)$ at $U$. Common translation can retain at least $m-o(m)$. Even pairwise independence does not determine triple probabilities. For independent uniform $a,b\bmod p$, choosing the single coordinate $2((a+bi+i^2)\bmod p)$ in each row of length $2p-1$ gives pairwise independent rows and a free union. This toy example has no near-maximum guarantee.

### C4 · What simultaneous replacements must overcome

- For actual maxima, charging the size shortfall plus the minimum repair can reproduce the original deficiency exactly. At $N=50$ the row $5\bmod11$ shows that insisting on a maximum replacement can cost more.
- At length 18, after two common deletions all three pairs of changes reach the maximum. Doing all three creates $(11,14,17)$. With $d$ common deletions and no pair conflict, the recorded upper bound on total individually feasible gain is $d\exp(O(\sqrt{\log(2d)}))$ for $d\ge1$. A constant multiple of $d$ fails when large deletions are allowed.
- Under score excess, for every maximum and typical primes, proposals from the translated optimizer force at least $m/3-o(m)$ site-disjoint mixed triples before deletion. After $o(m)$ deletions on both sides, if single-proposal conflicts are $O(tm)$, at least $(1-o(1))tm$ two-proposal conflicts remain. The length-eight test blocks a stronger coefficient.
- Refining parent rows gives size deficit at most $1/\log\log N$ relative to each row maximum while retaining the stated conflict control on almost all rows. The stride becomes a product of primes. Transferring this to the original $p$ is open. Near equality in size also gives no automatic extension to a maximum.

**Proof sources.** `response19/README.md` (3), `couple19/README.md` (1)–(7), `signed19/README.md`, `nesting18/README.md`, `switch18/README.md`, `rows19/README.md`, `batch19/README.md`, `stress19/README.md`, `close19/README.md`.

## D. Signed defects

### D1 · Costs at the original dilation

With the margin in C2, every integer $2\le D\le\sqrt M/25$ satisfies

$$
D|A|-r_3(Dn)\ll D^2 W_p(A,q)/p^2.
$$

For a row on all of $[n]$, add $6DqM$ to the upper bound by trimming. No coprimality between $D$ and $10q$ is needed in this range. The earlier coprime bound extends to $\sqrt M/5$. With only the terms of zero carry $(i+l-2j)/p=0$, the corresponding estimate holds for $D\le\sqrt M/125$ prime to five, including even $D$.

- **Same length.** At $D=2,3$, a fixed positive value of $1-r_3(Dn)/(Dr)$ forces $W_p(A,q)\gg p^2r$ for every row of size $(1-o(1))r$. This rules out C2 there. The record also obtains a simultaneous cost bound $\gg X^{1/9}Um$ on a collection of row lengths of harmonic mass $\gg(\log T)^{1/9}$ through $T$ for deficit at most $cr/(\log n)^{8/9}$, using a cited density-decay input.
- **Possibly later length.** If $\rho_3(n)\ge(1+\delta)\rho_3(N)$ for fixed $\delta>0$, the window theorem forces high cost at $n$ or throughout a later interval whose endpoint ratio is $(1+o(1))V^{1-\epsilon}$ for fixed $0<\epsilon<1$. The later interval can begin at or beyond $nV^{\epsilon/4}$. The original length is essential to C2.
- **Different dilation.** Near maximum, $W_p(A,q)+W_p(A,2q)\gg p^2r$. A stronger result with ordinary midpoints says that low ordinary cost at $q$ forces ordinary cost $\gg p^2r\log\log N$ at $2q$ on every subset of fixed positive relative rank. Neither estimate forces the original cost to be large.

### D2 · Residues, positions and enlargement

Write $W=W_p(A,q)$. In the central range $0<|h|\le M$ the weight comparison gives $\sum_h\omega(h)T_A(qh)\ll MW/p^2$, with

$$
\omega(h)=
\begin{cases}
1 & h\equiv\pm1\pmod5,\\
2\cdot5^u & h=5^{2u+1}v,\quad v\equiv\pm2\pmod5,\quad u\ge0,\\
0 & \text{otherwise}.
\end{cases}
$$

Call a size $h$ uncharged when $\omega(h)=0$. The following tests constrain a proposed row and isolate why simpler tests stalled.

**Residues and local exchanges.** A favorable dilation must absorb certain small discrepant prime factors. The refined test works even for even moduli, powers of five and divisors of $q$. For each residue modulo $d$ partition into intervals of length at least $n/L$. In a cell $C=(i,I)$ put $w_C=|I|/(dn)$ and let $A_C$ be the old sites. For $K^3L\max(d^2,X^{1/4})\ll V$, the specified menus in `refine21` allow up to $K$ proposals per site at a prescribed spacing. If $R-p|A|=o(m)$ and $W=o(Um)$, the cell maxima $c_C$ satisfy

$$
\sum_C\bigl||A_C|-rw_C\bigr|=o(m/p),\qquad
\sum_C(c_C-|A_C|)=o(m/p).
$$

The Fourier test leaves moving frequencies in permitted rational neighborhoods. Some near-maximum rows defeat every small dilation in the tested range. At length 39 two maxima with equal counts modulo 3 and 7 have costs 0 and 168 in a finite test without the asymptotic margin. Under the recorded low-cost premise, a balanced row with robustly high cost can also be built. Balance alone cannot certify low cost.

**All three sites.** Put $a=|A|$ locally. For $A+t\subset[n]$, $t>0$, link $x\to y$ when $x+t<y$ and a distinct third site $w\in A$ equals $2(x+t)-y$ or $2(y-t)-x$. Let $\nu_t(Z)$ be the maximum number of links with each head and each tail used at most once and $w\notin Z$. The path-cover test gives

$$
G_t=\max_{Z\subseteq A}(a-\nu_t(Z)-2|Z|),\qquad
(G_t-(r-a))_+\le S_A(t)+S_A(4t)/2.
$$

Lists can also limit third-site reuse and control counts on three intervals. Prime partitions force many distinct steps at almost every site for most prescribed shifts under the low-cost hypotheses. A digit construction has $W_p(A,1)=0$ together with almost complete lists and long paths, yet $|A|\le3r/(25M)$. Any exclusion needs information that distinguishes a near-maximum row.

**Two translates.** If $S_A(t)=o(a)$ and $S_A(2t)\le(4-\epsilon)a$, exchanges inside the available two translates give linear gain. At $4+o(1)$, failure of linear gain forces long alternating strings $c\pm d(-3)^i$. There are zero-cost rows of size $n^{1-o(1)}$ with unbounded complementary multiplicity resisting every individual tested two-translate exchange. They sit inside much larger free sets. The scale $n^{1-o(1)}$ alone cannot replace near-maximality.

**Three translates.** Suppose $A\subset[n-2d]$ and $S_A(2d)=S_A(3d)=0$. For $C\subseteq B\subseteq A$, the set $C\cup(C+2d)\cup((B\setminus C)+d)$ is free exactly when the endpoints of every defect $\pm d$ in $B$ agree in color and no defect $\pm4d$ is all red, with $C$ red. This gives $3a/2$ on the earlier high-multiplicity example. The general ten-color test gives

$$
11a\le10r+11\tau_d(A)+11\bigl(S_A(2d)+S_A(3d)\bigr),
$$

where $\tau_d$ is the least deletion cost for the specified color constraints at defects $\pm d,\pm4d$. Thus cheap cleanup gives a 10% gain on the survivors. The graph example caps the gain at $1/3+o(1)$ on its tested spacings and has size $o(r)$. It leaves positive gain for near-maxima undecided. A product example gives $6a/5$ with unrestricted label choices while its symmetric rule gives at most $a+o(a)$ after $o(a)$ deletions. For the finite rank test, let $\beta_d(n)$ be the largest free row with $S_A(2d)=S_A(3d)=0$. Two searches give $3\beta_d(n)\le2r_3(n)$ for 2,080 pairs with $6d\le n\le160$. Lowering the cutoff by one fails at $(5,29)$ and $(14,83)$.

**Proof sources.** `carry21/README.md`, `carry21/ORDINARY.md`, `carry21/GENERAL.md`, `carry21/WINDOW.md`, `pairing19/README.md`, `refine21/README.md`, `refine21/FOURIER.md`, `balance19/README.md`, `locations19/README.md`, `spread21/CORE.md`, `spread21/README.md`, `coexist21/README.md`, `enlarge21/README.md`, `high21/README.md`, `three21/README.md`, `three21/FINITE.md`, `three21/PRODUCT.md`, `cyclic21/README.md`, `graph21/README.md`.

### D3 · Distinct defect sizes remain a separate test

Use $L=(M+1)/2$, $r_*=r_3(n+q(L-1))$ and $B\subseteq A$ with $b=|B|$. For each site $x\in B$ count different uncharged sizes $1\le h<M$ with absolute defect $qh$ inside $B$, separately for center and endpoint. Repeated sites are allowed. Let $k_x$ be the smaller count. The phase estimate (18) says

$$
\frac{r_3(L)b^2}{32r_*}\le b+\sum_{x\in B}k_x+O(MW/p^2).
$$

For fixed $0<\epsilon<1/2$ and $b\ge rV^{-1/2+\epsilon}$, a subset with $\sum k_x\le r_3(L)b^2/(100r)$ would rule out $W=O(Um)$ asymptotically. Existence of such a subset in every relevant row is open. Under the low-cost hypothesis, almost every site in a near-maximum row instead needs $M^{1-o(1)}$ distinct sizes in both roles. The count of sizes and the count of disjoint witnesses answer different questions.

### D4 · Unconditional bound for disjoint witnesses

Now require three distinct sites per triple. At $x$ ask for $t$ witnesses with $x$ the center and $t$ with $x$ an endpoint. All $2t$ absolute defects must be distinct and uncharged. No other site may repeat across these lists. Lists for different $x$ may overlap. The letter $t$ here denotes list length, unrelated to the price in C1.

Let $f$ count the sites failing the test inside a free $B\subset[n]$. For every $q,t\ge1$ and $M=25^e$, $e\ge1$, the finite theorem gives

$$
\boxed{r_3(L)f\le15360\,t\,r_*\sqrt M.}
$$

**Reusable proof pieces.**

1. **Blocking and averaging.** At a failing site, greedily alternate roles, recording the three distances and absolute defect of each chosen triple. Failure leaves fewer than $8t$ prohibited values. Keep a common failed role and average modular slopes and translations. At least $f/(512t)$ sites survive without the selected good triples.
2. **Spacing.** Write $d=e-1$, $Q=25q$, $R_0=(25^d-1)/6$. A short interval of diameter $2QR_0$ has at most three survivors in any residue modulo $Q$. Select one of two residue halves and thin within each residue. At least a sixth remain. This controls coincidences even when only $Q\mid2(x-y)$ is known.
3. **Free labels.** Let $\mathcal D$ consist of the $d$-digit base-25 numbers with digits $0,1,2,3,4$. For each free $J\subseteq\mathcal D$, using translates by $Qj$ gives $|J|f\le3072t r_*$. The first nonzero digit **defect**, starting at the least significant digit, governs the argument. Unequal digits can have zero defect.
4. **Intersections with a true maximum.** For a maximum free $F\subset[L]$ take $J_z=\{j\in\mathcal D:z-j\in F\}$ for $z\in[M]$. Every pair in $\mathcal D\times F$ contributes once since $R_0+L-1<M$. Thus $\sum_z|J_z|=5^d r_3(L)$. Summing the previous bound and using $M/5^d=5\sqrt M$ gives the displayed inequality.

A separate sphere estimate gives $f/r\ll\sqrt{\log X}/X$ at $t=\lceil V\rceil$ uniformly over subsets in the original regime. Consequently almost every site in any subset of fixed positive relative rank has the lists, with **no cost assumption**. The limit is a written deduction. At $n=32,q=1,M=625$, the recorded enumeration covered all 8,191 nonempty subsets of one 13-site maximum. At least one site succeeds for $t=1$ from size five and for $t=2$ from size nine.

### D5 · Inequality (24) cannot give a positive lower bound

The hypothesis of (24) is that all sites fail, so $f=b>0$. Its lower-bound expression is

$$
\frac{p^2}{M}\left[\frac{r_3(L)b^2}{262144\,t\,r_*}-\sqrt M\,b\right]_+.
$$

Positivity would require $r_3(L)b>262144\,t\,r_*\sqrt M$. D4 bounds the same left side by $15360\,t\,r_*\sqrt M$. Since $15360/262144=15/256<1$, the expression vanishes for every admissible input. **The actual cost remains unknown.** Do not restart a search for a subset making (24) positive. The earlier conditional lists in (22) are also insufficient as evidence of low cost.

**Proof sources.** `carry21/ROLES.md` (18), `carry21/PARTNERS.md` (22)–(24), `carry21/DIGITS.md`, `inverse21/README.md` (25)–(27), `inverse21/VERIFY.md` and `inverse21/src/Theorem.antt`. The reusable components are in `inverse21/src/Barrier.antt`, `inverse21/src/Thin.antt` and `inverse21/src/Overlap.antt`.

## Other routes

### E. Counting small sets and controlling exceptional scales

Let $a_j$ count free $j$-sets in $[N]$. With $g$ as in A1 take the first integer $t\ge1$ with $t!a_t\le(gt)^t$ and put $F_g=(g+1)t$.

- **Every length.** $r_k(N)<F_g$. If a free set had $(g+1)t$ sites, its ordered $t$-tuples without replacement would exceed $(gt)^t$. The written analysis eventually needs only $t\le r_k(N)(\log N)^{-4+o(1)}$. Computation can still be expensive.
- **Most lengths.** The recorded estimate $F_g/r_k(N)\to1$ holds on one set of logarithmic density one common to all fixed $k$. Infinitely many exceptions may remain. From counts alone one can select a length in $[T,T\exp(O_k((\log\log T)^3))]$ with relative error $O_k((\log\log T)^{-1/2})$.
- **Limitation.** A fixed-cardinality entropy comparison governs the all-length version. Its upper argument imports a counting theorem. A1 suffices for $Z_g$, with no corresponding deduction for this first crossing. Changing $g$ to $N^a$ with $1/(k-1)<a<1$ makes the altered rule predict $(1+o(1))N$, already excluded by disjoint length-$k$ blocks.
- **Critical sets.** A hitting set for crossing edges allows free pieces to be joined after deletion. Maximal disjoint crossing families cover the crossing edges. The local fractional certificate forces many disjoint crossings on a suitable critical subset if a large gap survives. Abstract bounded-degree examples and sparse arithmetic examples below rank cannot decide whether a gap comparable to $r_k(N)$ survives on a full interval.
- **First contact.** In the separate real-price selection of `CRITICAL_SCORE.tex`, excess allows a contact $1<t\le H$ with internal degrees below $t$ and outside insertion degrees at least $t$. The penalty obeys $e_k(B)/(tr_k(N))\ge\delta/((1+\log t)(1+\log(1+\log t))^2)$ for the selected excess parameter. The partition argument pays for crossing edges on a common scale. This contact has its own selection hypotheses.

For doubling let $\Delta_k(n)=1-r_k(2n)/(2r_k(n))$. The window paper reduces $\Delta_k(n)\to0$ to finding a vanishingly small loss in every sufficiently late interval $[s,(2/\lambda)s]$ with $\lambda>1$ solving $\lambda^2(\lambda-1)=1$. The ratio is about $1.36466$. The probability test uses weights $w_t(j)=t/((t+j)(t+j+1))$ on $j\ge0$. Let $V(t)$ and $U(t)$ be the best probability of landing in a free set with one draw and with the sum of two independent draws respectively. A loss $\Delta_k(N)\ge\delta$ implies $1-U(t)/V(t)\ge\delta t/(8N)$ throughout $0<t\le\delta N/4$. An average over many scales leaves individual exceptions possible.

**Proof sources.** `output/erdos142_sparse_counts/README.md`, `output/erdos142_dec13/window.tex`, `output/erdos142_density_drops/README.md`, `MATCHING_COUNT.tex`, `SPARSE_COUNTING.tex`, `EXCEPTIONAL_DROPS.tex`, `ENTROPY_SCALES.tex`, `pressure17/README.md`, `lean/LocalCuts.lean`, `lean/Critical.lean` and `lean/WeightedCuts.lean`.

### F. Induced matchings

Let $M_k(n)$ be the most disjoint $k$-term progressions whose union contains no others. Deleting one point per progression and subdividing gives $(k-1)M_k(Qm)\le Qr_k(m)$. The open challenge is **one fixed** $Q\ge2$ and $\epsilon>0$, depending only on $k$, such that

$$
(k-1)M_k(Qm)\le(1-\epsilon)Q r_k(m)\qquad\text{for every integer }m\ge1.
$$

- The fixed-factor band test is equivalent to a uniform inequality at one multiplier. For the least prime factor $p$ of $k$, the stronger $kM_k(Qm)\le Qr_k(m)$ holds when $m\le(k-1)p$. For triples the computational extension reaches $m=22$ for all $Q\ge2$.
- Exact tilings for triples with $Q=60$ bound $2M_3(60m)/(60r_3(m))$ by $20/23$ through $m=103{,}766{,}362{,}376$ and by $1807/1837$ through $m=19{,}381{,}424{,}329{,}554{,}463{,}401{,}825{,}600$. These are finite ranges proved by estimates. At larger lengths many steps may be divisible by every small modulus.
- For $s$ induced triples at length $60m$, the implication-path argument would give ratio at most $16/17$ from a free exterior pool of size at least $s/2$ and a cover of all short contradictions costing at most $s/4$ old sites or targets. Both opposing paths have length at most $2\lceil\log(3s)/\log(25/24)\rceil$. A general cover is missing.
- Repeated steps, parity, short spans, folding, dispersion and joint replacements give conditional savings. Examples defeat fixed-radius repairs for specified pools, pruning by odd shifts, and conclusions from high raw conflict counts alone. Near-saturation on the required rows still needs proof.

**Missing link to A1.** For a score witness $B$ write $e_p$ for its progressions with step divisible by $p$. Row restriction gives $R(p)\ge |B|-e_p$ and $\sum_p e_p\log p\le e_k(B)\log N$. These give a lower bound on the mean row rank. The earlier saturation argument requires an upper bound and limiting prime weight simultaneously. General score excess has not been shown to give either joint hypothesis. Even a uniform matching gap needs this link or another reduction.

**Proof sources.** `output/erdos142_matching/README.md` and its three papers, `affine17/README.md`, `bridge17/README.md`, `joint17/README.md`, `survive17/README.md`, `jointgain17/README.md`, `paths17/note.md` and `pair18/README.md`.

### G. Separation and shared templates for triples

For this section put $m=r_3(n)$ and suppose $r_3(2n)\le2(1-\delta)m$ with $0<\delta\le1/2$. A challenger is a free set of size at least $m-e$ with $e=\delta m/8$. These are tests for a doubling loss. They do not automatically bound the rate in B2.

**Which sites must interact?** Under the auxiliary size conditions of `block18`, there is a single family of $J$ disjoint free sets $U_i$ of size at least $(1-\delta/2)m$. With $H(U)=\{(2n-1-x-z)/2:x,z\in U,\ x+z\text{ odd}\}$, every challenger $B$ satisfies $\sum_i|B\cap H(U_i)|\ge(\delta/8)J|B|$. Endpoint disjointness for one site need not persist across sites. Mere coverage already fails as a converse at length eight.

**Where must the defects lie?** Choose $L$ with $r_3(L)\le e$. For positive odd $q$ with $2q-1\le L$, assign to $x+z-2y=q$ the interval $[y,z)$ and to $x+z-2y=-q$ the interval $[x,y)$, using $x<z$. Except for at most $4m/\delta$ shifts per challenger, two families each of $\lfloor\delta m/16\rfloor$ triples use distinct sites across both families. For some cut $t$, all first intervals end by $t$ and all second intervals start after $t+L$. The cut may depend on both the set and the shift.

Separated whole triples can occur for a positive fraction of shifts in arbitrarily large near-maximum sets with negligible doubling loss. The unresolved issue is simultaneous behavior across every challenger and almost every allowed shift. For $K$ free references covering a family within $e$ one-sided edits, the union of failed shifts in any progression of $T$ allowed shifts has size at most $16Kr_3(T)/(3\delta)$. Literal coverage of all challengers requires at least $L+1$ references by translations alone.

**How much sharing is feasible?** A challenger may delete another $e$ points and split the survivors into consecutive pieces. Each piece moves by translation or reflection. Images must be disjoint within a challenger. A finite library of free hosts can be combined at equal total size using widely spaced ternary labels. The important quantity is total host size.

| Result | Scope and limit |
|---|---|
| Rigid embeddings | At length 39 the rigid optimum is 1,566 sites for rank 14. At length 50, 55 certified maxima force at least 55 host sites even with one deletion and two pieces. These examples do not determine growth. |
| Fractional assignment | For group parameter $l\ge1$, a full neighborhood has $s=4l-3$ sites. If each retained site sends a unit to fitting free templates $D_i$ under capacities $c_i$ per challenger, Hall matching gives at most $\lfloor m/l\rfloor$ pieces and a host of size at most $\sum_i\lvert D_i\rvert\lceil c_i/l\rceil$. The separate cut budget must also hold. |
| Narrow templates | Put $\alpha=\delta/8$. If each template has at most $(1+\alpha/6)s$ sites, total capacity is at least $(m-2e-s)_+s\alpha^2/36$, even for near-maximum subsets of a single maximum after extra deletions. With variable template sizes that same family needs only $O(m)$ capacity. |
| Padded blocks | Let $w=5l-4$, edit budget $E=\lfloor e\rfloor$ and template cap $W$. The fractional cost is exponential in $w$ for the full family if $w\le W\le(2-\epsilon)w$, $E/w\to\infty$ and $w/\log m\to\infty$. For $W\ge(2+\epsilon)w$ the one-maximum family has integral cost $O_\epsilon((m/l)(1+\log m)^{O_\epsilon(1)})$. |
| Rounding and voting | Capacity constraints are required for every subset of types. Singletons fail at length 26. Shared rounding costs a factor $O(\log(2d))$ for at most $d$ types per template. Local voting needs up to 15 slots per class under its loss hypothesis. At length 39 all 307 maxima fit 130 slots in this more flexible model. |
| Original rank positions | For loss $d=\lfloor Ew/(2m)\rfloor$, $16E\le m$, $m-2E\ge w$, $w=o(n)$ and $\log(n/E)=o(\log(n/w))$, the minimum average class count has logarithm $(1+o(1))(3w-d-1)\log(n/w)$. In the witness family, editing the variable strip first reduces the average to at most four when $E\ge3w$. |

**Reusable modular calculation.** For prime $P$, distinct residues $a_i$ ($1\le i\le s$), and $0\le q\le P$, put $Y(t,z)=\sum_i1_{(ta_i+z)\bmod P<q}$. On all $P^2$ pairs,

$$
\sum Y=Psq,\qquad \sum Y^2=Psq+s(s-1)q^2.
$$

Each single residue has $Pq$ hits. For two different residues, the difference is invertible and each ordered target pair gives one parameter pair. Composite moduli need the separate correction. The capacity proof combines the moments with deletion masks, both orientations, demand aggregation and real allocations via interval names. The narrow-template hypothesis survives every extension.

**Open question.** Can unrelated near-maxima share larger templates after challenger-specific edits within the cut budget? The lower bound before edits cannot resolve this. For odd lengths, three affine orders of the same set detect all modular defects. Separate maximizing sets already fail at length seven. Two orders alone admit large examples that still need substantial repair.

**Proof sources.** `charts18/README.md`, `block18/README.md`, `cut18/README.md`, `separate18/README.md`, `local18/README.md`, `cover18/README.md`, `host18/README.md`, `edit18/README.md`, `capacity18/README.md`, `antt19/MODULAR.md`, `antt19/GEOMETRY.md`, `antt19/REAL_LOADS.md`, `antt19/SLOTS.md`, `antt19/PREFIX.md`, `antt19/VOTING.md` and `antt19/CLASSES.md`.

### H. Bounds, analytic tools and corrections

The entries below preserve the conclusions that remain useful from the earlier papers and audits. Numerical coefficients are those of the archived arguments. No priority or current-record claim is intended.

**Constructions.** The envelope, strip and lift calculations gave the intermediate torus rates 0.560650 and 0.560674. Later refinements and the precision audit give the written interval bound $r_3(N)\ge N2^{-2.578437\sqrt{\log_2 N}}$ for all sufficiently large $N$. The literal last decimal uses the adjusted internal rate $0.562123040$. Direct conversion of $0.562123$ would give a coefficient slightly above $2.578437$. The portfolio review dropped the record claim. A separate group draft gives a proposed $(0.562123m)^d$ construction for fixed modulus $m\ge2$ and sufficiently large dimension $d$. The group theorem has a different domain, and its last Lean statement retains five hypotheses.

**Forcing progressions.** The restricted-grid manuscript, using order-eight convolution and a separate order-two interval estimate, proposes in particular

$$
E_3(N)\ge c\left(\frac{\log N}{\log\log N}\right)^{1/4}
\left(\frac{\log\log N}{\log\log\log N}\right)^{1/16}.
$$

The construction side gives $E_3(N)=O(\sqrt{\log N})$. These claims remain separated even in their leading power. The common-shift, two-site, moment, erasure and overlap arguments quantify losses from simultaneous restrictions. The corrected grid increment after removing background is at least $S/64$ under the paper's $S\ge64T$ hypothesis. Keep the outer shell fixed when shrinking the inner width, and check the rounded ambient law.

**Longer progressions.** For $h=\lceil\log_2 k\rceil$ the encoding and repeated-box work leads to a proposed $\limsup_{N\to\infty}E_k(N)/(\log N)^{1/h}\ll(\log k)^2$ after the jet, valuation and exact-torsion arguments. The earlier exponent on $\log k$ was three. Take the fixed-$k$ limit first. Counts with growing $k$ and comparisons of successive progression lengths have different quantifiers. A small ratio at some length in a bounded range does not settle convergence for a prescribed adjacent pair.

**Tools to keep.** Reverse-order variance and entropy comparisons bound losses on common refinements. Gaussian transfers retain a second moment while paying for precision on old directions. The arithmetic shell prevents treating that cost as constant on every host. Repeated-sum extraction, paired frequencies and entropy growth bound mixing of long sums. The outstanding issue is control of short, signed, correlated sums at the actual progression sites. Shannon entropy alone cannot bound the largest atom. Digit and sphere constructions supply explicit lower ranks for the row and witness arguments.

**Corrections that govern any reuse.**

- The October and November four-term closure claims were withdrawn. The Boolean fourth-moment identity, tight-frame calculation, weighted pair estimates, completion projections, covariance identities and conditional twelve-slot ceiling $7/11$ survive within their stated hypotheses. Neither a terminal inequality nor the Lean recurrence supplies the missing phase selection and signed residual estimate.
- The canonical bound $\Xi\le3a^2$ fails even on the audited cyclic four-term-free example. For a **given** phase $z$ with correlation $\delta=|\mathbb E(1_A-a)z|>0$, some arc of length $1/m$ has discrepancy at least $\delta/m$. This includes the quarter-arc increment. Selecting a phase remains separate.
- The earlier $r_4(N)=o(N/\log N)$ milestone follows from a cited external input in the local audit. Its base-four deduction takes summable $b_j=r_k(4^j)/4^j$, uses subdivision to make $b_j$ nonincreasing, and obtains $jb_j\to0$. This weaker target cannot determine an equivalent.
- The midpoint walk requires the potential $\max V-V$. A source projection may repeat sites within a triple even when different triples are disjoint. For $n=2$, the projected triples $(0,0,1)$ and $(0,1,1)$ exhibit the issue. The signed construction has a separate distinctness argument.
- The 21-paper audit also corrects unequal window lengths, boundary discards, logarithm cutoffs and strict inequalities. Reuse the corrected versions. Earlier closure prompts, token reports, numerical logs and archived manuscript titles supply no new proof obligations.

**Proof sources.** `docs/STUDY.md`, `docs/PROGRESS.md`, `docs/audits/OCT21_CLOSURE_CORRECTION_20261021.md`, `docs/audits/LOCAL_TARGET_20261211.md`, `docs/audits/CR26_CANONICAL_CEILING_20261211.md`, `docs/audits/GEOMETRY_20261211.md`, `docs/audits/REVIEW_21.md`, `output/erdos142_dec13/README.md`, `VERIFIED_RESULTS.md`, `EXACT_TORSION.tex`, `behrend_review/AUDIT.md`, `priority17/portfolio.md`, `paper17/README.md` and `lean_blocks/certificates/panels/lower/README.md`.

### I. Arithmetic supersaturation without smoothness

**What changed on 22 December.** At the original price $H$, a maximizing set must support many modular progressions that fail to be ordinary progressions. This holds simultaneously at a positive proportion of shorter periods, with a bound on how often each site is used. The argument compares scores inside the same $[N]$ throughout. It gives no lower bound of the required size for the **ordinary** count. I.3 explains why a change of affine order alone can fail.

**Scope of the literature check.** The smoothness issue in [Morris, Ortega and Rué, §1.3](https://arxiv.org/pdf/2607.17746#page=5) and the logarithmic-density-one result in [Yang, Theorem 5.2](https://arxiv.org/pdf/2611.39808#page=21) leave the all-length step here to prove. Neither result is a premise of the arguments below.

#### I.1 · Shorter periods force many progressions across the boundary

Fix $k\ge3$. Write $h=k-1$, $t\ge1$, $C=C_t(N)$, and let $B$ be **any** maximizer, with $m=|B|$, $e=e_k(B)$. Removing one point shows every internal degree is at most $t$. Thus $ke\le tm$ and $r\le C\le m\le kC/h$.

Use periods $3N/4\le P\le7N/8$ coprime to $h!$. Delete one site from every pair at distance $P$, at a cost of $c_P$ sites. These pairs are disjoint since $2P>N$. Choose either representative of each pair. In the resulting set, a modular word is an ordered progression of distinct sites modulo $P$, counted up to reversal. Different orders on the same sites can count separately. A **wrap** is a word whose ordered integer second differences do not all vanish. Call it active if its step $a\in\{1,\ldots,P-1\}$ satisfies $h\min(a,P-a)<N$.

**Claim.** If $c_P\le C/16$, every inclusion-maximal collection of active wraps with each site used at most $d=\lceil t\rceil$ times has size

$$
 f_P\ \ge\ \frac{tC}{16k}. \tag{25}
$$

For fixed $k$ at $t=H$, all but $o_k(N)$ of the allowed periods satisfy the collision test. Consequently the same set supports $\gg_k NH C_H(N)$ distinct ordered wraps up to reversal across these periods. The degree cap applies separately at each period. In particular, a failure of A1 would force this conclusion at the failing lengths.

**Proof.** After resolving collisions delete any further $s$ sites. Write $w$ for the remaining active wraps. For each of the $P$ translations of the surviving residue set take **all** its representatives in $[N]$. Each original residue contributes $N$ points in total over translations. Each increasing target progression has step less than $P$, and its residues are distinct since every nonzero step modulo $P$ has additive order greater than $h$. The target therefore comes from one source word. A word of step $a$ contributes exactly

$$
 (N-ha)_+ + (N-h(P-a))_+\le N
$$

target progressions in total. Each possible starting point determines one translation in the chosen orientation. If both terms are positive their sum is $2N-hP\le N$. At most $e$ surviving words are ordinary. Comparing the sum of the translated scores to $PC$ gives

$$
 N(m-c_P-s)-N(e+w)/t\le PC,\qquad
 t(c_P+s)+w\ge t(1-P/N)C. \tag{26}
$$

Take the $s$ sites saturated by the chosen collection. Every surviving active wrap was selected, since it could otherwise be added. The $ds$ incidences at saturated sites and at least one incidence per surviving word are disjoint charges to the $kf_P$ incidences. Hence $kf_P\ge ds+w\ge tC/16$.

There are $\gg_k N$ allowed periods by periodicity modulo $h!$. Each pair contributes to at most one $c_P$, so at most $16\binom m2/C=O_k(m)$ periods fail. For completeness, $m=o(N)$ at $H$ follows from the fixed-length Szemerédi theorem. At positive density choose a fixed length $J$ forcing a $k$-AP at one quarter of that density. For each stride up to a sufficiently small constant times $N/J$, a positive fraction of the length-$J$ progressions have that density, by counting interior sites in all $J$ positions. Each resulting $k$-AP occurs in $O_J(1)$ such progressions, since its step fixes the stride given the positions. This would force $e\gg N^2$, contradicting $ke\le HN$. Finally a nonzero absolute second difference of a wrap is less than $2N$, hence equals $P$ or $2P$. Those two ranges are disjoint and determine $P$ uniquely. This proves the simultaneous count.

**Boundary check.** For $N=7$, $P=6$, $k=3$, the target $(0,3,6)$ reuses residue zero. This breaks the source-word argument if the order condition is simply removed. A high modular count is compatible with a small ordinary count. Summing (25) as though these were ordinary edges would invalidate the proof.

#### I.2 · A complementary test at primes above the length

For a prime $p\ge N$ with $p>k$, let $w_p(B)$ count **all** wraps, with the same word convention. This differs from the signed row cost in C2. Put $M=p(p-1)$, $Q=N(p-1)$, $K=2e_k([N])$ and assume $N\ge k$. Apply each invertible affine map modulo $p$ and keep representatives below $N$. The images have total size $Qm$. Their total ordinary edge count is $K(e+w_p(B))$, since the first two sites fix a unique map to each oriented target progression. Deleting one point per edge proves for **every** $B$

$$
 Qm\le Mr+K(e+w_p(B)).
$$

For a maximizer at $t$, first delete $S\subseteq B$, $|S|=s$. Comparing all the mapped scores to $C_t(N)$ gives

$$
 tQs+K w_p(B\setminus S)\ge (M-K)e-t(M-Q)m+K(e-e_k(B\setminus S)).
$$

If $e>0$ and $p\le N(1+e/(8tm))$, the right side is at least $3Me/8$. Indeed $2K\le M$ by counting the first three sites of each progression and $t(M-Q)m\le Me/8$. Saturate as in I.1 with cap $\lceil tQ/K\rceil$. Any maximal collection has $8Kkf\ge3Me$. Across these primes the words are distinct by the same second-difference test. At the first contact in E the allowed relative width is at least

$$
 \frac{(k-1)\delta}{8k(1+2\delta)(1+\log H)(1+\log(1+\log H))^2}
$$

by the stated lower bound on $e/(tr)$ and $m\le k(1+2\delta)r/(k-1)$. I.1 avoids that price selection entirely.

#### I.3 · A counterexample to uniform improvement by an affine map

For $k=3$, $N=1000L$ and all sufficiently large $L$, there are sets $B$ of size $.003r\le m\le .018r$, $r=r_3(N)$, whose only progressions are $s=m/3$ disjoint consecutive triples. For **every** odd $P$ from $N$ to $N+L$, apply any affine permutation modulo $P$ and take least nonnegative representatives. After **any** $D$ deletions, including all points clipped outside $[N]$, the remaining image $B'$ satisfies

$$
 e_3(B')+8D\ge s-O((N/r)^2). \tag{27}
$$

Thus at $t\ge8$ the score gain is at most $O((N/r)^2/t)=o(r/t)$. These examples also pass the packing lower bound in I.2 at $t=H$ for large $N$. They rule out a uniform gain comparable to $s/t$ for disjoint triples at this size. Their size is below $r$, so they do **not** refute A1 or settle how optimizers behave.

**Construction.** Take a prime $2N<\ell<4N$ and put $\theta=r/\ell$. Even $r\gg N^{3/4}$ suffices here. To see this, take eight base-$2u$ digits less than $u=\lfloor N^{1/8}/2\rfloor$ and keep a most frequent squared norm. There are $O(u^2)$ norms and no carries in the midpoint equation. Strict convexity forces equal points in a progression on a sphere. In particular $L\theta^2\gg\sqrt N$ and $\theta^{-2}=o(r)$.

For each $i\in\{0,1,3,4\}$ independently apply a uniform invertible affine map modulo $\ell$ to a maximum free set of $[N]$. Retain the labels $u\in[-L,L]$ whose residues are in the image, forming $A_i$. These are free because $\ell>2N$ prevents false modular triples in the seed. For each $u\in A_i$ put the three sites

$$
 X_i(u)=c_i+5u+\{0,1,2\},\qquad c_i=100L(2i+1)
$$

in $B$. Call this triple a slot. The four blocks lie in $[N]$. In an ordinary progression a nonzero block second difference would have magnitude at least $200L$, exceeding the error $20L+4$. The indices themselves are free, so all three sites lie in one block. The low digits have second difference at most four in absolute value, forcing the labels to form a progression or coincide. Only one slot is possible.

**Two possible replacement triples.** Use the following assignments $(i,j,h,\sigma)$ of source, partner, center and sign, with $h$ now a block index.

$$
 (0,1,3,-1),\quad (1,4,0,+1),\quad (4,3,1,+1),\quad (3,0,4,-1).
$$

Each block occurs once in each role and $c_i+c_j-2c_h=\sigma N$. For $\Delta=P-N$, choose $0\le a\le2$, $0\le b\le1$ with $a-2b\equiv\sigma\Delta\bmod 5$ and put $d=(\sigma\Delta-a+2b)/5$. All five residues occur and $|d|\le(L+2)/5$. For $u\in A_i$, use witnesses $v\in A_j$, $z\in A_h$ with $|v|\le\lfloor3L/4\rfloor$ and $u+v-2z=d$. Put $x=c_i+5u$, $y=x+2$, $V=c_j+5v+a$, $Z=c_h+5z+b$. Then

$$
 x+V-2Z=y+V-2(Z+1)=\sigma P.
$$

After mapping, a modular midpoint of two endpoints in $[P]$ is their ordinary midpoint exactly when the endpoints have the same parity. The discrepancy can only be zero or $\pm P$, and $P$ is odd. If an intact source loses its original midpoint equality, its two endpoint images have opposite parity. One matches the parity of the image of $V$, giving an ordinary triple if the partner and center slots survive. Each such new triple identifies its witness. Its ordinary center is unique, the unordered endpoint block pair identifies the assignment, and the inverse images determine all three labels. It differs from every surviving original triple.

**Choosing the four sets simultaneously.** Each label is present with probability $\theta$. Two distinct labels in one block have joint probability $r(r-1)/(\ell(\ell-1))\le\theta^2$ by uniformity on ordered pairs. Hence with probability tending to one all four sizes lie between $L\theta$ and $3L\theta$ by the variance bound for sums. This gives the claimed size range.

For each assignment, fix one role and count possible pairs in the other two sets for each integer target $\tau$ in the box. The equations are $v-2z=\tau$, $u-2z=\tau$, $u+v=\tau$, respectively. Impose the same bounds on the two varying labels without testing membership of the fixed label. At fixed $\tau$ the candidate pairs form a matching. Distinct pair indicators have nonpositive covariance by independence across blocks and the preceding two-label estimate. The count $n_\tau$ has mean $\mu_\tau$ equal to the number of candidate pairs times $\theta^2$ and variance at most $\mu_\tau$. Sum over the four assignments, three roles and all attainable targets. Each box pair contributes once per role and there are $O(L)$ targets per role. Thus with $a_\tau=\lceil|n_\tau-\mu_\tau|\rceil$ the expected total $E=\sum a_\tau^2$ is $O(L^2\theta^2+L)$. Markov's inequality and the size bounds fix one choice with $E=O(L^2\theta^2)$. For each $P$ the targets $d-u,d-v,d+2z$ are injective separately in their fixed labels. The same $E$ works for every $P$ without summing over moduli.

Put $b_0=\lfloor L\theta^2/2\rfloor$. For any source, each allowed $v$ of the required parity gives $|z|\le L$ since $L+3L/4+(L+2)/5<2L$ eventually. There are at least $3L/4-2$ such choices. For a fixed partner there are at most $L+1$ choices of $u$ by parity, and for a fixed center at most $3L/2+1$ choices of $v$. Consequently the source mean is at least $5b_0/4$ and the other means are at most $(K-1/4)b_0$ for $K=3,4$ respectively, for large $L$. Using $4b_0 a_\tau\le b_0^2+4a_\tau^2$ gives

$$
 b_0^2\le b_0 n_\tau+a_\tau^2\quad\text{at a source},\qquad
 b_0 n_\tau\le Kb_0^2+a_\tau^2\quad\text{in the other roles}.
$$

**Charging deletions.** At most $D$ slots are touched. Among untouched slots let $I$ keep their midpoint and $J$ lose it. Sum the source bound over $J$. Witnesses meeting touched partners or centers cost at most $(3+4)b_0^2D$ plus their squared errors, since each block occurs once per role. All others yield distinct new triples, say $F$ of them. Thus

$$
 b_0^2 J\le b_0F+7b_0^2D+E,\qquad
 s\le D+I+J,\qquad I+F\le e_3(B').
$$

Since $b_0\ge1$ and $E/b_0^2=O(\theta^{-2})$, this proves (27).

Before mapping, use **all** untouched sources and keep the first wrap of each witness. The same injectivity and charges give $b_0^2s\le b_0 w_P+8b_0^2D+E$, where $w_P$ counts wraps avoiding the deleted sites. Delete the saturated sites of any maximal packing of cap $d'\le8b_0$. From $d'D+w_P\le3f$ we obtain $24f\ge d'(s-E/b_0^2)$. At $t=H$, the prime band in I.2 lies here since $e/(8Hm)=1/(24H)$. Its cap is of order $H=o(b_0)$, so this packing has size $\gg Hs$, more than the required $3Ms/(24K)=O(s)$. This comparison concerns I.2 only. The shorter periods in I.1 use a different operation that can duplicate sites.

**Status before J.** Further changes of affine order that use only disjointness and scale would encounter (27). The next question is whether the simultaneous families in (25), together with $m-e/H\ge(1+\delta)r$ and the optimizer's insertion and deletion constraints, force more **ordinary** progressions than the score permits. A bound using only one period or only a total number of wraps leaves this implication open.

### J. What (25) implies about ordinary progressions

**22 December 2026, second investigation.** There is a lower bound (29) at the original length and price. It needs an upper estimate for a specific deletion cost to prove A1. For triples the exact version of that upper estimate fails on almost all periods, including at a free maximizer. A separate comparison with the free maximum can improve a finite bound. J.4–J.5 show why the size excess and the modular tests alone are insufficient. No assumption on the variation of $r_k$ with length is made.

#### J.1 · Charge a pair only when it belongs to an ordinary progression

Fix $N,k$ and the allowed periods of I.1. Put $U_P=N-P$, $r=r_k(N)$, $C=C_H(N)$ and $R=HC$. Take one optimizer $B$ of size $m$ with $e=e_k(B)$, so $R=Hm-e$. Say a wrap is **supported** if two of its sites belong to a common ordinary $k$-AP anywhere in the original $B$. Call the other wraps **clean**. Keep this test fixed when deleting sites. Define

$$
 D_P=\min_{T\subseteq B\text{ injective modulo }P}
 \left[H(m-|T|)+\#\{\text{clean active wraps in }T\}\right].
$$

Choose a minimizing $T$ for each $P$ and write $b_P$ for the supported active wraps left in it. Applying the translated lifts of I.1 to $T$ gives

$$
 R U_P\le N(D_P+b_P),\qquad
 \sum_P b_P\le L_k m e,\quad L_3=9,\quad
 L_k=3k^4\binom{k}{2}\quad(k>3). \tag{28}
$$

For the second inequality, first fix any forbidden pair $x,y$. For triples choose the third site and the midpoint role. A nonzero second difference determines the period by I.1, giving at most $3m$ words over all periods. In general, assign $x,y$ to positions $i,j$. In a wrap some other position $l$ with value $z$ has

$$
 0\ne (j-i)(z-x)-(l-i)(y-x)\equiv0\pmod P.
$$

Its absolute value is at most $2(k-1)N$, giving at most $3(k-1)$ possible positive quotients by $P$ and hence that many periods. The assigned pair determines the word modulo each period since $j-i$ is a unit. The chosen $T$ fixes the representatives. Counting the three positions and $z$ gives at most $3k^4m$ choices. Sum over at most $\binom k2 e$ pairs. This proof works for any one collision resolution per period and for all wraps, even inactive ones.

For any nonempty selection of periods let $U=\sum U_P$ and take all sums in (29) over that selection. Rearranging (28) gives the ordinary count

$$
 \boxed{\displaystyle e\ge
 \frac{HmU-N\sum D_P}{U+N L_k m}.} \tag{29}
$$

Always retain $e\ge m-r$ as well. If $B$ has score shortfall $g/H$ with $Hm+g=R+e$, add $gU-Ng\cdot\#\{P\}$ to the numerator. Indeed the comparison for each $P$ becomes $RU_P\le N(D_P+b_P+g)$. Half sampling gives $4Hm\le8R+e$, so $3Hm\le7R+g$ and $3e\le4R+4g$.

**What would suffice.** At each alleged failure it would suffice to find one such $B$ with $g=o(R)$ and a collection of periods of size $\omega(m)$ such that

$$
 N\sum D_P\le(1+o(1))Hr U.
$$

Indeed $U\ge N\cdot\#\{P\}/8$ and the supported contribution divided by $U$ is $O_k(me/\#\{P\})=o(R)$. This would give $C\le(1+o(1))r$. J.2 explains the obstruction to this strategy.

**What survives excluding pairs.** Given a graph of $G$ forbidden pairs on $B$, resolve collisions and take any maximal degree-$H$ packing using only active wraps avoiding those pairs. If it has $f$ members, the saturated sites and remaining allowed wraps cost at most $kf$ as in I.1. With $16c_P\le C$ this gives $R\le16(kf+b_P)$, now counting the forbidden wraps. Since their sum is $O_k(mG)$, at most $O_k(G/(\epsilon H))$ such periods have $16kf<(1-\epsilon)R$, using $Hm\le2R$. In particular the ordinary pairs cost only $O_k(m/\epsilon)$ exceptional periods. Since $m=o(N)$, almost the full strength of (25) survives excluding every one of them.

For triples this also allows excluding pairs close to one another in the ordinary graph, even with a growing cutoff. Join sites on a common ordinary triple. The degree is at most $2H$. Greedy coloring gives $m\le(2H+1)r$. By the [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353), $r/N\le\exp(-c(\log N)^{1/9})$ eventually. Even for distance $\lfloor(\log N)^{1/10}\rfloor$, the number of nearby pairs is at most $m(2H+1)^{1+\lfloor(\log N)^{1/10}\rfloor}=o(N)$. Thus a proof cannot assume the members of an arbitrary packing have short paths to one another within each word in the ordinary graph.

#### J.2 · Unit multipliers rule out the exact low-cost test for triples

Let $D_P^+$ count **all** clean wraps in its minimum. For $k=3$ every modular word is active, so $D_P^+=D_P$. For any exact optimizer, at most $14L_km$ allowed periods can have

$$
 ND_P^+\le HmU_P. \tag{30}
$$

For triples this is **at most $126m$ periods**. The bound applies even if the optimizer is free. In particular the exact upper test $ND_P\le Hr U_P$ cannot work at $\omega(m)$ periods for triples. The approximate test in J.1 would already require $m\le(1+o(1))r$ for exact optimizers of triples, by summing the stronger inequality below.

**Proof.** Precede the translated lift by a uniform unit multiplier modulo $P$. A modular word of step of additive order $q>1$ has $q\mid P$, $q$ odd, $q\ge k$. Its transformed step divided by $P$ is uniform on $a/q$ for the units $a$ modulo $q$. Reduction of units modulo a divisor is onto by the prime-power decomposition, with equal fibers. Summing both orientations and averaging translations gives at most

$$
 \lambda(q)=\frac{2}{\varphi(q)}
 \sum_{\substack{1\le a<q\\(a,q)=1}}\left(\frac43-\frac{2a}{q}\right)_+
 \le\frac{14}{15}
$$

ordinary images per word, using $N/P\le4/3$ and $k-1\ge2$.

Here is the constant calculation. Summing the linear terms through $\lfloor2u/3\rfloor$ without the unit restriction gives $4u/9-2/3+2{\bf1}_{3\nmid u}/(9u)$. Möbius inversion yields

$$
 \lambda(q)=\frac89+\frac4{9\varphi(q)}
 \sum_{\substack{u\mid q\\3\nmid u}}\frac{\mu(q/u)}u.
$$

Write $q=3^a v$, $3\nmid v$. The sum divided by $\varphi(q)$ vanishes if $a\ge2$. Otherwise it is
$(-1)^{a+\omega(v)}2^{-a}\prod_{\ell^j\parallel v}\ell^{1-2j}$, where $\omega$ counts distinct primes. A positive term when $a=1$ has magnitude at most $1/10$, and when $a=0$ at most $1/35$. Equality in the first bound occurs at $q=15$, attained for triples with $N/P=4/3$.

For a minimizer of $D_P^+$ let $w$ be its clean word count and $b_P$ its supported word count. The expected lifted size is $N|T|/P$, and the expected ordinary count is at most $14(e+w+b_P)/15$. Comparing the score with $C$ gives

$$
 15HmU_P+Pe+Nw\le15ND_P^+ +14P b_P. \tag{31}
$$

Here $15N-14P\ge N$ was used. If (30) holds and $e>0$, then $e\le14b_P$, proving the bound by (28). For $e=0$ one has $b_P=0$, so (30) forces $w=0$ and $N(m-|T|)=mU_P$. Thus $N\mid mP$, giving at most $\gcd(m,N)\le m$ choices in the band. Finally the sum of $14P b_P$ over any collection is $O_k(Nme)$, negligible against $HmU$ for $\omega(m)$ periods since $ke\le Hm$.

**Boundary of the proof.** For $k=4,N=13,P=11$ the inactive word $(0,5,10,4)$ becomes $(0,1,2,3)$ under multiplication by 9. The active-only cost for $k>3$ cannot be substituted in (31) on this reasoning.

**Finite optimizer check.** At $N=20,k=3$ replace $H$ by $t=3$. The free maximum is 9 and the optimal score is $28/3$. Each row has ten sites and two ordinary triples. The rank thresholds $tr U_P/N$ are $6.75$ and $4.05$.

| Optimizer | $D_{15}$ | $D_{17}$ |
|---|---:|---:|
| $\{0,1,2,5,6,11,13,14,18,19\}$ | 12 | 10 |
| $\{0,1,3,4,9,10,12,13,18,19\}$ | 6 | 9 |

The first set has no collision at 15, while the second has two. These are exact minima over all injective retained subsets. Price 3 tests the argument at finite scale only.

#### J.3 · Spend the excess once per original progression

Here is a second conversion using the exact free maximum. Use any period from I.1, any resolution of collisions, any affine permutation modulo that period and any subset $Y$ of the lifted image. Each target point has a source label. Require that every ordinary target progression in $Y$ comes from an ordinary progression in $B$ in the given order up to reversal. Subsets of the original $B$ are also allowed. Write $a_{Y,F}$ for the number of target progressions charged to original progression $F$, counting multiplicities. The target residues are distinct within each edge by I.1. Removing a point per target edge gives $(|Y|-r)_+\le\sum_F a_{Y,F}$.

For nonnegative weights $\alpha_Y$ with $\sum_Y\alpha_Y a_{Y,F}\le1$ for each $F$,

$$
 e\ \ge\ \sum_Y\alpha_Y(|Y|-r)_+. \tag{32}
$$

This follows by summation. A right side of $H(m-r)-o(Hr)$ would prove A1. Conversely, if a collection $\mathcal F$ of original edges already satisfies $\sum_{F\in\mathcal F}a_{Y,F}\ge(|Y|-r)_+$ for every allowed $Y$, no such weighted combination can exceed $|\mathcal F|$. This upper bound on the method says nothing by itself about how many other edges actually occur.

**A genuine finite improvement.** At $N=8,k=3,t=4$, $B=\{0,1,2,3,5,6,7\}$ maximizes the score, with $r=4$ and six triples. Using only subsets of $B$, the optimum of (32) is five. Each of the five triples other than $(1,3,5)$ can be isolated as the only edge of a five-site subset, and those five edges suffice for every subset inequality by enumeration. Resolve $0,7$ in favor of 0 modulo 7 and translate by 2. In $Y=\{0,2,3,5,7\}$ the only triple $(3,5,7)$ has source $(1,3,5)$. This supplies the sixth unit. The repeated source label at target sites 0 and 7 is allowed.

At $N=6,k=3,t=3$, $B=\{0,1,2,4,5\}$ also maximizes the score, $r=4$, and $e=2$. Even with every admissible affine lift, (32) gives exactly one. Enumeration of both choices at $0,5$ modulo 5 and all twenty affine maps leaves two qualifying lifted subsets of size above four, both charging $(0,1,2)$. That one edge pays every claim including the original subset. Both examples have a collision and illustrate (32) separately from the small-collision hypothesis of (25).

#### J.4 · Actual sets above the free maximum that defeat both estimates

For fixed $k\ge3$ and $0<\eta<1$, there are sets $B\subseteq[N]$ for all sufficiently large $N$ with

$$
 m=(1+\eta+o(1))r,\qquad
 D_P\ge(4/3-o(1))HmU_P/N\quad\text{for every allowed }P,
 \qquad \sup_{\alpha}\sum_Y\alpha_Y(|Y|-r)_+=O_k(m\log N). \tag{33}
$$

In particular (25) with $m$ in place of $C$ holds even for maximal packings restricted to clean active wraps when $c_P\le m/16$. Yet (29) has a nonpositive numerator here and (32) gives $o(Hr)$. **These sets have $e/(Hm)\to\infty$.** They show that a size surplus and the modular tests do not suffice for these two conversions. They are far from maximizing the true score.

**Blocks.** Use consecutive blocks of length $l=\lceil\log N\rceil$, truncating at the boundary of each quarter and at the interval ends. Select each block independently with probability $p$ in the first and last quarters and $p/2$ elsewhere. Take all its sites. Set $p=4(1+\eta)r/(3N)$. More generally the construction works whenever $p=o(1)$ and $p=N^{-o(1)}$, with $m=(3/4+o(1))pN$. The required rank estimates follow from Szemerédi's theorem and the sphere argument of I.3 using $j=\lfloor\sqrt{\log N}\rfloor$ digits less than $u=\lfloor N^{1/j}/2\rfloor$. One norm class has at least $u^j/(ju^2+1)=N^{1-o(1)}$ points.

For (32) use as $\mathcal F$ just the progressions within individual selected blocks. They number $O_k(lm)$. Remove a point per image edge charged to $\mathcal F$. Split the target interval into three consecutive parts of length at most $\lceil N/3\rceil$. In each part each label occurs at most once. Any original progression in one block represented there would have every target second difference divisible by $P$ and of magnitude below $P$, so would already have been removed. Thus each block contributes at most $3r_k(l)$ remaining sites. Together these give at most $3(m/l+O(1))r_k(l)=o(m)<r$ in the stated regime. The same argument covers the untransformed set. This proves the asserted upper bound on (32).

**A fixed pattern with two colors.** Given small $\epsilon>0$, take an arbitrarily large $J$ with $r_k(\lceil(1+\epsilon)J\rceil)\le(1+2\epsilon)r_k(J)$. Otherwise iteration would grow faster than the length, since the rounded length increases by a factor at most $1+3\epsilon/2$ eventually. This selects a fixed auxiliary pattern, with no regularity assumption at $N$. Let $A$ be maximum free in $[J]$. Some shift from 1 through $\lfloor\epsilon J\rfloor$ has intersection at most $|A|^2/\lfloor\epsilon J\rfloor=o(|A|)$ by counting pairs. Take $A$ in color 0 and the new part of that translate in color 1. Write $I$ for the union of indices, $s=|I|$, $M=\lceil(1+\epsilon)J\rceil$ and $\beta_i$ for the colors. Every progression in $I$ is mixed. A subset avoiding all mixed progressions therefore has at most $r_k(M)\le(1/2+O(\epsilon))s$ indices. For triples the eight indices with colors $00110011$ work with the exact fraction $1/2$.

**Realizations at a period.** Write $U=U_P$. Put the pattern at

$$
 x_i=a+id+\beta_iP,\qquad i\in I,
 \quad 4l<d\le\epsilon N/M,\qquad 0\le a,\quad a+(M-1)d<U,
$$

also using the complementary coloring. All sites lie in the end quarters, in distinct blocks. Every index progression becomes an active wrap, since a nonconstant binary word of length $k\ge3$ cannot be arithmetic. For $\epsilon$ sufficiently small the displacement of the low coordinates is below $P/4$.

Discard a realization if **any two** of its sites are together on an ordinary progression in $B$. Conditional on all its blocks being selected, this costs probability $O_{I,k}(p)$. Indeed a pair fixes only $O_k(1)$ possible completions. Each completion needs at least one block outside the pattern. Otherwise replace each site of the completed progression by its pattern representative in the same block. Each new second difference is bounded in magnitude by $4l$. Since $2Md+4l<P$, the color second difference must vanish, and since $d>4l$ so must the index second difference. This gives a monochromatic index progression, nonconstant because the given pair is distinct. This is impossible. The strict separation matters. At block length 4 and step 4 the eight-index example with $a=0,P=1001$ has sites 1025 and 1029 whose midpoint 1027 lies in an already occupied block.

Let $D$ be the number of allowed steps. For fixed pattern, $D\gg_\epsilon N$ with the constant also depending on $M$. Uniformly in $P$, the number of surviving realizations is at least $2D(U-O(\epsilon N))p^s-o(NDp^s)$ and the number at any one site is at most $(1+o(1))sDp^{s-1}$. For the latter bound, an index and step determine the start and only one coloring matches the given site. Count the other $s-1$ blocks without imposing the discard test.

**Justification of concentration.** These expectation bounds hold with the indicated slack simultaneously. For independent block variables, changing one block changes the total realization count by $O_{I,k}(Nl)$. This includes the discarded realizations, since for each step every possible completion coordinate has the start $a$ with coefficient one. At a fixed site, omit its own block from the test. Any other coordinate varies with a nonzero integer slope in the step, so one block affects $O_I(l)$ terms. There are $O(N/l)$ independent blocks. The bounded differences inequality with deviations $N^{2-1/10}$ and $N^{1-1/10}$ respectively gives exponentially small tails, enough for all polynomially many choices. These deviations are negligible since $p=N^{-o(1)}$ and the pattern is fixed. The same argument gives the size estimate and at least $c_k Np^{k-1}$ ordinary endpoint completions at **every** site using the other $k-1$ sites in $B$. For this last claim, use steps greater than $l$ toward the longer side of the interval. There are $\gg_k N$ choices, each using distinct blocks. This proves the large ordinary count in (33).

For any retained set $T$ of J.1 let $w$ count its clean active wraps. Each of these occurs in at most $2s^2$ realizations, since two assigned indices and their sites recover the step and start, with at most two colorings. All but $2s^2w$ realizations therefore lose at least $(1/2-O(\epsilon))s$ sites. Divide by the maximum load of a deleted site. As $H=o(Dp^{s-1})$, this gives

$$
 m-|T|+w/H\ \ge\ (1-O(\epsilon))pU-o(pN).
$$

The constants in the relative $O(\epsilon)$ are absolute since $U\ge N/8$. First fix the pattern, then let $N$ grow. A diagonal choice as $\epsilon\downarrow0$ gives (33) simultaneously. Saturating a maximal clean packing gives $D_P\le Hc_P+kf_P$, proving the assertion about (25).

**A further check on the example.** Precede the translation in I.1 by any unit multiplier. For any subset $Y$ of the lift let $w(Y)$ count target progressions with wrap sources. Then $|Y|-w(Y)/H\le m+o(m)$ uniformly for these examples. This compares with the size $m$. The actual initial score is much lower.

To verify this, write $z(x)=(ax+c)\bmod P$ in $[P]$. For source residues $x<U$ the possible original sites are $x,x+P$. The target copies have the form $z(x)+jP$ for $j=0,1$ on the domains $I_0=[U]$ and $I_1=\{x<U:z(x)<U\}$. For each domain repeat the preceding pattern count using steps $d$ as before with least absolute residue of $ad$ at most $\epsilon N/M$. There are still $\gg_{\epsilon,M} N$ such steps. Divide $[P]$ into $O(M/\epsilon)$ intervals of that width and count pairs among the residues $ai\bmod P$ for $0\le i\le\lfloor\epsilon N/M\rfloor$ falling in a common interval. Cauchy–Schwarz gives quadratically many pairs, each difference occurs at most linearly often, and dropping $d\le4l$ costs $o(N)$ differences.

For each step there are at least $|I_j|-O(\epsilon N)$ starts. Exclude starts near the ends of $[U]$ and those whose target residues are near the ends of the target range, using that $z$ is a permutation. The target pattern is then an ordinary affine copy of the indices. Each surviving mixed progression contributes to $w(Y)$ on that sheet. The same concentration estimates apply since the start restrictions are deterministic and there are polynomially many maps. Before deletions there are $2p|I_j|+o(pN)$ available labels, counting both original choices. The incidence bound, now with $U$ replaced by $|I_j|$ and additive error $O(\epsilon pN)+o(pN)$, leaves at most $p|I_j|+w_j/H+o(pN)$ selected target sites, with $w_0+w_1\le w(Y)$.

Residues outside $[U]$ initially supply $m-2pU+o(pN)$ sites. At most $p(U-|I_1|)+o(pN)$ extra copies arise there by concentration and the upper bound $p$ on selection probability. Adding the two sheet bounds proves the claim. Here and in (33) the diagonal choice can enforce all these estimates together.

#### J.5 · A comparison problem with an exact optimizer

This example identifies an assumption that a continuation must use. It **changes the edge family** and is neither a counterexample to A1 nor an example of an exceptional length for the original rank.

Fix $0<\eta<1/(k-1)$. Use the blocks in J.4 with $p=(C_H(N)/N)^{1/(2(k-1))}$, where $C_H$ still refers to the full interval problem. By I.1 and the sphere bound this tends to zero as $N^{-o(1)}$. Now $Np^{k-1}=\sqrt{NC_H}\gg C_H$ with ratio tending to infinity. Independently mark each selected block with probability $\beta=k\eta/(1+\eta)$. In each marked block take consecutive disjoint $k$-tuples. Together they form a matching of size $s=(\beta/k+o(1))m$. Keep **only** this matching among the internal progressions of $B$. Keep every progression meeting $[N]\setminus B$. Write $\widetilde r,\widetilde C_t$ for this edited problem.

Let $K$ be all sites in selected unmarked blocks. As in J.4, every exterior site completes $\gg_{k,\eta} Np^{k-1}$ original progressions with all other sites in $K$, since each required block has probability at least $(1-\beta)p/2$. These progressions are retained. For any $1\le t\le H$ compare $B$ with an arbitrary set $Y$, writing $X=Y\setminus B$ and $d=|K\setminus Y|$. In passing to $Y\cap B$, each lost matching edge saves at most one score unit and uses a distinct deletion outside $K$. The score loss is at least $d$.

- If $d\ge C_H(N)$, the exterior set $X$ alone scores at most $C_H(N)$ and crossing edges only lower the total.
- If $d<C_H(N)$, at most $\binom k2 d$ of the displayed completions per exterior point are lost, by the bound on the number of progressions through a pair. More than $H$ remain per point. They have exactly one exterior point, so the insertions cannot raise the score.

Thus $B$ is globally optimal at every such price. At price one, deleting a point per edge identifies the optimal score with the free maximum. Consequently

$$
 \widetilde r=m-s,\qquad \widetilde C_t=m-s/t,\qquad
 \widetilde C_H/\widetilde r\longrightarrow 1+\eta .
$$

These same sets meet the strong cut bound in J.4 using **all original ordinary pairs** to define support. Restricting support to the matching can only increase the clean count. Thus the numeric packing and cut requirements survive, as do the score comparisons in the edited problem. A target edge in a new arrangement may have an ordinary preimage that the edited problem left out. That breaks precisely the use of the complete progression family when transferring counts. As a finite check, in $[8]$ take $B=[8]\setminus\{2\}$ and retain just $(5,6,7)$ internally. The edited rank is 6, the true rank is 4, and $B$ is optimal at prices 1 through 5 but fails at 6.

**Where to stop.** Packings reaching nearly the bound in (25) can avoid all ordinary pairs. For triples, trying to upper-bound the cost in (30) repeats a comparison that forces the opposite inequality. Size excess alone does not guarantee enough independent rank claims in (32). The missing step must use the fact that *every* geometric progression within the actual low-degree optimizer counts. One concrete test for a new argument is whether it forces many ordinary progressions among the sites which the edited example leaves uncharged, with multiplicities controlled at the $H(m-r)$ scale. No such inference is proved here. Section K tests that requirement directly.

### K. Reconstructing ordinary completions from free subsets

**What survives the test.** Every genuine optimizer has small, disjoint free subsets whose yes/no answers recover the number of ordinary completions at every site, up to truncation and a small error. To handle ties, a small price perturbation gives a deterministic description of a *near* optimizer at the original price. This gives another equivalent form of A1, (36). For triples, even the correct sample sizes and agreement on every arithmetic progression and every Fourier frequency allow a false prediction of $(2+o(1))r$. The check against actual ordinary completions matters. **A1 remains open.**

#### K.1 · A test at every site, including sites outside the set

Write $C=C_H(N)$, $r=r_k(N)$, $h=k-1$. Let $\mathcal F$ contain **all** increasing ordinary $k$-APs in $[N]$. Define

$$
 E(p)=\sum_{F\in\mathcal F}\prod_{i\in F}p_i,\qquad
 d_p(x)=\sum_{F\ni x}\prod_{i\in F\setminus\{x\}}p_i .
$$

For sets use their indicators as subscripts. Thus $d_B(x)$ ignores membership of $x$. A pair determines at most $J=\binom k2$ edges, by fixing its positions. For triples, a pair in a free sample votes at both reflected endpoints and at the integral midpoint whenever these sites lie in the interval. Count at most one vote per sample per site. Set

$$
 u=\lceil b^{1/24}\rceil,\quad \delta=u^{-1},\quad\beta=u^{-2},\quad
 \epsilon=u^{-16},\quad
 s=\frac1{\lceil(10^4 k^4 H/\epsilon)^{1/h}\rceil},\quad
 \lambda=Hs^h,\quad L=\left\lceil\frac{10^6 b}{\lambda\epsilon^2}\right\rceil.
$$

Here $\lambda\asymp_k\epsilon$, $L=O_k(b^3)$ and $Ls=O_k(b^{-1-2/(3h)})$. For disjoint free samples $S_1,\ldots,S_L$ put $U=\bigcup_j S_j$ and

$$
 q_x=\min\left(2,\frac{\#\{j:d_{S_j}(x)>0\}}{L\lambda}\right).
$$

The raw data for a site consist of one bit from each sample, recording whether adding that site would create an ordinary progression. No shorter period is involved.

**Sampling claim.** Suppose $B$ has $m\ge r/2$ sites and $d_B\le 2H$ on $B$. There are disjoint free $S_j\subset B$ such that simultaneously

$$
 \max_x |q_x-\min(2,d_B(x)/H)|\le\epsilon,\qquad
 \left|\sum_{S_j} f-s\sum_B f\right|\le O_k(\epsilon sm). \tag{34}
$$

The second estimate holds for every $j$ and every $f$ in any preassigned family of polynomial size with $|f|\le1$, which may depend on $B$. Include $1$, every ordinary progression indicator of any length, and every phase $e^{2\pi i\theta x}$. For phases a grid of mesh $N^{-3}$ suffices by the derivative bound $2\pi N$.

**Proof.** Independently at each point of $B$, give it color $j$ with probability $s$ each, otherwise leave it uncolored. In each color erase all sites of every monochromatic edge. For a fixed $x$ test any $d'=\min(2H,d_B(x))$ of its links $F\setminus\{x\}$. In one color the probability of a raw hit is between
$d's^h(1-2Hs^h-hJs)$ and $d's^h$. Indeed, conditional on one present link, disjoint others cost at most $2Hs^h$ by a union bound. At most $hJ$ intersect it and each needs another site. The probability a present tested link touches a monochromatic edge is at most
$d's^h(2hHs^h+h^2Js)$. An edge sharing one link site needs $h$ more sites. Those sharing two or more number at most $h^2J$ and still need at least one more site.

Raw hits and damage are each increasing events in a single color. For disjoint color groups increasing functions have nonpositive covariance. For one site subtract the values at the zero vector, after which the two increments have zero product. Independent sites preserve the property by conditioning on one block and applying it again to the conditional means on the other block. Decreasing functions work too. Hence the exponential moment of each count across colors is bounded by the product of the marginal moments, for either sign. Apply the Bernoulli Chernoff bound with deviation $L\lambda\epsilon/5$ to each count. The means are at most $2L\lambda$, so the union over $N$ sites costs $o(1)$. Subtract damage for the lower bound. For the upper bound use raw hits when $d_B(x)\le2H$ and clipping otherwise. The two relative losses above are each less than $\epsilon/10$ eventually. This proves the first estimate without any independence claim about the surviving votes.

Each selected site is erased conditionally with probability at most $2Hs^h$. Changing one color choice changes a fixed sample sum by at most $1+2kH$ because only incident edges can change status. Bounded differences at scale $\epsilon sm$ gives an exponent $\gg_k\epsilon^2s^2m/H^2=N^{1-o(1)}$ using J.4. This handles all the stated sums, taking real and imaginary parts separately.

At an exact optimizer deletion gives $d_B\le H$ inside and insertion gives $d_B\ge H$ outside. Equality really can occur on both sides. At test price 1 in $[8]$, $k=3$, the maximizer $\{0,1,3,4,6\}$ scores 4, with completion counts $(1,0,5,1,0,3,1,1)$. A membership rule based only on that count cannot recover this optimizer.

#### K.2 · A deterministic score and its error

Use only the samples to compute the following quantities. Let $\Pr(G\ge j)=(1-\beta)^j$ for nonnegative integers $j$ and $v=1+\epsilon\min(G,u^{16})$. Put $p_x=1$ on $U$ and $p_x=\Pr(v>q_x+\epsilon)$ elsewhere. Write $M=\sum p_x$. In lexicographic order give edge $F$ the largest possible mass $a_F$ up to $\prod_{x\in F}p_x$ subject to cumulative load at $x$ at most $2kHp_x$. Let $W=\sum a_F$. Zero out saturated sites of $p$ to obtain $z$ and write $Z=\sum z_x$. Every surviving edge received full mass. On the support of $z$, $d_z(x)\le2kH$. Charging the removed sites gives
$2kH(M-Z)\le k(W-E(z))$, hence

$$
 M-W/H+(M-Z)\le Z-E(z)/H\le C .
$$

The upper bound follows by independently including sites with probabilities $z_x$. Set

$$
 T=\sum_x p_x(1-q_x/k),\qquad
 D=M-Z+\frac1k\sum_x z_x|q_x-d_z(x)/H|.
$$

The first term in $D$ charges discarded mass. The second charges disagreement between the votes and the true incidence counts on what remains.

**Claim.** Always $T-D\le Z-E(z)/H$ by $\sum z_xd_z(x)=kE(z)$. Some disjoint free samples simultaneously give

$$
 M\asymp_k C,\quad D=O_k(\delta C),\quad
 Z-E(z)/H\ge C-O_k(\delta C),\quad
 \left|\sum_{S_j} f-s\sum_x p_x f(x)\right|=O_k(\delta sM). \tag{35}
$$

The functions here include all the tests in (34) specified independently of $B$. They include in particular the size test. Thus $\max(T-D)=C+o(r)$, even restricting to $sM/2\le |S_j|\le 2sM$. To see that $\delta C=o(r)$, take $Q=\lceil 2H\log N\rceil$, $n=\lfloor N/Q\rfloor$. B1 gives $C\le(1+o(1))(N/n)r_k(n)$. The product in base $2n$ gives $r\ge r_k(n)r_k(\lfloor Q/2\rfloor)$ by checking consecutive second differences. The sphere estimate in J.4 yields $C/r\le\exp(O_k(\sqrt{\log b}))=b^{o(1)}$.

Consequently an equivalent remaining assertion for A1 is

$$
 T\le r+o(r)\quad\text{for all sequences of disjoint free samples satisfying the last estimate of (35) and }D=o(M),\ M>0. \tag{36}
$$

Here take just the size, progression and phase tests. If A1 holds, $T\ge(1-2/k)M$ and $T\le C+D$ first give $M=O_k(r)$ and then the bound. Conversely (35) gives $T=C+o(r)$ on a qualifying sequence. This reduction uses the complete edge family to evaluate $D$. It gives no improvement to the running time in A3.

#### K.3 · Why one description works at the original price

**Resolve ties first.** Give the sites independent copies $v_x$ of $v$. Maximize $\sum_B v_x-e_k(B)/H$, breaking ties by a fixed ordering of sets. This is an exact optimizer of the perturbed objective only. It has $m\ge C/2\ge r/2$, with $d_B(x)/H\le v_x$ inside and $\ge v_x$ outside. Also $ke_k(B)\le 2Hm$ gives $m\le kC_{2H}/(k-1)\le3C$ by thinning with probability $2^{-1/h}$.

With probability tending to one, $\sum_B(v_x-1)=O(\delta C)$. Indeed the expected number of sites anywhere with $v_x>1+\delta$ is at most $N\exp(-u^{13})=o(\delta r)$ by J.4. Also with probability tending to one, only $O(\delta C)$ chosen sites have $v_x-d_B(x)/H\le2\epsilon$. Fix the other prices. The best value with $x$ is $A+v_x$ and the best without it is a constant $B_0$. When chosen, the winning gap is at most $v_x-d_B(x)/H$ by deleting $x$. A small gap therefore restricts the price to an interval of length $2\epsilon$ starting at $B_0-A$. Each of the at most three winning uncapped bins there has mass at most $\beta$ times the conditional probability of selection, since every higher price wins. The final bin adds at most $\exp(-u^{14})$. Sum over sites and use Markov's inequality and $\beta=o(\delta)$.

Choose (34) for this optimizer. For these actual prices define
$Y=U\cup\{x:v_x>q_x+\epsilon\}$. The clipped estimate gives $Y\subseteq B$ because prices never exceed 2. Every omitted interior site has the small gap just bounded. Thus
$|B\setminus Y|=O(\delta C)$ and $|Y|-e_k(Y)/H\ge C-O(\delta C)$.

**Avoid selection bias.** The samples depend on the prices. Instead prove the following estimates simultaneously for every possible ordered sample list with $|U|\le6LsC$, which includes the list above. Their number has logarithm at most
$O(LsC\log(eN/(sC)))=o(\delta^2 C)$ by J.4 and the size of $Ls$. For a *fixed* list, $Y$ has independent indicators of means $p_x$, including the forced ones. Chernoff excludes $|Y|\le3C$ with $M>6C$ simultaneously. For $M\le6C$, all prescribed polynomially many sums with bounded coefficients, even coefficients determined by that fixed list, differ from their means by $O_k(\delta C)$ by Bernstein's inequality and the same union bound.

We also need lower tails for $X=\sum_F w_F 1_{F\subseteq Y}$ with deterministic $0\le w_F\le k$, $\mu=\mathbb E X=O_k(HC)$ and $\sum_{F\ni x} w_F\prod_{i\in F}p_i=O_k(Hp_x)$. Write $X_F$ for its summands and $X_{\sim F}$ for the sum over edges meeting $F$, including $F$. Then

$$
 \Delta=\sum_F\mathbb E[X_F X_{\sim F}]=O_k(H\mu).
$$

Indeed, conditional on $F$ present, edges sharing just one point cost $O_k(H)$ by dividing its load by its positive probability. Edges sharing two or more cost $O_k(1)$ by the pair bound. Ignore zero summands. For completeness, split $X=X_{\sim F}+X_{\rm far}$. For $t\ge0$ use $e^{-tX_{\sim F}}\ge1-tX_{\sim F}$. The far part is independent of $X_F$. The increasing variable $X_F X_{\sim F}$ and decreasing $e^{-t X_{\rm far}}$ have nonpositive covariance by conditioning successively on independent bits. This gives

$$
 \mathbb E[X_F e^{-tX}]\ge
 (\mathbb E X_F-t\mathbb E[X_F X_{\sim F}])\mathbb E e^{-tX}.
$$

When the coefficient is negative the inequality is trivial, otherwise use $X_{\rm far}\le X$. Sum, integrate the logarithmic derivative and apply Markov to get $\Pr(X<\mu-a)\le\exp(-a^2/(2\Delta))$ for $a>0$, with the zero case immediate. At $a=\delta HC$ this permits the same simultaneous choice for polynomially many systems per list.

**Transfer the score, then the local counts.** First take weights $a_F/\prod_{i\in F}p_i$ with zero for a zero denominator. Then $e_k(Y)\ge W-O_k(\delta HC)$, so $M-W/H\ge C-O_k(\delta C)$. The trimming inequality gives both $M-Z=O_k(\delta C)$ and the near-optimal score in (35). Size concentration gives $M=m+O_k(\delta C)$, and (34), the small omission count and concentration give the last assertion of (35).

Now take the deterministic set $I=\{x:z_x>0,\ d_z(x)>Hq_x\}$. Give edges supported by $z$ weight $|F\cap I|$ and the others zero. The load condition follows from the degree cap after trimming. The mean is $\sum_I z_xd_z(x)$. The realized count is at most $\sum_{Y\cap I}d_B(x)$ since $Y\subseteq B$. By (34) this is at most $H\sum_{Y\cap I}(q_x+\epsilon)$. Concentration of the latter bounded coefficients shows
$\sum_I z_x(d_z(x)/H-q_x)=O_k(\delta C)$.
Finally $\sum z_xq_x=\sum_B q_x+O_k(\delta C)=k e_k(B)/H+O_k(\delta C)$. Both $B$ and $z$ score within $O_k(\delta C)$ of $C$ with masses that close, so $e_k(B)/H=E(z)/H+O_k(\delta C)$. Subtracting the signed sum bounds the negative part too. This proves (35).

#### K.4 · A false prediction that passes all the linear tests

**Counterexample to dropping $D$ from (36), for $k=3$.** There exist disjoint free samples satisfying the size, progression and phase estimates there, with $p$ an indicator, $M=(2+o(1))r$ and $T=(2+o(1))r$. Nevertheless $M-Z=(1-o(1))M$. This is a statement about what observations suffice. The predicted set is very far from an optimizer. The construction does not assume an exceptional length.

The construction protects a union of residue classes from every vote. Independent affine maps in different columns make the samples look uniform on the linear tests while leaving those protected classes untouched.

For the proof $s\asymp u^{-104}$, $L\asymp u^{72}$, $\lambda\asymp u^{-16}$. Use the [Kelley–Meka bound for triples](https://arxiv.org/abs/2302.05537) only to ensure $N/r$ grows faster than every fixed power of $u$. J.4 gives $\log(N/r)=O(u^{12})$.

**Where the prediction will be one.** Choose a prime $Q$ between $u^{15}N/r$ and twice that, put $R=\lfloor 2Qr/N\rfloor\asymp u^{15}$ and take $R$ residues $D_0$ modulo $Q$ with normalized nonzero Fourier coefficients $O(\sqrt{\log Q/R})=o(\delta)$. Here and below normalize by set size. A uniform sample works by the bounded sum tail and a union bound, or take independent draws and exclude repetitions, which have probability $O(R^2/Q)$. Let $P_0=\{x\in[N]:x\bmod Q\in D_0\}$ and $m_0=|P_0|\sim2r$. Each sample will have size $\lfloor sm_0\rfloor$, will miss $P_0$ and will never vote on $P_0$. Outside $P_0$ every site will obtain at least $2L\lambda$ votes. Thus $p=1_{P_0\cup U}$ with $|U|=o(\delta m_0)$.

Here are two elementary uniformity facts used in the construction. For any nonempty set of residues of period $d=N^{o(1)}$ repeated on $[N]$, the difference between its normalized phase averages and those on $[N]$ is at most the largest normalized nonzero Fourier coefficient on the period plus $O(\sqrt{d/N})$. Indeed, discard the last incomplete block at cost $O(d/N)$. If $\|d\theta\|>\sqrt{d/N}$ the average over complete blocks is $O(\sqrt{d/N})$. Otherwise round $\theta$ to the nearest $j/d$ in the within-block factor only. For a progression whose step is coprime to $d$, complete cycles give discrepancy $O(d/N)$ in the two normalized proportions. For prime $d$ and a step divisible by it, the discrepancy is at most the reciprocal of the number of selected residues plus $O(d/N+1/d)$. Thus $P_0$ passes all the linear tests against uniform measure to $o(\delta)$.

**A free set with many distinct representations.** Fix a prime $\ell$ between $u^{11}$ and $2u^{11}$, let $t=u^3$, $n=\lfloor N/\ell\rfloor$. We will use $t$ different columns of length $n$ and omit the short remainder. For a large fixed constant $B_*=10^7$, set $v_*=B_* R s r/t$. We need a free $V\subset[n]$ with $v_*\le|V|\le2v_*$ and at least $c n$ distinct integers $z$ admitting $u^{26}$ pairwise vertex-disjoint representations $z=2v-w$ from $V$ with $v\ne w$. Constants $c>0$ below can decrease.

First, a maximum free $A\subset[m]$ has $|2A-A|\ge c m$. Write $d=|2A-A|$. Send $a$ to $\lfloor 20d\{\alpha a\}\rfloor$ with uniform $\alpha$ on the circle. Discard $a$ if $\|\alpha(a-y)\|\le 2/(20d)$ for some $y\in(2A-A)\setminus\{a\}$. Expected loss is at most $|A|/5$. The remaining bins are distinct since $A\subseteq 2A-A$. A progression of distinct bins would put its first original site $a$ within that tolerance of $y=2b-c$ after multiplication, with $a\ne y$ by freeness. Thus $r_3(20d)\ge4|A|/5$. If $m\ge80d$, two copies in base $40d$ with high digits 0 and 1 would beat $|A|$.

Take the largest $j$ with $2^j r_3(\lfloor n/(2\cdot3^j)\rfloor)\ge v_*$. Put $B=3^j$, $m=\lfloor n/(2B)\rfloor$, and take $V=2B A+V_j$ where $V_j$ has $j$ ternary digits in $\{0,1\}$. This is free by reducing the equation modulo $2B$ and then digit by digit. For the size estimates, subdivision gives $r_3(m)\ge c r/(\ell 3^j)$ as long as $n/(2\cdot 3^j)\ge2$. Hence $j\ge(81\log u-O(1))/\log(3/2)$ since $\ell v_*/r\asymp u^{-81}$. The chosen $m$ tends to infinity since $v_*=N^{1-o(1)}$ while $2^j\le N^{\log_3 2}$. Subdivision into at most four intervals of length $\lfloor m/3\rfloor$ now gives the upper bound $2v_*$ by failure at $j+1$.

Balanced ternary words of length $j$ give $B$ consecutive low values. Almost all have at least $j/5$ adjacent pairs $(-1,e)$ with $e=0,1$ in low-to-high order. Their number has mean $2(j-1)/9$ and variance $O(j)$ by independence at distance two. Such pairs never overlap. Independently replace any of them by $(2,e-1)$, preserving the value. Each digit in $\{-1,0,1,2\}$ has a unique expression $2i-h$ with $i,h\in\{0,1\}$. This gives at least $2^{j/5}$ different representations for each good low value. Combine with one representation of each high value in $2A-A$. The low intervals for distinct high values are disjoint. Each vertex occurs at most once per role for a fixed result, so after discarding at most one diagonal pair a greedy matching keeps at least a third. This exceeds $u^{26}$ eventually since $81\log 2/(5\log(3/2))>27$.

**How to draw a sample.** Proceed successively, excluding previously used sites. Their number is at most $Ls m_0$, which is $o(N/u^a)$ for each fixed $a$. The estimates below are uniform over the history.

1. Choose $t$ independent uniform column labels modulo $\ell$. Require distinct labels forming a set $J_0$ free modulo $\ell$, with nonzero normalized Fourier coefficients at most $u^{-5/4}$. Failure has probability $O(t^3/\ell)+O(\ell e^{-c t u^{-5/2}})=o(1)$. Condition on success. Translation invariance gives every label inclusion probability $t/\ell$.
2. On residues outside $D_0$ join distinct $a,b$ if any of $2a-b,2b-a,(a+b)/2$ lies in $D_0$ modulo $Q$. Maximum degree is $3R$ or less. Activate each vertex independently with probability $1/(100R)$, retaining only active vertices without active neighbors. Denote this set by $A_0$. No two sites in its classes can complete a site in $P_0$, even if the two residues coincide.
3. In each chosen column $a+\ell[n]$ independently send $V$ by a uniform invertible affine map modulo a prime $P\in(4n,8n)$, keeping images in $[n]$. Reinsert the column label, retain only residues in $A_0$ modulo $Q$ and exclude used sites. The union is free. A progression must be in one column by the labels, and pulling it back there gives a modular progression in $V$, hence an ordinary one since $P>4n$.
4. Subsample uniformly to $\lfloor sm_0\rfloor$. Restart the round if short or if the normalized size proportions on any progression or the normalized phase averages differ from uniform on $[N]$ by more than $10\delta$.

**Why restarts are rare.** Conditional on good labels, failure in steps 2–4 has probability $o(u^{-a})$ for every fixed $a$, as the following estimates show.

- For a vertex outside $D_0$ the expected retention is $(100R)^{-1}(1-1/(100R))^{\deg}$. All but $O(R^2+R)$ vertices have degree $3R$. Indeed the three neighbor lists indexed by $d\in D_0$ are $2a-d,(a+d)/2,2d-a$ with distinct slopes. A collision between lists or a hit on $D_0$ determines $a$. Changing one activation changes any bounded sum by at most $1+3R$. Bounded differences at scale $Q/(Ru^2)$ and a union over the $Q$ frequencies give $|A_0|\ge Q/(200R)$ and normalized nonzero coefficients $O(u^{-2})$ with the claimed probability.
- The allowed sites before the column maps are periodic with period $Q\ell$ apart from the remainder and used sites. The Fourier coefficients factor by the Chinese remainder theorem. For progression tests with step divisible by one prime, the mass in that single residue is at most $1/t$ or $1/|A_0|$, up to the incomplete block. The other steps use complete cycles. The omitted remainder and used sites are negligible even relative to the allowed mass $\gg Nt/(\ell R)$. Thus the allowed sites agree with uniform measure within $o(\delta)$ on all tests.
- Conditional on those sites, each column sum against a test of modulus at most one has expectation $|V|/P$ times the eligible sum there and variance $O(|V|)$ by uniform sampling of ordered distinct pairs. For the constant test require every column within $|V|/(Ru^2)$ of its mean. This fails with probability $N^{-1+o(1)}$. The resulting total is $\gg t|V|/R$, in particular at least $t|V|/(2000R)$ for large $N$ and hence enough for step 4. Each column contributes at most $2|V|/R$ using $|A_0|\le Q/(90R)$ from the same concentration. For a fixed other test the same deviation probability per column and independence imply probability at most $N^{-8+o(1)}$ of eight bad columns. Union over the progression tests and the phase grid. Seven exceptional columns contribute $O(1/t)=o(\delta)$ after normalization. Finally sampling without replacement preserves all these tests to $O(u^{-2})$ by the bounded sum tail, since $sm_0=N^{1-o(1)}$.

**Why every other site gets enough votes.** Fix $x\notin P_0$. Its column is selected with probability $t/\ell$. Write $x=a+\ell x'$ where even $x'=n$ is allowed. With probability at least $c$ its inverse image under the column map is a good result $z$ above. The good results stay distinct modulo $P$. Condition on that inverse image. The multiplier is uniform nonzero, so each of the $u^{26}$ chosen pairs maps to $x'+d,x'+2d$ for uniform nonzero $d$ modulo $P$. A constant fraction of signed steps toward the longer side place both in $[n]$. Used sites forbid $o(n)$ choices. For each $b_0\in D_0$ exclude the equations
$x+\ell d=b_0,\ x+2\ell d=b_0,\ 2x+3\ell d=2b_0,\ x+3\ell d=b_0$ modulo $Q$. These cost $O(R(n/Q+1))=o(n)$ choices and the remaining reflected endpoint is $x$ itself. Exclude equal residues as well.

We can insist the resulting pairs use **distinct** residues across all their endpoints. For two distinct original vertices the difference of their images is uniform nonzero modulo $P$. When both are kept in $[n]$, equality modulo $Q$ costs $O(1/Q+1/n)$. A union bound over the polynomially many pairs of vertices costs $o(1)$. By expectation and the trivial upper bound, with probability at least $c$ there are at least $cu^{26}$ usable pairs with disjoint residues. This argument needs no independence of the different mapped pairs.

Expose the residue activations last. Each usable pair survives isolation with probability $\gg R^{-2}$ and two distinct pairs simultaneously with probability at most $(100R)^{-4}$. The first two inclusion-exclusion terms give probability $\gg u^{26}/R^2\gg u^{-4}$ for at least one, since $u^{26}/R^2\to0$. The exceptional events above cost $o(u^{-4})$ conditional on the column labels. On good size outcomes the last subsampling keeps both members of a designated surviving pair with probability bounded below by a fixed positive constant since the pool has size $O(t|V|/R)=O(sm_0)$. Subtract any remaining bad test events before conditioning on acceptance.

Thus the conditional probability of a vote is $\gg(t/\ell)u^{-4}\gg u^{-12}\gg\lambda$ in each round. Iterating the conditional exponential moment for the negative of the count gives lower-tail failure at most $\exp(-cLu^{-12})$ per site. This beats $N$ since $\log N=O(u^{24})$. Hence some list has the asserted simultaneous votes. The linear tests follow by comparison with uniform measure, including the negligible forced mass. Since $q=0$ on $P_0$ and $q=2$ elsewhere, $T=m_0+|U|/3$.

**Why the full ordinary count rejects it.** If a fixed positive fraction of $P_0$ survived trimming, some residue in $D_0$ would retain that density up to a constant in an ordinary progression of length $m\sim N/Q$. Such a subset has $\gg m^2$ triples. Indeed choose a fixed length $j$ with free density below a quarter of that constant by Szemerédi. For each positive step up to a sufficiently small constant times $m/j$, averaging over all admissible starts loses only a small boundary fraction, giving $\gg m$ words of length $j$ containing a triple. Each triple occurs in $O_j(1)$ such words. But the surviving sites have degree at most $6H=o(m)$, a contradiction. This proves $Z=o(M)$.

**Limit of the example.** The votes on the samples themselves are all 2. Genuine samples satisfy an additional test. Include $f(x)=\min(2,d_B(x)/H)/2$ in (34), then use (34) to replace it by $q_x/2$ and K.3 to compare the total to $\sum p_x q_x/2$. This forces the average vote on each sample to agree with the predicted average to $O(\delta)$. The example fails that test by $2-o(1)$. In particular it says nothing against (36) with its stated hypotheses.

#### K.5 · A direct test on every ordered pair at an exact optimizer

Return to **any original, unperturbed optimizer** $B$ and write $m=|B|$. There is a further quantitative test of whether free samples could come from that same set. Define
$h_{ij}=|\{x\in S_i:d_{S_j}(x)>0\}|$ for $i\ne j$. In (34) one can ensure, simultaneously for every ordered pair,

$$
 h_{ij}=k s\lambda(m-C)+O_k(\epsilon s\lambda m),\qquad
 \frac{|S_i|}{s}-\frac{h_{ij}}{ks\lambda}=C+O_k(\epsilon m). \tag{37}
$$

In other words, count how many points in one free sample would create a progression in a second one. The same score can be estimated from every ordered pair, provided the samples were chosen together as in the proof.

Indeed condition at a fixed $x\in B$ on its initial color being $i$. For color $j$ all its $d_B(x)$ links have unchanged selection probabilities. The raw-hit and damage argument still works since forcing color $i$ at $x$ can only prevent monochromatic edges of color $j$. To lose $x$ itself to erasure after one specified link is present, a monochromatic edge of color $i$ must use $h$ additional sites outside that link. Its conditional union bound is $Hs^h=\lambda$. Thus the expected contribution of $x$ lies between $(1-O_k(\epsilon))s^{h+1}d_B(x)$ and $s^{h+1}d_B(x)$. Sum and use $\sum_B d_B=kH(m-C)$. Changing one initial color changes $O_k(H)$ sample sites. For this count only edges entirely in $B$ matter, so each changed site affects $O_k(H)$ tests. Bounded differences gives exponent $\gg_k(\epsilon s\lambda)^2m/H^4=N^{1-o(1)}$, enough for every pair together with (34). This estimate also holds with $m-C$ replaced by $e_k(B)/H$ for the perturbed set of K.3, adjusting constants for the degree bound $2H$.

Thus persistent excess would give, on the **same** exact optimizer, an entire list with
$h_{ij}\le k\lambda(|S_i|-sr)-\Omega_k(s\lambda r)$ for every distinct pair, with the constant depending also on the excess. This is a necessary condition. Freeness and disjointness alone cannot contradict it. For example partition part of a maximum free set into $L$ disjoint pieces of size $\lfloor2sr\rfloor$, possible since $Ls=o(1)$. Every $h_{ij}$ is zero. The estimate of $C$ in (37) requires the sampling hypotheses.

**Stopping point.** The outstanding step is a rank bound using simultaneous realization by the same optimizer. The example in K.4 excludes the indicated linear tests alone. The partition example excludes the pair inequality alone. Neither satisfies all the required conditions. Checking the candidate by simply counting its own ordinary edges again reduces to A1. L.1 now recovers all the internal edges using additional information about where the hits occur. L.2 separates this from the task of converting their cost into a free set.

### L. From simultaneous hits to a rank bound

**Result.** Keep a single exact optimizer at the original price. Several coordinated lists of the kind in (37) suffice to expose **every ordinary progression**, including its individual sites. Equation (39) gives a sufficient rank bound from these data. The unresolved costs are the excess of a fractional cover over the price budget and the cost of removing odd cycles before rounding. The nine-site example shows why an exterior replacement may be necessary. The ten-site example and the large construction show why a fractional cover alone does not suffice. **A1 remains open.**

#### L.1 · Recovering all incidences on one optimizer

Write $B$ for any optimizer of $C=C_H(N)$, $m=|B|$, $\mathcal E$ for its internal ordinary edges and $e=|\mathcal E|$. Thus $C=m-e/H$, $d_B\le H$ on $B$ and $m\le kC/(k-1)$. Use exactly $s,L,\lambda,\epsilon,h$ of K.1. A report for $(F,x)$, $F\in\mathcal E$, $x\in F$, means that in one list $x\in S_i$, $F\setminus\{x\}\subseteq S_j$, $i\ne j$, and $d_{S_j}(x)=1$. The sample coordinates identify the unique edge. Merely knowing the numerical matrix $(h_{ij})$ does not give these reports.

**Simultaneous claim.** For all sufficiently large $N$, there are

$$
 O_k(s^{-k}/L^2) \tag{38}
$$

lists of $L$ samples each, all drawn from this $B$, satisfying (34) and (37) in each list, such that **every** $(F,x)$ has a report. Disjointness is within each list. Different lists can reuse points. When $e\ge m/b$, one can additionally require $h_{ij}=(1+O_k(\epsilon))k s^k e$. This includes every fixed-excess sequence since $e\ge m-r$ by deleting one point per edge. Under this relative requirement the order in (38) is necessary. There are $ke$ required reports, and a list can supply at most $\sum_{i\ne j}h_{ij}=O_k(L^2s^k e)$. This is an incidence count, not a computational speed claim.

**Construction.** Put $D=1/s$. Choose a prime $D/2<q\le D$. In one round assign to each site of $B$ an independent uniform vector in $\mathbb F_q^h$ and an independent uniform label in $[D]$. For each nonzero linear functional up to scalar, use its $q$ values as colors. There are $(q^h-1)/(q-1)$ choices. Apply one of a bounded number of masks to the labels, leaving other labels uncolored. Each mask contains exactly $q$ labels and every set of at most $k$ labels lies in some mask. To construct them, partition $[D]$ into $4k$ nearly equal groups, take every union of $k$ groups and pad each to $q$. For a fixed direction and mask the probability of each color is exactly $s$. Erase all sites of monochromatic edges as in K.1.

Cover all pairs of colors by $O((q/L)^2)$ lists of length $L$. Partition the colors into groups of size at most $\lfloor L/2\rfloor$, take pairs of groups and pad with distinct colors. Here $q/L\to\infty$. Use a sufficiently large **constant** number of independent rounds depending only on $k$. This gives (38).

Fix $(F,x)$. Its $k$ vectors are affinely independent except with probability $O_k(1/q)$, by exposing a basis of differences. On success the other $h$ vectors span a hyperplane missing the vector of $x$. Choose its normal and a mask retaining all of $F$ using only the data on $F$. In that direction the other $h$ sites have one color and $x$ has a different color. Conditional on the data on $F$, an edge meeting $F$ in one site can erase that site with probability at most $q^{-h}$. There are at most $kH$ such edges. Only $O_k(1)$ other edges different from $F$ meet it twice or more, by pair codegree, and each needs at least one more site with a specified color. The same estimates exclude a second completion at $x$ in the chosen link color. Thus the chance of failure in one round is $O_k(1/q+Hq^{-h})=O_k(\epsilon)$. Erasure can destroy a completion but cannot create one.

**Why no exceptional edge need be left.** Here are details of the simultaneous probability argument. A union bound over the edges with only a constant number of rounds would be insufficient.

- Repeated failure of a given incidence is decided by the sites of $F$ and edges meeting $F$. This uses $O_k(H)$ sites, and a fixed site enters $O_k(H^2)$ such events. With enough rounds each probability is at most $b^{-A}$ for any prescribed fixed $A$.
- Use the raw-hit and damage deviations of (34) for each list and test site, with a predetermined choice of at most $2H$ links. These events depend on $O_k(H^2)$ sites even for an exterior test, and have probabilities at most $\exp(-100b)$ from the constants in K.1. Their total probabilities over $N$ sites and polynomially many lists in $b$ are $o(1)$.
- The sum and ordered-pair deviations in (34) and (37) are global events. Their individual probabilities are at most $\exp(-m b^{-a})$ for some fixed $a=a(k)$ by the bounded differences bounds there. For the relative claim use deviation $\epsilon s^k e$ when $e\ge m/b$. The expected hit count in K.5 already has the stated relative error. All these scales are inverse powers of $b$ times $m$ or larger. Include the same prescribed tests as in (34).

Join events using a common site variable. Give the three types respective weights $2b^{-A}$, $2\exp(-100b)$ and $\exp(-m b^{-a}/2)$. For either local type the neighboring weights sum to $o(1)$ by the support bounds, taking $A$ large. For a global event the total is $O_k(mH b^{-A})+o(1)=o(m b^{-a})$. Thus each probability is at most its weight times the product of one minus the neighboring weights. Indeed the local products exceed $1/2$ and the global product is at least the exponential of minus twice the total weight. These conditions give positive probability of avoiding all events. To see this, induct on the number of avoided events in a conditioning. First condition on avoiding non-neighbors, which does not affect the event. Adding avoidance of neighbors divides the upper bound by at most the reciprocal of the product just used, by the induction hypothesis applied successively. Each conditional probability is therefore at most its weight, strictly below one. This proves the claim.

**Consequence.** Merge identical reports by the original site coordinates. The resulting edges are exactly $\mathcal E$. Any proposed deletion can now be tested against the same data, even if chosen after seeing all lists. The following step uses that extra information beyond (37).

#### L.2 · A sufficient bound and a necessary obstruction

Allow a free set $X\subseteq[N]\setminus B$, possibly empty. For each ordinary edge $F\subseteq B\cup X$ require the nonempty set $F\cap B$ to be hit by a deletion. This includes every edge from L.1. When $X\ne\varnothing$ one must additionally check **all** mixed edges, even those using several exterior sites. Let $0\le y_x\le1$ on $B$ be a fractional deletion, meaning $\sum_{x\in F\cap B}y_x\ge1$ for every requirement. Write

$$
 a_X=\sum_B y_x-e/H-|X|.
$$

Choose $0<\gamma<1/(2k)$. Take all sites with $y_x\ge1-k\gamma$ for certain deletion and ignore requirements already hit. On the sites with $\gamma\le y_x<1-k\gamma$, join two whenever they occur in a common remaining requirement. Let $T$ be **any** set of vertices whose removal makes this graph bipartite. Then

$$
 \boxed{\displaystyle 0\le C-r\le a_X+k\gamma m+|T|.} \tag{39}
$$

In particular $a_X\le o(m)$, $\gamma=o(1)$ and $|T|=o(m)$ for the same choices suffice for A1 since $m\le kC/(k-1)$. No rank appears in these sufficient tests. They do not provide the choices.

**Proof.** Delete $T$ too. Each still unhit requirement contains at most two graph vertices, since three would make a triangle. The small coordinates contribute less than $k\gamma$, so at least one graph vertex is present. Increase the remaining graph coordinates by $k\gamma$, capped at one. Their sum in each unhit requirement is at least one. With a common uniform $\theta$ in $[0,1]$, delete a vertex on the first side if its increased coordinate is at least $\theta$, and on the other side if it is at least $1-\theta$. A singleton with weight one is always deleted. In a pair the two thresholds sum to one, so at least one member is always deleted. The expected cost including certain deletions is at most $\sum y_x+k\gamma m+|T|$. Keeping the other sites together with $X$ proves (39).

For $X=\varnothing$, the exact identity

$$
 H a_\varnothing=\sum_{x\in B}(H-d_B(x))y_x+
     \sum_{F\in\mathcal E}\left(\sum_{x\in F}y_x-1\right) \tag{40}
$$

has two nonnegative terms. It follows by counting incidences in the reports once. In particular the fractional cost can never be less than $e/H$. For an integral deletion leaving a free set together with $X$, the same right side divided by $H$, less $|X|$, is exactly the gap between $C$ and the resulting size. If $X$ contains even one point, at least $H/\binom k2$ original sites must be deleted. Insertion at the optimum gives at least $H$ completions there, and any one deletion destroys at most $\binom k2$ of them.

**What persistent excess would force.** Suppose $C-r\ge\alpha m$ for a fixed $\alpha>0$. For the original optimizer take a minimum fractional cover of its internal edges. Either $a_\varnothing\ge\alpha m/4$, or at $\gamma=\alpha/(4k)$ every odd-cycle transversal has at least $\alpha m/2$ sites by (39). If $a_\varnothing=o(m)$ along such a sequence, this second obstruction survives on sites of degree $(1-o(1))H$. Indeed (40) bounds the number of graph vertices below degree $(1-\eta)H$ by $a_\varnothing/(\gamma\eta)$. Choose $\eta\downarrow0$ sufficiently slowly.

In this last case the graph on the remaining sites contains $\Omega_\alpha(m/\log m)$ vertex-disjoint odd cycles of length $O_\alpha(\log m)$. For detail, greedily remove disjoint odd cycles of length at most $2R+1$, with $R=\lceil\log m/\log(1+\alpha/8)\rceil+1$. Every radius-$R$ ball in what remains is bipartite by distance parity. From any center some radius below $R$ has next layer of size at most $\alpha/8$ times the ball, or growth would exceed $m$. Keep that ball, discard its next layer and continue on the remainder. The kept balls have no edges between them. They cost at most $\alpha m/8$ discarded sites in total. Since the initial transversal bound was linear, the greedily removed cycles used a linear number of sites. The graph edges in these cycles are pairs from actual reported progressions.

**A second test available on the same data.** For $0<\theta<1$ repeatedly remove a site with residual degree at least $(1-\theta)H$ until there is none. Write $R_0$ for the remainder and let $v$ be the size of any maximal disjoint family of remaining edges. Each prior deletion lost at most $\theta$ in score. The endpoints of the family cover all residual edges, giving

$$
 C-r\le \theta(m-|R_0|)+kv-e_k(R_0)/H. \tag{41}
$$

Thus excess $\alpha m$ forces $v\ge\alpha m/(2k)$ at $\theta=\alpha/2$ in every such run. Even the fractional cover of $R_0$ now costs at least $e_k(R_0)/H+\theta v$, by applying (40) to $R_0$ and using the disjoint edges. The residual family is not necessarily induced, and $R_0$ need not be an optimizer. The point is that a highly saturated obstruction cannot indefinitely survive this removal process without leaving a different obstruction.

#### L.3 · Two counterexamples with genuine interval optimizers

These use small test prices $t$ in place of $H$. They test the inference from a single optimizer. They are not exceptional sequences at the asymptotic price.

- **An outside site can be necessary even at zero score gap.** In $[9]$ for $k=4$ take $B=[9]\setminus\{4\}$. The nine edges have site degrees $(2,3,5,5,6,5,5,3,2)$. Every eight-site set has at least three edges, with equality only for $B$. For $3<t<6$ its score $8-3/t$ beats both $7$ and $9-9/t$, so it is the unique optimizer. It is also optimal at $t=3$. The interval rank is 7, realized by $\{0,1,2,4,5,7,8\}$. Inside $B$ the two disjoint four-site end blocks force rank at most 6, attained by deleting 3 and 6. Inserting 4 then attains 7. Even as $t\downarrow3$ the cost of insisting on an internal solution stays one above the true minimum number of net deletions.
- **Fractional equality can miss an odd cycle.** For triples in $[10]$ at price 2, $B=\{0,1,2,5,6,8,9\}$ has precisely $(0,1,2),(1,5,9),(2,5,8)$. The minimum edge counts for sizes $5,\ldots,10$ are $0,1,3,6,12,20$. Hence $C_2=11/2$ and $r=5$. Weight $1/2$ at each of $1,2,5$ and zero elsewhere pays exactly $3/2=e/2$. The three chosen sites form a triangle in L.2. No single site hits all three edges. Two deletions are necessary and sufficient. This is the obstruction to discarding the graph term in (39).

#### L.4 · A large fractional obstruction at the actual price for triples

Here the degree bound, the complete ordinary edge set, (37), (38) and equality in the fractional budget hold simultaneously. **Global optimality is absent.** Write $t$ for the largest even integer with $2^t\le H$, $d=2t$. Work first in $[5^d]$ with $d$ digits in base 5. Let $U$ have all digits 0 or 2, so $u_0=|U|=2^d$. Identify it with binary strings.

Choose $H$ distinct masks of Hamming weight $t$, with $\lfloor H/3\rfloor$ disjoint groups of three of the form $a,b,a\mathbin{\oplus}b$, where $\oplus$ means coordinatewise addition modulo 2. Such triples exist by taking two $t$-sets meeting in $t/2$ sites. A uniform coordinate permutation makes each member uniform among the $\binom{2t}{t}>3H$ masks for large $t$. At every greedy step the union bound therefore allows a fresh triple. Fill the at most two remaining slots arbitrarily.

For each chosen mask add the points with digit 1 exactly on that mask and digits 0 or 2 elsewhere. Call their union $V$ and put $P=U\cup V$. Every ordinary triple has endpoints in $U$ and midpoint in $V$. Indeed the digit equations have no carry since discrepancies are at most four. Endpoints have the same 1-mask by parity. If this mask is nonempty and the endpoints differ, their midpoint would have more than $t$ ones. With both endpoints in $U$, their differing positions must be a chosen mask. Thus each $U$-site has degree $H$ and each $V$-site degree $2^{t-1}\le H/2$. In particular

$$
 |P|=(1+H/2^t)u_0\le5u_0,\qquad
 e_3(P)=Hu_0/2,\qquad y=\tfrac12 1_U .
$$

This $y$ covers each edge exactly and pays $e_3(P)/H$. Nevertheless **every** free subset of $P$ is smaller than its score by at least $u_0/8\ge |P|/40$.

To prove this let $a_0,b_0$ count deleted sites of $U,V$. Each three-mask group partitions the binary strings into four-site cliques on cosets of the span of its two generators. In each clique all six pairs have a chosen mask. In a clique with $j$ deleted sites, at least $5-2j$ endpoint pairs remain, by evaluating $\binom{4-j}{2}$. Different groups use different pairs. Each remaining pair requires its midpoint deleted. Consequently

$$
 \lfloor H/3\rfloor(5u_0/4-2a_0)\le 2^{t-1} b_0\le Hb_0/2.
$$

Since $\lfloor H/3\rfloor\ge H/4$ here, $a_0+b_0\ge5u_0/8$, treating a negative parenthesis separately. This proves the gap.

To realize sets of size $N^{1-o(1)}$, take $A$ maximum triple-free in $[\lfloor N/(2\cdot5^d)\rfloor]$ and use $2\cdot5^d A+P$. The guard in this base forces any triple to have identical high digits. The example therefore repeats with no edited edges and the same relative gap. Its size follows from J.4 since $5^d$ is polynomial in $b$. The sampling arguments apply here because they need only degree at most $H$ and size $N^{1-o(1)}$, with $m-C$ in (37) replaced by $e/H$. This verifies the simultaneous sampling property on the model, without asserting the insertion test outside it. The next argument shows why the scale $N^{1-o(1)}$ alone is misleading.

#### L.5 · A rank gain that excludes the common-spacing example

Let $W_d=\{0,2,\ldots,2\lfloor(5^d-1)/4\rfloor\}$, with $U$ as in L.4. Suppose $p_i+aU$ are disjoint copies in $[N]$ for one positive integer $a$ and their union is free. The following bound uses the whole interval, with no nesting or unknown rank at a comparable length. If there are $J_0$ copies then

$$
 r_3(N)\ge J_0\,r_3(|W_d|). \tag{42}
$$

**Proof.** The two patterns have the same endpoints. Moreover
$U+U-2U$ contains every even integer between $-(5^d-1)$ and $5^d-1$. After dividing by two each digit can be any of $-2,-1,0,1,2$, from the expressions $i+j-2l$ with binary digits. Balanced base 5 gives the whole range. This contains all discrepancies needed for $W_d+W_d-2W_d$.

Replace every copy by $p_i+aW_d$. A progression using different copies would supply a discrepancy of three offsets. Represent that same discrepancy by three offsets in $U$. The common spacing gives an original progression, necessarily nonconstant by disjointness. The same argument rules out a collision of expanded copies by taking a constant triple with sites assigned to different copies. Thus the expanded copies are disjoint with no mixed progression. Take a maximum free subset in each to obtain (42).

In particular, inside a genuine optimizer at the original price, if the endpoint sets of these copies have free union, their total size is at most
$2^d r_3(N)/r_3(|W_d|)\le(2/5)^d\exp(O(\sqrt d))m$
by the sphere bound. In L.4 their fraction is at least $1/5$. In fact the entire guarded model has size $o(r_3(N))$ by (42). This rules out explaining a fixed score excess by that example. In the same situation if $J_0 r_3(|W_d|)\ge C-o(C)$ then (42) directly gives A1 along the lengths in question.

**Spacing matters.** Already at $d=2$ take $U=\{0,2,10,12\}$ and $9+2U=\{9,13,29,33\}$. The union is free. Expanding the first pattern introduces 6 and the mixed triple $(6,9,12)$. The argument does not extend unchanged to separate spacings.

**Where to stop.** All the original incidences can be recovered, so adding more lists to improve (37) repeats a completed step. The remaining question is whether one can obtain the small combined cost in (39) for actual optimizers. One concrete test is to start with the residual disjoint edges in (41) and find an exterior gain when the internal cover costs too much. This must allow many edges among their endpoints and check every mixed edge with the proposed exterior sites. The common-spacing proof handles a particular family of obstructions. It gives no classification of arbitrary odd cycles or residual edges.

### M. Joint deletion costs on one optimizer

**Result and limit.** Keep $B,C,m,e,H,r$ from L, with $B$ a genuine score optimizer, and keep the same free exterior set $X$ throughout each test. There are two improvements to (39). One can repair a cycle at **any site of a progression witnessing it**. Alternatively, a cut and a weighted path problem give simultaneous bounds for a chosen pair from every requirement. Persistent excess would force many short witnesses for **every** such choice. Neither argument yet excludes these witnesses for all large intervals.

#### M.1 · Charge whole progressions in (39)

For the original $y,\gamma$ of L.2, label each graph edge by a witnessing progression, retaining parallel labels. A labelled cycle uses the union of the full progressions on its edges, including sites in $X$ and sites with zero weight. Let $L\subseteq B\cup X$ meet every such union for odd cycles of length at most $2R+1$, $R\ge1$. Then

$$
 C-r\le a_X+k\gamma m+|L\cap X|+\sum_{x\in L\cap B}(1-y_x)
        +m(m^{1/R}-1). \tag{43}
$$

Delete $L\cap B$, forgo $L\cap X$, and discard all requirements meeting $L$. On the remaining graph every radius-$R$ ball is bipartite. Otherwise two adjacent sites at the same distance give an odd cycle of length at most $2R+1$ using a breadth-first tree. From any center some radius below $R$ has next layer of size at most $(m^{1/R}-1)$ times the ball, by multiplying the growth ratios. Keep that ball, discard the next layer and repeat. No two retained balls are joined. The total discarded is bounded by the final term of (43). Apply the threshold rounding of (39) to the survivors. If $L$ meets all odd cycles the last term is unnecessary.

For example, with $\nu_R$ the largest number of these short cycles disjoint in **all their sites**, one can take $|L|\le k(2R+1)\nu_R$ by taking the unions from a maximal disjoint collection. Consequently if $C-r\ge\alpha m$ and $a_X+k\gamma m\le\alpha m/2$, taking $R=\lceil\log m/\log(1+\alpha/4)\rceil+1$ forces $\nu_R\ge\alpha m/[4k(2R+1)]$. The graph-vertex version in L.2 alone would allow every cycle to use a common midpoint outside the graph.

#### M.2 · A cut measures the fractional cost of a pair selection

For every progression $F\subseteq B\cup X$ select two sites of $F\cap B$, or its only site if forced. Call this selection $\pi$. A deletion must hit each selected pair or singleton. Write $\tau_\pi$ for the fewest such deletions. Fixing $\pi$ can strengthen the original requirements. Minimizing $\tau_\pi$ over selections gives exactly the minimum deletions with $X$ retained, since any feasible deletion can be included in the selection on each edge.

An internal progression has weight $w_F=1/H$, a mixed one weight zero. Give site $i\in B$ the unused capacity $c_i=1-\sum_{F:i\in\pi(F)} w_F\ge0$ by $d_B(i)\le H$. For a fractional cover $p$ of the selected requirements define

$$
 E(p)=\sum_i c_i p_i+\sum_{F\subseteq B}w_F(p_i+p_j-1)
     =\sum_i p_i-e/H,\qquad \{i,j\}=\pi(F).
 \tag{44}
$$

The second sum runs over internal progressions only. Both terms are nonnegative. At integral $p$ the second term charges exactly the pairs with **both** sites deleted. Denote the minimum by $\delta_\pi$. In (39) this choice pays $a_X=\delta_\pi-|X|$. The unrestricted fractional optimum of L.2 can be smaller.

Use literals $K_i,D_i$ meaning keep and delete, opposite to each other, and terminals $s,t$. A hard arc cannot leave the source side of a cut. A soft arc pays its capacity if it does. Use the following network.

| Requirement | Hard arcs | Soft arcs and capacities |
|---|---|---|
| Pair $i,j$ | $K_i\to D_j,\ K_j\to D_i$ | $D_i\to K_j,\ D_j\to K_i$, each $w_F$ |
| Singleton $i$ | $s\to D_i,\ K_i\to t$ | None |
| Site $i$ | None | $s\to K_i,\ D_i\to t$, each $c_i$ |

Omit zero-price soft arcs. Each pair of soft arcs shares a label. The minimum cut is exactly $2\delta_\pi$, and a minimizing $p$ can be chosen in $\{0,1/2,1\}^B$. Indeed, let $a_i,b_i$ indicate source-side membership of $K_i,D_i$. Put $2p_i=1-a_i+b_i$. The hard arcs give $a_i\le b_j$ and $a_j\le b_i$, or $p_i=1$ at a singleton. The two soft pair arcs contribute $w_F(b_i-a_j+b_j-a_i)$ and the site arcs contribute $2c_i p_i$. Conversely assign potentials $1-p_i,p_i$ to $K_i,D_i$ and $1,0$ to $s,t$. Thresholding at one common uniform level gives no hard crossings and expected cut price $2E(p)$. The same cut calculation holds if some costs in (44) are set to zero with the corresponding hard constraints retained.

As $\pi$ varies, the least $\delta_\pi$ is precisely the minimum over **half-integral** covers of the full requirements, less $e/H$. A half-integral cover either pays a whole site or pays two halves on every edge, which supplies the selection. This is a structural restriction on the test, with no claim of half-integrality for general progression hypergraphs.

#### M.3 · What an odd cycle actually costs

On a set of $u$ sites use just the pair rows of the table, with arbitrary nonnegative weights. Keep hard arcs at length zero. Give both soft arcs of a positive-weight pair the same length $z_F\ge0$. Write $\bar l$ for the opposite of a literal, $d$ for directed shortest-path distance, infinite if unreachable. Define the linear program

$$
 Z=\min\left\{\sum_F w_F z_F:
 d(l,\bar l)+d(\bar l,l)\ge1\ \text{for every literal }l\right\}. \tag{45}
$$

Equivalently impose the inequality on each pair of opposing paths, counting lengths with multiplicity. Simple paths suffice for this finite program. Let $Q$ be the minimum total weight of pairs deleted at both ends over covers of all the pairs. Then

$$
 Z\le Q\le 12\log(1+2u)Z.
$$

**Proof.** Give length one to each doubly deleted pair and zero to the rest. One opposing path goes from a true literal to a false one and must traverse a violated soft clause. This proves the lower bound.

For the upper bound the empty case is immediate. In the remaining graph choose a literal $a$ with $d(a,\bar a)\ge1/2$. At least one orientation works and removing variables can only increase distances. For $0<t<1/4$ take the forward ball $d(a,l)<t$. It contains no complementary pair, since reversing and negating one path would give $d(a,\bar a)<2t$. No hard arc leaves. Pay once per soft label with an arc leaving, set all ball literals true and their opposites false, then remove these variables. Every incident unpaid clause is satisfied regardless of later choices. A fixed false member of a clause forces its partner into the ball by the corresponding implication. When $Z=0$ no payment occurs.

For $Z>0$ use the volume
$$
 V(t)=Z/u+\sum_{\text{remaining soft arcs }i\to j}
              w_F\min\{z_F,(t-d(a,i))_+\}.
$$
Here $u$ stays at its initial value and unreachable tails contribute zero. Away from breakpoints the derivative dominates the crossing price, by $d(a,j)\le d(a,i)+z_F$. Since $V(1/4)\le Z/u+2Z$, integrating $(\log V)'$ gives a radius with price at most $4\log(1+2u)V(t)$. Across all rounds the base terms sum to at most $Z$, and positive contributions from an arc occur only in the round removing its tail. The two arcs per label contribute at most $2Z$ in total. This proves the bound.

**Use on the same optimizer.** Take a minimizing half-integral cut in M.2. Let $U=\{i:p_i=1/2\}$, $u=|U|$. Fix all the zero and one sites, leaving only pairs on $U$ to enforce. Use (45) on these pairs with their original prices, writing $Z_U$ for the result and $Z_B$ for (45) on all pairs, omitting terminals. Then

$$
 \boxed{\displaystyle
 C-r+|X|\le\tau_\pi-e/H
 \le 2\delta_\pi+12\log(1+2u)Z_U,\qquad
 \max(\delta_\pi,Z_B)\le\tau_\pi-e/H.} \tag{46}
$$

Indeed a site charge or a pair charge outside $U\times U$ costs at most twice its fractional charge. For a positive-weight pair with zero fractional charge and a fixed endpoint the other endpoint is fixed at the opposite value. The only additional charges are the doubly deleted pairs on $U$. The lower bounds follow from (44) and (45), and $Z_U\le Z_B$. This argument produces an integral deletion, so (39) can also be used with that deletion and empty graph. In particular at $X=\varnothing$ it suffices to find one selection with $\delta_\pi=o(m)$ and $Z_U=o(m/\log m)$ together. A poor selection can fail even when the original rank is large.

**A sharper version when the exterior credit matters.** Fix any $A\subseteq B$ with $S=A\cup X$ free. In $B\setminus A$ let $P$ consist of sites completing an edge with $S$ and $U=B\setminus(A\cup P)$. Put $u=|U|$. Giving $A,P,U$ values $0,1,1/2$ is feasible since each edge avoiding $P$ uses at least two sites of $U$. For fixed zero set $A$ this is cheapest among half-integral choices. Call $A$ the anchor. Maximize $2|A|+u$, equivalently minimize
$\sigma=C-|S|-u/2$. Choose any pair in $U$ on each remaining edge, forming a graph $G$.

Every independent $I$ in $G$ can join $A$. New blocked sites belong to $N_G(I)$, since the selected pair on a newly blocking edge must use its sole site outside $S\cup I$. The objective gain is at least $|I|-|N_G(I)|$. Thus $|N_G(I)|\ge |I|$. For arbitrary $Y$ apply this to $I=Y\setminus N_G(Y)$ with $N_G(I)\subseteq N_G(Y)\setminus Y$. This gives $|N_G(Y)|\ge|Y|$, so the bipartite double of $G$ has a perfect matching. Indeed an unmatched left vertex in a maximum matching would reach a deficient left set by alternating paths. Put weight $1/2$ on an original pair label for each directed match. The total incident weight at every vertex is one.

For these new weights a cover $D$ of $G$ has double-deletion price exactly $|D|-u/2$ by counting incidences. Hence with $Z_*$ from (45) for these weights,

$$
 C-r\le \sigma+12\log(1+2u)Z_* . \tag{47}
$$

This preserves the whole signed credit in $\sigma$. A nonbipartite graph can have $Z_*=0$. More generally (47) applies to any such choice admitting unit incident weights. The best extension containing $S$ has size $|S|+u-\min_\pi\tau(G)$, minimizing over remaining pair selections, since an actual extension supplies a deleted site on each remaining edge. The restriction to extensions of $S$ can lose rank.

#### M.4 · A necessary packing for every selection

Fix $0<\alpha\le1$, $C-r\ge\alpha m$. Work at the integer price $H$. Split each site label into $Hc_i$ parallel copies of price $1/H$ each, keeping its two arcs together. Internal pair labels already have that price. The total soft price is $m-e/H\le m$. Count **soft traversals**, with repetitions. Use two kinds of witnesses.

1. A path from $s$ to $t$ with at most $\ell_1=\lceil8/\alpha\rceil$ soft traversals.
2. A pair of opposing literal paths in (45) on $B$ with at most $\ell_2=\lceil24\log(1+2m)/\alpha\rceil$ soft traversals altogether.

Each progression arc uses all $k$ original sites of its label, even for a mixed singleton. A site arc uses its single site. Hard and soft arcs alternate, so a witness of type $i$ uses at most $3k\ell_i$ sites. It needs at least one soft arc.

**Hitting inequality.** Suppose $L\subseteq B\cup X$ and a set $Y$ of soft labels meet all witnesses, either at a site or at a **soft** traversal of a label in $Y$. Then

$$
 2|L|+|Y|/H\ge\alpha m/2. \tag{48}
$$

Discard requirements and site terms meeting $L$, and set the prices of $Y$ to zero, removing just those soft arcs. Keep all other coefficients unchanged. In this reduced problem the first cost expression of (44) still has its cut interpretation. Give every remaining soft arc length $1/\ell_1$ and hard arcs length zero. The distance from $s$ to $t$ is at least one. A uniform threshold in $(0,1)$ on distance from $s$ has expected cut price at most $2m/\ell_1$ because each soft label has two arcs. Thus the reduced minimum fractional charge is at most $m/\ell_1$. For (45) on the remaining half sites constant lengths $1/\ell_2$ are feasible, with cost at most $e/(H\ell_2)\le m/(2\ell_2)$ by the degree bound. The rounding proof of (46) gives a reduced integral charge at most
$2m/\ell_1+6m\log(1+2m)/\ell_2\le\alpha m/2$.

For precision, extend this deletion $D$ by zero on $L\cap B$ before restoring costs. The algebraic identity (44) holds even for an unhit erased pair, whose contribution is negative. Restoring soft labels adds at most $|Y|/H$. At most $H|L|$ internal progressions met $L$, adding at most $|L|$. Finally delete $L\cap B$ and forgo $L\cap X$ for at most $|L|$ more. The resulting set is free, giving (48) even after dropping the favorable $-|X|$.

**Consequence.** For every $X,\pi$, for all sufficiently large $m$ one of the two types $i$ admits at least $H/2$ families of at least
$$
 \left\lceil \alpha m/(48k\ell_i)\right\rceil \tag{49}
$$
witnesses each. Within each family the full site supports are disjoint. Across all the families a soft label is used softly by at most one witness. Hard labels can recur across families.

To prove it, build $H$ families successively. Retain as $Y$ all previously spent soft labels. Within a new family greedily choose witnesses avoiding both $Y$ on soft steps and the sites already used in that family. Stop as soon as either type reaches (49), keeping only that type. Before this happens the used sites number less than $\alpha m/8$. Previous families used at most $H(\alpha m/(48k)+\max_i\ell_i)\le H\alpha m/4$ soft labels for large $m$. By (48) another witness exists. A majority type now works. This gives a constant length bound for the first alternative and a logarithmic one for the second. It requires neither an induced matching as in F nor a hypothesis that the initial fractional cover is cheap.

**Where arithmetic must enter.** The threshold and packing arguments to this point used the genuine optimizer only through its score and degree bound. They do not exploit the insertion tests at all outside sites. A contradiction would follow by choosing **one** $X,\pi$ that precludes both packings at the stated scales for each putative fixed gap. A large packing for a single bad selection has no converse implication.

#### M.5 · Genuine interval checks and counterexamples

- In L.3 on $[10]$ at price 2 take $A=\{0,6,8,9\}$ and $X=\varnothing$. The remaining sites $1,2,5$ form a triangle, $\sigma=0$. Put weight $1/2$ on each pair. Opposing paths around the triangle together use each of the three soft labels once, forcing $Z_*\ge1/2$. Two deletions attain equality.
- A triangle can also cost **nothing** above the half price. In $[17]$ for triples at price 2 take $B=\{0,1,3,4,5,12,13,15,16\}$. Its only progressions are $(1,3,5),(3,4,5)$. The verified inequality $2|Y|\le16+e_3(Y)$ for all $Y\subseteq[17]$ proves optimality. Take $X=\{10,11,14\}$, $A=\{0,1,3\}$. Then $P=\{5,12\}$, $U=\{4,13,15,16\}$ and $\sigma=0$. This is one of four maximizing anchors for that $X$. The distinct residual pairs are $(4,16),(13,15),(13,16),(15,16)$. The graph in (39) needs a vertex removed. Give unit weight to $(4,16),(13,15)$ only. Deleting $15,16$ on $U$ pays no double charge. Thus $Z_*=0$ and $\{0,1,3,4,10,11,13,14\}$ attains $r=C_2=8$.
- **Minimizing the half cost first can lose rank even at the prescribed price.** For triples on $[21]$, $H=8\cdot6^8=13{,}436{,}928$ exceeds the full degree bound 20, so every insertion strictly improves score and $B=[21]$ is the unique optimizer. Among the 30,848 free sets, the unique maximizing $A$ for $2|A|+u$ is $\{0,5,15,20\}$, with $P=\{10\}$ and $u=16$. For a free $A'$, write $x_i$ for membership and $y_i$ for being blocked. Then $x_i+y_i\le1$ and $x_i+x_j\le1+y_l$ for each orientation of a progression with third site $l$. For $A'\ne A$ we also have $1+\sum_A x_i\le4+\sum_{i\notin A}x_i$. AnTT proves from these inequalities that $\sum x_i\le2+\sum y_i$, while $A$ has difference three. Since $2|A'|+u'=21+|A'|-|P'|$, this proves uniqueness. The best free extension of $A$ has eight sites, witnessed by adding $1,4,11,14$. The interval rank is nine, witnessed by $0,1,3,4,11,13,14,16,20$. The upper bounds use the residual and full indicator constraints, respectively. This is a finite obstruction to freezing the zero sites, with no claim that $\sigma$ is small here.
- **Limits of (45).** On $K_4$ the least double charge is one for any unit incident weights. The path minimum is $2/3$ with weight $1/2$ along a four-cycle and zero elsewhere, but $1/2$ with unit weights along a perfect matching only. On $K_6$ missing edge $\{3,5\}$, with vertices numbered from zero, the tested matching and ball choices delete five vertices where four suffice. These are graph tests. Neither the relaxation nor a particular rounding order should be treated as an exact rank calculation.

#### M.6 · Identical graphs can conceal different repair costs for triples

**Scope.** These are complete ordinary progression systems at the prescribed $H$, with the internal degree cap. They are **not asserted to be global optimizers**. The examples have the same size, edge count, unique optimal fractional weights up to relabelling, and isomorphic graphs in (39). Even the fraction of graph edges needed to make each graph bipartite is at most $1/H$. Yet the internal loss above the fractional price ranges from a positive fraction of the size to a vanishing fraction.

Take $t,d,U$ from L.4, $u=2^d$. Reserve coordinate zero. In the next $t$ coordinates group the positions into consecutive pairs. For even $2\le s\le t$, let $c_s$ flip the first $s$ positions of these $t$ coordinates. A good mask has weight $t$, includes coordinate zero and takes one position from each grouped pair. There are $2^{t/2}\binom{t-1}{t/2-1}>H$ choices for large $t$, since $2^t\le H<4\cdot2^t$. They come in pairs differing by $c_2$. Choose $J=(H-2)/2$ such pairs and one additional good mask.

Apply the binary linear involution $T_s x=x\oplus x_1(c_s\oplus c_2)$, where $x_1$ is the first grouped bit. It preserves the class of good masks and takes $c_2$ to $c_s$. Use the resulting $H-1$ good masks and the single exceptional mask $c_s$. Add all midpoint sites as in L.4. The masks form an antichain, since no good mask contains $c_s$. The same digit argument therefore excludes every other triple. To compare equal sizes, pad the system with $u/4-u/2^s$ isolated points from $2\cdot5^d+U$. The added sites are free, the two block indices are free and the base prevents carries between blocks. The common padded size is $u+u/4+(H-1)u/2^t$.

The endpoint graph on $U$ joins binary strings differing by one of the masks. The maps $T_s$ give graph isomorphisms, and deleting the $c_s$ matching leaves a bipartition by coordinate zero. Each endpoint has degree $H$, each good midpoint has degree $g_0=2^{t-1}$, and each exceptional midpoint has degree $M=2^{s-1}$. The fractional optimum is $u/2=e/H$. Equality in (40) forces zero at every nonendpoint and sum one on every endpoint pair. Each of the $J$ mask pairs together with $c_s$ partitions $U$ into four-site cliques, so the endpoint values are all $1/2$. Every odd-cycle transversal in (39) has size at least $u/2$.

**Exact cost.** For the full ordinary system just constructed, the minimum number of deletions is

$$
 \boxed{\displaystyle u/2+u/2^{s+1}.} \tag{50}
$$

Delete the endpoints with coordinate zero equal to one. The surviving exceptional pairs all have this coordinate zero, and their midpoints number $u/2^{s+1}$. Deleting these suffices. Equivalently the exceptional midpoints with that coordinate zero repair this particular rounding, while all $u/2^s$ exceptional midpoints meet every odd cycle for (43).

For the reverse inequality let $a,b,h$ count deletions of endpoints, good midpoints and exceptional midpoints. The $2J$ paired good matchings leave at least $2J(u/2-a)$ pairs, so $g_0 b\ge 2J(u/2-a)$ and $a+b\ge u/2$ since $g_0\le2J$. In a four-site clique with $j$ deletions at least $5-2j$ pairs survive. Sum over the $J$ partitions. Each good pair occurs at most once and each exceptional pair occurs $J$ times. Thus

$$
 J(5u/4-2a)\le g_0 b+JMh,\qquad
 2(a+b)+Mh\ge5u/4.
$$

Add $(M-2)(a+b)\ge(M-2)u/2$ to obtain $a+b+h\ge u/2+u/(4M)$. This proves (50). For $s=2$ the extra price is $u/8$. For $s=t$ it is $O(u/H)$. This also explains why M.4 permits hard labels to recur. In the endpoint graph all odd cycles use the single exceptional matching. Counting its edges alone loses the multiplicity at the **other** site of each progression. The guarded replication in L.4 is possible here as well, and L.5 still excludes the common-spacing construction as evidence for a global gap.


#### M.7 · The global score and mixed progressions

The following strengthening uses the score of other subsets of the same interval. It applies even when $X$ has linear size. First suppose $S,U$ are as in the half-integral construction of M.3. Maximality of $2|A|+u$ is unnecessary. Keep **all** residual progressions in $S\cup U$, choose two sites in $U$ from each, and now charge $1/H$ to **every** soft label, mixed ones included. For a set $L\subseteq S\cup U$ erase the progressions meeting $L$. Let $d_i^\pi$ count surviving selected pairs at $i$ with multiplicities, and set
$$
 D_\pi(L)=H^{-1}\sum_{i\in U\setminus L}(d_i^\pi-H)_+ .
$$
One may also discard a list $Y$ of soft labels, retaining their hard arcs. Let $Z'$ be (45) on the surviving sites with these conventions. Then

$$
 \boxed{\displaystyle C-r\le 2\sigma+2|L|+D_\pi(L)+|Y|/H+
        12\log(1+2u)Z'.} \tag{51}
$$

**Proof.** Write $f$ for the number of surviving progressions. Global optimality tested on $(S\cup U)\setminus L$ gives $f/H\ge |S|+u-|L|-C$. Round (45) on $U\setminus L$ and let $I$ consist of the kept sites. Each of the $f$ selected pairs meets $I$ at most once. Thus
$$
 f/H\le |I|+D_\pi(L)+|Y|/H+12\log(1+2u)Z'.
$$
The set $(S\setminus L)\cup I$ is free. Combining its size with both estimates gives (51). In particular overload is measured only at the selected surviving endpoints. Even a very high degree on $S$ does not enter this charge.

**An optimizer test for the overload.** For $V=B\cup X$ put $e_V=e_k(V)$, $s_V=C-|V|+e_V/H\ge0$ and $\Delta_V=H^{-1}\sum_{i\in V}(d_V(i)-H)_+$. Then
$$
 D_\pi(L)\le\Delta_V\le 2\sqrt{\binom{k}{2}(e_V/H)s_V}. \tag{52}
$$
Delete each overfull site of $V$ independently with probability $p$. For an edge with $j$ such sites its hit probability is at least $jp-\binom j2p^2$. The expected score gain is at least $p\Delta_V-p^2\binom{k}{2}e_V/H$, and at most $s_V$ by global optimality. Maximize the quadratic. Its maximizing probability is at most $1/(k-1)$ since $H\Delta_V\le k e_V$, with zero edges immediate.

Here $Hs_V=e_V-e-H|X|$ is precisely the surplus of mixed progressions above the insertion price. If $s_V=o(m)$ then $e_V/H=O(m)$ since $|X|\le r\le m$. Thus $\Delta_V=o(m)$. In fact $\Delta_V=0$ at $X=\varnothing$. A cheap cover alone does not imply the surplus condition.

For any fractional cover $y$ in (39), extend it by zero on $X$. Counting incidences on $V$ as in (40) gives
$$
 \sum_{i\in B}(1-d_V(i)/H)_+ y_i+
 H^{-1}\sum_{F\subseteq V}\left(\sum_{i\in F}y_i-1\right)
 \le a_X-s_V+\Delta_V. \tag{53}
$$
The sum is over progressions. In particular for $a_X\le o(m)$ and $s_V=o(m)$ the two nonnegative terms are simultaneously $o(m)$. This includes mixed edges. At half weights the number of residual edges with three or more half sites is then $o(Hm)$. As M.6 illustrates, small relative edge count by itself need not make the site repair cheap.

#### M.8 · A stronger alternative for every cheap fractional cover

Suppose $C-r\ge\alpha m$ with fixed $0<\alpha\le1$, $s_V=o(m)$, and $a_X+k\gamma m\le o(m)$ for the cover in (39). In particular the following statement applies to **any** cheap fractional cover on the optimizer itself. Call the sites used as graph vertices in (39) intermediate. For all sufficiently large $m$, one of the following must occur.

1. At least $\alpha m/(32k)$ pairwise site-disjoint unhit progressions each contain at least three intermediate sites.
2. There are $H$ families of labelled simple odd cycles in the graph of (39). Each cycle has length at most $2\ell+1$, where $\ell=\lceil48\log(1+2m)/\alpha\rceil$. In each family the full progression supports of distinct cycles are disjoint and the sum of cycle lengths is at least $\alpha m/(8k)$. In each cycle one can mark at least $\lfloor\text{length}/2\rfloor$ alternating edges so **all marked progression labels across all families are distinct**. Thus at least $\alpha Hm/(24k)$ different labels are marked. Unmarked labels may recur between families.

**Reduction from arbitrary weights.** If the first alternative fails, let $L_0$ be the union of a maximal disjoint collection of those progressions. It has size below $\alpha m/32$. Forgo $L_0\cap X$, delete $L_0\cap B$ and the certain deletions in (39). Each surviving edge must have two intermediate sites. Zero or one would give total weight below one since the small sites contribute less than $k\gamma$. Three or more would contradict maximality. Increase each intermediate weight by $k\gamma$ capped at one and reset small weights to zero. This covers the pairs. The cut proof of M.2 with unit site costs and zero pair costs yields a half-integral pair cover of no greater cost. Including all previous charges gives a half cover with
$\sigma\le a_X+k\gamma m+|L_0|$.
Here $S$ consists of the retained exterior and the new zero sites, $U$ of the half sites. Any extra sites paid in full may stay deleted. Every remaining progression uses precisely two sites of $U$, and its label is present in the original graph. By (52) we have $2\sigma+\Delta_V\le\alpha m/4$ for large $m$.

**Packing proof.** Apply (51) to this system. For any further $L,Y$ with $2|L|+|Y|/H<\alpha m/2$, there must be opposing paths using at most $\ell$ soft steps in total. Otherwise the constant length $1/\ell$ is feasible, and the last term of (51) is at most $\alpha m/4$ because the residual pair count divided by $H$ is at most $(u+\Delta_V)/2\le m$ for large $m$. This contradicts the gap.

A path between complementary literals projects to an odd closed walk, with alternating hard and soft steps and length at most $2\ell+1$. Cut out even closed portions, or retain a shorter odd closed portion, until a simple odd cycle remains. Alternation along the resulting linear list persists, with at most one seam when closed. Mark a nonadjacent subset of $\lfloor\text{length}/2\rfloor$ soft steps. The progression labels within a simple cycle are different because each label selected only one pair.

Build the families in order. Use as $Y$ all earlier marked labels and as $L$ the full supports already used in the current family. Before the target total length is reached, $|L|<\alpha m/8$. Allowing overshoot by one cycle per finished family, $|Y|/H\le\alpha m/(8k)+2\ell+1<\alpha m/4$ for large $m$. Thus another cycle is available. Each cycle marks at least one third of its edges. This proves the claim. The same proof works if $2\sigma+D_\pi(L)\le\alpha m/4$ is established directly for the required erasures and the surviving pair count is at most $Hm$.

**Why the internal degree cap cannot exclude the second alternative.** In M.6 every site-disjoint family of labelled odd cycles has at most $u/2^s$ cycles since each uses an exceptional midpoint. Conversely one can build $H$ families, each with $\lceil u/(128M)\rceil$ disjoint four-site cliques including their full progression supports, using distinct good edges throughout. There are $Ju/4$ candidate cliques across the partitions. Each uses at most ten sites. An endpoint occurs in $J$ cliques, a good midpoint in at most $g_0$, an exceptional midpoint in at most $MJ$. A new clique therefore excludes at most $10MJ$ candidates within its family. Permanently exclude just the chosen clique between families, since each paired good edge occurs in only one candidate. Greedy choice works for large $t$ because
$$
 (H+10MJ)\lceil u/(128M)\rceil < Ju/4
$$
using $H\le3J$, $M\ge2$ and $M=o(u)$. With vertices $x,y=x\oplus a,z=x\oplus b,h=x\oplus c_s$ for a paired $a,b$, the two paths
$K_x\to D_h\to K_y\to D_x$ and $D_x\to K_y\to D_z\to K_x$ use only good soft steps. Their triangles permit the required markings. For $s=2$ these families have linear total cycle length per family despite the exceptional matching having only $u/2$ edges. For $s=t$ even the upper bound multiplied by $O(\log N)$ is $o(u)$ since $2^t>H/4$. This is an obstruction to deducing the desired exclusion from the degree bound and fractional equality alone.

**Remaining step.** Neither the required cheap cover nor the exclusion of the two alternatives has been proved for genuine optimizers at exceptional lengths. The full-site multiplicities matter even for the unique minimizing weights. Repeating an unlabelled odd-cycle count or improving the fractional price in isolation misses that issue. A useful new test would bound how many *different* ordinary progressions can serve as the marked edges while the complete supports stay disjoint within each family. It must also handle the first alternative and the possibility that every fractional cover is expensive.

### N. A change of price and a test at every cardinality

**Result.** A1 failure at the original price forces a different kind of witness on the **same interval**. There is a genuine optimizer at a real price $v\le H^{1+o(1)}$ for which the progression count has a supporting power of growing exponent. In particular, cheap internal fractional deletion is impossible there. At that price no exterior set simultaneously gives a cheap fractional deletion and small insertion surplus as in M.8. This identifies a missing case in the proposed route through (39). It does not establish failure or prove A1. The new price may be above $H$.

#### N.1 · Comparing two prices at the same length

For real $t>0$ write $F(t)=C_t(N)$. Then $F(t)=r$ for $t\le1$, since deleting one site per edge suffices. Uniformly for $t>0$ and $u\ge1$,

$$
 F(ut)\le F(t)\exp\!\big(O(\sqrt{\log(2u)})\big). \tag{54}
$$

Here is a direct proof. Let $M=\lceil u\rceil$ and choose a triple-free $A\subseteq[M]$ of size $M\exp(-O(\sqrt{\log(2M)}))$. For completeness, take $j=\lceil\sqrt{\log M}\rceil$ for large $M$ and $a=\lfloor M^{1/j}/2\rfloor$. In base $2a$ take $j$ digits from $[a]$ and keep a largest level of the sum of their squares. There are at most $ja^2+1$ levels. Equal squared norms forbid a nonconstant midpoint by strict convexity, and addition has no carries. Bounded $M$ is absorbed by the constant.

On the unit circle use intervals $[i/(4M),i/(4M)+1/(16M))$ for $i\in A$. Choose independent uniform phases $\alpha,\beta$ and retain a site $x$ of an optimizer for $F(ut)$ when $\alpha x+\beta$ belongs to their union modulo one. Its retention probability is $p=|A|/(16M)$. In any surviving progression the first three interval indices must satisfy the exact midpoint equation. After scaling by $4M$ the error is less than $1/2$, and the index discrepancy is smaller than $4M$, excluding wraparound. Thus the first two indices agree. The two phases at distinct sites are independent uniform, since their difference is uniform and the first is uniform conditional on $\alpha$. The survival probability of an edge is at most $p/(16M)\le p/u$. The expected score at $t$ is at least $pF(ut)$. This proves (54).

#### N.2 · Selection and the supporting power

Assume $F(H)\ge(1+\delta)r$ on an unbounded sequence, with fixed $\delta>0$. Write $L=\log H$. Take an integer $J\to\infty$ with $J^2=o(L)$, for instance $\lfloor\sqrt L/\log L\rfloor$ eventually. Write $D=J+1$, $s=1/J$, $\lambda=\min(\delta/8,1/8)$ and
$$
 W(t)=1+\lambda\left(\frac{\log(1+t^s)}{\log(1+H^s)}+(t/H)^s\right).
$$
Choose $v>0$ maximizing $F(t)/W(t)$. A maximum exists by comparison with $H$, the limit $r$ at zero, and the limit zero at infinity. Thus $v>1$, and $F(v)\ge F(H)/(1+2\lambda)\ge(1+\delta')r$ for some fixed $\delta'>0$. If $v>H$, (54) gives
$\lambda(v/H)^s\le(1+2\lambda)\exp(O(\sqrt{\log(2v/H)}))$.
Hence $\log^+(v/H)=O_\delta(J^2)$.

Take **any** optimizer $B$ at $v$ and write $m=|B|$, $e=e_k(B)$, $d=e/v$, $C=F(v)$, $\beta=d/C$. Its own smooth ratio $(m-e/t)/W(t)$ attains its maximum at $v$. Differentiating this one branch, without differentiating the envelope, gives

$$
 \beta=\frac{vW'(v)}{W(v)},\qquad
 \frac{c_\delta}{L}\le\beta\le\frac1J. \tag{55}
$$

The upper bound follows from $x/(1+x)\le\log(1+x)$. For $1<v\le H$ the derivative of the log term in log price is at least $s/(2\log(1+H^s))\gg1/L$ before multiplication by $\lambda$, and $W(v)\le1+2\lambda$. For $v\ge H$ the log ratio in $W$ is at most $(v/H)^s$ by concavity. The power term alone then gives $\beta\gg_\delta 1/J$. All optimizers have the same $e,m$.

Since $W$ is concave as a function of $t^s$, its tangent gives for **every** $t>0$
$$
 F(t)\le C+Jd\big((t/v)^{1/J}-1\big). \tag{56}
$$
For any $Y\subseteq[N]$ write $j=|Y|$. In (56) put $t=vz^J$ and use its lower bound $j-e_k(Y)/t$. Maximizing $z^J(j-m+Dd-Jdz)$ over positive $z$ gives

$$
 \boxed{\displaystyle e_k(Y)\ \ge\ e\left(1+\frac{j-m}{Dd}\right)_+^D.} \tag{57}
$$

For a positive bracket the maximizing $z$ is the bracket itself. Otherwise the lower bound is zero. Conversely (57) for all $Y$ implies (56) by optimizing the resulting score over real cardinalities. Thus the finite test is a supporting line to the minima of $e_k(Y)^{1/D}$ at size $m$. Unlike a test on the two adjacent sizes it compares all cardinalities at once. Taking a maximum free set and using $e\ge m-r$ gives
$$
 m-r\ge Dd,\qquad D\le v\le H\exp(O_\delta(J^2)).
$$
In particular $d=o(m)$ and $m-r\gg_\delta m$. By (54) and the sphere lower bound for $r$, $d=N^{1-o(1)}$. The bound $m=o(N)$ follows as in I.1 at polylogarithmic prices.

#### N.3 · Consequences for (39) and M.8

Apply L and M at the selected real price $v$ wherever integrality of the price is unnecessary. The ordinary fractional cover of the internal edges has cost at least $(m-r)/k$ by taking every site with weight at least $1/k$. Thus any fractional deletion for a free exterior $X$ obeys
$$
 a_X\ \ge\ (m-r)/k-d-|X|.
$$
Define $V=B\cup X$ and $s_V=C-|V|+e_k(V)/v$. By (57), with $x=|X|$,
$$
 s_V\ \ge\ d\left[\left(1+\frac{x}{Dd}\right)^D-1\right]-x
 \ \ge\ \frac{D-1}{2D}\frac{x^2}{d}. \tag{58}
$$
Consequently $s_V=o(m)$ forces $x=o(m)$ and $a_X\gg_{\delta,k}m$. Conversely $a_X\le o(m)$ requires $x\gg_{\delta,k}m$ and $s_V/m\to\infty$. This holds simultaneously for every optimizer at this price. It rules out using the two small-cost assumptions of M.8 together on these witnesses. The original-price implication in M.8 is intact.

The obstruction concerns many progressions even if prices are capped. Put $b_k=(1-1/k)^k$, $q=1/b_k$, $\kappa=q-1$. For arbitrary $0\le y_i\le1$ on $B$, put $R=\sum_{F\subseteq B}(1-\sum_{i\in F}y_i)_+$ over the internal edges. Then

$$
 \sum_i y_i+\frac{\kappa R}{v}
 \ \ge\ J(1-q^{-1/J})d
 \ =\ \big(k\log(k/(k-1))-o(1)\big)d. \tag{59}
$$

Indeed delete independently with probabilities $y_i$. For a sum of probabilities $z$ on an edge its survival probability is at most $(1-z/k)^k$ by arithmetic-geometric mean. The chord on $[0,1]$ and monotonicity thereafter bound this by $b_k+(1-b_k)(1-z)_+$. Compare the expected score at $v/q$ to (56), using $q b_k=1$. Rearranging gives (59). By finite linear programming duality the minimum on the left equals the maximum total edge weight subject to incident weight at most one per site and individual weights in $[0,\kappa/v]$. Indeed introduce one nonnegative slack per edge with coefficient $\kappa/v$ to complete the cover. Site variables can be truncated at one. The uniform assignment $1/v$ has mass $d$ by the degree bound. The factor in (59) exceeds one by a fixed amount. This is stronger than just finding a large matching of sparse, isolated edges.

#### N.4 · Growth of mixed progressions and wrap counts

There is an all-subsets consequence of (57) beyond the linear fold test (25). Fix $0<c<1$ and let $Y$ be any random subset of the same interval, with no independence assumed, such that $\mathbb E|Y|\ge (1+c)m$. By convexity,

$$
 \mathbb E e_k(Y)\ \ge\ e\left(1+\frac{cm}{Dd}\right)^D
 \ \ge\ \frac{vm}{D}(1+c)^D \qquad(c(D-1)\ge1). \tag{60}
$$

Indeed $z=Dd/m\le1$ and $z(1+c/z)^D$ is decreasing on $(0,1]$ under this condition. Thus the lower bound exceeds $vm$ by a factor tending to infinity, despite the possibility that $e/(vm)$ tends to zero.

Use the periods and active words from I.1. Delete the $c_P$ collisions and at most $m/32$ further sites arbitrarily, assuming $c_P\le m/32$. Translate the remaining residues uniformly and take **all** representatives as in I.1. The expected size is at least $(8/7)(15/16)m=(15/14)m$. Every remaining ordinary progression or active wrap contributes at most $N$ target progressions over the $P$ translations. Thus with $w$ the number of remaining active wraps,
$$
 w\ \ge\ \frac{vm}{D}\left[\frac34(15/14)^D-1\right]. \tag{61}
$$
The $e$ ordinary progressions contribute at most $vm/D$ after division by $N$. This estimate holds simultaneously after **any** such further deletions. In particular put $A_D=[(3/4)(15/14)^D-1]/D$. For large $D$ a maximal wrap packing with degree cap $\lceil v A_D\rceil$ has at least $vm A_D/(32k)$ words. Otherwise fewer than $m/32$ sites are saturated, and removing them leaves at most the number of selected words, contrary to (61). Only $O(m)$ periods can have too many collisions, by counting pairs. This improves the forced wrap multiplicity at the selected price. The boundary word counts can be much larger still, so this supplies no contradiction by itself.

#### N.5 · A simultaneous comparison across lengths

One can instead select a nearby interval and get (57) and a strengthened partition comparison on **one** optimizer. This second choice changes the length. Start from a failing $N_0$, use $H_0=H(N_0)$ in $W$, $L=\log H_0$, and maximize
$$
 \frac{C_t(n)}{r_k(n)W(t)}\exp(-\zeta|\log(n/N_0)|),
 \qquad n\ge1,\quad t>0,\quad \zeta=(\log N_0)^{-1/2}.
$$
By (54) with base price one, the ratio without the length penalty is uniformly bounded for fixed $H_0$, and tends to zero as $t\to\infty$. Prices at most one cannot win. A maximum is attained. At the winning length $N$, comparison with price $H_0$ gives the same upper bound on $v$ as in N.2. Using (54) once more, $|\log(N/N_0)|=O_\delta(\sqrt{L\log N_0})$, so $H(N)/H_0=1+o(1)$. The proof of (55)–(59) on this interval is unchanged. Here it is $C_v(N)/r_k(N)$ that retains a fixed excess. We do not assume excess at $H(N)$ on this new length.

Partition $[N]$ into arithmetic progressions of lengths $n_i$. Write $m_i,e_i$ for the optimizer's size and internal edge count within part $i$, $p_i=e_i/e$, and
$$
 w_i=\frac{r_k(n_i)}{r_k(N)}\exp(\zeta|\log(n_i/N)|),\qquad
 W_0=\sum_i w_i,\qquad \xi=Dd/m.
$$
Every part can be tested at its own price $t_i>0$. From maximality and the same tangent as (56),
$m_i-e_i/t_i\le w_i[C+Jd((t_i/v)^{1/J}-1)]$.
Optimizing with $t_i/v=(p_i/w_i)^{J/D}$, or taking the limit at zero, yields

$$
 \frac{m_i}{m}\le(1-\xi)w_i+\xi w_i^{1-1/D}p_i^{1/D},
 \qquad
 1\le(1-\xi)W_0+\xi\sum_i w_i^{1-1/D}p_i^{1/D}. \tag{62}
$$

Hölder bounds the sum by $W_0^{1-1/D}(\sum p_i)^{1/D}$. In particular with $\pi=\sum_i p_i$ the fraction of edges that stay within parts, $W_0-1\ge \xi(1-\pi^{1/D})$ since $W_0\ge1$. This uses the whole distribution of the internal edges before the Hölder step. For block lengths with $|\log(n_i/N)|\le(\log N_0)^{1/3}$ the inflation in $w_i$ is $1+o(\beta)$ uniformly. As $\pi$ decreases, the improvement in (62) over pricing every part at $v$ can be large. The inequality does not say that the sum of the smaller ranks is close to the original rank.


#### N.6 · Minima anchored at or above the free maximum

There is a finite formulation that avoids choosing a differentiable weight. For $r\le a<N$, real $D>1$, choose $B$ minimizing
$$
 \frac{e_k(Y)}{(|Y|-a)^D}\quad (|Y|>a),\qquad
 x=m-a,\quad v=\frac{De}{x},\quad J=D-1. \tag{63}
$$
Every minimizer is a genuine optimizer at its own price $v$. Indeed (57) holds by definition with $Dd=x$. The tangent to the convex power gives the score bound at $v$, with strict loss at every other cardinality. More precisely
$$
 \max_{t>0}\frac{F(t)-a}{t^{1/J}}=
 \frac{J}{D}\left(\frac{x^D}{De}\right)^{1/J},\qquad
 F(t)-a\le\frac{Jx}{D}(t/v)^{1/J}. \tag{64}
$$
For each positive excess $j-a$ maximize $(j-a-g/t)t^{-1/J}$ at $Dg/(j-a)$, where $g=e_k(Y)$. The finite maximum over sets commutes with the maximum over prices. Sizes at most $a$ cannot win. Ties in (63) between different sizes thus give different prices.

**Anchoring exactly at $r$.** Under A1 failure take $a=r$. For every $J\ge L$ with $J^2=o(\log N)$, (64) gives
$F(v)-r\ge(F(H)-r)(v/H)^{1/J}\ge\delta r/\exp(1)$
since $v\ge D$. For $v\ge H$ the same comparison and (54) give $\log(v/H)=O_\delta(J^2)$. Hence $v=N^{o(1)}$, $m-r\gg_\delta m$, and $d=(m-r)/D$. The inequality (57) now passes through the exact free maximum. This permits much larger exponents at the cost of a weaker upper bound for $v$. The optimizer is interior eventually, since the full interval has order $N^2$ edges and $v=N^{o(1)}$.

**A positive measure of choices at smaller exponents.** Put $h=\delta r/2$ and take $a\in[r,r+h]$. For all these choices $F(H)-a\gg_\delta F(H)$. Thus $D\le v\le H\exp(O_\delta(J^2))$ for every minimizer. Define $P(a)=\max_{|Y|>a} (|Y|-a)/e_k(Y)^{1/D}$. This is a positive maximum of finitely many affine functions, also allowing nonpositive branches from sets with positive edge count. Its logarithmic derivative off the finitely many corners is $-1/(m-a)$. Winning sizes are nondecreasing with $a$, since the slopes $-e^{-1/D}$ increase and the minimum count is nondecreasing in size. At a switch the two excesses and counts satisfy $e_2/e_1=(x_2/x_1)^D$, so the price jumps by $(x_2/x_1)^{D-1}$. Between switches it increases as $1/(m-a)$.
$$
 \int_r^{r+h}\frac{da}{m(a)-a}
 =\log\frac{P(r)}{P(r+h)}
 \le \log 2+\frac{L}{J}. \tag{65}
$$
To see the bound, if a minimizer at $r$ has $m-r\ge2h$, using it at $r+h$ gives ratio at most two. Otherwise $e\ge m-r$ gives $P(r)\le (2h)^{J/D}$. At $r+h$, (64) tested at $H$ gives $P(r+h)^D\ge D(Dh/J)^J/H$. This proves $\log 2+L/J$ in (65).

For $1\le J\le L$, on at least half this interval of anchors in Lebesgue measure one has $m-a\ge h/[2(\log 2+L/J)]$. Since $m=(m-a)+a$, this yields $d/m\gg_\delta 1/L$ there. Thus for $J\to\infty$, $J^2=o(L)$ one recovers the size and price estimates of N.2 on a whole range of choices. Multiple choices may describe the very same set. Neither this argument nor N.2 guarantees a contact at $H$.

One may start with the already selected lengths in B1 before applying either fixed-length construction. The shorter-length density inequalities of B1 persist at those lengths. The additional comparisons of N.5, which choose a new length, do not follow from this observation.

#### N.7 · A necessary endpoint inequality and two failed shortcuts

Write $E= e_k([N])$. At any interior contact in (57), $r<m<N$, the inequality at $j=N$ and $Dd\le m-r$ imply
$$
 e(N-r)^D\le E(m-r)^D. \tag{66}
$$
Thus a strict reverse inequality at every interior size excludes the contact. By (63) at $a=r$, the strict reverse inequality at every interior size is **equivalent** to the full set being the sole minimizing size in (63). A single interior set meeting (66) guarantees an interior minimizing size, even if that particular set is not a minimizer. This statement has no bound on the resulting price.

**Checking nearby sizes is insufficient.** For triples on $[8]$ the minima at sizes four through eight are $0,1,2,6,12$. Take $B=\{0,1,3,4,6,7\}$, $m=6$, $e=2$. It wins throughout $1\le v\le4$. At $v=2$, $D=4$, both neighboring sizes pass (57), but the free maximum fails it. At $v=4$ every smaller size passes, yet size seven fails since $6<2(3/2)^4$. These are tests on genuine optimizers.

**A uniform packing is insufficient.** Without (56), the same deletion proof as for (59) still gives a lower bound $v(F(v)-F(v/q))$ on packing mass in units with site budget $v$ and edge cap $q-1$. At $N=8$ and $v=4$, $q=27/8$, the two disjoint edges attain this bound $19/4$ by using the full cap on both. Here $F(4)=22/4$ and $F(32/27)=138/32$.

At $N=19$ take $B=[19]\setminus\{8,9\}$, with 49 triples and largest degree 13. Then $F(14)=189/14$ is attained by $B$ and $F(112/27)=1078/112$ by $[19]\setminus\{6,7,8,9,10,14\}$. The necessary mass is $217/4$, exceeding the best uniform mass $49\cdot14/13=686/13$. The nonuniform feasible weights are in the certificate file for triples. This refutes uniform allocation as a general proof of the comparison.

#### N.8 · Dense triples and a counterexample to extending the cubic test

Here $k=3$, $E=\lfloor(N-1)^2/4\rfloor$. At $N=81$ the independently computed rank is 22. Delete just site 40 from the full interval. The result has size 80 and $1520$ triples. It is the unique optimizer at price 79. Site 40 has degree 80 and every other site has degree at most 78, so any further deletion costs more than it saves, even before accounting for repeated hits. Yet
$$
 1520\cdot59^3 < 1600\cdot58^3.
$$
This disproves the strict reverse of (66) for $D=3$. It also forces some interior minimizer in (63) at $D=3$, without identifying that minimizer with the price-79 example.

**An exact dense range.** For $h\ge1$ and $N\ge7h+3$, deleting $h$ consecutive sites as centrally as possible minimizes the remaining triple count among **all** deletions of size $h$. Let $M_h$ be the sum of the $h$ highest full-interval degrees. The minimum is
$$
 E-M_h+h(h-1). \tag{67}
$$

Here are the details. For a deletion set $Z$ let $O$ count ordered pairs of distinct sites $i,j\in Z$ with $2i-j\notin[N]$, and let $P$ count unordered same-parity pairs in $Z$. Pair inclusion-exclusion gives the remaining count
$$
 E-\sum_{i\in Z}\deg(i)+h(h-1)-O+P-e_3(Z).
$$
Each same-parity pair can serve as endpoints only once, so $P\ge e_3(Z)$. For a central interval of deletions equality holds and $O=0$. The degree at $i$ is $\lfloor i/2\rfloor+\lfloor(N-1-i)/2\rfloor+\min(i,N-1-i)$. It is nonincreasing in distance $d_i=|i-(N-1)/2|$ from the center. Apart from a common constant it equals $-d_i$ plus an error in $[-1,0]$. Match missing central sites to displaced ones. Each missing central site has distance at most $h/2$. Consequently
$$
 M_h-\sum_{i\in Z}\deg(i)\ \ge\ \sum_{i\in Z}(d_i-R)_+,\qquad R=h/2+1.
$$

It remains to bound $O$ by the right side. Put $b=h-1/2$, $u_i=(d_i-R)_+/b$, $t_i=\min(1,3u_i/2)$ and take signs $\epsilon_i$ by side of the center, assigning a central site either sign. For each unordered pair let $o_{ij}$ count its failed extrapolations in both directions. We claim
$$
 o_{ij}\le u_i+u_j-\tfrac23\epsilon_i\epsilon_j t_i t_j.
$$
Indeed a failure at $i$ implies $2d_i+d_j\ge(N+1)/2\ge3R+2b$, whence $2u_i+u_j\ge2$. On the same side there can be at most one failure and it requires $2d_i\ge(N+1)/2$, giving $u_i\ge1$. The subtracted term is at most $u_j$, which also handles no failures. On opposite sides a single failure is covered by $u_i+u_j\ge1$. For two failures order $u_i\le u_j$. Then $u_j\ge2/3$ and $2-u_i-u_j\le\min(u_i,2/3)=(2/3)t_i t_j$.

Sum over unordered pairs and use $(\sum_i\epsilon_i t_i)^2\ge0$. This gives $O\le(h-1)\sum u_i+\sum t_i^2/3\le b\sum u_i$, as required. The formula need not persist far outside the stated range. At $N=44$, $h=12$ the central deletion leaves 120 triples, while deleting $\{16,\ldots,26,35\}$ leaves 119.

**Even the fourth power eventually fails on genuine optimizers.** Take $v=39N/40$ and $N\to\infty$. If an optimizer omits $h$ sites, its score gain over the full set, multiplied by $v$, is at most $Nh/40-(h^2-1)/4$. This follows from $\deg(i)\le N-d_i$ and the sum of the $h$ smallest distances. Hence $h\le N/10+O(1)$, where (67) applies eventually. Uniformly there $M_h=Nh-h^2/4+O(N)$ and the optimal gain divided by $N^2$ in the same units is the maximum of $y/40-5y^2/4+O(1/N)$, $y=h/N$. Thus every optimizer has $y\to1/100$. Since $r/N\to0$, the two normalized sides in (66) tend respectively to $1-4y+5y^2$ and $(1-y)^4$ at $y=1/100$. The former is strictly smaller. These prices are of order $N$, well outside N.2.

**Every fixed exponent has a limitation.** For any fixed $D>1$, take a large fixed $M$ and a triple-free $A\subset[M]$ of size $s=M\exp(-O(\sqrt{\log M}))$ as in N.1. In $N=2MT$ use $Y=2T A+[T]$. A triple must have all three high digits equal because the error in the low digits is at most $2(T-1)$. Thus $e_3(Y)=s\lfloor(T-1)^2/4\rfloor$. As $T\to\infty$ its fraction of all triples tends to $s/(4M^2)$, strictly below $(s/(2M))^D$ for sufficiently large $M$. The last quantity is the limit of $((|Y|-r)/(N-r))^D$. Hence (63) has an interior genuine optimizer for arbitrarily large $N$ at every fixed $D$. Taking a diagonal sequence even permits $D\to\infty$. No bound of the required scale on $v$ follows. One must use the price restriction or other information in addition to the mere existence of a supporting power.

#### N.9 · Two ways to certify finite ranges for triples

**Retaining parity counts.** To lower-bound $e_3(Y)$, keep a table indexed by the number of even and odd occupied sites. The progressions of even step contribute the internal counts in the two parity rows. For odd step and even endpoints, write the endpoints as $4i,4j+2$. Their midpoint is $2(i+j)+1$. Thus a pair of occupied endpoint classes of sizes $a,b$ gives at least
$$
 \max_{0\le t\le\min(a,b),\ t\text{ integer}} t(a+b-h-t) \tag{68}
$$
such triples, where $h$ is the number of unoccupied odd sites. Order both lists increasingly. In their rectangular array of sums take the top row followed by the rest of the right column, then repeat in the remaining rectangle. In each disjoint path the sums strictly increase, so at most $h$ are forbidden. The first $t$ paths have $t(a+b-t)$ entries. For odd endpoints the argument is identical with a shift of one in the midpoint index.

For each parity row minimize its internal bound plus (68) over all splits into the two endpoint classes, using the known hole count in the opposite row. Add the two minima. Also split the full interval into two consecutive parts in every possible way. For each cut minimize the sum of the shorter scalar bounds over the size split, then maximize over cuts. Take the strongest of these bounds, $m-r$, (67) when applicable and exact minima when available. This proves by induction the recursion in `propagate.py`. A failed lower bound merely leaves a cell undecided.

**A much longer range at higher powers.** The following proof uses only two short rank tables and elementary arithmetic. Write $\alpha=m/N$, $z=(m-r)/(N-r)$ and $g=e_3(Y)$ for $r<m<N$. In particular $0<z\le\alpha<1$.

Take a block length $\ell$ and put $\rho=r_3(\ell)/\ell$, $p=\lfloor(\ell-1)/2\rfloor$ and $b\ge\max_{0\le i<\ell}(r_3(i)-\rho i)$, $b>0$, with $r_3(0)=0$. Partition each residue class of stride $j$ into full consecutive blocks of length $\ell$ and a remainder. At least $f-bj$ triples are internal to these blocks, where $f=m-\rho N$, by deleting one site per triple in each block. For different $j$ the same triple of step $d$ is counted at most $p$ times since $d=ji$ with $1\le i\le p$. For $f>0$ sum over $1\le j\le Q=\lfloor f/b\rfloor$ to get
$$
 pg\ge Qf-bQ(Q+1)/2\ge f(f-b)/(2b).
$$
The last inequality uses $0\le f-bQ<b$. If $f\ge2b$ use $E<N^2/4$. If $0<f<2b$ use $g\ge1$. Together they yield
$$
 g/E\ge (\alpha-\rho)^2/\max(pb,b^2). \tag{69}
$$

For smaller densities fix $a<1$ with $\alpha\le a$ and put $t=z/\alpha$, $y=r/m$. A random subset of $Y$ obtained with retention probability $u$ gives $r\ge um-u^3g$. Testing $u=3r/(2m)$ when $y\le2/3$, and using $g\ge m-r$ otherwise, gives
$$
 g\ge \frac4{27}\frac{m-r}{y^2}
 =\frac4{27}Nz\,\frac{(1-\alpha)(1-\alpha t)}{(1-t)^2}
 \ge\frac4{27}Nz\,\frac{(1-a)^2}{(1-t)^2}.
$$
Here $y=(1-t)/(1-\alpha t)$. Since $t^{D-1}(1-t)^2$ is maximized at $(D-1)/(D+1)$, this proves $g>E z^D$ whenever
$$
 N\le \frac4{27}(1-a)^2(D+1)^2
       \left(\frac{D+1}{D-1}\right)^{D-1} a^{1-D}. \tag{70}
$$
Strictness uses $E<N^2/4$.

For the remaining densities set $D\ge24$. Use the first row below on $[a,3/5]$ and the second on $[3/5,4/5]$. At both endpoints of each range (69) strictly exceeds $\alpha^{24}$ by rational comparison. The ratio of the right side of (69) to $\alpha^{24}$ has no interior minimum, by logarithmic differentiation. For $\alpha\ge4/5$ and $N\ge10$, the maximum degree is at most $N-1$ and $N(N-1)/E\le9/2$. Thus $g/E\ge1-(9/2)(1-\alpha)>\alpha^{24}$ by concavity of the difference and equality at one. For smaller $N$ use $16(8/9)^{24}<1$.

<!-- RANGE -->
| $\ell$ | $r_3(\ell)$ | $b$ | $p$ |
|---|---|---|---|
| 142 | 33 | 7 | 70 |
| 21 | 9 | 2 | 10 |

Use $a=33/142+1/4000=66071/284000$. Substitution into (70) at $D=24$ excludes every interior contact through **$N=136,622,166,673,067,056$** for triples. Larger exponents only weaken the right side of (66), so the exclusion persists on that range. This is a deduction from finite rank computations, without enumeration at the final length. It gives no asymptotic bound at the exponents selected by N.2. The failure mechanism at the end of N.8 prevents fixing the exponent permanently.

#### N.10 · Many ordinary progressions with controlled degrees at once

**A finite comparison.** Fix any $B$ of size $m$ and any $w>0$, and write $\Delta_w=(m-F(w))_+$. In the internal hypergraph give each site capacity one and each edge capacity $1/(kw)$. Then
$$
 \min_{0\le y_i\le1}\left(\sum_i y_i+\frac{1}{kw}
       \sum_F(1-\sum_{i\in F} y_i)_+\right)\ge\frac{\Delta_w}{k}. \tag{71}
$$
Indeed take one uniform random threshold on $[0,1/k]$ and delete sites with $y_i$ above it. The expected deletion count is at most $k\sum_i y_i$. An edge survives with probability $(1-k\max_{i\in F}y_i)_+\le(1-\sum_{i\in F}y_i)_+$. Compare the expected remaining score at $w$ with $F(w)$. This proof uses all the edges and a **shared** threshold. The coefficient $1/k$ cannot increase uniformly over intervals, even for genuine optimizers. For $w=1$ and $B=[N]$ the constant choice $y_i=1/k$ costs $N/k$, whereas $\Delta_1=N-r$. The full interval is optimal at prices above its maximum degree.

There is also an integral statement. For every positive integer $T$ and **every** inclusion-maximal collection $G_T$ of distinct ordinary edges of $B$ with degrees at most $T$,
$$
 |G_T|\ge (T/k)\Delta_{T/k}. \tag{72}
$$
If $s$ vertices have saturated degree, at least $Ts/k$ selected edges touch them. Every edge avoiding them is selected, and there are at least $(T/k)(m-s-F(T/k))$ such edges. These two counts are disjoint. One may choose all $G_T$ nested simply by extending a previous collection as the cap increases, with no nesting assumption on optimizers.

**Making this substantial over many caps.** Return to failure of A1 and $J=\lfloor\sqrt{L}/\log L\rfloor$ for large $L$. In the fixed-length selection of N.2 use
$$
 A(t)=\log(1+\log(1+t)),\quad U=A(H),\qquad
 \widetilde W(t)=W(t)+\lambda A(t)/U.
$$
Since $\widetilde W(H)=1+3\lambda<1+\delta$, a fixed excess persists at the winning $v$. The earlier price upper bound still holds by (54). Differentiation at $v$ gives $d/C=O(1/J+1/U)=o(1)$ since $tA'(t)\le1$. Therefore $v\to\infty$ by $e\ge m-r\gg_\delta m$.

In fact (56) and (57) hold here with $J$ replaced by $K=\min(J,\lfloor\log v\rfloor)$ and $D=K+1$. For the old terms the tangent bound follows by concavity in $t^{1/K}$. For the new term $A(\exp u)$ has decreasing derivative for $u\ge1$ since $\exp u\ge1+\log(1+\exp u)$ there. Thus for $t\ge\exp(1)$ use its tangent in log price and $\log(t/v)\le K((t/v)^{1/K}-1)$. For smaller $t$, $A(v)-A(\exp(1))\to\infty$ while $K vA'(v)\le1$, so the same upper tangent holds. This gives the supporting power on the very same witness.

For every $0<\epsilon\le1$ simultaneously we have
$$
 \Delta_{v^{1-\epsilon}}\ \gg_\delta\
       \frac{\epsilon m}{U},\qquad U\sim\log\log H. \tag{73}
$$
For $v\le H$, $A(v)-A(v^{1-\epsilon})\gg\epsilon$ by the derivative at $\log v$ integrated over at least the last $\epsilon\log v/2$ units of log price. Use the maximum ratio comparison with $\widetilde W(v)\le1+3\lambda$. For $v>H$ the power term is a fixed fraction of $\widetilde W(v)$ by concavity of the two log expressions in $t^{1/J}$ above $H$ and their tangent bounds there. Its proportional drop is $1-\exp(-\epsilon\log v/J)\gg\epsilon$. In both cases $C\sim m$.

Consequently the **same** optimizer admits nested collections with $|G_T|\gg_{\delta,k} T m/U$ for every integer $1\le T\le\sqrt v$. More generally replace $\sqrt v$ by $v^{1-\epsilon}$ and include the factor $\epsilon$. For fixed $\epsilon$ one can also obtain $\lfloor v^{1-\epsilon}\rfloor$ matchings with no repeated edge between them, each of size $\gg_{\delta,k,\epsilon}m/U$. Indeed put $w=v^{1-\epsilon}$ and ask for $\lfloor\Delta_w/(k+1)\rfloor$ edges per matching. Remove previously used edges. If a maximal new matching is too small, its sites meet all unused edges. Removing those sites leaves fewer than $w\lfloor\Delta_w/(k+1)\rfloor$ edges, whereas the score bound forces at least that many. The same sites can recur in different matchings.

**Testing the coefficient in (72).** Replacing $T/k$ outside the gap by $T/(k-1)$ fails even on a genuine optimizer. Take $B=[7]$, $k=T=3$ and the four triples $(1,2,3),(2,3,4),(2,4,6),(3,4,5)$. Sites $2,3,4$ are saturated, and every unselected triple meets them. Here $F(1)=4$, so the proposed strengthened bound is $9/2>4$. The full set wins for instance at price 7.

This gives a sufficient way to finish A1. Rule out (73) or its matching consequence for every such optimizer. The loss $U$ is unbounded, and none of these bounds forces a free set of size $m-o(m)$. The degree cap and the supporting power alone give no such rounding step.

#### N.11 · Why a subpolynomial price alone is insufficient

**A counterexample to a stronger target, for triples.** Replacing the specific price in A1 by an arbitrary $N^{o(1)}$ is false. There are genuine optimizers with a growing supporting exponent as in (57), the simultaneous packing conclusion of N.10 and $m=o(N)$, for which $C_v(N)/r_3(N)$ tends to infinity. The prices obtained below grow faster than every fixed power of $\log N$. This construction does **not** test the original polylogarithmic price.

First, there is an exact finite transfer. Take positive integers $T,M$, a set $A\subseteq[M]$ and $Y=2T A+[T]\subseteq[2TM]$. Write $E_T=e_3([T])$. Then
$$
 |Y|=T|A|,\qquad e_3(Y)=E_T|A|+(T+2E_T)e_3(A). \tag{74}
$$
Indeed projection onto the large digits preserves the midpoint equation because the discrepancy from the low digits has absolute value less than $2T$. Equal high digits give the internal term. For each increasing high-digit triple the low digits may be constant or progress in either direction. In particular for $v>E_T/T$,
$$
 C_v(2TM)\ \ge\ (T-E_T/v)\, C_{(Tv-E_T)/(T+2E_T)}(M).
$$
At $v=T$ just using a free maximum in $[M]$ gives $C_T(2TM)/(2TM)\ge(3/8)\rho_3(M)$.

For the infinite sequence use the [Bloom–Sisask bound for triples](https://arxiv.org/abs/2309.02353), $\rho_3(n)\le\exp(-c(\log n)^{1/9})$ eventually. Here is the weaker simultaneous density drop already noted in B1, now combined with the score transfer. Choose successive record highs of
$-\log\rho_3(n)-(c/2)(\log n)^{1/9}$.
It tends to infinity, so these lengths $N$ are unbounded. Write $X=\log N$. For **every** $1\le M<N$, the record property and concavity give
$$
 \log\frac{\rho_3(M)}{\rho_3(N)}
 \ge\frac c2(X^{1/9}-(\log M)^{1/9})
 \ge\frac{c}{18 X^{8/9}}\log(N/M).
$$
On these same lengths, for every integer $1\le T\le N/2$, take $M=\lfloor N/(2T)\rfloor$. Embedding the product into $[N]$ gives
$$
 \frac{C_T(N)}{r_3(N)}
 \ge \frac38\frac{2TM}{N}\frac{\rho_3(M)}{\rho_3(N)}
 \ge \frac38(1-2T/N)(2T)^{c/(18X^{8/9})}.
$$
Already $T=\lceil\exp(C X^{8/9})\rceil$ for a sufficiently large fixed constant $C$ yields fixed excess. For a diverging ratio take $T=\lceil\exp(X^{8/9}\log X)\rceil$, giving $C_T(N)/r_3(N)\gg X^{c/18}$.

Now run the fixed-length selection in N.10 with reference price $T$ in place of $H$, and with fixed $\lambda=1/8$. It uses only comparison with that reference, (54) and the displayed weights. It retains at least a fixed fraction of $C_T(N)$ and gives $v\le T^{1+o(1)}$. Conversely (54) from price one implies $\log v\gg(\log X)^2$. Consequently
$$
 (\log\log N)^2\ \ll\ \log v\ \ll\ (\log N)^{8/9}\log\log N,\qquad
 \frac{C_v(N)}{r_3(N)}\longrightarrow\infty. \tag{75}
$$
Here $K\to\infty$, $e_k(B)=o(vm)$ and $m=N^{1-o(1)}$ by the sphere construction. Also $m=o(N)$, since a fixed positive density would give order $N^2$ triples by (69) using one sufficiently large fixed $\ell$, whereas $v=N^{o(1)}$. In (73) the denominator is now $A(T)$, larger than $A(H(N))$. For a fixed subdivision the density gain proved here is of order at least $X^{-8/9}$ in the logarithm. The B1 lower bound on an A1 failure sequence is of order $1/\log X$. This difference in the guaranteed rates and the larger price leave A1 and #142 open.

**The slope distinguishes these examples.** Put $L_0=\log H(N)$ with the original price from A1. For (75), both $\log v$ and the parameter $J$ formed from $T$ are $\gg(\log\log N)^2$, so $K\gg L_0^2$. Testing the supporting power at a free maximum gives $d/m\le1/(K+1)=O(L_0^{-2})$. In contrast (55) for a failure at the original price gives $d/m\gg_\delta L_0^{-1}$.

#### N.12 · A precise next test

Use the B1 lengths and then N.2, keeping the original $H(N)$. To establish A1 it would suffice to prove the following uniform statement for each fixed $\eta>0$. At $1<v\le H(N)^2$, consider genuine optimizers with $C_v(N)\ge(1+\eta)r$ satisfying (57) for $D=1+\lfloor\sqrt{L_0}/\log L_0\rfloor$. Show that
$$
 \frac{L_0}{v m}\sum_{i\in B}\deg_B(i)\longrightarrow0.
$$
Indeed the sum is $k e$ and (55) contradicts this assertion on the selected sequence. The price range may be narrowed to $H(N)^{1+o(1)}$ with the allowance in N.2. If one uses B1 in this test, take its density-gain constants from the initial failure and retain the resulting smaller fixed excess when choosing $\eta$. This is a sufficient test, still unproved. Counting edges only up to the optimizer's degree cap gives an upper bound of order $L_0$ on this expression. The high-price examples above show why it matters which logarithm appears.

### O. Complementary exchanges at a single price

**Scope.** The audit below concerns the implication from N.12 back to A1. The exchange argument is new to this record. It gives constraints at one length and one price, with a quantified cost for using approximate copies. The reduction to a graph and the shifts in O.4 concern triples. The required small average degree is still open.

#### O.1 · Audit of the selection

Let $L=L_0=\log H(N)$ and take the exponent in N.12. Suppose A1 fails by a fixed amount. On the B1 subsequence use the retained excess in N.2. The following checks matter.

1. The maximum of $F/W$ is strictly above the limiting value at zero since $W(H)=1+2\lambda<1+\delta$. Every active branch touches the same upper function $C W(t)/W(v)$ from below. Differentiating at this interior point fixes $e/v$ separately on **every** active branch. Hence $e$ and $m$ are common, even at a tie of sets. This step needs no derivative of the envelope.
2. The growth estimate gives $x/J\le O_\delta(1+\sqrt{x})$ for $x=\log^+(v/H)$, hence $x=O_\delta(J^2)=o(L)$. The tangent in (56) is taken in $t^{1/J}$. The zero bracket in (57) must be clipped. At a free maximum it gives $m-r\ge Dd$. Since $e\ge m-r$ and $e>0$, this implies $v\ge D$.
3. The exact obstruction is $L\sum_{i\in B}\deg_B(i)/(vm)=kL\beta/(1+\beta)$, bounded away from zero by (55). A uniform little-oh in N.12 would contradict this on precisely the selected sequence. N.5 and N.10 involve further choices. They are not used simultaneously here. The examples in (75) have the wrong slope scale.

The uniform version over all lengths actually needs no B1 selection. One may apply N.2 directly to any unbounded A1 failure. B1 becomes relevant if N.12 is proved only with its extra density inequalities. In N.1 the two retained phases are independent at distinct sites, and the first three retained interval indices agree, giving the needed edge probability at most $p/(16M)$. No independence of three phases is being assumed. This checks sufficiency and supplies no estimate in the missing direction.

For completeness, the large-size step in A1's reverse implication can be made uniform. At $m\ge2r$ sample a uniform $2r$-subset. Its probability of keeping a prescribed edge is at most $(2r/m)^k$. The test at $\eta=1$ therefore forces $e_k(B)/(Hr)\ge(1-o(1))(m/(2r))^k$. For $x\ge2$ the function $x-(1-\varepsilon)(x/2)^k$ is decreasing once $\varepsilon<1-2/k$, giving an upper bound $1+\varepsilon$. On $[1,2]$ sample down to the preceding point of a fixed grid in $m/r$ and then let the mesh go to zero. This audit does not reprove the separate approximation algorithm in A3.

#### O.2 · A signed cut on two actual optimizers

Fix $k=3$. For two optimizers $A,B$ at the same $N,v$ put $I=A\cap B$, $V=A\triangle B$, $s_i=1$ on $A\setminus B$ and $s_i=-1$ on $B\setminus A$. Exchange membership at every site of $S\subseteq V$, obtaining $A',B'$. Keep $I$ in both layers. For $i,j\in V$, give an ordinary triple in $A\cup B$ containing them weight 2 if its third site is in $I$, and 1 if in $V$. Sum those weights to obtain $W_{ij}$. Define
$$
 Q(f)=-\sum_{i<j\in V}s_i s_j W_{ij}(f_i-f_j)^2 .
$$
Then
$$
 Q(1_S)=2\big(e_3(A')+e_3(B')-e_3(A)-e_3(B)\big)\ge0. \tag{76}
$$
Indeed a triangle of variable sites contributes twice its monochromatic indicator plus the number of opposite pairs, always 2. Two variable sites with a common third site give the same invariant with the pair counted twice. All other contributions are constant. Subtract the invariants and use the preservation of total size. Thus the original signs give a maximum cut, even among unbalanced recolorings.

Assume now the common $m,e>0$ of N.2 and (57). Write $t=|\sum_{i\in S}s_i|$. The new sizes are $m\pm t$. For integer $D\ge3$,
$$
 Q(1_S)\ge 2e\left[(1+z)^D+(1-z)_+^D-2\right]
 \ge \frac{2(D-1)v^2}{De}\,t^2,\qquad z=\frac{vt}{De}. \tag{77}
$$
Expand the symmetric sum. For $z>1$ clipping helps at odd exponents. At even $D\ge4$ the term $2z^D$ already covers the loss $(z-1)^D$. For $D=2$ the last bound holds when $z\le1$. The comparison before the quadratic bound works for every $k$ with the actual change in edge counts on the left.

**Real weights.** Put $\gamma=2(D-1)v^2/(De)$. At thresholds $a$ use $S_a=\{i:f_i>a\}$ and $t_a=|\sum_{i\in S_a}s_i|$. For nonconstant $f$ and when (77) holds at those thresholds,
$$
 -\sum_{i<j}s_i s_j W_{ij}|f_i-f_j|
 \ \ge\ \gamma\int t_a^2\,da
 \ =-\gamma\sum_{i<j}s_i s_j|f_i-f_j|
 \ \ge\ \gamma\frac{(\sum_i s_i f_i)^2}{\max f-\min f}. \tag{78}
$$
The first step integrates the binary inequalities. The identity follows by multiplying the signed sums on opposite sides of a cut, since the total sign is zero. The last step uses Cauchy–Schwarz on the signed sums. The integrals are finite sums over gaps of the ordered values.

**Failed strengthening.** Squared distances in place of absolute distances in the first two expressions of (78) would imply $Q(f)\ge\gamma(\sum_i s_i f_i)^2$. At $N=12$, take $A=\{0,1,2,3,7,8,10,11\}$ and its reflection $B$. Here $m=8,e=3,v=3,D=2$. Every set of size $j$ with $g$ triples satisfies $j\le6+g,\ 4j\le29+g,\ 8j\le68+g$. These imply $4g\ge3(j-6)_+^2$ for $0\le j\le12$, precisely (57). The score 7 is maximal by the tangent at 8. On $V=(2,4,7,9)$ the signs alternate and the only edges form a path of weight 4 per edge. All binary imbalances are at most $2=2e/v$. Yet $f=(3,0,1,0)$ gives $44<48$. This disproves a real quadratic inference from the finite hypotheses. It says nothing against N.12 with growing $D$.


Even $Q(f)\ge0$ can fail for genuine optimizers without (57). Take $N=10$, $A=\{0,1,3,4,7,9\}$ and its reflection. Both have size 6 and one triple. The bound $3j\le16+2g$ certifies optimality at $v=3/2$. On $V=(1,\ldots,8)$ the vector $(0,0,2,0,1,2,1,0)$ gives $Q=-2$. This is a different obstruction, since $v<D$ here for every $D\ge2$.

**The same pair can change verdict with the price.** At $N=23$ take $A=[8]\cup\{14,15,16,17,19,20,21,22\}$ and its reflection. They have $m=16,e=23$. Exhaustion over all $2^{23}$ subsets checks (57) for $D=2$ at both $v=27/4$ and $v=7$. For an independent arithmetic check the requirement is $184^2g\ge23(184+4v(j-16))_+^2$. All exchanges fall within $t\le2e/v$. The four variable sites $(4,8,14,18)$ again form the alternating path of weight 4. For successive differences $a,b,c$ the real comparison is
$$
 4(a^2+b^2+c^2)\ \ge\ (v^2/23)(a+c)^2.
$$
It holds for every displacement exactly when $v^2\le46$, by Cauchy–Schwarz with equality at $a=c$, $b=0$. Thus it holds at the first price and fails at the second. The binary inequality holds at both.


#### O.3 · Exchanges that survive repairs

Let $A,B$ now be **disjoint**, each of size $m-b$, each containing at most $e$ triples. The reference optimizer with $m,e,v$ satisfies (57). For an arbitrary exchange let $R$ count old triples split by the exchange and $\mathcal U$ consist of newly monochromatic triples. Let $t$ be the absolute imbalance as above. These are counts on the disjoint pair before any repairs.

Let $G\subseteq\mathcal U$ be any inclusion-maximal family of degree at most $T=\lceil 2v\rceil$. With $\alpha=(D-1)/(2D)$ define
$$
 \Phi(x)=
 \begin{cases}
 \alpha x^2/d & 0\le x\le d/(2\alpha),\\
 x-d/(4\alpha) & x\ge d/(2\alpha).
 \end{cases}
$$
Then for **every** exchange, including those selected after seeing the copies,
$$
 \boxed{R+v\Phi((t-b)_+)\le 3|G|+2vb.} \tag{79}
$$

To prove this, remove any $u$ sites from the two outputs in total. By optimality their remaining triple count is at least $2e-v(2b+u)$. The larger output before removal has remaining size at least $m+t-b-u$. For nonnegative excess above $m$, (57) and the first three binomial terms improve its linear lower bound by at least $v\alpha(t-b-u)_+^2/d$. The upper bound is $2e-R$ plus the number of new triples avoiding the deletions. Now delete the saturated sites of $G$. Every avoiding new triple lies in $G$, while $2vu\le Tu\le3$ times the number of members of $G$ meeting a deletion. After paying the deletion cost $vu$, one retains $vu$ on the left. Minimize $u+\alpha(x-u)_+^2/d$ over real $u\ge0$ with $x=(t-b)_+$ to get $\Phi(x)$. If only $R$ is needed one may drop $\Phi$ and lower the cap to $\lceil v\rceil$. Using that lower cap in the proof of the full estimate would spend the same capacity twice.

The exact birth rule is useful. For $f$ on the union and a threshold cut, an old triple is lost over a total threshold length $\max_F f-\min_F f$. A mixed triple is born over a length equal to the distance of its minority value from the closed interval between its two majority values. For $f_i=i/N$ this excludes every minority midpoint. An eligible minority endpoint contributes just the step divided by $N$. These are lengths for individual triples. Replacing $\int |G_a|\,da$ by the number of distinct triples ever packed would in general lose the dependence on the threshold.

#### O.4 · Copies at the original price

In the N.12 range one can apply (79) with $b=o(m/L^A)$ for **any fixed** $A>0$ on almost all shifts in a growing window. Here are the details for triples. Start with a reference optimizer $B_0$ and let $B_1$ be either itself or its reflection. Set $h_0=\lfloor N\exp(-L^{2/3})\rfloor$. The degree bound gives $e_3(P)\le v|P|/3$ for the part $P$ of either optimizer in an interval of length $h_0$. By (54),
$$
 |P|\le \tfrac32 C_v(h_0)\le r_3(h_0)\exp(O(\sqrt L)).
$$
Use free sets on the low and high digits in base $2h_0$. The low digit lies in $[h_0]$, so a zero progression equation modulo $2h_0$ vanishes over the integers there. This gives $r_3(N)\ge r_3(h_0)r_3(\lfloor N/(2h_0)\rfloor)$. The sphere bound from N.1 and $m\ge r_3(N)$ make the boundary loss at most $m\exp(-L^{2/3}+O(\sqrt L))$.

For $1\le h\le h_0$ translate $B_1$ by $h$ and discard out-of-range sites. The sum of the overlaps with $B_0$ over these shifts is at most $m^2$. By (54), $m\le 3C_v(N)/2$ and the [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353), $m/h_0=o(L^{-A})$ for every fixed $A$. Discard shifts with overlap exceeding $m/L^{A+1}$, a vanishing fraction. Remove the common sites from both copies and trim the larger to match. Each copy has lost $b=o(m/L^A)$ sites and has at most $e$ triples. These choices precede the exchange and work simultaneously for every cut.

For $f\in[0,1]$ integrate (79) over the threshold $a$. The old triples removed in forming the copies number at most $2vb$. In particular a test that splits a fixed fraction of old triples in expectation gives a route to N.12 **if** the mean packed count is $o(vm/L)$ at the same time. Independent fair bits on sites split each old triple with probability $3/4$. This last observation by itself gives no upper bound on the mixed packing.


#### O.5 · Why independent bits cannot give the small packing

Take the copies in O.4 and a maximal family $K$ of **all mixed triples** subject to cap $T=\lceil2v\rceil$. Remove its saturated vertices. If $|K|\le Tm/16$, this removes at most $3m/16$ sites. More than $3m/2$ remain, with at most $2e+|K|$ triples, since every untouched mixed triple was selected. This contradicts (60) for large $D$. Thus $|K|>Tm/16$.

Now choose independent fair exchange bits. Each member of $K$ becomes monochromatic with probability $1/4$. Every one so born either meets a saturated vertex of the post-exchange packing $G$ or already belongs to $G$. The cap on $K$ bounds the former count by three times the number of members of $G$ meeting those vertices. Thus $\mathbb E|G|\ge|K|/12>Tm/192$. This applies even when the maximal packing is chosen after the exchange. The same argument only needs the three bits on each member of $K$ to be independent and fair.

### P. Counting entire families at a supporting price

**Result.** At a putative N.2 witness the number of genuine optimizers on the whole interval is at most $\exp(O_k(d))$. The bound uses ordinary progressions of every step. It also controls near-optimal sets with an explicit loss for score slack. This limits the entropy of possible exchanges. Its direction is important. A large family would force a **lower** bound on $d$. A small family alone does not imply the upper bound in N.12.

#### P.1 · Statement

Let $e>0,\ d=e/v\ge1,\ v\ge1$, $m\le N$ and $D\ge 2k+2$ an integer. Assume (57) for every subset, with equality at some set of size $m$. Write
$$
 \mathcal F_s=\{Y:\ |Y|-e_k(Y)/v\ge m-d-s\},\qquad 0\le s\le d.
$$
Then
$$
 \log|\mathcal F_s|\ \le\ O_k\!\left(d+s\log(2m/s)\right). \tag{80}
$$
Use zero for the second term at $s=0$. Only the bound $P=\binom{k}{2}$ on the number of edges through a pair uses arithmetic. Two prescribed positions of the pair in an increasing progression determine the whole progression. The proof also works for any $k$-uniform system with bounded pair multiplicity, with the constant allowed to depend on that bound.

By the tangent to (57), the reference score is maximal and $m\ge Dd$ by testing the empty set. For $Y\in\mathcal F_s$ of size $j$, nonnegativity gives $j\ge m-2d$. For $j\ge m$, the quadratic term as in (58) gives $(j-m)^2\le4ds$. Thus $j\le m+2d$ and $e_k(Y)\le4e$. For $s=0$ strict convexity at positive bracket and the strict tangent gap at zero force $j=m$.

#### P.2 · Decisions at large excess

Start with $W=[N]$. Keep some sites permanently, discard others from $W$, and leave the rest undecided. Follow the membership of an arbitrary $Y\in\mathcal F_s$. At all times the kept sites lie in $Y\subseteq W$. For $\Delta=|W|-m$ divide the process into stages
$$
 Xd\le \Delta<2Xd,\qquad X=2^a\ge X_0(k),
$$
where $X_0$ is a sufficiently large fixed power of two. For $1\le i\le k$ set $a_i=vX^{2i}$. A site is eligible at index $i$ when it is undecided and occurs in at least $a_i$ edges of $W$ having exactly $i$ undecided sites. Choose the **least** available index and then the least eligible site. Record one bit for keep or discard. Only discarding decreases $\Delta$.

There is always a choice on a valid path. Indeed $|W\setminus Y|\le(2X+2)d$. With no eligible site, every edge outside $Y$ is counted at least once at these undecided missing sites, giving
$$
 e_k(W)\le 4e+(2X+2)d\sum_{i=1}^k a_i\le e(4+4kX^{2k+1}).
$$
But (57) gives at least $e(1+X/D)^D\ge e(1+X/(2k+2))^{2k+2}$ by monotonicity in the exponent, which is larger for $X\ge X_0$.

**The charge for keeping a site.** For each keep at index $i$ charge all its incident edges then having $i$ undecided sites. Within an index, each edge is charged at most once, since the number of undecided sites strictly decreases. Charge edges inside $Y$ to the budget $4e$. Assign each other charged edge to its first eventually discarded site, using a fixed completion of the decisions according to $Y$ after stopping. Consider the **last** charge assigned to a particular missing site $y$ at this index in this stage. Immediately before it, every earlier edge assigned to $y$ at this index is still present, contains undecided $y$, and has strictly fewer than $i$ undecided sites. By the choice of least index there are at most $\sum_{\ell<i}a_\ell$ such edges. The last decision itself can add at most $P$, since its site and $y$ are distinct. This counts even charges whose edges survive the entire stage.

Consequently the number $h_i$ of keeps at index $i$ obeys
$$
 h_i a_i\le 4e+(2X+2)d\left(P+\sum_{\ell<i}a_\ell\right),
 \qquad \sum_i h_i=O_k(d/X). \tag{81}
$$
Here $\sum_{\ell<i}a_\ell\le k a_i/X^2$ and $P\le P a_i/X^2$. The number of discards in the stage is at most $2Xd+2d$. The number of discards required to leave a stage is fixed by its starting size, so the bit record can be decoded without identifying any sites separately. The elementary binomial bound for at most $O_k(d/X)$ ones among $O_k(Xd)$ positions gives log count $O_k((d/X)\log(2X))$, with just one path when no keep is possible. Summing over dyadic stages costs $O_k(d)$ even if $N/m$ is very large. At the end there are at most $\exp(O_k(d))$ possible sets $W$, each of size below $m+X_0d$.

**Order matters in (81).** Consider the local charging rule alone with $k=3$, thresholds $(4,16,64)$, all ordinary triples in $[175]$, and a target omitting just site 0. If the greatest index is processed first, breaking ties by greatest site, the sites $174,173,\ldots,128$ are all kept at index 3. At decision $i$ the remaining undecided interval is $[i+1]$, so its last site has $\lfloor i/2\rfloor\ge64$ triples in that interval. Every even $i$ charges $(0,i/2,i)$ to 0, for 24 charges against an allowance of $3+4+16=23$. This tests the local rule independently of any optimizer hypothesis.

#### P.3 · The last deletions

Fix a terminal $W$ and size $j$. For a candidate $Y\subseteq W$ put $l=|W|-j$. As long as $l>2s$ choose a uniformly random edge of $W$, then a uniformly random site on that edge and discard it. Conditional on $Y$ still being present, optimality and the slack of $Y$ give
$$
 e_k(W)-e_k(Y)\ge v(l-s)\ge vl/2 .
$$
Since $e_k(Y)\le4vd$, the probability that the deleted site lies outside $Y$ is at least $l/[k(8d+l)]$. There is an edge whenever the lower bound is needed. Stop with $l\le2s$. The probability of retaining this particular $Y$ is at least $\exp(-O_k(d))$. Indeed with $n\le(X_0+2)d$ initial excess over $j$, even the product down to $l=1$ is at least $k^{-n}/\binom{n+\lceil8d\rceil}{n}$. A path losing all candidates can be stopped and counted as a failure.

At termination at most $\binom{j+l}{l}$ candidates of size $j$ remain. Taking expectations bounds the initial number by $\exp(O_k(d))$ times the maximum of this binomial coefficient for integer $0\le l\le2s$. Its log is $O(s\log(2m/s))$ for $s>0$. There are at most $4d+1$ possible sizes, proving (80). In particular the log count is $O_k(d)$ for exact optimizers. Bounding the last stage by arbitrary deletions of $O_k(d)$ sites would have lost a factor of order $\log(m/d)$.

**Exchange consequence.** For two disjoint copies from O.4, suppose $|G|\le g$. Removing the saturated sites deletes at most $3g/T$ sites and leaves at most $2e+g$ edges in total. The sum of the two score slacks is therefore at most $s=2b+3g/T+g/v$. Each slack is nonnegative. If $s\le d$, (80) bounds the number of ordered repaired pairs by $\exp(O(d+s\log(2m/s)))$. Given a repaired pair the missing sites are determined by the fixed union. Their original output labels take at most $2^{3g/T}$ choices. Thus the same log bound holds for the number of such cuts. This applies to cheap **repaired** exchanges without imposing a raw bound on the number of new edges.


#### P.4 · A countermodel for a proof using only bounded pair counts

There are abstract triple systems satisfying (54), (57), the original price range, a fixed score excess, and even pair multiplicity at most **two**, for which the conclusion of N.12 fails. The construction uses the same $H(N),L,D$ as for triples. Its edges are not the ordinary progressions of an interval.

Take large even $M$, $N=5M$. On a core of $3M$ vertices place $M$ disjoint triples. On the remaining two parts $A,B$ of size $M$ use the following mixed triples, with no interactions with the core. Partition the pairs of $A$ into $M-1$ perfect matchings, repeat one matching once and label these $M$ matchings bijectively by $B$. Append the label to each pair in the matching. Repeat with $A,B$ exchanged. To form the matchings use $\{\infty\}\cup\mathbb Z/(M-1)$, matching $\infty$ to $a$ and $a+i$ to $a-i$ for $1\le i\le(M-2)/2$. The unique midpoint of a finite pair determines its matching. Each cross pair lies in one triple from each direction. A same-part pair occurs at most twice, including the repeated matching.

If $x\ge y$ sites are chosen from the larger and smaller part respectively and $x+y=M+u$ with $u>0$, every label from the smaller side supplies at least $x-M/2$ internal pairs.

Thus the mixed count is at least $Mu/4$, since
$$
 4y(x-M/2)-Mu=(2y-u)(x-y)+u^2\ge0.
$$
In particular the free rank is exactly $3M$, realized by two vertices per core triple and all of $A$. All of the core together with $A$ has $m=4M$ and $e=M$.

Here is a direct check of (57). If the set size is $m-t$ for $t\ge0$, its edge count is at least $(M-t)_+$. Indeed if $z$ core vertices are missing, at least $M-z$ core edges remain, and any $z>t$ forces at least $M(z-t)/4$ mixed edges. For size $m+t$, $0<t\le M$, one similarly gets at least $M+Mt/4$. For $v=L$ we have $v\ge D$ eventually, so the negative side dominates $M(1-vt/(DM))_+^D$. On the positive side convexity on $[0,M]$ bounds the required power by its endpoint chord. Its slope $(1+L/D)^D-1$ is $M^{o(1)}<M/4$. Thus (57) holds, and its tangent certifies optimality. The score ratio tends to $4/3$, while $L\sum\deg/(vm)=3/4$.

Even selecting the price again by N.2 cannot rescue a purely abstract argument. The free rank and total size give (54) with an absolute constant, and $C_H/r\ge(4-1/H)/3$. The same selection therefore yields the lower slope in (55). This example lacks the interval geometry, including the small density and the B1 comparisons. It rules out an inference from bounded pair counts and the one-length score data alone.

**Direction of the implication.** To use the family bound for N.12 one would need an interval-specific reason for more than $\exp(O_k(d))$ genuinely optimal alternatives or a corresponding excess over (80) at a specified slack. Counting the translates of one set cannot attain that scale on the selected sequence. Repeating the independent-bit experiment in O.5 or replacing binary cuts by a real quadratic form cannot provide that reason.


#### P.5 · A small covering family and independent deletions

There is a version at larger slack. Under P.1 let $d\le b\le m$. There is a family of subsets of $[N]$ covering every set of score at least $m-d-b$ by containment, with
$$
 \log\#\{\text{hosts}\}=O_k(d\log(2b/d)),\qquad
 \max_W |W|\le m+O_k(\sqrt{bd}). \tag{82}
$$
In particular $b=m$ covers **all free sets** and all nonnegative-score sets. These hosts need not be free. The size is measured against the selected $m$, which exceeds $r$ by a fixed proportion on a failure sequence. Thus this does not supply the free templates required in G.

**Proof.** Write $R=b/d\ge1$. For such a target $Y$, the linear bound and (58) give $m-2b\le|Y|\le m+2\sqrt{bd}$ and $e_k(Y)\le4vb$. Run P.2 only for $X\ge C_k\sqrt R$, rounding the threshold up to the next power of two. There are at most $2d(X+R)$ missing sites per stage. In the absence of an eligible site,
$$
 e_k(W)/e \le 4R+2k(X+R)X^{2k}.
$$
Dividing by $X^{2k+2}$ gives a bound tending uniformly to zero as the fixed $C_k$ increases, since $R/X^2\le C_k^{-2}$. This contradicts the same lower bound as in P.2 for sufficiently large $C_k$. The last-charge argument with the new budgets gives
$$
 \sum_i h_i=O_k(d(X+R)/X^2).
$$
Indeed $4vb/a_i\le4b/X^2$ and each missing site costs at most $(P+k)/X^2$ after dividing by $a_i$. With at most $O(d(X+R))$ positions, the log count at this stage is $O_k(d(X+R)\log(2X)/X^2)$. Summing the two geometric series from the first allowed dyadic scale proves (82). Take the terminal sets themselves. No random deletion is needed to construct the family.

**A consequence at the original length.** Suppose $b/d\to\infty$. Form $U$ by deleting each site independently with probability $p=b/m$. With probability tending to one,
$$
 \max_{Y\subseteq U}\big(|Y|-e_k(Y)/v\big)
       =m-b+O_k\!\left(\sqrt{bd\log(2b/d)}\right)=m-b+o(b). \tag{83}
$$
For the lower bound intersect a fixed optimizer with $U$. Its edge cost can only decrease, and the number of deleted sites in it has mean $b$. For the upper bound a score below $m-d-b$ already suffices. Otherwise use (82). The intersection of each fixed host with $U$ has mean at most $m-b+O_k(\sqrt{bd})$ and variance at most $O_k(b)$. To see the needed tail directly, for a sum of independent centered Bernoulli variables of total variance $V$ the log moment generating function at $|\lambda|\le1$ is at most $\lambda^2 V$, by $e^x\le1+x+x^2$ on $[-1,1]$. Taking $\lambda$ of order the desired deviation divided by $b$ gives an exponentially small tail in $d\log(2b/d)$ with arbitrarily large constant in the exponent. A union bound over the hosts gives (83). This uses $d\ge1$ and $\log(2b/d)=o(b/d)$.

**Limit.** At the scale $b=O(d)$ the error in (83) can be of the same order as the quantity under study. Independent deletions also give no uniform assertion for an interval, a prescribed residue class or a progression selected in B1.


#### P.6 · A linear triple system and a failure of pairwise independence

One can strengthen P.4 to **at most one** triple through each pair. This also gives a counterexample to extending (83) to pairwise-independent deletion bits under the same abstract assumptions.

Take $M=2^{2h}$, $h\to\infty$, $N=5M-1$. Keep the core of $M$ disjoint triples. Replace the two mixed parts by the $2M-1$ nonzero vectors of $V=\mathbb F_2^{2h+1}$, with triples $\{x,y,x+y\}$ for $x\ne y$. There are no edges between the core and this block. A pair in the block determines its third site. The level set of a nonzero linear functional at 1 is free of size $M$. If $S$ in the block has size $M+u$, $u>0$, then for each $x\in S$,
$$
 |S\cap(x+S)|\ge 2|S|-|V|=2u.
$$
The terms count ordered representations of a triple. There are exactly six per unordered triple since zero is absent. Hence $e_3(S)\ge(M+u)u/3\ge Mu/4$. All the score and power estimates in P.4 follow with this lower bound, including $m=4M$, $e=M$, $r=3M$ and the slope $3/4$ at $v=L$ for the new $N$.

Here is an explicit mask. Give the nonzero block vectors labels $(x,0,0)$ in $V\oplus\mathbb F_2^2$. Let $E$ be the subspace of $V$ with last coordinate zero and $T$ act on each successive coordinate pair of $E$ by $(a,b)\mapsto(b,a+b)$. Both $T$ and $I+T$ are invertible. Label the three sites of the core triple indexed by $w\in E$ by
$$
 (w,1,0),\quad (Tw,0,1),\quad (w+Tw,1,1).
$$
All labels are distinct and nonzero. Every included edge has zero label sum. We impose only the specified edges, with no claim that all zero sums are edges.

Retain the sites where a uniform random linear functional on the label space takes the value 1. The bits are fair and pairwise independent because two different nonzero binary vectors are linearly independent. The retained set is always free, since three ones sum to 1 in $\mathbb F_2$. Its size has mean $N/2$ and variance $N/4$. With probability tending to one its best score is therefore $(5/2+o(1))M$. Full independence in (83) at $b=m/2$ gives $(2+o(1))M$. Thus even perfectly uniform pair probabilities can miss the score by a fixed proportion. This explains the need to track higher correlations before using (83) on structured arithmetic samples. It gives no counterexample for ordinary progressions on $[N]$.


#### P.7 · Higher exponents reduce the necessary independence

There is a sharper version of (82) when the exponent is large. For any fixed integer $a\ge1$, put $q=2a+4$. Suppose $D\ge qk+2$ and retain the notation $R=b/d\ge1$ of P.5. Then the same targets have hosts with
$$
 \max_W |W|\le m+O_{k,a}(\sqrt{bd}),\qquad
 \log\#\{\text{hosts}\}\le O_{k,a}\!\left(d R^{-a-1}\log(2R)\right). \tag{84}
$$
Indeed keep the same stages $X\ge C_{k,a}\sqrt R$ but set $a_i=vX^{qi}$. In the absence of a choice the upper bound divided by $e$ is $4R+2k(X+R)X^{qk}$, smaller than $(1+X/(qk+2))^{qk+2}$ for a sufficiently large fixed cutoff constant. In the charge estimate each lower threshold and the pair allowance now cost at most a constant times $X^{-q}$ after division by $a_i$. Thus the number of keeps is $O_{k,a}(d(X+R)X^{-q})$ per stage. The binomial count costs another factor $\log(2X)$ in the logarithm. The dyadic sum is bounded by a constant times $d R^{1-q/2}\log(2R)$, as claimed.

**Application.** Suppose $d\to\infty$ and $R\to\infty$. With the same deletion probability as (83), independence of every group of at most $2l$ bits for $l=\lceil d R^{-a}\rceil$ suffices to give, with probability tending to one,
$$
 \max_{Y\subseteq U} (|Y|-e_k(Y)/v) = m-b+O_{k,a}(\sqrt{bd}). \tag{85}
$$
In particular this improves the error for fully independent bits. To check the weaker hypothesis, take a fixed host or the reference optimizer and let $Z$ be its centered retained count. The $2l$-th moment agrees with the independent one by expansion. For the latter use the moment generating function estimate in P.5 with $\lambda=\sqrt{l/b}\le1$ eventually. The nonnegative terms of the hyperbolic cosine series give
$$
 \mathbb E Z^{2l}\le (2l)!\,(b/l)^l \exp(O_{k,a}(l))
       \le (C_{k,a} b l)^l .
$$
By Markov's inequality the probability of a deviation greater than $K\sqrt{bd}$ is at most $(C_{k,a}l/(K^2d))^l$. Here $l/d\to0$, and (84) has log count $o(l)$. The union bound therefore works even if $l$ stays bounded. Intersect the optimizer and apply the same score comparison as in P.5. The constants depend on **fixed** $a$. No uniform assertion for $a$ growing with $N$ follows.

At a selected failure one may take $b=m$ in (84). Since $m/d\ge D$ and $D=1+\lfloor\sqrt{L}/\log L\rfloor$, for every fixed $A>0$ the log count is $o(m/L^A)$ by choosing a sufficiently large fixed $a$. This statement concerns the number of hosts. Their allowed excess in size is still $O_{k,a}(\sqrt{md})$, larger than $d$ when $d=o(m)$. Thus it does not bound the slope in N.12. P.6 also explains why one cannot simply substitute the two phases from N.1 in (85).


#### P.8 · Vanishing density does not remove the abstract obstruction

One can also require $m/N$ to decay faster than every negative power of $\log N$, retain (54) at all prices and keep pair multiplicity at most three. This construction has a genuine interval of ordinary progressions on $N-o(N)$ sites. The exceptional part and the triples joining it to that interval are artificial. Consequently this is **not** a counterexample for the interval problem.

Take the system of P.6, now called the base, with $5M-1$ sites. Let
$$
 N=\left\lceil M\exp((\log M)^{1/12})\right\rceil,\qquad
 K=2\left\lfloor M^2/(20N)\right\rfloor.
$$
Put all ordinary triples on a separate interval of $N-(5M-1)$ new sites. For each new site choose a matching of $K$ pairs between the first and second positions of the $M$ disjoint core triples, avoiding pairs in the same triple. Require that no pair is used for two new sites. This is possible by taking the $M-1$ nonzero cyclic shifts of the $M$ indices and splitting each matching into groups of $K$ pairs, discarding remainders. There are $(M-1)\lfloor M/K\rfloor>N$ groups eventually. Append each new site to its assigned pairs. An old-new pair occurs at most once, a base pair at most once and a pair inside the new interval at most three times.

Again let $m=4M,e=M$, taking the core and a free half of the vector block. Use the **new** $H(N),L,D$ and $v=L$. To prove (57) write $|Y|=m+t$, let $s$ be its number of new sites, $z$ its number of missing core sites and $g$ its edge count.

1. If $s\le K/4$, then the inserted matchings and P.6 give
$$
 g\ge M-z+s(K-z)_+ + (M/4)(t+z-s)_+ .
$$
For $z\le K/2$ the last two terms total at least $(K/2)(t+z)_+$. For $z>K/2$ the last term alone is at least $K(t+z/2)_+$. Thus in both cases
$$
 g\ge M-2(-t)_+ +(K/2)t_+. \tag{86}
$$
On the negative side use $v\ge2D$ eventually and $g\ge0$. On the positive side $t\le2M$. The chord as in P.4 has slope $((1+2v/D)^D-1)/2<K/2$ eventually. This proves the required power.

2. If $s>K/4$, put $P_*=\exp((\log N)^{1/10})$. By (54) for the ordinary interval and the [Bloom–Sisask estimate](https://arxiv.org/abs/2309.02353), its optimum at $P_*$ is at most $N\exp(-c(\log N)^{1/9}+O((\log N)^{1/20}))=o(K)$. Hence $g\ge P_*(s-o(K))\ge P_* K/8$. This exceeds the required power even at $|Y|=N$, since
$$
 \log\!\left[(1+vN/(DM))^D\right]=O(D((\log N)^{1/12}+\log L))=o((\log N)^{1/10})
$$
and $\log(M/K)=O((\log N)^{1/12})$.

The free rank lies between $3M$ and $3M+o(M)$ by restriction to the two parts. The complete score is at least either separate score and at most their sum, because joining edges only cost points. Thus (54) for both parts implies (54) for the union, absorbing a factor of two. The tangent to (57) again gives a genuine optimizer at $L$, score excess tending to a factor $4/3$ over the rank, and normalized degree sum $3/4$. Even $C_H$ exceeds the free rank by a fixed proportion. The same price selection as N.2 applies. The example has vanishing density but does not attain the full quantitative density bound for ordinary intervals. The mechanism concentrates the witness on the exceptional sites. Any argument discarding an arbitrary $o(N)$ set of sites without controlling its intersection with the optimizer would miss this distinction.

### Q. Ordinary progressions across residue rows

**Purpose.** Sections Q through U test N.12 at its own length and price. There is no reoptimization in the choice of the interval or of the price. Two restrictions are useful. The sites carrying the degree cannot systematically favor many coprime moduli, even after conditioning on a common label. For all fixed $k$, many simultaneous copies force new progressions whose signed errors are tied to their original spacings. Neither statement yet bounds the total degree as required.

#### Q.1 · Replicating one actual row

Let $B$ be a genuine optimizer at $v>1$, $m=|B|$, $e=e_k(B)$, $d=e/v$ and $C=m-d$. Write $B_i$ for the portion in class $i$ modulo an integer $Q\ge2$, with size $m_i$ and internal count $g_i$. Let $s_Q$ be the largest size of a residue set in which $a+c=2b\bmod Q$ implies $a=b=c$, allowing repeated entries in the test. For $Q\le N$,
$$
 s_Q(m_i-g_i/v-1)\le C,\qquad
 m_i\le\frac{k}{k-1}(C/s_Q+1). \tag{87}
$$
Indeed, divide the row indices by $Q$ after subtracting $i$ and trim to $[\lfloor N/Q\rfloor]$, losing at most one site. Place an identical copy in every chosen class. The first three residues of an ordinary progression agree, so its step is divisible by $Q$. Thus all its sites are in one copy. Each copy has score at least $m_i-g_i/v-1$. The degree bound inside $B$ gives $k g_i\le v m_i$. This use of the entire interval does not follow from bounded pair multiplicity. If $Q\mid N$ the trim can be omitted.

The no-carry construction of N.1 inside $[\lfloor Q/2\rfloor]$ gives $s_Q\ge Q\exp(-O(\sqrt{\log(2Q)}))$. Likewise $m\ge r_k(N)\ge N\exp(-O(\sqrt{\log(2N)}))$. For $Q\le m$ use (87) and for $m<Q\le N$ use $m_i\le\lceil N/Q\rceil$. In particular
$$
 Q\max_i m_i/m \le \exp(O_k(\sqrt{\log(2Q)}))\qquad(Q\le N).
$$

#### Q.2 · Simultaneous control at individual sites of an edge

Let $X$ be a random site of $B$, with each point probability at most $P/m$. Let $Z$ be any finite label on the same experiment. For pairwise coprime moduli $q_j\ge2$, let $Q=\prod_jq_j\le N$, $U_j$ uniform modulo $q_j$, and
$$
 \varepsilon_j=\operatorname{TV}\big(\mathcal L(X\bmod q_j,Z),\, U_j\otimes\mathcal L(Z)\big).
$$
Total variation is half the sum of absolute differences. With natural-log entropy,
$$
 2\sum_j\varepsilon_j^2\le \log P+\mathsf H(Z)
             +O_k\big(\sqrt{\log(2Q)}\big). \tag{88}
$$
Indeed the divergence for each comparison is $\log q_j-\mathsf H(X\bmod q_j\mid Z)$. It dominates $2\varepsilon_j^2$ by merging the entries with positive excess into one event and the others into its complement. The merge decreases divergence by convexity of $t\log t$. For two events the divergence as a function of the first probability $u$ has minimum zero at the reference probability and second derivative $1/(u(1-u))\ge4$, with boundary cases by limits. Conditional subadditivity and the Chinese remainder theorem bound the sum of the divergences by $\log Q-\mathsf H(X\bmod Q)+\mathsf H(Z)$. Use $\mathsf H(X\bmod Q)\ge-\log\max_x\Pr(X\bmod Q=x)$ and the largest atom bound above.

For a direct test of N.12 suppose $d\ge c m/L$ on a subsequence with $c>0$ fixed and $L=\log H(N)$. Choose an ordinary edge of $B$ uniformly and let $X$ be its site in any one fixed position. Each site belongs to at most $v$ edges, so one may take $P=m/d\le L/c$. This works also for any fixed positive fraction of the edges, increasing $P$ by the reciprocal fraction. The label can be a function of **all** the sites, such as the coarse location of each, a class of the step, or a chosen degree range.

For each fixed $A>0$ consider any pairwise coprime list $q\le\exp(A L)$. If $\mathsf H(Z)=O(L)$, then except at $O_{k,A,c}(L\epsilon^{-4})$ moduli one has $\varepsilon_j\le\epsilon$, for $\epsilon$ a fixed inverse power of $L$ or a fixed constant in $(0,1]$. Constants also depend on the entropy bound. Otherwise choose $t=\lceil C_1 L\epsilon^{-4}\rceil$ bad moduli. Their product has log at most $A L t=o(\log N)$. Then $2t\epsilon^2\le O(L+\sqrt{ALt})$ is impossible for sufficiently large $C_1$. The large list itself need not have product below $N$.

For example let $E_{q,i}$ be the incidence count at sites of residue $i$. For any fixed $B_*>0$, outside $O(L^{4B_*+1})$ moduli as above one has
$$
 \sum_i\left|\frac{E_{q,i}}{ke}-\frac{m_i}{m}\right|\le 4 L^{-B_*}. \tag{89}
$$
Apply (88) to the uniform site and each of the $k$ positions and average. The label version also bounds the total error summed over bins of one fixed partition. The exceptional moduli may depend on the optimizer and the partition. This is a necessary test on a hypothetical failure. In particular it is a statement about the **normalized** incidence count. It cannot recover its total from these marginals.

#### Q.3 · Local information retained by one such partition

For each prime $p>k$ in a list with $p\ge P_0$, delete all vertices on internal edges of a single residue and all vertices $x$ for which two distinct neighbors of $x$ have equal residues. Here neighbors share an ordinary edge with $x$. Summed over the list the number deleted is at most
$$
 \left(ke + m\binom{\lfloor(k-1)v\rfloor}{2}\right)\frac{\log N}{\log P_0}. \tag{90}
$$
Each internal edge charges a prime dividing its step. Each neighbor pair charges a prime dividing its nonzero difference. All integers charged have magnitude below $N$. The remaining edges have distinct residues within each edge. At any retained vertex, another residue now specifies at most one neighboring site. It may still take more than one edge to account for this pair. In particular the triples with one fixed **ordered** progression of three residues form a matching, since at a shared vertex the other two residues determine their sites.

For $v\le H^2$ and $d\ge c m/L$, choosing a sufficiently large fixed power of $\log N$ as a lower bound on the **number** of primes makes the deletions $o(m/L)$ and the lost edges $o(e)$ for almost all of them. This follows by averaging (90) and charging at most $v$ edges per lost vertex. These prime tests and (89) hold simultaneously on the intersection of the good lists. They do not give a matching across different residue progressions.

### R. Signed defects with a prescribed spacing

#### R.1 · Moving many copies on the same interval

Here $k=3$. Let $u\ge1$, $R=9^u$, $J=2^u$, and use the labels
$$
 \mathcal T=\left\{\sum_{j=0}^{u-1}3\,\epsilon_j9^j:\epsilon_j\in\{0,1\}\right\}.
$$
Fix a unit $\lambda\bmod R$, and write $F_t(x)$ for the least nonnegative residue of $\lambda x^2+t\bmod R$. For integers $a,q\ge1$ use the positions
$$
             X_t(x)=x+aqR F_t(x),\qquad t\in\mathcal T. \tag{91}
$$
The multiplication by $a$ is over the integers. Reducing the product again modulo $R$ would change the carry calculation. One copy is injective because its positions retain their source residues modulo $R$.

For an increasing target triple with ordered sources $(x,y,z)$ and labels $(t_1,t_2,t_3)$ put $h=y-x$, $\Delta=x+z-2y$, and $w=F_{t_1}(x)+F_{t_3}(z)-2F_{t_2}(y)$. Necessarily
$$
 \Delta=-aqR w,\qquad |w|<2R,\qquad
 w\equiv2\lambda h^2+t_1+t_3-2t_2\pmod R. \tag{92}
$$
Indeed $z\equiv2y-x\bmod R$ and $x^2+(2y-x)^2-2y^2=2h^2$.

For nonconstant labels the first digit where the three bits differ contributes a coefficient in $\{\pm1,\pm2\}$. The label discrepancy has **odd** 3-adic valuation strictly below $2u$. A nonzero square term modulo $R$ has **even** valuation, so cancellation to zero is impossible. Thus $\Delta=0$ forces the same label three times and $3^u\mid h$. This is necessary only. An ordinary source triple need not survive the integer carry. Altogether at most $Je$ target triples can come from zero defect. For constant sources and constant labels the target is constant, and for any nonconstant source with $\Delta=0$ one can count the original unordered triple and its common label. Its image has only one increasing order.

Let $\mathcal W_{q,a,\lambda}(B)$ consist of ordered triples of **distinct** sites of $B$ passing the following test. The quotient $w=-\Delta/(aqR)$ must be integral, $0<|w|<2R$, and
$$
              w-2\lambda h^2\bmod R\ \in\
              \mathcal T+\mathcal T-2\mathcal T\bmod R. \tag{93}
$$
The last set has at most $5^u$ elements since a digit has five possible coefficients. Thus a fixed ordered source triple can pass at most $4\cdot5^u$ multipliers $a$ for fixed $q,\lambda$. Each admissible signed representative fixes $a$. This test uses the actual positions of the three sites. It is weaker than equality with the three prescribed integer representatives in (92).

#### R.2 · A necessary packing at many multipliers

At the N.12 hypotheses for triples put $X=\log N$, $u=\lfloor X^{1/12}\rfloor$. Fix $0<\epsilon<1/2$ and let $A,q$ be any positive integers with $A\ge N^\epsilon$ and $2AqR^2\le N^{1-\epsilon}$. Then for all but $o(A)$ of the integers $A\le a<2A$, **simultaneously for every unit** $\lambda\bmod R$, set
$$
 T=\left\lfloor \frac{v}{4DJ^3}(J/2)^D\right\rfloor .
$$
Every inclusion-maximal packing of words from (93) subject to maximum site degree $T$ has size at least
$$
                           mT/12 . \tag{94}
$$
Here a word has three sites and uses one unit of capacity at each. In particular $T/v$ exceeds every fixed power of $\log N$ eventually. This concerns the small original price range even though the packing uses a larger cap.

**Boundary and collisions.** Discard the last $\lceil 2AqR^2\rceil$ sites of the interval before moving copies. This costs $o(m)$ by the sphere bound $m\ge r_3(N)=N^{1-o(1)}$. Any collision between different labels requires $x\equiv y\bmod R$. For fixed $x,t,s$ with $t\ne s$, the possible $y$ therefore have the form $x+aqR b$ where $b$ is one of at most two nonzero representatives of $t-s$ of magnitude below $R$, independent of the unit. For either representative these candidates lie in an ordinary progression with $A$ sites. Restricting $B$ to that progression gives at most $(3/2)C_v(A)$ points, by the degree bound and affine pullback, even if some sites lie outside $[N]$. From (54) and the [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353),
$$
 C_v(A)/A\le\exp(-c_\epsilon X^{1/9}+O(\sqrt L))=o(J^{-2}).
$$
Summed over $a$, the number of potential collisions is at most $3m J^2 C_v(A)=o(m A)$, including the union over all units. Except at $o(A)$ multipliers discard both source sites of each potential collision. Only $o(m)$ sites are lost. This selection works separately for each $q,A$. It does not claim a common exceptional set for all $q$.

**Surviving an arbitrary repair.** After any further deletion of at most $m/4$ source sites, (91) gives a set $Y\subset[N]$ of size at least $Jm/2$. By (57),
$$
 e_3(Y)\ge \frac{vm}{D}(J/2)^D .
$$
Indeed $z=Dd/m\le1$ and $z(1+(J/2-1)/z)^D$ is decreasing on $(0,1]$ for large $J,D$. At most $Je$ of these triples have zero defect. At most $3mJ^2$ use some source twice, since choosing the two target positions, the repeated source and the two labels determines the third position. Together these two bounds are below half the displayed lower bound eventually. The remaining triples project to words (93) avoiding the repair, with at most $J^3$ preimages per word. At least $2mT$ words thus remain. If a maximal packing had fewer than $mT/12$ words, fewer than $m/4$ sites would be saturated. Delete those sites. Every avoiding word would already have been packed, a contradiction. This proves (94).

**Aggregate consequence and limit.** For each fixed unit the union over the tested multipliers contains at least $(1-o(1))AmT/(48\cdot5^u)$ distinct ordered words. No single common packing at cap $T$ is asserted for this union. The test is more restrictive than simply asking for many signed errors. The upper bound on how many such words a genuine optimizer can support is still missing. The trivial bound $m^3$ is much too large. Growth under (57) is a necessary condition, not an upper bound on $d$.


#### R.3 · Near-perfect matchings for every fixed progression length

The next version works for every fixed $k\ge3$ at the original N.12 price and length. It uses the sparsity $m=o(N)$ from I.1 and no particular rate. Use integers $u\to\infty$, $q\ge1$ with $qR^4m/N=o(1)$, where $R=9^u$, $J=2^u$. These exist with $q=1$. Let
$$
 A=\lfloor N/(8qR^2)\rfloor,\qquad A\le a<2A,\qquad M=aqR .
$$
Choose any unit $\lambda\bmod R$. For an ordered tuple of **distinct** sites $(x_0,\ldots,x_{k-1})$ put $\Delta_i=x_i+x_{i+2}-2x_{i+1}$, $h_i=x_{i+1}-x_i$ for $0\le i<k-2$. Require at least one $\Delta_i\ne0$, and require **one common label sequence** in $\mathcal T^k$ such that
$$
 \begin{split}
 w_i&=-\Delta_i/M\in\mathbb Z,\qquad |w_i|<2R,\\
 w_i&\equiv 2\lambda h_i^2+t_i+t_{i+2}-2t_{i+1}\pmod R
 \quad (0\le i<k-2).
 \end{split} \tag{95}
$$
Here the sources are ordered by target positions. In particular the source order need not be increasing. The hypothesis that some $\Delta_i$ is nonzero excludes ordinary progressions in that order.

Define
$$
 B_0=\frac{v}{D}(\sqrt J/4)^D,\qquad
 P_0=\left\lfloor B_0/(10 k^2 J^k)\right\rfloor.
$$
Since $D,J\to\infty$, $P_0/v\to\infty$. For all but $o(A)$ multipliers, simultaneously for all units, the following holds.

**Every subset $S$ of at least $m/\sqrt J$ source sites still contains a word (95) after forbidding any $mP_0$ site pairs.** Consequently one may take $P_0$ successive matchings, each covering more than $m-m/\sqrt J$ sites up to integer rounding, without repeating a word. One may even require no two chosen words to share a pair across the matchings by reducing the number of rounds to $\lfloor P_0/k^2\rfloor$. All these matchings may additionally avoid every pair lying on an ordinary edge of $B$.

**Proof.** For fixed distinct $x,y$, the relation $M\mid x-y$ determines $a$ once the nonzero integer $(x-y)/M$ is specified. It has $O(R)$ choices. Thus the mean over $a$ of the number of sites sharing a residue modulo $M$ with another site of $B$ is $O(m^2R/A)=O(m^2 qR^3/N)=o(m/\sqrt J)$. Remove all such sites. Apart from $o(A)$ multipliers this costs $o(m/\sqrt J)$, independently of the subset, labels, unit or forbidden pairs.

At least $m/(4\sqrt J)$ remaining sites of $S$ lie in one half of $[N]$. From the left half use (91). From the right half use $x-MF_t(x)$ with coefficient $-\lambda$ inside $F_t$. All sites stay in the interval since $MR\le N/4$. Distinct sources have distinct residues modulo $M$ and each source gives $J$ distinct sites. In the right-half case complement all label digits after pulling back the progressions. The complement $t\mapsto\max\mathcal T-t$ negates every label second difference, giving the same sign in (95).

Now the target size is at least $m\sqrt J/4$, giving at least $m B_0$ ordinary target progressions by (57) as in R.2. At most $Je$ can have all $\Delta_i=0$ by applying the digit argument on overlapping triples. At most $\binom{k}{2}mJ^2$ use a repeated source, because two target positions with their values determine the whole progression. For each forbidden site pair, at most $k(k-1)J^2$ target progressions use it by the same reasoning. Even $mP_0$ such pairs cost at most $mB_0/10$, and the other two errors together are $o(mB_0)$. This leaves at least $mB_0/(2J^k)$ distinct ordered source words. Forbidding ordinary pairs uses at most $\binom{k}{2}e=o(mP_0)$ pairs. Greedily take a matching until fewer than $m/\sqrt J$ sites remain. For the next round, forbid one pair from each previous word to prevent repetition, or all its pairs for the stronger conclusion. Even the latter uses at most $\binom{k}{2}(m/k)\lfloor P_0/k^2\rfloor$ pairs. This proves the assertions.

The two limits on the test matter. For $u=1,\lambda=3$, sources $(0,1,2)$ and labels $(0,0,3)$ have representatives $(0,3,6)$, so a nonconstant label pattern survives at zero defect if the unit assumption is dropped. Even for the unit 1, sources $(0,3,6)$ with constant zero label survive. Therefore the ordinary contribution cannot simply be omitted.

**Link to Q.** A site in one fixed position of a uniformly selected word of one of the matchings has point mass at most $(k+o(1))/m$. Thus (88) applies, including conditional labels, with bounded $P$. This does not give independence between the positions. A way to exclude (95) would be to find, on a positive fraction of the tested multipliers, even one unit and one qualifying subset where all such words can be hit by at most $mP_0$ pairs. This remains open. The use of high powers gives this result also at some prices with much smaller slope. One still needs a restriction distinguishing the N.12 slope.


### S. Testing the slope directly by quadratic row shifts

The many-copy argument can apply even when the slope is small. For a direct upper bound on the quantity in N.12 use **one copy** and disjoint classes of new progressions. This test uses ordinary progression counts at the original price, including all steps and boundary sites.

#### S.1 · The exact loss and repair inequality

Fix an odd prime $p>k$, any integer $a\ge1$, and a nonzero residue $\lambda\bmod p$. On each residue $i$ choose an arbitrary integer $f(i)$ with
$$
 f(i)\equiv\lambda i^2+b i+c\pmod p .
$$
The linear and constant coefficients and the integer representatives may all be chosen after seeing $B$. Map $x$ to $\psi(x)=x+ap f(x\bmod p)$. This is injective on the integers. Let $b_0$ count the sites of $B$ mapped outside $[N]$. Write $e_p$ for the old count with step divisible by $p$.

List the ordered source words of the increasing target progressions in $[N]$ whose step is nonzero modulo $p$. Denote this list by $\mathcal C_f$. Their residues form an arithmetic progression with step $h=x_1-x_0\bmod p\ne0$. Every consecutive second difference has
$$
 ap\mid\Delta_i,\qquad -\Delta_i/(ap)\equiv 2\lambda h^2\bmod p.
 \tag{96}
$$
This follows by substituting into the target equations. Thus every one of these second differences is nonzero. Each ordered word identifies **at most one** $\lambda$ for the given $p,a$, even if the representatives differ between tests. If the step is zero modulo $p$, the shift is constant along the word so the target comes from one of the $e_p$ old edges. It may be lost at the boundary.

For $Z\subseteq B$ let $c_f(Z)$ count words of $\mathcal C_f$ avoiding $Z$. Let $G_f$ be any inclusion-maximal subfamily of these words with each site used at most $\lceil v\rceil$ times. Then
$$
 \boxed{\quad e-e_p\ \le\ v b_0+\min_{Z\subseteq B}\{v|Z|+c_f(Z)\}
          \ \le\ v b_0+k|G_f| .\quad} \tag{97}
$$
Indeed the trimmed, repaired image has at least $m-b_0-|Z|$ sites and at most $e_p+c_f(Z)$ edges. Compare it at price $v$ with the original optimum. For the second inequality take $Z$ to be the saturated sites. Their incidences pay $v|Z|$ at a cost of at most $k$ per touching selected word. Every avoiding word is selected. The equalities defining the actual integer image are important. Merely passing (96) does not guarantee an increasing target progression.

#### S.2 · What would suffice

Take the exact N.12 hypotheses. For any finite prime list $\mathcal P$ with all $p\ge P_*>k$,
$$
 \sum_{p\in\mathcal P} e_p\le e\,\log N/\log P_* .
$$
Each step is a positive integer below $N$. When $\#\mathcal P\gg(\log N)^2$, all but $o(\#\mathcal P)$ primes have $e_p=o(e)$. If $e=0$ the desired estimate already holds. With least nonnegative representatives $b_0\le ap(p-1)$, so for instance $ap^2\le N^{1-\epsilon}$ costs $o(m/L)$ uniformly. One may also use larger or signed representatives with the actual boundary count.

It would suffice, on any putative failure sequence, to find **one** choice of $p,a,\lambda,f$ with $e_p=o(e)$, $b_0=o(m/L)$ and
$$
 \min_Z\{v|Z|+c_f(Z)\}=o(vm/L). \tag{98}
$$
This implication follows immediately from (97) and the incidence identity. Conversely failure forces $\Omega(vm/L)$ packed words for each choice with those first two errors. In particular for one such $p,a$ and bounded boundary losses it forces $p-1$ disjoint classes of ordered words, one for every unit. Reversal, if counted separately, leaves the residue of the quotient in (96) unchanged relative to $h^2$. No common degree cap across classes is asserted.

**Limit of this test.** Test (98) retains the original scale of the slope. The lower bounds from R concern a larger collection of words or simultaneous copies. They cannot be used as upper bounds in (98). There is no proof here that any one of the required repairs is cheap.


#### S.3 · Exact accounting at a supporting power

Take $Z$ to consist only of retained sites, put $u=b_0+|Z|$ and let $Y$ be the image after both losses. Write $\ell$ for the number of old step-divisible edges lost, and $\sigma=C-(|Y|-e_k(Y)/v)$. Then
$$
 vu+c_f(Z)-(e-e_p)=v\sigma+\ell
 \ \ge\ \ell+v\left[u-d+d\left(1-\frac{u}{Dd}\right)_+^D\right].
 \tag{99}
$$
The equality follows by counting the $e_p-\ell$ surviving internal progressions exactly. The inequality uses (57), assuming $d>0$. For $D\ge2$ the bracket is at least $\min(u^2/d,u)/6$. Indeed, up to $Dd$ its derivative at $t$ is $1-(1-t/(Dd))^{D-1}$. By Bernoulli's inequality this is at least $t/(2d+t)$, and above $Dd$ the derivative is 1. Integrate the weaker bounds $t/(3d)$ up to $d$ and $1/3$ afterwards. Consequently equality in the first comparison in (97) at a supporting power requires no losses at all and an optimal entire image. For an arbitrary optimizer without (57), only the equality in (99) and nonnegativity of the slack are automatic.


### T. A single error magnitude at the original price

#### T.1 · An exact average over linear shifts

Take **any** prime $p$ (including 2), $a\ge1$, and set $P=ap^2$. Write $[z]_p$ for the least nonnegative residue. Independently choose $\ell$ uniformly nonzero modulo $p$ and $c$ uniformly modulo $p$, and put
$$
 \phi(x)=x+ap[\ell x+c]_p .
$$
This permutes the integers by translating each residue class. First count progressions on the full integer image, before any clipping. The test below uses **one** magnitude $P$ for all errors, even when $k>3$.

For independent uniform $s\in[p]$, $r\in\{1,\ldots,p-1\}$ form the $k-1$ carry bits
$$
 \epsilon_j=\lfloor(s+(j+1)r)/p\rfloor-\lfloor(s+jr)/p\rfloor
 \qquad(0\le j\le k-2).
$$
Let $\pi_\epsilon$ be their joint law and $\alpha$ the probability the bits are nonconstant. The first two differ for $2\min(r,p-r)$ initial residues. Hence $\alpha\ge1/2$ and for triples $\alpha=(p+1)/(2p)$ for odd $p$, with $\alpha=1$ for $p=2$.

For a finite set $U$ count ordered distinct source tuples in $U$ with gaps
$$
 x_{j+1}-x_j=g+P\epsilon_j,\qquad g\in\mathbb Z,\quad p\nmid g.
$$
Call this count $D_\epsilon(U)$ for a nonconstant pattern. Put $W(U)=\sum_{\epsilon\ {\rm nonconstant}}\pi_\epsilon D_\epsilon(U)/\alpha$. Write $e_p(U)$ for the ordinary count with step divisible by $p$. Then
$$
 \boxed{\displaystyle
 \mathbb E e_k(\phi(U))= e_k(U)-\alpha(e_k(U)-e_p(U))+
                       \tfrac{\alpha}{2}W(U).} \tag{100}
$$

**Proof.** For an ordered target progression of either direction the source gaps have common residue $h$ modulo $p$. If $h=0$, all shifts are equal and these are precisely the internal edges in both directions. Otherwise set $s=[\ell x_0+c]_p$ and $r=[\ell h]_p$. Consecutive shift differences are $ap(r-p\epsilon_j)$. A prescribed source tuple with common nonzero gap residue has uniform independent $s,r$ as $\ell,c$ vary. A constant source gap survives precisely on the constant patterns. A nonconstant one can survive only if the two possible gaps differ by $P$, and the positions of the larger gap then determine the required pattern uniquely. When the pattern agrees, the target step is $g+ap r\ne0$ since it is nonzero modulo $p$. Divide the directed count by two. This proves (100), including negative source gaps. Arbitrary binary gap sequences need not arise from the same $s,r$.

#### T.2 · The consequence for N.12

For an optimizer $B$ and any $Z\subseteq B$, set $U=B\setminus Z$. Translate the whole image by an integer chosen after the shift and then clip to $[N]$. Let $b(Z)$ be the expected minimum number of sites lost. We have $b(Z)\le ap(p-1)$ even with zero translation. Write $e_{\rm in}=e_p(B)$, $e_{\rm out}=e-e_{\rm in}$. Optimality and (100) give
$$
 \alpha e_{\rm out}+(e_{\rm in}-e_p(U))+
 (1-\alpha)\big(e_{\rm out}-e_k(U)+e_p(U)\big)
 \ \le\ v(|Z|+b(Z))+\tfrac{\alpha}{2}W(U). \tag{101}
$$
Indeed the full image count bounds the clipped count above, and the latter has expectation at least $e-v(|Z|+b(Z))$. Both extra terms on the left are nonnegative. The cost is for one common deletion, without sorting the new edges by their varied target steps.

For **triples** the two patterns have equal probabilities. Thus $W(U)$ is half the number of ordered solutions
$$
 |x+z-2y|=P,\qquad p\nmid y-x,\qquad x,y,z\in U\ \text{distinct}. \tag{102}
$$
In particular this counts each unordered endpoint pair once for its specified midpoint site. Both signs are essential in the identity. Reversal preserves the second difference. For $U=\{0,1,3\}$ and $p=2,a=1$, the distinguished site 0 with endpoints 1 and 3 has difference $+4$, and there is no difference $-4$. Reflection exchanges the two signs. At a putative N.12 failure with $e_p(B)=o(e)$, $P=o(m/L)$ and $|Z|=o(m/L)$ one must have $W(U)\ge(2-o(1))e$. More generally this same bound holds for the stated average at every fixed $k$. It follows that a single such $p,a$ and a deletion of this size with $W(U)\le(2-\delta)e$ for fixed $\delta>0$ would contradict failure. This is a relative bound, weaker than asking for a vanishing count. It gives no reason yet that one of these magnitudes is cheap.



#### T.3 · If one magnitude is cheap, every row must resist enlargement

Return to triples with $P=ap^2$ and $p$ odd. The next test uses (57) even if the slope is small. Let $U\subseteq B\cap[N-P]$, $P<N$, and write $U_i$ for its sites in residue $i$. Fix one residue $i$ and take **any**
$$
             A\subseteq U_i\cup(U_i+P).
$$
In the linear shift of T.1 use $c=-\ell i\bmod p$, with any nonzero $\ell$. Keep the other rows and use $A$ on row $i$. This is an actual set $Y$ in the interval, with
$$
 |Y|=|U|-|U_i|+|A|,\qquad
 e_3(Y)\le e_3(A)+3e_3(U)+2W(U). \tag{102a}
$$
Here $W(U)$ counts both signs as in (102). The estimate has no cost term from the other rows at magnitude $2P$.

**Proof.** Give each point of $A$ one of its possible sources, making an arbitrary choice at overlaps. All representatives on the special row are 0 or $p$ in units of $ap$, and every other row has its fixed representative between 1 and $p-1$. A cross progression has three distinct source residues. Its representative second difference is divisible by $p$ and belongs to $(-2p,2p)$ since the two extreme values would require all three sites in the special row. Thus its source second difference is $0$ or $\pm P$. An unordered endpoint pair with its distinguished middle site has at most two realizations, because at most one site is in row $i$. For zero difference the underlying triple is ordinary. The other internal rows together cost at most $e_3(U)$. This proves the estimate.

Suppose $p\le\sqrt D$, $|B\setminus U|\le m/(24p)$ and $W(U)=O(vm)$. For **every** $i$, if $|A|\ge |U_i|+m/(3p)$ then
$$
 \frac{e_3(A)}{vm}\ \ge\
 \frac{(1+1/(4p))^D}{D}-O(1)\ \longrightarrow\ \infty .
 \tag{102b}
$$
Indeed $|Y|\ge m+m/(4p)$. In (57), $z=Dd/m\le1$ and $z(1+1/(4pz))^D$ decreases on $(0,1]$ once $D-1\ge4p$. Subtract (102a) using $e\le vm/D$. The same proof works with $m/(3p)$ replaced by any fixed $\gamma m/p$ for $\gamma>0$ and loss $o(m/p)$, replacing $1/(4p)$ by $\gamma/(2p)$. In particular for loss $o(m/p)$ the maximum free size inside each of these unions is at most $|U_i|+o(m/p)$, uniformly in $i$. It suffices to exhibit **one** row violating this prediction to exclude that cheap magnitude. This condition is in addition to the slope test. It cannot supply the needed cheap magnitude.

**When the union has room.** For example let $a$ range from $A_0=\lfloor N^{1/2}\rfloor$ to $2A_0-1$. The boundary cost $P$ is $o(m/p)$. For any fixed source the possible partners at distance $ap^2$ on its right lie in a progression of length $A_0$. The argument of R.2 gives $O(C_v(A_0))$ partners. The mean number of pairs is $O(mC_v(A_0)/A_0)=o(m/p)$ for $p\le\sqrt D$. Thus for each such $p$, apart from $o(A_0)$ choices of $a$, even a largest retained row has room for the indicated enlargement in its union. This concerns the available number of sites. How many ordinary progressions an enlargement must carry is the issue.

**Limit of this construction.** Consider giving each residue zero, one or two representatives, with the two options separated by $P$ in actual displacement. Require every cross residue progression, for every choice of options, to have displacement second difference in $[-P,P]$. If $i$ and $j$ are distinct doubled residues, $2i-j$ must be absent. Otherwise the center $i$ and endpoint $j$ alone allow a range of width $3P$. Fixing one doubled $i$ thus forces at least as many missing residues as the number of other doubled residues. There are at most $p+1$ options in total. The construction above attains this at the level of representatives. This bound assumes the condition on every residue progression, including those with no actual sites realizing it.


### U. Compatibility across ordinary progressions

#### U.1 · All shifts are determined by one integer vector

For triples fix an odd prime $p$. Translate each residue $i$ by $pu_i$, with arbitrary integers $u_i$. For $1\le h\le(p-1)/2$ let $F_{i,h}(t;U)$ count the choices of $x,y,z\in U$ in residues $i-h,i,i+h$, respectively, with $x+z-2y=pt$. This fixes the endpoint order by residue, including when the endpoint in residue $i-h$ is the larger integer. A single shift tests the whole array at
$$
 t_{i,h}=2u_i-u_{i-h}-u_{i+h}
       =\sum_{|j|<h}(h-|j|)\,s_{i+j},\qquad s_i=2u_i-u_{i-1}-u_{i+1}.
 \tag{103}
$$
All indices are cyclic. The formula telescopes by taking successive differences. The exact range of $s$ is
$$
                 \sum_i s_i=0,\qquad \sum_{i=0}^{p-1} i s_i\equiv0\pmod p .
$$
Indeed $d_i=u_i-u_{i-1}$ satisfies $d_{i+1}=d_i-s_i$. The first condition closes this recurrence. Summing the resulting $d_i$ gives $p d_0-\sum_{j=0}^{p-2}(p-1-j)s_j$. The second condition is exactly what allows an integer $d_0$ making this zero. Integrate the differences, leaving one free translation.

Consequently for every $U=B\setminus Z$ and any such $s$, the full image has exactly
$$
 e_p(U)+\sum_{i,h}F_{i,h}(t_{i,h};U)
$$
triples. This includes every ordinary step. If $b$ sites must be clipped after a common translation, the sum is at least $e-e_p(U)-v(|Z|+b)$. The individual arguments of $F$ cannot be chosen separately, even where the old count vanishes.

**Finite failure of separate minimization.** At $N=17$, $p=7$ take $B=\{0,\ldots,6\}\cup\{11,\ldots,16\}$. It has 13 sites, 18 triples, none internal, and satisfies (57) for $D=2,v=36/5$. Indeed the exact minima by size from 9 to 17 are $2,4,8,12,18,26,36,48,64$, each at least $18(j-8)^2/25$. Smaller sizes have minimum zero. The tangent certifies optimality. Here $H=8\cdot6^8$ and the exponent prescribed in N.12 really is 2, with $C_v/r=(13-5/2)/8=21/16$. This tests the finite price, power and excess hypotheses only. The limit in N.12 and the B1 selection of lengths are separate. With each row staying inside $[17]$ and no further translation, only residue 3 can move, replacing 3 by 10. This loses one triple in class $(2,1)$ and introduces two in each of $(5,2),(6,3)$. Separate minima sum to 17, while the two feasible totals are 18 and 21. A common translation cannot lower the count to 17 while retaining all sites, by optimality.

#### U.2 · How many residue equations must change?

For any integer vector $u$ on the residues let
$$
 \delta=p^{-2}\#\{(i,h)\in(\mathbb Z/p)^2:2u_i\ne u_{i-h}+u_{i+h}\}.
$$
The test includes all $h$, even zero. Either $\delta\ge2/9$ or one value of $u$ occurs on at least $(1-3\delta/2)p$ residues.

**Proof.** For each fixed $t$ draw $x,y$ independently uniformly. The pairs $(x+t,y)$ and $(x,y+t)$ have the same midpoint, and each fails the equality for its midpoint with probability $\delta$, since 2 is invertible. Thus two independent samples of $u(x+t)-u(x)$ agree with probability at least $1-2\delta$. When $\delta<2/9$, this exceeds $5/9$. The largest atom $M$ is at least the agreement probability. For $1/2\le M\le2/3$ agreement is at most $M^2+(1-M)^2\le5/9$. So the modal increment $a_t$ occurs on more than two thirds of all inputs. For some $x$ both consecutive increments at step $t$ and the total increment at step $2t$ are modal, by the union bound. Hence $a_{2t}=2a_t$. Iteration in a finite set of integers forces every $a_t=0$.

Writing $M$ for the mass at zero for this $t$, disagreement is at least $2M(1-M)$, so $1-M\le3\delta/2$. Average over $t$. The probability that two independent sites have the same value of $u$ is at least $1-3\delta/2$. This bounds the largest atom of $u$ from below.

#### U.3 · A constraint from previously empty classes

At a putative N.12 failure one can test primes **larger than $\sqrt N$**. Put $R=\lfloor N^{3/4}\rfloor$. For all but a vanishing fraction of primes in $[R^{3/4},R]$, each of the $k$ positions of a uniform old edge has residue distribution within $o(1)$ of uniform in total variation, and $e_p=o(e)$. The errors are independent of any subsequent row shifts.

Here is a proof for this larger range, beyond the product restriction of Q.2. For a site law $\mu$ with maximum atom $O(L/m)$ let $f(t)=\sum_x\mu(x)\exp(2\pi ixt)$. Nonzero fractions $a/p$ in lowest terms for these primes are separated on the circle by $R^{-2}$. On each disjoint interval of length $R^{-2}$ about such a point, its $|f|^2$ is bounded by the interval mean plus the integral of $2|ff'|$. Summing, using Cauchy–Schwarz and integrating the exponentials, gives
$$
 \sum_{p}\sum_{a=1}^{p-1}|f(a/p)|^2
 \le (R^2+4\pi N)\sum_x\mu(x)^2=O((R^2+N)L/m).
$$
For each $p$ the inner sum is $p$ times the sum of squared deviations of the residue probabilities from $1/p$, at least four times squared total variation. There are $\gg R/\log R$ primes in this range. Indeed for $n=\lfloor R/2\rfloor$, the central binomial coefficient is at least $4^n/(2n+1)$, and each prime contributes a factor at most $2n$ by the factorial valuation formula (each prime power contributes at most one to the exponent). Remove at most $R^{3/4}$ small primes. The mean square error tends to zero since $m=N^{1-o(1)}$. Apply the estimate at each position as in Q.2 and use step divisibility for $e_p$.

Now let $\theta$ be the fraction of old edges whose **ordered** images under $x\mapsto x+p u_{x\bmod p}$ fail to be arithmetic progressions before clipping. For any such good prime, uniformly in $u$,
$$
                         \delta\ \ge\ \frac{2\theta}{3k}-o(1). \tag{104}
$$
For $\delta\ge2/9$ this is automatic. Otherwise an edge all of whose positions use the modal shift survives in order. Apply U.2 and the union bound on its $k$ positions. Allowing reversal or counting actual disappearing edges can only weaken this lower bound.

For triples there are at most $2e$ ordered residue tests occupied by old cross triples, and $e\le vm=N^{1+o(1)}=o(p^2)$. Thus an attempt to break a fixed fraction $\theta>0$ of the old triples necessarily changes the tested offset in at least $(\theta/9-o(1))p^2$ **formerly empty** classes $(i,h)$ of (103). If a repaired image has $O(e)$ triples, only $o(p^2)$ of these changed classes can actually contain a surviving new triple. This distinguishes changing an equation from creating a progression. The proof gives the first count alone. A successful shift has to keep almost all of those newly tested classes empty simultaneously.


### V. A separate necessary test at price one

This test looks for a counterexample to A1 at the opposite end of the price range. It requires no large supporting exponent. Write $r=r_k(N)$. Since $C_1(N)=r$, an optimizer with $s$ progressions has $r+s$ sites. Its progressions are vertex-disjoint. Otherwise one can hit two with a single site and all the rest with at most $s-2$ other sites, leaving more than $r$ free sites. There are therefore exactly $k^s$ free sets of size $r$ inside it, obtained by deleting one site from each progression.

For an exact converse construction start from any maximum free set. Add sites having just one completing progression each with the original set, requiring the original parts of those progressions to be disjoint. Also exclude **every** progression using two or more added sites. The result has exactly one edge per added site, so it is optimal at price one. Conversely all the preceding $k^s$ deletions lead back by this construction. Each outside site has at least one completion by maximality.

At the original price this gives
$$
                        C_H(N)\ge r+(1-1/H)s. \tag{105}
$$
A family with $s/r$ bounded away from zero would refute A1. An upper bound at price one would leave all higher-price optimizers to consider. No optimizer with $s>0$ here satisfies (57) with $D>1$, since $m-r=d=s$.

**Interval data for triples.** Using the free ranks in the earlier N checks, the enumeration through $N=128$ gives 42,558 pairs $(N,B)$ optimal at price one. Of these 38,281 have zero triples, 4,107 have one and 170 have two. The lengths with two are $8,23,70,78,79,80,81,83,90,91$. There are none with three or more in this range. This gives no asymptotic estimate.

* At length eight, $\{0,1,3,4,6,7\}$ has only $(0,3,6)$ and $(1,4,7)$. The free rank is four. This refutes a universal bound of one.
* Equal step is unnecessary. At length 70 the set $\{0,2,3,6,7,13,15,16,18,22,39,43,45,46,48,54,58,59,61,66,67,69\}$ has only $(0,3,6)$ and $(39,54,69)$. The rank is 20.
* Equality in the shift comparison can occur with a different image. For $N=8$, $B=\{0,1,2,5,7\}$, $p=5$, $a=1$ and centered representatives of $4i^2+2i$ in $[-2,2]$, the image is $\{0,2,5,6,7\}$. Both sets attain score four with one triple and no internal triple.

**Status before the price comparison in W.** The bound required in N.12 remains open. For triples, a direct sufficient test is a single height magnitude in (102) with its cost strictly below the threshold in T.2 after negligible deletions. T.3 shows why this requires attention to the progression structure inside *each* row. U.3 explains why experiments confined to classes occupied by old triples cannot certify the cost of the shifts. Neither the finite price-one enumeration nor consistency of the new necessary conditions establishes the missing asymptotic bound.


### W. The slope test at almost every integer height

#### W.1 · A version without a prime condition

This strengthens the sufficient test in T.2. Work with any fixed $k\ge3$ and a genuine optimizer at $1<v\le H^2$. Throughout this section set $L=\log H$, $A=\lfloor N/L^4\rfloor$. A height is an ordinary positive integer $t\le A$.

For a nonconstant binary word $\epsilon$ of length $k-1$, put $S_0=0$ and $S_j=\sum_{a<j}\epsilon_a$. Count the ordered tuples of distinct sites in $U$ of the form
$$
           x_j=x_0+jg+t S_j\qquad (0\le j<k),\qquad g\in\mathbb Z .
$$
Write $D_{\epsilon,t}(U)$ for the count. There is no residue restriction on $g$. Let $\pi_\epsilon$ be the probability of the carry pattern for two independent uniform **real** numbers $s,r$ in $[0,1)$, namely $\lfloor s+jr\rfloor=S_j$ at every $j$. The two constant patterns each have mass $1/(2(k-1))$, by integrating the triangle $s+(k-1)r<1$ and reflecting. Define
$$
 \alpha=1-\frac1{k-1},\qquad
 W_t(U)=\frac1\alpha\sum_{\epsilon\ {\rm nonconstant}}\pi_\epsilon D_{\epsilon,t}(U).
$$
For triples $W_t$ counts the unordered endpoint pairs with a distinguished third site $y$ and $|x+z-2y|=t$, all three sites distinct. The letter $W_t$ here has no connection to the price-selection weight in N.2.

Except for $o(A)$ heights, **simultaneously for all** $Z\subset B$,
$$
 \boxed{\displaystyle (\alpha-o(1))e
 \le v|Z|+\frac{\alpha+o(1)}2\, W_t(B\setminus Z)+o(vm/L).} \tag{106}
$$
In particular any failure sequence in N.12 must have $W_t(B\setminus Z)\ge(2-o(1))e$ at almost every height after any $o(m/L)$ deletions. It would suffice to beat this by a fixed relative margin on a positive fraction of heights, or on one height satisfying the explicit good-pair test in W.2. A single unspecified exceptional height does not suffice.

#### W.2 · Proof

**Scale and boundary.** For every fixed $b>0$ one has $m/N=o(L^{-b})$ at these prices. Here is the external input for general $k$. The [Leng–Sah–Sawhney bound](https://arxiv.org/abs/2402.17995) gives $r_j(n)/n\ll_j\exp(-(\log\log n)^{c_j})$ for fixed $j\ge5$ with $c_j>0$. Take $j=\max(5,k)$, since every $k$-free set is $j$-free. To pass from free sets to $B$, put $X=\lfloor H^4\rfloor$ and use primes in $[\sqrt X,X]$. By the prime count in U.3 and step divisibility, some prime has at most $O(e\log N/X)=o(m)$ internal progressions. Delete one site per such progression and apply the free bound in every residue. Their lengths are $\lfloor N/p\rfloor$ or $\lceil N/p\rceil$, with $\log\log(N/p)\sim\log\log N$. This proves the asserted rate since $L\asymp_k\log\log N$.

Discard the last $A$ sites. This loses $o(m/L^2)$ sites of $B$. Indeed if their count is $b_0$, their score is at least $(1-1/k)b_0$ by the degree bound. Copy that interval, preserving all ordinary progressions by affine maps, into $s_Q$ residue classes with $Q=\lfloor N/A\rfloor$ as in Q.1. The copies fit because $QA\le N$. Thus $s_Q(1-1/k)b_0\le C$ and $s_Q\ge L^{4-o(1)}$.

**Good heights.** Mark each source site in a distinct pair at difference $h$ with $t/\gcd(t,h)\le L^2$. A height is good here if at most $m/L^2$ sites are marked. All but $o(A)$ heights are good. For $t\ge A/L$, each such pair gives $t\mid bh$ for some $1\le b\le L^2$. For each $b$ the positive quotient $b|h|/t$ has at most $bNL/A$ choices and determines $t$. The total number of incidences between marked sites and these heights is $O(m^2 NL^5/A)$. Dividing by $A$ gives $O(m(m/N)L^{13})=o(m/L^2)$. The omitted initial heights also number $o(A)$. This test involves only the original $B$ and precedes all choices of $Z$.

**Carry law.** At a good height, remove the marked sites, the boundary and $Z$ to obtain $U$. Choose $c$ uniform modulo $t$ and $u$ independently uniform among its units. Use
$$
             \psi(x)=x+[(u-1)x+c]_t .
$$
The target residues are $ux+c$ modulo $t$, so the map is injective and every target progression has source gaps constant modulo $t$. It stays in the interval on $U$. In a prescribed tuple the initial shift divided by $t$ is uniform on the grid of mesh $1/t$ and independent of $u$. The normalized increment is $r=[(u-1)h]_t/t$ for first gap $h$. Put $b=t/\gcd(t,h)>L^2$. Then $r$ is a translate, modulo one, of the uniform law on reduced fractions with denominator $b$. Indeed reduction of units onto any divisor is surjective with equal fibers by prime-power lifting and the Chinese remainder theorem. Multiplication by $h/\gcd(t,h)$ permutes the units of $b$.

For a fixed pattern the conditional probability at $r$ is exactly
$$
 F_\epsilon(r)=\left(1-\max_j(jr-S_j)+\min_j(jr-S_j)\right)_+ .
$$
The allowed interval of initial phases is half open with both endpoints on the grid if nonempty. This continuous piecewise linear function has bounded variation $O_k(1)$. Its mean on any translated grid of size $d$ differs from its integral by $O_k(1/d)$, by integrating the variation on each grid cell, allowing one jump at the origin. Inclusion-exclusion on the prime divisors of $b$ gives error $O_k(2^{\omega(b)}/\varphi(b))=O_k(b^{-1/2})$, where $\omega$ counts distinct prime divisors and $\varphi$ counts units. Indeed each divisor term in the unnormalized sum contributes $O_k(1)$ error. For a prime power $p^a$ with $p\ge7$ one has $2\sqrt{p^a}\le\varphi(p^a)$, and the factors at 2, 3 and 5 are bounded. This proves uniform convergence to $\pi_\epsilon$. A pattern of zero limiting mass has $F_\epsilon$ identically zero. For the finitely many other patterns the errors can therefore be taken relative.

Now apply the two-gap argument of (100). Old tuples survive with probability $1-\alpha+O_k(1/L)$. A nonconstant pattern gives a target progression precisely when its gaps are as prescribed and the carries agree. A zero target step is excluded by injectivity. Divide by two for orientation. Thus
$$
 e-v(|Z|+o(m/L))\ \le\ \mathbb E e_k(\psi(U))
 \ \le\ (1-\alpha+O_k(1/L))e+
                (\alpha+O_k(1/L))W_t(B\setminus Z)/2 .
$$
This proves (106). For $t=6$ the unrestricted choice $u=2,c=4$ sends $(0,1,2)$ to $(4,6,2)$. These are three distinct sites, but in increasing target order the source has second difference 3. Restricting to units is necessary for this argument even if accidental collisions are separately deleted.

#### W.3 · Discarding old pairs and packing new words

Fix before choosing the height any list of at most $C_1 e$ forbidden unordered site pairs, for constant $C_1$. At almost every height, (106) remains valid when all tuples touching a forbidden pair are omitted from $W_t$, with an extra $o(e)$ absorbed on the left. In particular take all pairs on ordinary progressions of $B$.

Indeed fix two positions and their sites, and a nonconstant pattern. The points $(j,S_j)$ are not collinear. Some third position lies off the line through those two points. Its site determines $x_0,g,t$ uniquely by a nonsingular three-by-three linear system. Thus a fixed pair is used in at most $O_k(m)$ words **summed over all heights**. The average number removed is $O_k(C_1em/A)=o(e)$ by W.2. The exceptional heights may depend on this list. The bound holds for all subsequent deletions since their words form a subset.

For example on a failure sequence take a maximal family of the surviving positive-weight ordered words with degree cap $\lceil v\rceil$, of size $s$. Use its saturated sites as $Z$. Then $v|Z|\le ks$, and all avoiding words are selected, so their weighted count is at most $s$. Consequently
$$
                  s\ge\left(\frac{\alpha}{k+\alpha/2}-o(1)\right)e .
                  \tag{107}
$$
Words for distinct heights are distinct because their gap range determines the height. This gives a necessary condition using the original degree scale, one positive magnitude at a time, excluding every ordinary pair. It does not show that the packed words can be made scarce. A proof using W.3 must find cheap heights outside the additional exceptional set, for instance on a fixed positive fraction of the range.


#### W.4 · Credit the ordinary progressions destroyed by the repair

For repairs that destroy old progressions there is a useful alternative at the actual supporting price. It improves the packing estimate. For zero deletions (106) retains the better coefficient on the signed count. Put $q=k-1$, $J=D-1$ and
$$
 \Lambda_D=J(1-q^{-1/J})\longrightarrow\log q,\qquad
 \Delta_v(Z)=v|Z|-\big(e-e_k(B\setminus Z)\big)\ge0 .
$$
The second expression is the exact loss of score multiplied by $v$. Let $W_t^*$ omit all words using any pair from an ordinary progression of $B$, as in W.3. At the hypotheses of N.12, for all but $o(A)$ heights and for **every** deletion $Z$,
$$
 \boxed{\displaystyle
  (\log(k-1)-o(1))e\le
       \Delta_v(Z)+\frac{k-2}{2} W_t^*(B\setminus Z)+o(vm/L).} \tag{108}
$$
For the version with no forbidden pairs one may take every good height of W.2. The error terms are uniform over the deletions.

**Proof.** Compare the new image at $v/q$, the price that cancels its expected surviving ordinary contribution. Formula (56), which follows from (57) alone by N.2, gives $C_{v/q}(N)\le C_v(N)-\Lambda_D d$. The parameters $q$ and $J$ here refer to this price comparison, independently of the shift parameters in R. Applying it to the image of W.2 gives
$$
 (1+\Lambda_D)e\le v|Z|+q\,\mathbb E e_k(\psi(U))+o(vm/L).
$$
Keep the old count **after** deleting $Z$ in the upper estimate of W.2. Since $q(1-\alpha)=1$, the right side is bounded by
$$
 v|Z|+e_k(B\setminus Z)+\left(\frac{k-2}{2}+O_k(1/L)\right)
 W_t^*(B\setminus Z)+o(e)+o(vm/L).
$$
The words excluded by W.3 account for $o(e)$. Subtract $e$ and divide by $1+O_k(1/L)$ chosen at least one to absorb the coefficient error. The deletion loss is nonnegative, so its coefficient may be enlarged to one. This proves (108).

For triples, a putative failure thus requires
$$
 v|Z|-\#\{\text{ordinary triples hit by }Z\}
      +\tfrac12 W_t^*(B\setminus Z)\ \ge\ (\log 2-o(1))e .
$$
This only counts signed triples using **no** old pair. For example a deletion hitting all such signed triples must lose at least $(\log2-o(1))e$ in multiplied score, even if it also hits many old triples. This goes beyond a lower bound on the number of deleted sites.

For the packing in W.3, split the $s$ chosen words into $s_1$ meeting a saturated site and $s_0$ avoiding all of them. With the saturated sites as $Z$, $v|Z|\le k s_1$ and $W_t^*(B\setminus Z)\le s_0$. So on a failure sequence (107) improves to
$$
             s\ge\left(\frac{\log(k-1)}{k}-o(1)\right)e .
             \tag{109}
$$
The pair exclusion and the quantifier over all heights outside the exceptional set are unchanged.

**What remains.** To exclude the N.12 failure it suffices, on a fixed positive fraction of heights, to find one deletion per height with the two costs on the right of (108) summing to at most $(\log(k-1)-\eta)e$ for fixed $\eta>0$. The deletion can depend on the height. There is no proof of this upper bound here. Further lower bounds on unrestricted signed counts do not resolve it.


#### W.5 · One optimizer can mislead a search for cheap repairs

At $N=23$, $k=3$, $v=8/3$, the exact rank is nine. The seven optimizers each have $m=12$, $e=4$, score $21/2$, and four disjoint ordinary triples. All satisfy the prescribed $D=2$ inequality $9e_3(Y)\ge4(|Y|-9)_+^2$. The minimum counts by size 10 through 23 are
$$
                  1,2,4,8,12,17,23,31,40,51,64,81,100,121 .
$$
Consider the finite objective $M_t(B)=\min_{Z\subseteq B}\{\Delta_v(Z)+W_t^*(B\setminus Z)/2\}$ without asserting any asymptotic error estimate at this length.

* For $B=\{0,1,3,4,6,7,15,16,17,20,21,22\}$, every $5\le t\le22$ has $M_t(B)\ge3>4\log 2$. There are at least six counted signed triples, and at least three remain on deleting any one site. Two or more deletions cost at least $2(8/3-1)>3$ in $\Delta_v$ alone. These counts follow by running through endpoint pairs $x<z$ and testing $(x+z\pm t)/2$ for membership and the old-pair exclusion.
* For $B'=\{0,1,3,4,9,10,12,13,18,19,21,22\}$, every positive multiple of three has $M_t(B')=0$. The set occupies only residues 0 and 1 modulo 3, so a triple at such a height stays in one residue. In either residue its three sites must include two from one of the two ordinary triples in that residue. They give a forbidden pair. The same reasoning applies to three other optimizers at this price.
* Even choosing the optimizer after the height does not always work. Exactly $t=5,7,8,10,11,19,20,22$ in the tested range $1\le t\le22$ have $M_t\ge3$ on all seven. This was checked over all $2^{12}$ deletions on every optimizer and height. The first counterexample concerns a finite extension of the proposed upper bound. The zero-cost case illustrates why (108) needs its scale and exceptional set.

A four-term example rules out a universal finite cheap-height bound even with a **unique** optimizer and $e=1$. At $k=4,N=17,v=2$ the unique optimizer is
$$
                  B=\{0,1,2,4,5,7,9,11,12,14,15,16\}.
$$
Its sole ordinary edge is $(5,7,9,11)$, the score is $23/2$ and $e_4(Y)\ge(|Y|-11)_+^2$ for every $Y$, giving (57) for $D=2$. For $t=1,\ldots,16$ the respective minima of $\Delta_v+W_t^*$ are
$$
 3,\ 7/2,\ 3,\ 7/2,\ 17/4,\ 4,\ 11/4,\ 7/2,\ 4,\ 2,\ 2,\ 11/4,\ 4,\ 2,\ 1,\ 15/4.
$$
Only $t=15$ beats $\log 3$. To check this, enumerate ordered quadruples avoiding old pairs with gaps taking two values differing by $t$. The weight per order is $1/4$ when the first and third gaps agree and $1/8$ otherwise, by integrating the six nonconstant patterns. Outside $t=15$, the undeleted weight is at least two, and it is at least $3/2$ after removing a single site of the old edge, which costs one. All other nonempty deletions cost at least two in $\Delta_v$ alone. At $t=5$ there are eleven distinct supports of total weight five before deletion. The displayed minima use all $2^{12}$ deletions at every height. These computations do not control the asymptotic exceptional set.

### X. Selecting lengths that resist concentration in residue classes

#### X.1 · A reduction for the N.12 strategy

The second example in W.5 uses the few residues sufficient to isolate independent rows. In the asymptotic problem a further selection can exclude this explanation, even after deletions of small score cost. This selection starts from a fixed A1 failure and can change the interval. It need not keep the B1 density inequalities. As in O.1, the uniform N.12 route to A1 does not require those inequalities.

Fix $0<\sigma\le1$ and $K>0$. From any unbounded A1 failure by a fixed margin one can select an unbounded sequence of lengths $n$, prices and genuine optimizers satisfying the fixed excess, power and price requirements of N.12 with
$$
       \frac{d}{m}\gg\frac{1}{L},\qquad L=\log H(n).
$$
Moreover set $a=8\sigma/9$. Simultaneously for every $2\le p\le \exp(K L^\sigma)$, write $n'=\lfloor n/p\rfloor$ and
$$
     R_p=\min\left(\frac{r_k(n)}{r_k(n')},\sqrt{p\,s_p}\right)
$$
with the cyclic triple-free size $s_p$ of Q.1. Then $R_p\ge s_p$ and for a fixed $c>0$,
$$
                  R_p C_v(n')\le(1-cL^{-a})C_v(n). \tag{110}
$$
The first assertion about $R_p$ follows by copying a free set of length $n'$ into $s_p$ residue classes. Primality is unnecessary.

#### X.2 · Proof by repeated selection at one reference price scale

Let the original failure be at $N_0$, $H_0=H(N_0)$, $L_0=\log H_0$. Freeze the weight $W$ of N.2 with these reference parameters, its fixed margin $\delta$ and $J=\lfloor\sqrt{L_0}/\log L_0\rfloor$. For all candidate lengths define
$$
       G(n)=\sup_{t>0} C_t(n)/W(t).
$$
There is a fixed $\gamma>0$ with $G(N_0)\ge(1+\gamma)r_k(N_0)$ by using $t=H_0$. For $P\le n$ the same residue copying gives $G(n)\ge s_P G(\lfloor n/P\rfloor)$.

Set $\epsilon=c_0 L_0^{-a}$ with $c_0>0$ sufficiently small. At a current $n$, if there is a modulus $p\le\min(n,\exp(K L_0^\sigma))$, $p\ge2$, with
$$
              R_p G(\lfloor n/p\rfloor)\ge (1-\epsilon)G(n),
$$
pass to that shorter length. The ratio $G/r_k$ loses at most a factor $1-\epsilon$ per step since $R_p\le r_k(n)/r_k(n')$. More precisely the new ratio is at least $1-\epsilon$ times the previous one.

Here is a bound on the number of steps that does **not** assume any regularity of the ranks. After $T$ steps write $P=\prod_j p_j$, with the corresponding $R_{p_j}$ evaluated at each preceding length. The final length is exactly $\lfloor N_0/P\rfloor$. Comparing with copying at the product modulus gives
$$
     s_P\le(1-\epsilon)^{-T}\prod_j R_{p_j}
            \le(1-\epsilon)^{-T}\prod_j\sqrt{p_j s_{p_j}}. \tag{111}
$$
By Q.1, $s_P\ge P\exp(-C\sqrt{\log P})$ for $P\ge2$. By the [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353), $s_p\le p\exp(-b(\log p)^{1/9})$ for a fixed $b>0$. A cyclic triple-free set is free on its integer representatives, and $s_p<p$ handles bounded $p$. Taking logs in (111) gives
$$
 \tfrac b2 \sum_j(\log p_j)^{1/9}\le C\sqrt{\log P}+2\epsilon T .
$$
Absorb the last term for large $N_0$ using $\log p_j\ge\log 2$. Each summand is at least $\log p_j/(K L_0^\sigma)^{8/9}$. It follows successively that $\sqrt{\log P}=O_K(L_0^a)$ and $T=O_K(L_0^a)$. The constants here are independent of $0<c_0\le1$.

Thus $H(n)/H_0\to1$ and $L/L_0\to1$. Taking $c_0$ small enough in terms of $\gamma$ and the step bound leaves a fixed excess in $G(n)/r_k(n)$. At the terminal length choose any price $v$ attaining the supremum. Existence and $v>1$ follow as in N.2 since the limit at zero is $r_k(n)$ and the limit at infinity is zero. Comparing with $H_0$ and applying (54) gives $v\le H_0\exp(O_\delta(J^2))\le H(n)^{1+o(1)}$. The derivative argument (55) and the tangent (56) use this same frozen weight and give the claimed slope and (57) with exponent $J+1$. The exponent prescribed at $n$ can only be smaller for large $n$. For fixed real $x$, $(1+x/D)_+^D$ increases weakly with $D$ by concavity of the logarithm, so the smaller exponent is valid. Finally $C_v(n')\le W(v)G(n')$, with equality for the corresponding comparison at $n$. Termination proves (110), decreasing $c$ if necessary.

**Why selection is needed.** At $n=24,k=3,v=20/3$, take
$B=\{0,1,2,3,5,6,7,8,15,16,17,18,20,21,22,23\}$.
It has $m=16,e=20$ and $d=3$. Direct enumeration gives $9e_3(Y)\ge5(|Y|-10)_+^2$ for every $Y$, precisely (57) at the prescribed $D=2$. It gives $C_v(24)=13$, $C_v(8)=31/5$ and ranks 10 and 4. At $p=3$, $s_p=2$ and $R_p=\sqrt6$, so $R_p C_v(8)>13$, even though 3 divides 24. Thus the finite power and excess hypotheses alone do not imply the proposed gap at an arbitrary length. This is not an asymptotic counterexample.

#### X.3 · Consequence for the actual repairs

Let $U=B\setminus Z$. The score of $U$ is $C_v(n)-\Delta_v(Z)/v$. For any choice of at most $\lfloor R_p\rfloor$ residue classes, sum their individual scores and bound the remaining contribution by the number of sites outside them. Each chosen class has score at most $C_v(n')+1$ by dropping its possible last site. Hence
$$
 \#\{\text{sites of }U\text{ outside the chosen classes}\}
 \ \ge\ c L^{-a} C_v(n)-\Delta_v(Z)/v-p . \tag{112}
$$
The same proof works with any competitor whose score is within $\Delta_v(Z)/v$ of optimum. This is a bound on actual sites, even when deletions have removed many old edges.

For example take $\sigma=1/2$, so $a=4/9$. Every candidate repair in W.4 with $\Delta_v(Z)=O(e)$ satisfies $\Delta_v(Z)/v=O(m/D)=o(m/L^{4/9})$ and $p=o(m/L^{4/9})$. Thus **every** such repair retains $\gg m/L^{4/9}$ sites outside any $s_p$ residue classes simultaneously for every $p\le\exp(K\sqrt L)$. In particular it cannot use the two-residue mechanism of W.5 at $p=3$. The case $\sigma=1$ covers every fixed power of $\log n$ if $K$ is chosen accordingly, with the smaller guarantee $L^{-8/9}$ and the explicit loss in (112). These are separate choices of sequence.

**Stopping point.** The selected optimizers resist this form of concentration. That alone gives no upper bound on the simultaneous ordinary and signed counts in (108). To use this reduction one may work solely on the X.1 sequences, with the same $B$ in (108) and (112). The missing implication is still to obtain the strict cost saving in W.4 or to rule out these sequences by another argument.


### Y. Lowering the height range to the price scale

**Guide.** Y.1 and Y.2 give the first reduction. Y.3 and Y.4 treat primes. Y.5 removes the logarithmic loss in the first reduction. The test on any arithmetic progression of heights in Y.6 uses Y.1, Y.2 and Y.5. Only its prime variant uses Y.4.

#### Y.1 · A local test for a positive fraction of integers

For (108) at the selected failure it suffices to look at heights as small as $H(N)^{1+o(1)}$. Here is a version for every fixed $k\ge3$. Use the hypotheses of N.12 and let $T$ be an integer satisfying
$$
 (\log N)^2\le T\le(\log N)^{C_0},\qquad v\log T=o(T)
$$
for some fixed $C_0$. Let $\mathcal H_T$ consist of $1\le t\le T$ having a prime divisor $p\in[T^{2/3},T^{3/4}]$. Then $\#\mathcal H_T\gg T$ and **(108) holds outside $o(T)$ members of $\mathcal H_T$**, uniformly over the deletions. Thus (109) holds there on a putative failure. One can take $T=\lceil H(N)^{1+o(1)}\rceil$ on the sequences of X, for example $T=\lceil(H(N)+v)L^3\rceil$. At the broader prices $v\le H(N)^2$ the same choice is still polylogarithmic.

**Why there are enough heights.** A height in this range cannot have two such prime divisors. Write $Y=T^{2/3}$ and $X=T^{3/4}$. The sum of $1/p$ over $Y<p\le X$ is bounded below by the integral of $(\pi(z)-\pi(Y))/z^2$ from $Y$ to $X$, where $\pi$ counts primes. On $T^{7/10}\le z\le X$, U.3 gives $\pi(z)-\pi(Y)\gg z/\log z$ using the trivial $\pi(Y)\le Y$. The integral over this interval is bounded below by a positive constant. Counting multiples loses at most $X$ to rounding. Also $\sum_p e_p\le e\log N/\log Y$, so the primes with $e_p>e/L$ account for at most $T L\log N/(Y\log Y)=o(T)$ heights.

**An exact map for each remaining height.** Write $t=ap$. On $B\setminus Z$ use
$$
          x\longmapsto x+a[\ell x+c]_p,
          \qquad 1+a\ell\not\equiv0\pmod p.                    \tag{113}
$$
Here $c$ is uniform, and $\ell$ is independently uniform subject to the displayed restriction. The map on residues has nonzero slope. Sites in the last $T$ places can be dropped in advance at cost $T=o(m/L)$, since $m=N^{1-o(1)}$. A source step divisible by $p$ is unchanged. All other target progressions pull back to gaps constant modulo $p$. Their normalized initial phase is uniform on the grid of mesh $1/p$, and the normalized increment is uniform on that grid with just one value missing. For nonzero gap residue, integrating the same $F_\epsilon$ as in W.2 therefore gives probabilities $\pi_\epsilon+O_k(1/p)$, with impossible patterns still absent. The gap range of a new word is exactly $ap=t$. The unaffected internal count is at most $e/L$, so the calculation of W.4 applies with an extra $o(e)$ error.

#### Y.2 · Why discarding the ordinary pairs still works here

The bound $O_k(m)$ per pair in W.3 is too expensive at these heights. Instead the stronger bound over $1\le t\le T$ is
$$
 \#\{\text{nonconstant words using one prescribed pair}\}
             \ \le\ O_k(C_v(T))=o(T).                         \tag{114}
$$
Here the sites come from the original optimizer $B$, and the count includes all the patterns of W.1.

Fix positions $i<j$ of a pair with values $x_i,x_j$ and a pattern. Choose a third position $l$ off their line in the diagram $(j,S_j)$ as in W.3. Then
$$
 (j-i)x_l=(j-i)x_i+(l-i)(x_j-x_i)
       +t\big[(j-i)(S_l-S_i)-(l-i)(S_j-S_i)\big].
$$
The coefficient of $t$ is nonzero. Integral possibilities for $x_l$ thus lie in an arithmetic progression with at most $T$ terms, since the possible $t$ satisfy one linear congruence. Each such value fixes the word. Intersect this progression with $B$ and pull back to $[T]$. The degree bound inside $B$ shows its size is at most $k C_v(T)/(k-1)$. This proves the first inequality, including both possible assignments of the fixed pair.

For the second, put $R=\lfloor\sqrt{Tv\log T}\rfloor$ and consider a fresh optimizer at length $T$ and the **same** price. It has at most $vT/k$ ordinary progressions. Averaging their step divisors over primes $\sqrt R\le q\le R$ as in W.2 leaves a prime with $O(vT\log T/R)=o(T)$ internal progressions. Delete one site per internal edge. The remaining rows are free of lengths at least $\lfloor T/R\rfloor\to\infty$, hence total size $o(T)$ by the vanishing of the free density. This comparison takes place only in the proof of the uniform upper bound on $C_v(T)$.

Summing (114) over the $O_k(e)$ old pairs gives $o(Te)$ words in total. Outside $o(T)$ heights their omission therefore costs $o(e)$, uniformly in the subsequent repairs. This completes the proof of Y.1. The full height family in W.1 and the shorter family here have **different** exceptional sets.

#### Y.3 · For triples even the prime heights suffice

Take $T=\lceil(H(N)+v)\exp(\sqrt L)\rceil$. For triples (108) holds for all but $o(T/\log T)$ primes in $[\sqrt T,T]$. There are $\gg T/\log T$ such primes by U.3. In (113) use $a=1$, $p=t$. Step divisibility excludes at most $L\log N/\log(\sqrt T)=o(T/\log T)$ primes with $e_p>e/L$. To control the old pairs over this thinner list, (114) can be improved to $o(T/\log T)$ per pair. Indeed in its last argument use $R=\lceil v(\log T)^4\rceil$. The internal deletion costs $O(T/(\log T)^3)$, and $\log(T/R)\gg\sqrt L$ since $\log T\asymp L$. The [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353) on the free rows gives total size at most $T\exp(-c L^{1/18})=o(T/\log T)$ for a suitable $c>0$.

**Remaining test.** On the triple sequences from X.1, one can now focus on primes of this smaller scale. To contradict the slope lower bound, it suffices to beat the threshold in (108) by a fixed relative margin on $\gg T/\log T$ of those primes. Count both signs, credit old triples hit just once, and omit any signed triple using an old pair. Section X still constrains the very same repaired sets at small moduli. No bound here ensures the existence of even one qualifying repair among the good primes.


#### Y.4 · Prime heights for every fixed length

A relative counting argument gives a shorter prime test for all fixed $k$. Suppose $(\log N)^3\le T\le(\log N)^{C_0}$ and
$$
                 v(\log T)^{k-1}=o(T).
$$
Then (108) holds for all but $o(T/\log T)$ of the primes in $[T/2,T]$. In particular take
$$
                 T=\left\lceil\max(H(N),v L^k)\right\rceil .        \tag{115}
$$
This is $H(N)^{1+o(1)}$ on the X.1 sequences. It equals $H(N)$ when $vL^k\le H(N)$. The required upper bound on the price does not guarantee this last inequality.

**Counting input and its scope.** For fixed $\eta>0$, a subset of the primes in $[T/2,T]$ of size at least $\eta T/\log T$ contains
$\gg_{\eta,k} T^2/(M^2(\log T)^k)$ increasing $k$-term progressions for a sufficiently slowly growing primorial $M$. We include the deduction since qualitative existence of a progression is insufficient. Use the relative Szemerédi theorem and prime majorant in [Conlon–Fox–Zhao, Theorem 4.3, Proposition 8.1 and footnote 9](https://arxiv.org/pdf/1403.2957#page=17), with the reduced-residue modification also described in [Green–Tao, final remarks](https://arxiv.org/pdf/math/0404188#page=49).

Choose $M$ as a product of the primes up to a cutoff tending to infinity sufficiently slowly that $M^2v(\log T)^{k-1}=o(T)$ and $M\le\log T$. Choose $n=T/M+O_k(1)$ coprime to $(k-1)!$. After discarding $O_k(M)$ boundary sites there is a reduced class $b$ with $\gg\eta T/(\varphi(M)\log T)$ of the chosen primes of the form $Mz+b$, $n/2\le z<n$. On these $z$ alone put weight $c_k(\varphi(M)/M)\log(Mz+b)$, zero elsewhere. Its mean on the cyclic group of order $n$ is bounded below by a positive constant depending only on $\eta,k$.

The majorant in Proposition 8.1 is stated for class 1. The use for class $b$ relies on the modification in footnote 9. In the linear forms estimate for the sieve weights, primes dividing $M$ divide none of $M\psi_i+b$. For primes above the cutoff, each linear constraint has probability $1/p$ and each pair has probability $1/p^2$ because the fixed forms are pairwise linearly independent modulo all sufficiently large primes. Higher intersections are bounded by the same pair probability. These estimates and the box boundary error are uniform in the reduced class, so the same majorization applies with $c_k$ sufficiently small.

The relative theorem bounds the normalized mean of the $k$-fold product along progressions below by a positive constant. Zero steps contribute $O_k((\log T)^k/n)=o(1)$. Every remaining product is $O_k((\log T)^k)$, and the half-interval support makes the cyclic progression ordinary by taking the common signed representative of its gaps. Accounting for reversal gives the asserted count, since $n\asymp T/M$. This argument invokes the published relative theorem and sieve majorant. It is independent of the finite AnTT checks.

**Application.** For fixed positions, pattern and two source sites in (114), the third coordinate is a nonconstant affine rational function of the height. If at least $\eta T/\log T$ distinct prime heights worked, they would contain $\gg_{\eta,k}T^2/(M^2(\log T)^k)$ progressions. The affine map injects the progressions of prime heights into the ordinary progressions of the corresponding third sites of $B$, reversing the order for a negative slope. Yet these sites number $O(T/\log T)$ by the prime number theorem, and together support $O(vT/\log T)$ progressions by the degree cap. This contradicts $M^2v(\log T)^{k-1}=o(T)$. Applying the argument on a subsequence if necessary gives the **uniform** per-pair bound $o(T/\log T)$. Summing over the original pairs and repeating (113) for $a=1$ proves the claim, since at most $O(L\log N/\log T)=o(T/\log T)$ primes have $e_p>e/L$.

**Current target.** On the lengths of X.1, an upper bound below $(\log(k-1)-\eta)e$ for the combined repair cost on $\gg T/\log T$ primes of (115) would rule out the selected failure. The two terms must use one deletion on the same optimizer at the original price. No argument yet gives such repairs. The reductions and finite examples leave N.12, A1 and the requested asymptotic formula open.


#### Y.5 · A finite bound using progressions throughout a short interval

There is a way to remove the logarithm in the condition $v\log T=o(T)$ of Y.1. It will also let us put the heights on a sparse arithmetic progression. For $h\ge k$, define
$$
 S_k(h)=\sum_{b=1}^{\lfloor(h-1)/(k-1)\rfloor}(h-(k-1)b).
$$
For any two positive prices $v,w$ and any positive integer $R$ with $v S_k(h)\le w hR$,
$$
 \boxed{\displaystyle C_v(T)\le
   \frac{C_w(h)}h\left(T+\frac{(h-1)(R+1)}2\right).}             \tag{116}
$$
For each $1\le f\le R$ take all $h$-term windows $a+f[0,h-1]$ with $-(h-1)f\le a<T$. Use integer points and allow the window to extend beyond the interval, counting those places as absent. Sum the score at $w$ of the occupied indices of each window, for one optimizer of size $m_T$ with $e_T$ edges at price $v$ on $[0,T-1]$.

Each occupied site is counted $hR$ times. An ordinary edge of step $d$ can occur with index increment $b$ only at $f=d/b$, and at most $h-(k-1)b$ starting indices work. Thus the summed number of edges is at most $S_k(h)e_T$, even for very divisible steps. The summed score is at least $hR(m_T-e_T/v)$. The number of windows is $RT+(h-1)R(R+1)/2$. Bounding each score by $C_w(h)$ proves (116).

The correction in (116) cannot simply be dropped. At $k=h=v=3$, $R=w=1$, $T=4$, the condition holds with equality. Yet $C_3(4)=10/3>8/3=4 C_1(3)/3$. Taking the whole interval gives the first score and a proper subset has size at most three.

Set $w=1$ so $C_w(h)=r_k(h)$, and $R=\lceil vS_k(h)/h\rceil$. Whenever $v=o(T)$, take $h\to\infty$ slowly enough that $vh^2=o(T)$, using $v>1$. Then $C_v(T)=o(T)$ by the vanishing free density used in W.2. All of Y.1 and (114) therefore hold under the weaker condition $v=o(T)$. The estimate is uniform over translated or dilated copies of a $T$-term progression, since restriction to its indices preserves ordinary edges.

#### Y.6 · Every sufficiently long progression of heights

Write $A=\lfloor N/L^4\rfloor$ as in W. Take **any**
$$
 {\cal G}=\{c+sj:0\le j<T\}\subset[1,A],\qquad
 s\ge1,\quad (\log N)^3\le T\le A,\quad v=o(T).                   \tag{117}
$$
Here $c,s$ are integers. At least $\rho_0 T$ members of **each** such grid satisfy (108) for **all** deletions, with $\rho_0>0$ fixed and the error uniform over $c,s$. In particular the grid can be chosen after seeing the optimizer. The bound on the number of heights in W.4 by itself gives no such conclusion on a very sparse grid.

**Finding a useful prime divisor.** Let $Y=T^{2/5}$ and $X=T^{9/20}$. From the primes in $[Y,X]$ remove those dividing $s$ and those with $e_p>e/L$. Here $e_p$ counts old progressions with step divisible by $p$. At most $(1+L)\log N/\log Y$ primes are removed by summing log divisors. Their reciprocal sum is $o(1)$, uniformly by the lower bound on $T$. As in Y.1, integrating from $T^{17/40}$ to $X$ gives a positive constant lower bound on the initial reciprocal sum. Select from the remaining primes a sublist of size $P$ with reciprocal sum in $[\rho,2\rho]$ for a small fixed $0<\rho\le1/4$. The individual terms are $o(1)$.

Let $z_j$ count the selected primes dividing $c+sj$. Each divisibility condition selects a single index class modulo its prime. Each pair selects one class modulo the product. Thus
$$
 \sum_j z_j\ge \rho T-P,\qquad
 \sum_j z_j(z_j-1)\le 4\rho^2 T+P^2.
$$
Using $2{\bf1}_{z>0}\ge2z-z(z-1)$, at least $(\rho-2\rho^2)T-P-P^2/2$ indices qualify. This is $\gg T$ since $P\le X$. The exclusion of divisors of $s$ matters. For example $1+11\cdot13\cdot17j$ is never divisible by any of those three primes.

**Using the divisor.** For each qualifying height $t$ choose one such $p$ and take $a=t/p$ in (113). The proof allows $p\mid a$, in which case no multiplier is excluded. The shift is at most $t\le A$, so the boundary costs $o(m/L)$ by W.2. The old count at step divisible by $p$ is at most $e/L$. The carry estimates are uniform as $p\ge Y$. This gives the comparison before discarding pairs.

**Discarding old pairs.** Substitute $t=c+sj$ in the third-site identity in Y.2, using $j$ here for the grid index. The resulting affine map has nonzero slope. Its integral values again form a progression of at most $T$ terms. The degree bound inside $B$ and (116) give $O_k(C_v(T))=o(T)$ possible completions per forbidden pair over this grid. Hence $o(T)$ indices suffice to discard the exceptional contributions, uniformly over subsequent deletions. This proves the assertion, for instance with $\rho_0=\rho/4$. More generally one may prescribe any list of $O_k(e)$ forbidden pairs for the grid before choosing the height. There is no assertion of a common exceptional set for all such lists.

**A shorter grid for a fixed saving.** On a failure sequence, fix $0<\eta<\log(k-1)$. There is a constant $K_\eta$ depending also on $k$ such that if
$$
                T\ge \max\{(\log N)^3,K_\eta v\},                 \tag{118}
$$
a fixed fraction of every grid in $[1,A]$ still has combined cost at least $(\log(k-1)-\eta/2)e$ for all deletions. Indeed take a small $\xi>0$, choose $h$ with $r_k(h)/h<\xi/2$, then take $K_\eta$ large enough that (116) gives $C_v(T)/T<\xi$ using the choices of Y.5. The sum of the discarded weights over the grid is $O_k(\xi eT)$. At most $O_k(\xi T/\eta)$ indices lose more than $\eta e/4$ in the weighted term of (108). Choose $\xi$ to make that number smaller than $\rho T/8$. The other errors in W.4 are $o(e)$ on the failure sequence. This proves the fixed-saving version without a growing multiplier on $v$.

**A prime variant.** In Y.4 one may take $t=ap$ for **any common integer** $a\ge1$ with $aT\le A$, and all but $o(T/\log T)$ primes $p\in[T/2,T]$ satisfy (108). The third site is still a nonconstant affine function of the prime index. The count in Y.4 applies to those indices with no dependence on the slope. Boundary losses are again covered by W.2, and the number of excluded primes from step divisibility is unchanged. Here $a$ is fixed across the tested primes and may vary with the original interval. This gives a test even for sets of heights made entirely of multiples of one prescribed large number.

**What would end this route.** Finding one grid as in (118) on which every height admits cost at most $(\log(k-1)-\eta)e$ would suffice for a contradiction. So would a saving on a fixed positive fraction of the primes in the last variant. The grid test rules out a direct extension of the zero-cost multiples from W.5 to a failure sequence. It does not supply a cheap grid. The problem is still to use the same optimizer's ordinary progressions to force a saving.

### Z. Simultaneous residue restrictions for composite moduli

There are two different quantifiers here. The selection in Z.1 keeps every modulus in range, with a saving that depends on the modulus. Z.2–3 keep the original interval and give a stronger bound outside a sparse exceptional set. They allow moduli sharing factors. In Z.4 the sites and the old progressions counted in the repair test are controlled together.

#### Z.1 · Weight the selection by the actual cyclic rank

Use $a_p=\log(p/s_p)$, $L_0=\log H(N_0)$, $P_*=\exp(K L_0^\sigma)$, and
$$
                  M_*=\max_{2\le p\le P_*}\frac{\log p}{a_p}.
$$
One can replace $cL^{-8\sigma/9}$ in both (110) and (112) by $c a_p/M_*$ on the **same selected sequence for all these moduli**. Here the range in the conclusion is still $p\le\exp(KL^\sigma)$ with the terminal $L$. Indeed $M_*\ll_K L_0^{8\sigma/9}$ by the bounds in X.2 and $M_*\to\infty$ by the sphere construction. Since $a_p$ is bounded below by a positive constant, this version includes X.1.

Repeat the descent with $\epsilon_p=c_0a_p/M_*$. Since $a_p\ll\sqrt{\log p}$ by Q.1, one has $a_p^2\ll\log p\le M_* a_p$. Thus $\epsilon_p\le1/2$ for small $c_0$. Write $U=\sum_j a_{p_j}$ and $P=\prod_j p_j$. Comparing at the product as in (111) gives
$$
 U/2 \le C\sqrt{\log P}+2c_0 U/M_*,\qquad \log P\le M_* U.
$$
Consequently $U=O(M_*)$, $\log P=O(M_*^2)$, and $\sum_j\epsilon_{p_j}=O(c_0)$. The ratio loss is at most a factor $\exp(O(c_0))$, which keeps a fixed excess for small $c_0$. The rest of X.2–3 applies unchanged.

For example take $\sigma=1$. On this selection a repair with $\Delta_v(Z)=O(e)$ leaving only $O(d)$ sites outside $s_p$ classes requires
$$
 a_p\ll M_*d/m\ll_K L^{7/18}\log L,\qquad
 r_k(n)/r_k(\lfloor n/p\rfloor)=(1+O(d/m))s_p.                  \tag{119}
$$
For the first bound apply the strengthened (112) and $d/m\le1/D$. For the second use $C_v(n)\le s_p C_v(\lfloor n/p\rfloor)+O(d+p)$ from the classes actually used, and $R_p C_v(\lfloor n/p\rfloor)\le C_v(n)$ from (110). Here $p=o(d)$ and $C_v(n)\asymp m$, so $1\le R_p/s_p\le 1+O(d/m)$. The alternative $\sqrt{p/s_p}$ stays bounded away from one. This proves (119). For $p$ a fixed power of $\log n$ the known lower bound for $a_p$ in X.2 alone does not contradict (119).

#### Z.2 · Separate the common divisors of all the moduli

Let $X\to\infty$ with $X\le\exp(KL)$, let $u=(\log X)^{1/9}$, and take **any** genuine optimizer in the N.12 price range. There is $b>0$ such that for all but $O(X\exp(-bu))$ integers $p\in[X/2,X]$ one has
$$
 \boxed{\displaystyle
 \max_{|I|\le s_p}\#\{x\in B:x\bmod p\in I\}\ \le\ m\exp(-bu).}       \tag{120}
$$
This estimates the mass **inside** the chosen classes. They need not be cyclically free. The excluded moduli may depend on $B$. The conclusion about all choices of $I$ is simultaneous. No length selection is needed.

Here is a proof. For a uniform site $V$ of $B$, put
$$
            D(q)=\log q-\mathsf H(V\bmod q).
$$
Here $D(q)$ denotes the entropy loss at modulus $q$. In (57) the unadorned $D$ denotes the supporting exponent. By Q.1, $D(q)\le C\sqrt{\log(2q)}$ for $q\le N$. For $g=\gcd(M,p)$, $M'=\operatorname{lcm}(M,p)$,
$$
             D(M')-D(M)\ge D(p)-D(g).
$$
The joint residues determine the residue modulo $M'$ and conversely. The residue modulo $M$ already determines that modulo $g$, so conditioning on the former gives at most the conditional entropy given the latter. This proves the inequality using $M'/M=p/g$.

Starting at $M=1$, whenever a $p$ in the range has $D(p)-D(\gcd(M,p))>2\epsilon^2$, replace $M$ by $M'$. Use $\epsilon=\exp(-u)$. After $j$ steps $2j\epsilon^2\le C\sqrt{\log 2+j\log X}$. This bounds $j$ by $O(\epsilon^{-4}\log X)$ and proves termination with
$$
                    \log M=O(\epsilon^{-4}(\log X)^2).
$$
There is no circular use of the bound for $q\le N$. The first integer past this step bound would still give $\log M\le O(\exp(4u)(\log X)^2)=o(\log N)$, since $L\asymp\log\log N$.

Fix this one $M$. For **every** $p$ in range, model $V\bmod p$ by first choosing its actual residue modulo $g$ and then choosing uniformly among the refinements modulo $p$. The divergence from that model is exactly $D(p)-D(g)\le 2\epsilon^2$ by the chain rule. Hence the total variation is at most $\epsilon$ by Q.2. Each model atom is at most $\exp(C\sqrt{\log(2g)})/p$ by Q.1. Thus for any choice of $s$ classes the true fraction is at most
$$
              \epsilon+\frac{s}{p}\exp(C\sqrt{\log(2g)}).          \tag{121}
$$
For $s=s_p$ the ratio $s/p$ is at most $\exp(-b_0u)$ by X.2, with fixed $b_0>0$ for large $X$. Choose $\delta>0$ so small that $\log g\le\delta u^2$ gives $C\sqrt{\log(2g)}\le b_0 u/2$ eventually. It remains to count the larger common divisors.

#### Z.3 · An elementary tail bound and a failed simplification

Take $y=\exp(10u)$ and $\theta=1/\log y$. For $p$ uniform among integers from 1 to $\lfloor X\rfloor$,
$$
 \mathbb E\,\gcd(p,M)^\theta
 \ \le\ \prod_{\ell\mid M,\ \ell\ {\rm prime}}
       \left(1+\frac{\ell^\theta-1}{\ell-\ell^\theta}\right)
 \ =\ O(1).                                                     \tag{122}
$$
Indeed expand each prime power contribution by successive differences $\ell^{j\theta}-\ell^{(j-1)\theta}$. A product of the resulting divisibility indicators has expectation at most the reciprocal of the product of the indicated prime powers. Extending each positive sum to infinity gives the displayed factors. For $\theta\le1/2$ the log of the product is at most
$$
 C\theta\left(\sum_{\ell\le y,\ \ell\ {\rm prime}}\frac{\log\ell}{\ell}
                      +y^{\theta-1}\log M\right).
$$
Here $\ell^\theta\le\exp(1)$ for $\ell\le y$. The first sum is $O(\log y)$ since $\sum_{\ell\le y}\lfloor y/\ell\rfloor\log\ell\le\log(\lfloor y\rfloor!)$ over primes and $\lfloor y/\ell\rfloor\ge y/(2\ell)$. The second term tends to zero by the bound on $\log M$. Markov's inequality now excludes at most $O(X\exp(-\delta u/10))$ moduli with $\log g>\delta u^2$. Combining this with (121) proves (120), reducing $b$ if necessary.

It would be incorrect to sum the individual divergences as if all the moduli were coprime. For instance the second optimizer in W.5 misses one residue modulo three, hence its distance from uniform is at least $1/3$ at every multiple of three. Even for the family $p=3,6,12,24,\ldots$, the same missing class would be charged at every step. The new entropy paid at a refinement is the difference in Z.2.

#### Z.4 · Apply the restriction before or after a repair

Suppose $X$ is between two fixed positive powers of $\log N$. Then $\exp(-bu)$ is smaller than every negative power of $L$. For any list of at most $\exp(bu/2)$ nonexceptional moduli in (120), choose up to $s_p$ classes separately at each modulus and let $F$ be the union of the selected sites of $B$. Uniformly,
$$
 |F|\le m\exp(-bu/2)=o(m/L),\qquad
 \#\{\text{old edges meeting }F\}\le v|F|=o(e)                     \tag{123}
$$
on a failure sequence. In particular the same restriction holds at each position of a uniform old progression. There is no need to assume that the step is uniform.

For every $Z$ the increase $\Delta_v(Z\cup F)-\Delta_v(Z)$ is at most $v|F|$. Apply (108) to $Z\cup F$. One still needs the full lower bound, up to $o(e)$, with the **original** deletion charge $\Delta_v(Z)$ and only signed words avoiding $F$. The list and all the classes can depend on the height and the deletion. This holds on the same good heights as (108), including those in each grid of Y.6. For example with $T$ as in (115), the exception count of (120) at $X=T$ is $o(T/\log T)$. Thus almost every prime height in Y.4 allows this restriction even at its own modulus, together with any additional nonexceptional moduli within the list budget.

**Limit.** These estimates rule out explaining the required counts by a small list of sparse residue supports. They give no upper bound on the remaining signed words. To finish via Y.6 one must exhibit a cheap grid or a sufficient family of cheap prime multiples using the same optimizer throughout. N.12 and A1 are open.

#### Z.5 · How stronger triple bounds affect the range

This is an optional improvement using [Raghavan, *Improved Bounds for 3-Progressions*, Theorem 1.4, v3](https://arxiv.org/pdf/2603.27045v3#page=2). We use just the weaker rate stated in the abstract. The argument in Q–Z.4 is independent of this preprint. The cyclic sets defining $s_p$ are triple-free on their ordinary representatives even when the target problem has $k>3$. Thus, for $p\ge2$ and $u_p=\log p$,
$$
             a_p\gg\frac{u_p^{1/6}}{\log(2+u_p)} .
$$
Bounded $p$ are included by decreasing the constant. Here and below the estimates using this input are written deductions. The cited theorem itself was not independently proved here.

* In Z.1, $M_*\ll_K L^{5\sigma/6}\log L$. The gain in (112) is at least a constant times $L^{-5\sigma/6}/\log L$ throughout the range. If $\sigma<3/5$, this dominates the $O(d/m)=O(L^{-1/2}\log L)$ cost fraction of every repair with $\Delta_v(Z)=O(e)$.
* On the band $\exp(c_1L^\sigma)\le p\le\exp(KL^\sigma)$ with fixed $0<c_1<K$, the numerator $a_p$ gives another factor $\gg L^{\sigma/6}/\log L$. For **any fixed $\sigma<3/4$** the result after the repair is
$$
 \#\{\text{retained sites outside any }s_p\text{ classes}\}
      \gg_{k,K,c_1} m L^{-2\sigma/3}(\log L)^{-2}.                \tag{124}
$$
Indeed $p=o(d)$ and $L^{2\sigma/3-1/2}(\log L)^3\to0$. The implicit constant also depends on the original excess and the fixed $\sigma$. This is for all moduli in the band simultaneously at the selected length. Changing $\sigma$ can change the sequence. The calculation does not reach $\sigma=1$.
* In (120) one may instead take $u=(\log X)^{1/6}/\log(2+\log X)$, adjusting $b$. The proof only needs $a_p\gg u$ in the dyadic range, $u/\log\log X\to\infty$, and $\exp(4u)(\log X)^2=o(\log N)$. All three hold.

Even (124) leaves the actual count of the surviving signed words undetermined. Improving the cyclic-rank input alone does not yield the repair required in (118).

### AA. Constructing repairs and eliminating grids with doubles

#### AA.1 · A restriction from the whole interval for triples

Write $M_t(Z)$ for the right-hand cost of (108) before the error term, and $M_t$ for its minimum on the **same original** $B$. At $k=3$, the signed part is half the number of triples of distinct sites with unordered endpoints and $|x+z-2y|=t$, excluding old pairs. Keep the definition even for $t>A$. Endpoints need not straddle $y$.

**Result.** Assume (57) at $k=3$, $D\ge2$, $v>1$, $e>0$, $d=e/v$, with $d/m\to0$. Assume also that the last $A$ places contain $o(m)$ sites of $B$, as in W.2. On every progression of $T$ heights in $[1,A]$ with $T\to\infty$ and $e=o(mT)$, all but $o(T)$ of its members satisfy
$$
 \boxed{\displaystyle M_t+M_{2t}\ \ge\ (1/2-o(1))vm.}              \tag{125}
$$
In particular these hypotheses hold for (118) on the proposed failure, since $d/m\le1/D$ and $D\to\infty$. The scale here is much larger than $e$. This rules out a cheap repair at every height of $\{s,2s,\ldots,Ts\}$ for *any* admissible $s$. More generally it rules out any grid with a fixed positive proportion of elements whose doubles belong to the grid. It leaves, for example, the odd heights and grids contained in an interval $[a,2a)$.

**Finite inequality.** Set $r(t)=|B\cap(B+t)|$, $b=|B\cap[N-t,N)|$ in zero-based coordinates. For $e\le vm$ one has
$$
 vm\ \le\ 2(M_t+M_{2t})+4e+v(b+r(t))+\sqrt{560e\,vm}.             \tag{126}
$$
Take minimizing deletions $Z_1,Z_2$ at $t,2t$, $U=B\setminus(Z_1\cup Z_2)$ and $Y=U\cup((U+t)\cap[0,N))$. Each $M_i$ hereafter indexed by height is at most $vm$ by deleting everything. Since each score loss is nonnegative, the two screened counts on $U$ are at most $2M_t,2M_{2t}$. To restore omitted triples at either height, allow at most $3e$ old pairs, six assignments of a pair to two of the three ordered roles, and two signs. Each determines the last site. Thus the full distinct-site counts $F_1,F_2$ on $U$ are at most $2M_t+36e,2M_{2t}+36e$.

Choose one preimage for each site of $Y$. A pure triple lies in one of the two copies. For a mixed triple the coefficient of $t$ is $i+k-2j$ for copy bits $i,j,k$. At absolute value one, one endpoint is distinguished and either endpoint can play that part. The sign fixes the bit of that endpoint. At absolute value two, the middle is distinguished and the sign fixes its bit. Thus the contribution with distinct sources is at most $2F_1+F_2$. Repeated sources cost at most $24m$ by specifying the eight bit patterns, a pair of coincident roles and their common source. Consequently
$$
 e_3(Y)\le 2e+2F_1+F_2+24m\le140vm.
$$
If $j=|Y|>m$, the quadratic term of (57) gives $v^2(j-m)^2\le4e\,e_3(Y)$. On the other hand $j\ge2m-2(|Z_1|+|Z_2|)-b-r(t)$ and $v(|Z_1|+|Z_2|)\le M_t+M_{2t}+2e$. These inequalities give (126), also when $j\le m$.

**Uniform overlap estimate.** For $t=c+si$, $0\le i<T$, and each $x\in B$, take the set of indices $i$ with $x+c+si\in B$. The total of their sizes is $\sum_t r(t)$. Each ordinary triple of $B$ contributes to the sum of their ordinary counts at most $T$ times, by specifying the index of its least site. Hence, at an auxiliary price $u>1$,
$$
 \frac{1}{mT}\sum_{t} r(t) \le \frac{C_u(T)}T+\frac{e}{mu}.
$$
Take $u=\sqrt{T(1+e/m)}$. The second term tends to zero and $u=o(T)$, so (116) handles the first. Markov's inequality and (126) prove (125). Using the original price here could lose uniformity for $T$ comparable with $v$.

**Why the qualifications matter.** The old-pair omission is affordable at the scale $vm$ even pointwise. The same argument gives no pointwise $o(e)$ estimate for it. Repeated sources, boundary loss and overlap really occur. The proof uses the two possible nonzero absolute second differences of three bits. Longer mixed words can have three distinct gaps and need not occur in W.1.

#### AA.2 · Constructive deletion and exchange tests at any length

At fixed $t$ put weight one on each old edge. Give each ordered signed word allowed by the original pair screen weight $(k-1)\pi_\epsilon/2$. Sum weights on the same support. This includes both orientations when appropriate. Write $w(\cdot)$ for total weight, $H(Z)$ for the weight hit by a deletion and $F=M_t(\varnothing)$. For any benchmark $b$,
$$
 M_t(Z)=F+v|Z|-H(Z),\qquad
 v_*=\max_{\varnothing\ne Z\subseteq B}
       \frac{b-F+H(Z)}{|Z|}.                                    \tag{127}
$$
If $F\ge b$, a strict repair exists exactly when $v<v_*$. Equality fails the strict test. The comparison is made at a fixed $B$ even when several optimizers are tied.

Use the current weight $D_Z(x)$ of surviving supports through $x$. It only decreases as $Z$ grows. A minimum-cardinality minimizer admits strictly profitable deletions in *any* order of its sites. Indeed even when a site comes last its saving is positive by minimality and optimality. At a node with available sites $P$, any extension has cost at least
$$
               M_t(Z)-\sum_{x\in P}(D_Z(x)-v)_+ .
$$
This permits exact branching, or trying the largest $D_Z$ first and testing every prefix in (127). A simple correction reinserts $R\subseteq Z$ and deletes $Q\subseteq B\setminus Z$. Let $a$ be the weight currently live hit by $Q$, and $h$ the weight currently hit whose deleted sites are all in $R$ and which avoids $Q$. The exchange improves the bill exactly when $a+v|R|>h+v|Q|$. The original old-pair list stays fixed.

**A genuine greedy failure.** For $k=5,N=58$, take all sites $0\le i<58$ except $i\equiv4\bmod 5$. Here $m=47,e=46,v=85/6$, and (57) holds on the full interval for $D=2$. At $t=47$ the screened signed supports consist of 159 of weight $1/3$ and 78 of weight $1/6$. The initial cost is 66. The unique first two maximum-weight choices are 51 and 25 with incident weights $93/6,90/6$. The remaining maximum is 13. Greedy stops at $383/6$. Reinserting 51 and deleting 12 and 46 gives
$$
        M_{47}(\{12,25,46\})=382/6<46\log4<383/6.
$$
The lower bound $382/6$ holds over all deletions. This one-unit difference in sixths survives exact arithmetic. The example also defeats any rule confined to changing how ties are decided.

**How many templates can one use?** At $k=3,N=49,v=90/11$ take the union of the closed intervals $[0,6],[11,17],[33,39],[43,48]$. Here $m=27,e=45$. A single deletion working simultaneously for $1\le t\le48$ has optimal worst cost $694/22>45\log2$, attained by $\{4,15,35\}$. Just $15,17,47,48$ enforce the lower bound. Yet $\{15,37\}$ costs at most $668/22$ through height 46, and $\{6,17,43\}$ costs at most $683/22$ for the last two heights. Both are strictly below $45\log2$.

At $N=50,v=17/2$ use the same first two intervals followed by $[33,40],[44,49]$. Now $m=28,e=51$. A single deletion $\{6,33,38,44\}$ attains worst cost $67/2$, forced already by height 49. The smaller $\{17,35,44\}$ still gives at most $69/2<51\log2$ everywhere. Both examples satisfy the full $D=2$ test. Thus the order of the minimum and maximum can matter even on actual optimizers. These are finite comparisons with the **limiting** benchmark. The coefficient $\Lambda_2$ is smaller, and neither the asymptotic errors nor the required height ranges are certified here.

#### AA.3 · A construction using affine maps of the residues

Fix any preliminary deletion $Z_0$ and an active set $P\subseteq B\setminus Z_0$, for instance the sites with $D_{Z_0}>v$. For a prime $p\ge k$ dividing $t$, take $1\le a\le p$ with $(k-1)(a-1)<p$. Try the $p(p-1)$ maps
$$
        Z=Z_0\cup\{x\in P:[ux+c]_p<a\},\qquad u\ne0\bmod p.
$$
Here brackets give the least nonnegative representative. Work per surviving **ordered word**, including a single order for each old progression. For a word $E$ let $S$ be the positions belonging to $P$. Let $H_E$ count the maps hitting at least one of them. Then some map gives cost at most
$$
 M_t(Z_0)+\frac{va|P|}{p}
              -\frac{\sum_E w_E H_E}{p(p-1)}.                    \tag{128}
$$
This follows by summing the bills, and a minimizing map realizes the guarantee. There is no independence assumption.

An empty $S$ gives zero. The word reduces to an ordinary progression modulo $p$. If constant and $S$ nonempty, $H_E=a(p-1)$. Otherwise the slope after applying the map is uniform nonzero and the intercept is independently uniform. For $j\in S$ and each positive divisor $d$ of some $j-i$ with $i<j$ in $S$, let $m_{j,d}$ be the shortest such distance divisible by $d$. Then
$$
 H_E=|S|a(p-1)-
 2\sum_{j,d}\ \sum_{\substack{b\ge1\\(b,d)=1}}
          (a-bm_{j,d}/d)_+.                                     \tag{129}
$$
Count hits in increasing order of position, subtracting those already seen. Fix the hit at $j$. With any earlier hit the lifted slope between the two values in $[0,a)$ is $\pm b/d$ in lowest terms. Any three hits are collinear over the integers. Indeed the weighted sum of the two endpoint values and the span times the middle value agree modulo $p$ and both lie in $[0,(k-1)(a-1)]$. Thus the lifted slope is unique. The nearest eligible earlier position also hits since it interpolates at an integer value. Conversely either sign and each admissible last value produce a unique map, determined by two distinct positions. There are $(a-bm_{j,d}/d)_+$ last values. This proves (129). Without the width bound even $p=k=a=3$ gives a prediction of two maps for all three positions, versus six in fact.

For fixed $k$ and $r=a/p$ the transversal probability is
$|S|r-r^2\sum_{j,d}\varphi(d)/m_{j,d}+O_k(1/p)$, by counting complete periods of integers coprime to $d$ in each triangular sum. In particular three active positions on a triple give
$$
 H_E=3a(p-1)-3a(a-1)+2\lfloor(a-1)^2/4\rfloor .
$$
At fixed $0<r<1/2$ the limiting gain in hit probability over independent deletion at rate $r$ is $r^2(1/2-r)$. Using the exact sum matters when the total weight is large compared with $e$.

**A complete finite grid even with all signed triples charged.** At $N=50$ take $[0,18]\cup[31,49]$, $m=38,e=186,v=19$. This is a full-interval $D=2$ optimizer. At $t=3,6,\ldots,48$ the raw counts without screening range from 332 to 460. Thus the undeleted bills all exceed $186\log 2$. Delete the 12 sites congruent to 2 modulo 3. The old count drops to 36. The surviving signed counts in order are
$$
 54,44,78,74,98,88,96,78,78,64,68,66,74,72,80,72.
$$
Hence the largest bill is $19\cdot12-150+98/2=127<186\log2$. This illustrates the construction. The deletion fraction is large, $\Lambda_2 e=93$, and (125) excludes precisely this type of grid in the asymptotic problem for triples.

**Small rates.** If (128) is $O(e)$, its two nonnegative contributions, expected score loss and remaining signed weight, are $O(e)$. In particular $r|P|=O(d)$. If $r=o(1)$ then the pre-step signed mass is $O(e)$ since each word survives with probability at least $1-kr$. Each transversal hit probability differs from that of independent deletion by $O_k(r^2)$ by the pair bound. For a constant word the absolute difference is at most $kr$. Consequently this mean cannot improve on independent deletion by a fixed multiple of $e$ at a vanishing rate. For a fixed-order improvement by the mean one must concentrate on $O(d)$ active sites. A specially chosen map can still beat the mean.

### AB. What a cheap height would force after shortening the interval

#### AB.1 · A map that works for any offset and any fixed k

There is a second obstruction even when the grid avoids doubles. Let $0<c<1$, $t$ a positive integer, $u$ any integer coprime to $t$ and $s$ a real phase. Define
$$
 f(x)=\{(u-c)x/t+s\},\quad
 V=\{x\in B\setminus Z:f(x)<c\},\quad
 \psi(x)=u x-t\lfloor (u-c)x/t+s\rfloor .
$$
Curly brackets denote fractional part. Then $\psi(x)=cx-ts+t f(x)$. Its span on $V$ is strictly less than $c(N+t)$, so translation puts the image in an interval of length $n'=\lceil c(N+t)\rceil$. It is injective there. Equal images imply equal source residues modulo $t$, and the strict error bound forces the distance to be less than $t$.

For any ordinary target progression, the ordered source gaps agree modulo $t$. By the same formula they lie in an open interval of length $2t$. They are either constant or take values $g,g+t$. In the latter case let $S_j$ be the cumulative number of larger gaps. Writing the target step as $h$ gives
$$
            f(x_j)/c=f(x_0)/c+j(h-cg)/(ct)-S_j .
$$
The increment lies strictly between zero and one since both types of gap occur. Every fractional value on the left lies in $[0,1)$, so a small positive change of intercept makes all constraints strict. The carry word therefore has **positive** area in W.1. This matters for $k>3$.

The least positive signed weight is a constant depending only on $k$. At most $O_k(e)$ signed words use an old pair, since the two assigned positions, their values, the pattern and $t$ determine the word. Thus the number of ordinary image edges is $O_k(e+M_t(Z))$. Also $v|Z|\le e+M_t(Z)$. In particular
$$
 \boxed{\displaystyle
 |\{x\in B:f(x)<c\}|
   \le C_v(\lceil c(N+t)\rceil)+O_k((e+M_t)/v).}                 \tag{130}
$$
To see this take a minimizing deletion and bound the image score by the shorter optimum. This is pointwise in the height. No divisor search or averaging over $t$ is used. The argument permits equality at zero and requires strict inequality at $c$. If $t=1,u=0,c=1/2,s=0$ the closed cut collides at 1 and 2. Dropping coprimality, $t=2,u=0,c=1/2,s=0$ collides at 3 and 4 even with the open upper endpoint.

#### AB.2 · Selecting an interval with a proportional score gap

Here is a separate length selection from an A1 failure. It retains the excess, slope and supporting power of X.1. We do not assume simultaneous selection with (110). One can ensure for a constant $\beta>0$ that
$$
 C_v(\lfloor(1-\delta/2)N\rfloor)
       \le (1-\beta\delta)C_v(N)
       \qquad (0<\delta\le 1/2).                                 \tag{131}
$$
For clarity take the frozen $G,W,N_0,\gamma$ of X.2. Whenever the corresponding inequality for $G$ fails, pass from $n$ to $n'=\lfloor(1-\delta/2)n\rfloor$. Put $S=\log(N_0/n)$ at the current length. Over any prefix the sum of the chosen $\delta$ is at most $2S$. For $\beta\le1/8$ the product of the factors $1-\beta\delta$ is at least $\exp(-4\beta S)$. But with $Q=\lfloor N_0/n\rfloor$, copying into $s_Q$ classes gives $G(N_0)\ge s_Q G(n)$ when $Q\ge2$. Hence
$$
       S-O(1+\sqrt S)\le\log s_Q\le4\beta S
$$
for $Q\ge2$ by Q.1. Thus $S$ is bounded by an absolute constant independent of $\beta$. Take $\beta$ small enough that $(1+\gamma)\exp(-4\beta S)$ stays above one by a fixed margin. Since $r_k(n)\le r_k(N_0)$, the excess persists. Each step strictly decreases an integer and no step can leave the derived length range. At termination use the maximizing price there and the comparison with $W$ exactly as in X.2. This proves (131) without assuming short-scale smoothness of the free ranks. Only an upper bound with a small constant $\beta$ is obtained.

#### AB.3 · A gap test against residue-based repairs

Take $t\le A$, $c=1-\delta$, $4(t+1)/N\le\delta\le1/2$. Then the length in (130) is at most the length in (131). Every phase $s$ and every $u$ coprime to $t$ satisfy
$$
 \#\{x\in B:\{(u-1+\delta)x/t+s\}\ge 1-\delta\}
       \ge \beta\delta C_v(N)-O_k((e+M_t)/v).                     \tag{132}
$$
Thus an arc with too few sites forces an **expensive** height. At $M_t=O(e)$ and $\delta\gg d/m$ with $\delta/(d/m)\to\infty$ this lower bound is $\gg\delta m$. It persists after an additional $O(d)$ deletions.

For $2\le p\le L^{1/4}$ and $\gcd(t,p(p-1))=1$, choose an inverse $a$ of $t$ modulo $p$, $u=(at+p-1)/p$ and $\delta=1/p$. Now $u$ is coprime to $t$, and the rotation is $a/p$. The discarded arc can be made **any single residue** by choosing $s$. Since $d/m\le1/D=o(L^{-1/4})$, a cheap height forces $\gg m/p$ sites in each of the $p$ classes, uniformly. In particular no deletion of $O(d)$ sites can remove an entire class. For a grid $c_0+sj$ of length (118), if $\gcd(c_0,s,p(p-1))=1$, some member is coprime to $p(p-1)$ by avoiding one forbidden index class per relevant prime and using the Chinese remainder theorem. The product of those primes is at most $p(p-1)<T$. Therefore a successful *whole* grid must pass the full-residue test for **every** such $p$. This goes beyond bounding the mass on cyclically free classes. It does not rule out a cheap deletion cutting only a few sites in each class.

#### AB.4 · Using both length tests on one optimizer

There is also a joint version, with a smaller coefficient in (131). For fixed $0<\sigma\le1$ and $K>0$ let $a=8\sigma/9$ as in X.1. One may demand **both** (110) and (131) with $\beta=c_1 L^{-a}$ for a sufficiently small fixed $c_1>0$. Consequently (132) holds on the X.1 selection with this coefficient if the selection is made by the following rule. For $a<1/2$ and $0<b<1/2-a$ the resulting lower bound is $\gg m L^{-a}/p$ in every eligible class for $p\le L^b$, even after an $O(d)$ deletion.

At each current length allow either type of descent. Use the same frozen $\epsilon=c_0 L_0^{-a}$ for the loss in X.2 and for $\beta$ in AB.2. Over a prefix let $U$ be the sum of the actual log contractions of the AB steps, $V$ the sum of $\log p$ on the X steps and $R$ the sum of $(\log p)^{1/9}$ on those steps. Set $S=\log(N_0/n)$ so $S\ge U+V$. The loss in log score from the factors $1-\epsilon\delta$ and $1-\epsilon$ is at most $C\epsilon(U+R)$, since $\sum\delta\le2U$ and the count of X steps is $O(R)$. Also $\sum\log R_p\le V-b_0 R$ by the bound used in (111) with a fixed $b_0>0$. Copy at the **single** modulus $\lfloor N_0/n\rfloor$ as in AB.2. It follows that
$$
    S-V+b_0R\le C(1+\sqrt S)+C\epsilon(U+R).
$$
Absorb the last term since $U\le S-V$. Now $S-V+R=O(1+\sqrt S)$, while $V\le (K L_0^\sigma)^{8/9}R$. Hence $\sqrt S=O_K(L_0^a)$ and **$U+R=O_K(L_0^a)$**. This stronger bound on the accumulated losses permits the original exponent in (110). The ratio to the free rank loses at most $O_K(c_0)$ in logarithms by the two separate step comparisons. As in X.2, $\log(N_0/n)=o(\log N_0)$ permits transfer of the parameters. This argument accounts for the floor errors through the actual log contraction. It does not require that the products of the two types of floor operations commute.


### AC. Equal ordinary progressions with opposite repair costs

#### AC.1 · Certifying a deletion by assigning weights to its witnesses

For a proposed deletion $Z$, assign numbers $0\le a_E\le w_E$ to all supports in AA.2, with $\sum_{E\ni x}a_E\le v$ at each site. Then
$$
 \sum_E a_E-e\ \le M_t\ \le M_t(Z).                              \tag{133}
$$
Indeed, charge each hit support to one of its deleted sites, and each surviving support to its own weight. For equality on the right and left, fully charge the live supports, give zero to those meeting $Z$ more than once and saturate every site of $Z$ with singly hit supports. These conditions are also necessary for equality of these two certificates, by summing the nonnegative slacks. This is a sufficient certificate for an integral optimum. It need not exist for every optimum.

In particular suppose the ordinary edges can all be given unit weight and a set $F$ of sites off those edges meets all signed triples. To certify deletion of $F$, it suffices to assign $2v$ signed witnesses to each $f\in F$ (for integral $2v$), each containing just that one site of $F$, with the other two sites off old edges and disjoint across the witnesses. Assign half weight to each such witness. More generally shared leaves are allowed up to their remaining capacity. The bill is exactly $v|F|$.

**A finite test.** Set $P=257$, $b=59051$, $N=5Pb$, $v=3$. There are two sets of size 2,272 with exactly the same 96 ordinary triples in their original positions. They have the same residue counts at every modulus 2 through 12 and at 257. At $t=30+257h$, $h=226,482,738,994,1250,1506$, their exact minimum bills are respectively 48 and 96 at **each** height. Their initial signed counts are respectively
$$
 (153,155,152,158,174,134),\qquad(304,327,331,314,326,297).
$$
Even the smallest initial bill exceeds $96\log2$. A common deletion of 16 sites beats the benchmark in the first example. In the second, even height-dependent repairs fail. Six witnesses per deleted site certify both results by (133).

To reproduce, take $A$ with five base-nine digits in $\{0,1,3,4\}$, in lexicographic order from the units digit. Form $X,Y$ by affine maps modulo $b$ with multiplier and intercept $(34429,35507)$ and $(23448,52173)$. Put a site at $257x$ and $257y+10$ for each respective index, with the next two sites also occupied for the first 48 indices of each list. Use the 32 indices $z$ recorded by `twins.py` in the evidence directory, at $257z+50$. In the cheaper example move the last 16 of these by $257\cdot194040$. The program reconstructs the list, selects the witnesses, and counts all triples independently of the selection rule. Both sets admit the profitable addition 3995115. Neither is a genuine optimizer.

#### AC.2 · An unbounded version at the scale of (118)

**Statement.** Fix any two constants $0<\lambda_1<\log2<\lambda_2$. There are pairs of sets on the same unbounded intervals with the same size, identical ordinary progressions at their actual locations, identical residue histograms at every $p\le\sqrt{\log N}$, size $\gg r_3(N)$, and $d/m\asymp1/L$. They obey (57) on **all subsets of the respective set**. On one common grid satisfying the numerical size and range conditions of (118), uniformly over the heights,
$$
 \frac{M_t(B_i)}{e}=\lambda_i+o(1),\qquad i=1,2.                  \tag{134}
$$
This holds with or without the original pair screen. The cheap repair is one common deletion of order $d$. The initial bill at each height is $\gg e$ with ratio tending to infinity. These sets lack full-interval optimality, as made explicit below.

**Construction.** Now take $P=343=7^3$, let $b$ tend to infinity through odd primes, and take $N=5Pb$, $v=\lceil L\rceil$. Let $A$ be a maximum triple-free subset of $[0,\lfloor b/3\rfloor)$ of size $s$. Thus $s=b^{1-o(1)}$ by N.1, and partition into such intervals gives $r_3(N)=O_P(s)$. The set is also cyclically free modulo $b$ since integer second differences have magnitude less than $b$. Use independent uniform invertible affine images $X,Y,Z$ of $A$ modulo $b$, written in $[0,b)$. Put in the two collections of blocks
$$
           PX+[0,6],\qquad PY+21+[0,6].
$$
Here the small intervals are closed. Set $e=18s$, $d=e/v$, $z_i=\lfloor\lambda_i d\rfloor$. For large $b$, $z_2<s$. In a fixed preimage order, take the first $z_2$ points of $Z$. In set $B_i$ put the first $z_i$ at $Pz+105$ and move the remainder to $P(z+J)+105$. Choose $J\in[3b,4b)$ divisible by all integers up to $\lfloor\sqrt{\log N}\rfloor$. Such a multiple exists since even the product of those integers is $b^{o(1)}$.

An ordinary triple reduces modulo $P$ to a second difference of labels $0,21,105$ with error at most twelve. The only zero possibilities have all three labels equal. Within the first two labels the low digits must satisfy the exact midpoint equation. Cyclic freeness forces the three high indices to coincide, so each block supplies exactly nine ordinary edges. At label 105 the near and far bands cannot mix, and neither contains a triple. Thus $m=14s+z_2$, $e=18s$ as claimed, and the maximum old degree is six. For $r$ removed sites the remaining count is at least $e-6r$. For $0\le r\le Dd$, the right side of (57) is at most $e-vr/D$, and $v/D\to\infty$. For larger $r$ it vanishes. This verifies the restricted power at the prescribed exponent.

Take $T=\lceil(\log N)^3\rceil$, $h=2j$ for $0\le j<T$, and $t=63+Ph$. These heights lie in $[1,A_{\rm ht}]$ where $A_{\rm ht}=\lfloor N/L^4\rfloor$, and $T/v\to\infty$. Only endpoints with labels 0 and 105 and middle label 21 can give signed difference $\pm63$ modulo $P$ with the allowed error. The sign is positive. A far site cannot occur since its high index exceeds $2b+h$. Every signed triple therefore meets a near singleton and has no old pair. Removing the near singletons costs $vz_i$. In particular this bound is attained by an explicit rule that does not inspect the random choices.

**Lower certificate.** Use only the low digit zero inside each block. This leaves
$$
                  x+z-2y=h,\qquad x\in X,\ y\in Y,\ z\in Z_i,     \tag{135}
$$
where $Z_i$ is the near part of size $z_i$. Put $R=s^2/b=b^{1-o(1)}$. For a fixed potential $z$, the number of candidate pairs before intersection with $X,Y$ is at least $b/3$ for all large $b$. Indeed choose $x$ of the required parity with $0\le x+z-h\le2b-2$. Candidate pairs have both coordinates distinct across the list. Hence conditional on membership of $z$, its random degree has mean between $R/3$ and $R$ and variance at most the mean. To see the variance bound, two different indices in an affine image of a fixed $l$-set have joint inclusion probability $l(l-1)/(b(b-1))\le(l/b)^2$ by the unique map between ordered distinct pairs. The two other images are independent.

For a fixed member of $X$ or $Y$ the analogous candidate list is also a matching. Its degree has mean at most $Rz_i/s=o(R)$ and variance at most that mean. Call a leaf bad if its degree exceeds $R/20$. Once the mean $\mu$ is at most $R/40$, the expected degree on this event is at most $80\mu/R$ since $D_x\le80(D_x-\mu)^2/R$ there. Thus the expected total number of incidences lost on bad leaves is $O(z_i)$ per height. The expected number of centers of degree below $R/4$ is $O(z_i/R)$ by the variance bound. After deleting the bad leaves, at most another $O(z_i/R)$ centers in expectation fall from at least $R/4$ to below $R/5$. Summing these exceptional counts over both choices and all $T$ heights still gives $o(z_1)$, since $T=o(R)$. Choose one realization with this bound.

At each remaining center divide weight $v$ equally among its remaining witnesses. Each weight is at most $5v/R<1/2$ for large $b$. Each leaf receives at most $v/4$, leaving room for up to six old incidences. Giving every old edge unit weight in (133) proves the lower bound $v(z_i-o(z_i))$. It also gives at least $(z_i-o(z_i))R/5$ raw signed triples. This proves (134). The choices of good centers need not coincide across heights.

**Additional residue checks.** These heights are odd and divisible by seven exactly once. Every modulus eligible for AB.3 is coprime to $P$. Every divisor of any grid member has at most one factor of seven. The following checks can be required in the same realization. For $X$ and $Y$, simultaneously for every modulus $q\le b^{1/5}$, each class count is $s/q+O(s/(qL))$. Indeed the mean is $s/q+O(s/b)$ and the variance is at most the mean by the same two-point formula. Summing Chebyshev bounds over the classes and moduli gives $O(L^2 b^{3/5}/s)=o(1)$. The exceptional-center bound also holds with probability tending to one after increasing its vanishing relative tolerance by Markov's inequality.

For $q$ coprime to seven, each low digit separately preserves the estimate after multiplying by $P$ and translating. For $q=7q'$ with $(7,q')=1$, each of the seven digits contributes to a distinct class modulo seven and is uniform to the same precision modulo $q'$. Thus, on every divisor of a tested height, the total variation distance from uniformity for the full set is $O(1/L)=O(d/m)$, allowing the singleton mass arbitrarily. This passes the order of magnitude in (137) below. In each eligible class of AB.3 a lower bound of order $m/p$ persists even after $O(d)$ deletions. No claim is made for all real phases of (132).

**Limit.** Adding an unused near point from the third image creates no ordinary edge. Thus even the first outside insertion test fails, and (57) for the whole interval fails. These examples cannot refute N.12. They show that internal ordinary incidences, restricted power and matching low-modulus histograms cannot by themselves decide the repair problem.


### AD. Constructing a repair by deleting a row

#### AD.1 · A single-site example with the cubic supporting power

Let $p\le k$ be prime and $p\mid t$. The residues of every signed word follow an ordinary progression modulo $p$. A nonzero step visits every residue in the first $p$ positions. Thus deleting an entire class $B_i$ leaves only words internal to other classes. If $F_{j,t}$ is the signed weight internal to class $j$, and $o_i$ the number of old edges meeting class $i$, this gives
$$
       M_t(B_i)=v|B_i|-o_i+\sum_{j\ne i} F_{j,t}.                \tag{136}
$$
It also works without screening as long as the same convention is used in the sum. One may repair the remaining rows separately, remembering to recompute the lost old-edge credit. Every surviving old edge is also internal.

Here is a full-interval example for $k=7$, $N=49$, $v=89/10$. Delete $8,15,22,29,36,43$ from $[0,48]$ to form $B$. Then $m=43$, $e=13$, $r=38$. The minima by size from 38 through 49 are
$$
      0,1,3,5,6,13,28,52,77,109,140,176 .
$$
These give (57) for $D=3$ by checking $9\cdot3\cdot13^2g_j\ge(39+v(j-43))_+^3$ at every size. Class 1 modulo 7 consists solely of site 1, incident to seven old edges. At $t=7,14,21,28,35,42$ the signed weights **before old-pair screening**, multiplied by 20, are
$$
      873,781,781,672,678,498.
$$
After deleting site 1 they are $0,0,30,0,30,6$ on the same scale. Thus even the largest new bill $17/5$ beats $13\Lambda_3=26(1-1/\sqrt6)$, while all initial bills exceed it. With the actual pair screen, the six initial weights are $0,0,2/5,1/2,13/20,1/20$. They were already below the benchmark. The example demonstrates a low-cost construction for the more expensive convention only.

#### AD.2 · Why a vanishingly small row cannot generally pay for (136)

**Extension.** AF.1 proves (137) for all divisors. The exact-divisor restriction and the grid cutoff below apply to the original construction only.

An **exact divisor** below means $q\ge2$ with $t=aq$ and $\gcd(a,q)=1$ (also called a unitary divisor). Let $B_i$ denote the $q$ rows, $b$ the number of sites in the last $t$ places, $J=D-1$, and let $\mu_q$ be the residue law of a uniform site of $B$. Under (57), $e>0$, one has
$$
 \boxed{\displaystyle
 m\|\mu_q-\mathrm{Unif}_q\|_{\rm TV}
 \le b+dJ(q^{1/J}-1)+O_k\!\left(\frac{e+M_t+m}{v}\right).}       \tag{137}
$$
In particular at any $t\le A$ with $M_t=O(e)$ on the N.12 failure sequence, this is $O_k(d\log(2q))$ for $\log q\le J$, with the constant also depending on the excess and cost bounds. Indeed $e\ge m-r\gg m$, $b=o(d)$ and $\exp(x)-1\le2x$ on $[0,1]$. For fixed $q$ the discrepancy is $O(d)$ sites simultaneously in every class. If $q\log(2q)=o(m/d)$ then every class has size $(1+o(1))m/q$.

**Proof.** Make one minimizing deletion and remove the last $t$ places, leaving $U_i$ in each row. For each $i$ form a **separate** competitor
$$
             Y_i=\{x+aj:x\in U_i,\ 0\le j<q\}.
$$
It fits in the full interval and has $q|U_i|$ sites by coprimality. In a target progression the labels $j$ follow an arithmetic progression modulo $q$. Their integer gaps are constant or take two consecutive representatives differing by $q$. Consequently the source gaps are constant or differ by $t$. In the nonconstant case the label sequence gives the carry representation by dividing the initial label and the least nonnegative residue of the label step by $q$. A small increase of intercept preserves all floors, so the pattern has positive area. For each ordered source word at most $q^2$ first label pairs are possible and they force the whole progression. Repeated source values cost $O_k(q^2m)$ across all rows by specifying two positions, their common site and their two labels. As in AB.1, restoring screened pairs costs $O_k(e)$ source words. Hence
$$
       \sum_i e_k(Y_i)\le C_k q^2(e+M_t+m).
$$
For each row with $q|U_i|>m$, apply (56) at the higher price $qv$ to obtain
$$
      q|U_i|-m\le dJ(q^{1/J}-1)+e_k(Y_i)/(qv).
$$
Sum over only the positive rows and divide by $q$. Restoring the original sites increases the sum of positive deviations by at most $b+(M_t+e)/v$. This proves (137). Coprimality is used for the label reconstruction and injectivity. At $q=a=2$ the pairs $(x,j)=(0,1),(2,0)$ collide.

**Implication for an entire grid.** For each $q$ coprime to its step with $q^2\le T$, some member of the grid equals $q$ modulo $q^2$. Thus a successful grid gives (137) for every such $q$ simultaneously on the original optimizer. For example, when $p\le k$ is a fixed prime and the grid has a member divisible by $p$ exactly once, a whole-row deletion costs at least $(1/p-o(1))vm$ at a cheap height, by (137) and $o_i\le e$. This excludes the asymptotic use of the singleton construction in that case. If all tested heights are divisible by $p^2$, one must check the exact divisors that actually occur. The example in AC.2 obeys the order of this residue bound yet permits both costs. A proof of a cheap repair must still use information beyond these row sizes.


#### AD.3 · When the old-pair screen alone pays the bill

For any $B\subset[0,N)$ let $h=N-m$. Even without optimality, uniformly over all heights,
$$
 M_t(\varnothing)\le
 \frac{(k-2)^2}{2}\,h\left(1+\frac{2(N-1)}{k-1}\right).           \tag{138}
$$
Indeed, for fixed pattern and first parameter $g$, write $b_i=ig+tS_i$. If the offsets are distinct, two of them agree modulo $k-1$ by pigeonhole. Fix one such pair before choosing the starting site. The ordinary $k$-term progression between the two corresponding values lies in the interval. For a screened word at least one of its $k-2$ interior sites must be absent from **the original $B$**. Each hole and interior index fix at most one starting site. There are at most $1+2(N-1)/(k-1)$ possible integer $g$ by the endpoint distance. Finally sum the ordered weights, using $\sum_{\epsilon\text{ nonconstant}}(k-1)\pi_\epsilon/2=(k-2)/2$. In particular the excluded full-interval sets have screened bill zero at all heights. For $h=o(N)$ and fixed $k$, $e\asymp_k N^2$ by counting the full interval and subtracting $O_k(Nh)$. The **empty** deletion then gives $o(e)$ simultaneously. This density range is disjoint from W.2.

#### AD.4 · The cubic check on all tied optimizers in the tested range

This is a finite result. Test $k=3,4,5,6,7$ up to lengths $52,48,58,58,62$ respectively. Among all $e>0$, $m<N$ satisfying (57) for $D=3$ at some $v>1$, there are 18 length-size choices and 57 tied sets. The count by $k$ of these sets is $0,0,3,1,53$. Take every $1\le t<N$. In these **2,703** cases, with the original screen:

| Benchmark | Empty deletion already strictly below | At or above for every deletion |
|---|---:|---:|
| $e\Lambda_3$ | 2,241 | 462 |
| $e\log(k-1)$ | 2,272 | 431 |

Thus a deletion never converts an initially expensive case to a strict success in this sample, throughout the entire supporting price interval. For every one of the 462 cases the certificate in (133) works already at $v=3e/(m-r)$, the necessary lower bound from size $r$. The 431 cases above the logarithmic benchmark are a subset. The same coefficients certify a normalized bill of at least $13/9$ for $k=5$ and $9/5$ for $k=7$ in that subset. There are no other $k$ there. These statements use strict crossing, so equality counts as failure. The enumeration also found no nonfull interior case satisfying (57) at $D=4$ in these ranges. The counts place no restriction on longer intervals.

Restoring all the screened words changes the answer. At the lower inward cubic prices in the evidence, there are 24 crossings of the finite benchmark, all at $k=7,N=49,m=43$, four masks and six heights. AD.1 gives one of the masks at a nearby simple rational price. The cubic sample neither proves a general dichotomy nor rules out a repair at the growing exponents in N.12.

### AE. Local degrees at twice a cheap height

For triples, (125) controls a total bill. The following test identifies **which sites must participate**, with a specified sign and a restriction on both partners. It uses the same supporting power (57). There is no primality or exact-divisor condition.

#### AE.1 · A finite bound for one orientation

Take $k=3$, (57), $D\ge2$, $J=D-1$, $e>0$, $v>1$. Write $t=ap$ with positive integers $a,p$, allowing $p=1$. Fix integers $\ell,w$ with
$$
 \gcd(1+a\ell,p)=1,\qquad 1\le w\le\lceil p/2\rceil .
$$
Write $\|b\|_p$ for distance to the nearest multiple of $p$. Take a minimizing deletion $Z$ at $t$, and allow **any further deletion** $W\subseteq B$. Set
$$
 U=(B\setminus(Z\cup W))\cap[0,N-2t),\qquad h=m-|U|.
$$
Use the empty set if the interval is empty. For $x\in U$ count screened distinct triples in $U$ with unordered endpoints and distinguished middle role, using the original old pairs of $B$ for the screen. Define $n_+(x)$ by counting only

* triples with endpoint sum minus twice the middle equal to $-2t$ if $x$ is an endpoint, or $+2t$ if $x$ is the middle,
* with $\|\ell(y-x)\|_p\le 2w-2$ for **each** other site $y$.

**Correction.** Moving $x$ to the right by $t$ cancels the indicated middle defect. For an endpoint the cancelling displacement is $2t$. The earlier description gave $t$ for both roles. The signs and the proof below are unchanged. For $R\ge1$ put $S=\{x\in U:x+t\notin U,\ n_+(x)\le Rv\}$. Then
$$
 \boxed{\displaystyle
 \frac{w}{2p}|S|
 \le h+dJ((16R)^{1/J}-1)
       +\frac{8(73e+2M_t)+24m}{16Rv}.}                         \tag{139}
$$
Reflection gives the opposite signs with $x-t\notin U$ and the first $2t$ places clipped instead. The same $Z,W$ work after reflection.

**Proof.** For a phase $c$ let $i(x)=[\ell x+c]_p$. Use all images $x+ai(x)$ of $U$ and, only for $x\in E=\{x\in S:i(x)<w\}$, add $x+a(i(x)+p)$. All fit. An equality of images forces equal source residues modulo $p$ by the gcd condition, hence equal base labels. A collision between sheets would require $x+t\in U$ for an extra source. Thus the set $Y$ has $m-h+|E|$ sites.

For a target triple in increasing order write its source roles as $x,y,z$ and its actual labels as $i,j,b$. The source roles form a progression modulo $p$ by the same gcd condition. Hence $i+b-2j$ is divisible by $p$. Its absolute value is at most $2(p+w-1)<3p$. The source defect is $-a(i+b-2j)$.

When $i+b-2j=2p$, both endpoints have labels at least $p-w+1$, the middle has label at most $w-1$, and at least one endpoint is extra. When the value is $-2p$, the middle is extra and $i+b\le2w-2$. In either case every other label is within cyclic distance $2w-2$ of an extra label, by subtracting $p$ from the high labels. Thus each screened distinct extreme triple charges an incidence counted at an extra source in $E$.

For distinct sources a fixed unordered endpoint pair and middle have at most eight images by choosing one sheet per site. Defect zero uses at most $e$ source triples. At magnitude $t$ the screened count is at most $2M_t$ by nonnegative score loss. At either positive magnitude at most $36e$ triples use old pairs by (126). Repeated sources cost at most $24m$ by fixing the coincident roles, their source and the three sheet bits, since the remaining target value is forced. Therefore
$$
 e_3(Y)\le 8(73e+2M_t+Rv|E|)+24m.
$$
Apply (56) at $16Rv$, bounding $C_v(N)$ by $m$. Absorb $|E|/2$ and average over the $p$ phases. Membership of $S$ was independent of the phase, so the mean of $|E|$ is $w|S|/p$. This proves (139).

**Width matters.** At $p=2,w=2,a=2,\ell=1,c=0$ the sources $1,10,7$ with labels $3,0,3$ produce $7,10,13$ from defect $-3t$. Neither extra source has its translate by $t=4$ among the three. Thus allowing all widths breaks the two-magnitude count.

#### AE.2 · Consequences on the selected sequence

Suppose $M_t=O(e)$ and $t\le A$ on the N.2 failure sequence. By W.2 the two end strips of length $2t$ cost $o(d)$ sites (or use the interval bound there at twice the length). Also $|Z|\le(e+M_t)/v$, $m=O(e)$ and $d/m\le1/D$. For $\log(16R)\le J$, (139) gives
$$
 |S|=O\!\left(\frac p w (|W|+d\log(16R))\right).                \tag{140}
$$
To count in $B\setminus(Z\cup W)$ without clipping, add back the boundary exceptions. Sites with a translate present cost at most $r(t)$ more exceptions in each direction. The retained triples only increase when the boundary is restored.

On every grid of (118), $r(t)=o(m)$ outside $o(T)$ heights by AA.1. At **each cheap height outside that exception**, whenever
$$
 |W|+d\log(16R)=o(mw/p),\qquad \log(16R)\le J,
$$
all but $o(m)$ retained sites have more than $Rv$ incidences **in each orientation**. This holds for each allowed multiplier separately, with a uniform bound on the number of exceptions. The exceptional sites can depend on the multiplier and on $W$. For instance take $w=1$, $p\le D^{1/3}$, $\ell=1$ when admissible and $R=\exp(D^{1/3})$, $W=\varnothing$. Both partners must then lie in the very same residue class as the site. More generally for any divisor $p$ one can take $w=\lceil p D^{-1/3}\rceil$ for sufficiently large $D$ and the same $R$. This gives a shrinking window even at large prime heights.

**Simultaneous small divisors.** With $W$ empty and $R=\exp(D^{1/3})$, the same $m-o(m)$ sites pass both orientations for **all** $p\mid t$ up to $D^{1/4}$ with $\gcd(1+t/p,p)=1$, taking $w=1,\ell=1$. Indeed remove overlap and boundary exceptions just once. Summing (140) over these divisors costs $O(dD^{1/3}D^{1/2})=O(mD^{-1/6})$. The partner pairs need not be common across divisors.

In particular a proposed cheap grid can be ruled out by finding, outside the overlap exceptions, a positive proportion of sites deficient in just one of these two local counts, even after an allowed further deletion. For this test the counts may be taken directly in $B$ if $W$ is empty, by monotonicity and $|Z|=O(d)$. The argument gives no upper bound forcing such a deficiency. Abundant triples at $2t$ remain compatible with a cheap grid avoiding doubles. A1 and N.12 remain open.

### AF. A row construction for every divisor

The coprimality hypothesis in AD.2 can be dropped. For triples the same construction strengthens (140) inside a single residue class. The exceptional count now depends logarithmically on the divisor in the range below. The argument uses (57) on the original interval throughout.

#### AF.1 · Inverting the residue map

Fix $t=qa$ with $a,q$ positive integers. Write $[z]_a$ for the least nonnegative residue. For each row $i\in[0,q)$ and each of its sites $x=i+qu$, give $x$ the following $q$ targets
$$
 y=x+r_x+aj,\qquad r_x=[u-x]_a,\quad 0\le j<q.                    \tag{141}
$$
Equivalently these are exactly the integers in $[x,x+t)$ satisfying
$$
                        qy+i\equiv x\pmod t .
$$
Indeed this congruence is $y\equiv u\pmod a$. Within the competitor for one row a target determines the source uniquely, since two candidate sources would be congruent modulo $t$ in $(y-t,y]$. Different rows give separate competitors. For instance at $t=4,q=2,i=0$ the sources 0 and 2 give respectively $\{0,2\}$ and $\{3,5\}$. This resolves the collision in AD.2.

**Theorem.** For every fixed $k\ge3$, under (57) with $e>0$, $D\ge2$ and $v>1$, inequality (137) holds for **every** divisor $q$ of $t$.

**Proof.** Use a minimizing deletion $Z$ for $M_t$, clip the last $t$ places and let $U_i$ be the retained sites in row $i$. Their targets $Y_i$ fit in $[N]$ and $|Y_i|=q|U_i|$. Given an increasing target progression $y_n=y_0+nH$, let $x_n$ be its sources and $\lambda_n=y_n-x_n$. Then $\lambda_n=[(1-q)y_n-i]_t$. With $r=[(1-q)H]_t$,
$$
 x_n=x_0+n(H-r)+t\left\lfloor\frac{\lambda_0+nr}{t}\right\rfloor .
$$
If all sources are distinct, this is an ordinary progression in either direction or a W.1 word. The nonconstant pattern has positive area because the intercept can be shifted slightly up to make all finitely many floor inequalities strict, and a nonconstant pattern requires $0<r<t$.

There are at most $2e$ ordered ordinary words. The number of screened nonconstant words is $O_k(M_t)$ since the least positive weight depends only on $k$ and the deletion loss is nonnegative. Words using an old pair number $O_k(e)$ by fixing the pair, its positions and the pattern, which determines the starting value and gap. Each word belongs to one row and has at most $q^2$ images by specifying its first two targets. For repeated sources specify two coincident positions, the common source and its two targets. These determine the target progression and cost at most $\binom k2 m q^2$ across the rows. Thus
$$
 \sum_i e_k(Y_i)\ll_k q^2(e+M_t+m).
$$
Put $J=D-1$ and $d=e/v$. By (56) at $qv$, the positive part of $q|U_i|-m$ is at most $dJ(q^{1/J}-1)+e_k(Y_i)/(qv)$. Sum over rows and divide by $q$. Restoring at most $b+(e+M_t)/v$ sites, with $b$ as in AD.2, gives (137) since total variation times $m$ is the sum of positive deviations from $m/q$. This proves the theorem.

In a grid $c+sj$, $0\le j<T$, write $g=\gcd(q,s)$. It suffices that $g\mid c$ and $q/g\le T$ to apply the conclusion at some member of the grid. Indeed the indices giving multiples of $q$ form one class modulo $q/g$. In particular all moduli $q\le T$ coprime to the step qualify on a wholly cheap grid. There is no square cutoff.

#### AF.2 · A bound in each direction within the rows

Take $k=3$ under the same hypotheses. Use $U,h,Z,W$ from AE.1. For $q\mid t$ define $n_{+,q}(x)$ as in AE.1 with the partner condition replaced by **both partners congruent to $x$ modulo $q$**. More explicitly, use distinct screened triples of $U$ with unordered endpoints. Count defect $-2t$ at an endpoint and $+2t$ at the middle. For $R\ge1$ let
$$
 S=\{x\in U:x+t\notin U,\ n_{+,q}(x)\le Rv\},\qquad
 K=73e+2M_t+3m .
$$
Then
$$
 \boxed{\displaystyle
 |S|\le 6h+6dJ\big((24qR)^{1/J}-1\big)+\frac{K}{Rv}.}             \tag{142}
$$
The reflected statement uses the opposite signs, $x-t\notin U$ and clipping at the other end. The same deleted sites may be used in the original coordinates.

**Proof.** For each row take its base targets (141). For each $x\in S$ additionally include $y+t$ for every base target $y$ of $x$ satisfying $2(y-x)<t$. Denote the expanded set by $Y_i$. For $q\ge2$ at least $\lfloor q/2\rfloor\ge q/3$ targets qualify, since $r_x<a$. For $q=1$ the only row has $r_x=0$, and the target qualifies. All targets fit after the $2t$ clipping. Extra targets are distinct by base injectivity. An extra target $y+t$ coinciding with a base target would have base source $x+t$, by the congruence and the unique representative in $(y,y+t]$. This was excluded. Thus
$$
                  \sum_i |Y_i|\ge q(m-h)+q|S|/3.                 \tag{143}
$$
Every displacement is in $[0,3t/2)$ and still satisfies the target congruence. For a target triple write its displacements as $I,J',K'$ in increasing **target** order. Their second difference $I+K'-2J'$ is a multiple of $t$ strictly between $-3t$ and $3t$, equal to the negative of the source defect. At $2t$ at least one endpoint is extra and the middle is base. At $-2t$ the middle is extra and both endpoints are base. Therefore every distinct screened source triple of magnitude $2t$ that occurs is counted at a site of $S$ with the required sign and row. There are at most $Rv|S|$ such source triples.

For defect zero there are at most $e$ unordered endpoint triples. For magnitude $t$ the screened count is at most $2M_t$. Each positive magnitude contributes at most $36e$ further triples involving old pairs, as in (126). For each distinct source triple choose the target of the numerically smaller source endpoint and the target of the middle. The other endpoint is forced, even if the source order was reversed. This costs at most $(2q)^2$ choices. Repeated sources give at most $3m(2q)^2$ choices by specifying two positions and their common source and targets. Consequently
$$
              \sum_i e_3(Y_i)\le4q^2(K+Rv|S|).                   \tag{144}
$$
Set $P=Rv$ and $L'=dJ((24qR)^{1/J}-1)$. Apply (56) at $24qP$ to each row and use $C_v(N)\le m$. Summing and using (143) and (144) gives
$$
 q(m-h)+q|S|/3\le q(m+L')+\frac{4q^2(K+P|S|)}{24qP}.
$$
Divide by $q$ and move $|S|/6$ to the left. This gives (142).

#### AF.3 · Simultaneous divisors with the same witnesses

On the N.2 failure sequence take $t\le A$ with $M_t=O(e)$ and $r(t)=o(m)$. As in AE.2, $h\le |W|+O(d)$, $m=O(e)$ and $d/m\le1/D$. If $\log(24qR)\le J$, the number of retained sites deficient in either orientation, measured after restoring the clipped ends, is at most
$$
             2r(t)+O\big(|W|+d\log(24qR)\big).                   \tag{145}
$$
This follows by adding the two exceptional sets, including the two end strips, and using $\exp(z)-1\le2z$ on $[0,1]$. The screen always refers to $B$.

In particular take $|W|=o(m)$, $R=\exp(\sqrt D)$ and **any** divisor $q$ of $t$ with $\log q=o(D)$. All but $o(m)$ retained sites have more than $Rv$ counted incidences in each orientation within their row. The same witnesses work for every divisor of this $q$.

For example, choose $Q=\lfloor D^{3/4}\rfloor$ and let $q$ be the least common multiple of all divisors of $t$ up to $Q$. It divides $t$ and $\log q\le Q\log Q=o(D)$. Thus all divisors up to $Q$ work simultaneously, with common partner pairs per site and orientation. This improves the range, the coprimality restriction and the separate witnesses of AE.2. In fact **every $Q=o(D)$ suffices**. Write $F(n)=\operatorname{lcm}(1,\ldots,n)$. Then $F(2n)/F(n)$ divides $\binom{2n}{n}$. Indeed its prime factors correspond to powers $p^j\in(n,2n]$, at most one per prime. Such a power contributes one to the valuation of the binomial coefficient by counting multiples of $p^j$ in the factorials, and all other powers contribute nonnegatively. Iterating at powers of two and using $\binom{2n}{n}\le4^n$ gives $\log F(Q)\le 2Q\log 4$ by rounding up. Now $q\mid F(Q)$. On a grid of (118) only $o(T)$ heights need be excluded for overlap by AA.1.

**Remaining implication.** This is a necessary condition for cheap heights. It would obstruct a proposed wholly cheap grid if it forced too many local triples at $2t$ for the available partners. Even the crude capacity per site in a row of size $n$ is of order $n$ (one partner and the role determine the other). In the range above the average row size $m/q$ is $N^{1-o(1)}$, much larger than $Rv=N^{o(1)}$. The capacity comparison alone gives no contradiction. There is still no proof of N.12 or A1.

### AG. Transferring an absolute bound to the score

**Purpose.** The [OpenAI manuscript on arithmetic progressions](https://github.com/openai/math/tree/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026) states an upper bound for the free rank. The [associated formalization notes](https://github.com/openai/math/blob/main/lean/docs/159.md) specify the reciprocal-sum consequence as the selected theorem. We isolate the quantitative estimate as an external input. The transfer below is a local deduction.

#### AG.1 · Exact finite inequality

Fix $N\ge2$, $k\ge3$, $v>0$. Let $\mathcal P$ be a nonempty set of $s$ distinct primes at most $N$. Write $b$ for the largest number of these primes dividing any one integer in $[1,N-1]$. For every $B\subseteq[N]$,
$$
 |B|-e_k(B)/v
 \le \frac1s\sum_{p\in\mathcal P} p\,r_k(\lceil N/p\rceil)
 -\left(\frac1v-\frac bs\right)e_k(B).                          \tag{146}
$$
For each prime $p$, the edges internal to its rows are precisely those with step divisible by $p$. Delete one point per such edge, taking a union of the chosen points. Each remaining row scales to a free subset of an interval of length at most $\lceil N/p\rceil$. Thus $|B|\le p r_k(\lceil N/p\rceil)+e_p(B)$. Sum this inequality. Each step contributes to at most $b$ counts, so $\sum_p e_p(B)\le b e_k(B)$. Division and subtraction give (146). The deleted points may differ for each prime.

#### AG.2 · Consequence under the manuscript bound

Assume for the fixed $k$ and constants $C,c,\epsilon>0$ that
$$
 r_k(n)\le Cn\exp(-c(\log n)^\epsilon)\qquad(n\ge2).
$$
This is the [quantitative input stated in the manuscript](https://github.com/openai/math/blob/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/09-consequences.tex). For any fixed $0<\delta<1$, all large $N$ and every $0<v\le N^{1-\delta}$,
$$
 C_v(N)\le 2CN\exp\!\big[-c(\delta/2)^\epsilon(\log N)^\epsilon\big]. \tag{147}
$$

Take all primes in $(\sqrt N,X]$ with $X=N^{1-\delta/2}$. Two distinct such primes have product exceeding $N$, so $b\le1$. There are at least $2v$ primes here eventually. Indeed with $n=\lfloor X/2\rfloor$, the central binomial coefficient is at least $4^n/(2n+1)$ and at most $(2n)^{\pi(2n)}$. For the upper bound each prime power at most $2n$ contributes at most one to the factorial valuation difference, so the entire factor for one prime is at most $2n$. Hence $\pi(X)\gg X/\log X$, and both $\sqrt N$ and $N^{1-\delta}$ are $o(X/\log X)$. Now $\lceil N/p\rceil\ge N^{\delta/2}$ and $p\lceil N/p\rceil\le N+p\le2N$. Insert the external bound into (146), discard the nonpositive edge term and maximize. This proves (147).

For any optimizer $B$ the degree argument in I.1 gives $|B|\le k C_v(N)/(k-1)$. For fixed $k$, eventually $H\le N^{1/2}$, so (147) with $\delta=1/2$ also bounds $D_G$ by A2. This gives absolute decay at the original price.

**Where the transfer stops.** A1 needs $C_H-r_k=o(r_k)$. Dividing two upper bounds does not control that quotient. In (146) a sufficient new input would be a family with $s\ge bH$ and average $p r_k(\lceil N/p\rceil)\le(1+o(1))r_k(N)$ at the relevant lengths. Each summand is itself at least $r_k(N)$ by row partition. The manuscript estimate alone gives no such relative comparison. This is a second expression of the smoothness issue in B.

### AH. The exact cost of joining two free pieces

**Status.** The requested rate holds uniformly over every length in most dyadic blocks, with a bound on the exceptional blocks in each window. The selected lengths of B1 could all lie in those exceptions. This section gives the precise distinction.

#### AH.1 · Exact finite minimum

Fix $k\ge3$, $N\ge2$, $n=\lceil N/2\rceil$, $u=r_k(n)$, $r=r_k(N)$. Let $A\subset[0,n)$ and $B\subset[n,N)$ each be free. Let $\tau(A,B)$ be the minimum number of sites of $A\cup B$ meeting all increasing $k$-term progressions in the union that use both halves. Define
$$
 J_k(N)=\min_{A,B}\{(u-|A|)+(u-|B|)+\tau(A,B)\}.
$$
Both deficits are nonnegative, including when the right half has length $n-1$. Then
$$
 \boxed{J_k(N)=2u-r.}                                             \tag{148}
$$

**Proof.** Any progression surviving a crossing cover would be internal to a free half. Thus $|A|+|B|-\tau(A,B)\le r$. Conversely, split a maximum free set of $[N]$ at $n$. Its two pieces incur total deficit $2u-r$ and no crossing cost. This attains the lower bound. If the right deficit is measured against $r_k(N-n)$ instead, the answer decreases by $u-r_k(N-n)\in\{0,1\}$, since adding a site changes rank by at most one.

Write $\rho_k(s)=r_k(s)/s$. The exact density relation is
$$
 \log(1+J_k(N)/r)
 =\log\frac{\rho_k(n)}{\rho_k(N)}+\log(2n/N).                     \tag{149}
$$
The last term belongs to $[0,1/N]$. For $0\le x=J_k(N)/r\le1$, $x/2\le\log(1+x)\le x$. Thus along any unbounded sequence the proposed $J_k(N)=o(r/\log\log N)$ is **equivalent** to the rounded halving estimate with logarithm $o(1/\log\log N)$. Here a signed upper bound suffices because the logarithm is at least $-1/N$. At B1 selected lengths arising from fixed $a>1$,
$$
 \liminf (\log\log N)J_k(N)/r
 \ \ge\ \frac{\log a\,\log 2}{2(4k-3)}.                         \tag{150}
$$
This is conditional on the B1 failure sequence. It does not establish that such a sequence exists. Invoking a maximum free set in the reverse half of (148) cannot by itself prove the needed estimate.

#### AH.2 · Maximum pieces can cost strictly more

At $k=5,N=15$, the two half ranks are 7 and 6. Each interval of length 8 or 7 has a run of five, and deleting a common site of its length-five runs suffices since a step-two progression needs span eight. The full rank is 12. The three disjoint consecutive blocks of five give the upper bound. Deleting $4,9,14$ attains it, since every possible step is 1, 2 or 3 and every five-term progression visits all residues modulo 5.

Consequently (148) gives cost 2. If both pieces are maximum in their own halves the omitted sites are $x\in\{3,4\}$ and $y\in\{10,11,12\}$ by intersecting the length-five runs. Suppose one further deletion $z$ sufficed. The three consecutive blocks force $5\le z\le9$, and the step-one runs force $z-x\le5$ and $y-z\le5$. The three step-three progressions require three different residues modulo 3. The remaining cases each miss a step-two progression, as shown below.

| $(x,z,y)$ | Start of an unhit step-two progression |
|---|---:|
| $(3,5,10)$ | 0 |
| $(3,8,10)$ | 5 |
| $(3,7,11)$ | 0 |
| $(4,6,11)$ | 1 |
| $(4,9,11)$ | 6 |
| $(4,8,12)$ | 1 |

Thus the restricted cost is at least $1+2=3$. Omitting $4,10$ and then deleting $9,14$ leaves a subset of the free set above, giving equality. This counterexample concerns the finite restriction to maximum halves. Its one-site gap says nothing about an asymptotic gap.

#### AH.3 · A construction uniform over whole blocks of lengths

For integers $j>h\ge2$, let $d_i=\rho_k(2^i)$, $a=2^{j-h}$ and $b=2^{j+h}$. Choose **one** maximum free set $F$ in $[b]$. For each $2^j\le N<2^{j+1}$ partition $[b]$ into consecutive intervals of length $N$ and possibly a final shorter interval. Take the interval containing the most points of $F$, translate its left endpoint to zero and pad the right end by empty sites. Split the resulting set at $n$. These pieces have no crossings. If their total deficit is $D_N$, then
$$
 0\le J_k(N)/r\le D_N/r\le
 (1+1/N+2^{1-h})(1+2^{1-h})\,d_{j-h}/d_{j+h}-1.                 \tag{151}
$$

**Proof.** The translated set has size $s\ge b d_{j+h}/\lceil b/N\rceil\ge N d_{j+h}/(1+N/b)$. Partitioning $[n]$ into lengths at most $a$ gives $u\le\lceil n/a\rceil r_k(a)\le(n+a)d_{j-h}$. Now $D_N=2u-s$, $r\ge s$, $2n\le N+1$, $2a/N\le2^{1-h}$ and $N/b\le2^{1-h}$. Substitution proves (151). The construction requires the large free set at $b$ and is an existence proof, with no efficient search claim.

**Controlling the scale change.** The sequence $d_i$ is nonincreasing by halving. For integers $l\ge0$ and $m\ge1$,
$$
                   \log(d_l/d_{l+m})\le C\sqrt m .                \tag{152}
$$
Here is a self-contained verification. Set $Q=2^m$. For $m\ge4$ let $s=\lfloor\sqrt m\rfloor$, $b_0=\lfloor 2^{(m-1)/s}/2\rfloor$. Use $s$ digits from $[0,b_0)$ in base $2b_0$. The resulting numbers lie below $Q/2$. Take one most frequent value of the sum of squared digits. Its class has at least $b_0^s/(1+s b_0^2)$ elements. A modular midpoint equation in the class is an integer equation by the range, and is digitwise by absence of carries. Equal squared norms force the three digit vectors equal by strict convexity. The class size is at least $Q\exp(-C\sqrt m)$ since $b_0\ge2^{(m-1)/s}/4$, $s=O(\sqrt m)$ and $\log b_0=O(\sqrt m)$. Enlarge $C$ for $m<4$ using a singleton. For each chosen residue $c$ place $Qx+c$ for every $x$ in a maximum free set of length $2^l$. The first three residues of an ordinary progression must agree, so its step is divisible by $Q$ and it would be internal to a free copy. Counting the copies proves (152).

**Local count of exceptions.** For $J>h\ge2$, $M\ge1$, $\epsilon>0$, at most
$$
 \frac{2Ch\sqrt{M+2h}}{\epsilon}                                  \tag{153}
$$
indices $J\le j<J+M$ have $\log(d_{j-h}/d_{j+h})>\epsilon$. Indeed write each logarithm as the sum of the nonnegative consecutive drops $\log(d_i/d_{i+1})$. Each drop occurs at most $2h$ times. Their sum over the union telescopes and is bounded by (152). This also proves (153) when the bound exceeds the window length.

**Rate.** For $J\to\infty$ take $h=\lceil3\log_2\log J\rceil$ and $\epsilon=(\log J)^{-2}$. In $J\le j<2J$, all but
$$
             O(\sqrt J\,(\log J)^2\log\log J)=o(J)
$$
indices satisfy, simultaneously for every integer $2^j\le N<2^{j+1}$,
$$
  D_N=O\!\left(\frac{r_k(N)}{(\log\log N)^2}\right)
        =o\!\left(\frac{r_k(N)}{\log\log N}\right).                \tag{154}
$$
Indeed $2^{-h}\le(\log J)^{-3}$, $\exp(\epsilon)=1+O(\epsilon)$ and $\log\log N=\log J+O(1)$ throughout. The two individual deficits are bounded by their sum. No crossing deletions are needed.

#### AH.4 · What remains at selected lengths

For the **weaker task of locating B1 exceptions**, use (150) with $c_a=\log a\,\log 2/(2(4k-3))$. In (153) keep the same $h$ but take $\epsilon=c_a/(4\log J)$. At a good index (151) then gives $(\log\log N)J_k(N)/r\le c_a/4+o(1)$ uniformly. Every sufficiently late B1 selected length therefore lies in one of at most $O_a(\sqrt J\,\log J\log\log J)$ blocks among $J\le j<2J$.

This is a bound on the number of blocks, not on the existence of an exceptional sequence. One selected length per widely separated window can evade it. To finish by this route one must rule out the concentration of fixed score excess at those exceptional blocks or give a direct joining construction there. Moving to a nearby good block without retaining the B1 hypothesis loses the contradiction.

### AI. Counting blocks with genuine score excess

**Logical status.** B1 and AH.4 already imply that every sufficiently late B1 selected length, if any such sequence exists, belongs to an exceptional block. Proving that an unbounded B1 sequence cannot stay there therefore requires ruling out the sequence itself. Here we strengthen the count using the score and show exactly why the resulting numerical information is insufficient.

#### AI.1 · An aggregate bound at the original price

Fix $k\ge3$. Define
$$
 X_j=\max_{2^j\le N<2^{j+1}}\log\frac{C_{H(N)}(N)}{r_k(N)}\ge0,
 \qquad d_i=\rho_k(2^i).
$$
For all large $J$ and $1\le M\le J$,
$$
 \boxed{\displaystyle
 \sum_{j=J}^{J+M-1} X_j
 \ll_k (\log J)\sqrt{M+\log J}+M/J^2.}                          \tag{155}
$$
In particular, among $J\le j<2J$ the number of blocks containing even one length of score ratio at least $1+\delta$ is $O_{k,\delta}(\sqrt J\log J)$ for every fixed $\delta>0$. This removes the $\log\log J$ in AH.4 and covers all fixed score excesses, including lengths before selection.

**Proof.** Put $P=J^{4k-2}$, $h=\lceil 2\log_2 J\rceil$ and $w=h+\lceil\log_2 P\rceil$. In (146) take all primes at most $P$. Their number is $\gg P/\log P$ by the elementary argument in AG.2, while a step below $N$ has at most $2J$ distinct prime divisors. Also $H(N)\ll_k J^{4k-4}$ throughout. Thus $s\ge bH(N)$ in the notation of AG.1, so the edge term is nonpositive. For each $p\le P$, partition the shorter interval of length $\lceil N/p\rceil$ into pieces of length at most $A=2^{j-w}$. This gives
$$
 p\,r_k(\lceil N/p\rceil)
 \le (N+p+pA)d_{j-w}\le N(1+2^{1-h})d_{j-w}.
$$
Here $pA\le N2^{-h}$ and $A\ge1$. Conversely partition $[2^{j+h}]$ into lengths at most $N$ to get $d_{j+h}\le(1+2^{1-h})\rho_k(N)$. Combining the two comparisons yields
$$
 0\le X_j\le \log(d_{j-w}/d_{j+h})+2^{2-h}.                     \tag{156}
$$
Each consecutive nonnegative log drop occurs at most $h+w$ times. Their total over the union is at most $C\sqrt{M+h+w}$ by (152). This proves (155). For B1 use any $1+\delta<\sqrt a$.

**A stronger restriction on separated blocks.** Among indices with $X_j\ge\log(1+\delta)$ in that same window, a subfamily with mutual distances at least $w+h$ has size $O_{k,\delta}(\sqrt{M+\log J})$. Indeed the sums of consecutive drops in (156) then have disjoint interiors and each costs at least $\tfrac12\log(1+\delta)$ for large $J$. A maximal separated family therefore covers all the bad indices by intervals of radius $w+h$. Neither restriction prevents isolated clusters.

#### AI.2 · Sharpness for numerical rank and row tests

This is an artificial model for $k=3$, extending the isolated ramps described in B2. It has integer ranks and integer counts indexed by step. **No vertex set realizing those numbers is asserted.** It tests the deductions from subadditivity, the product and scale bounds, aggregate residue-row capacities, (146), and the selection in B1. It does not test full optimizer exchanges or common site assignments.

Use base-two logarithms in the construction. For $i\ge4$ set $w_i=\lceil\log_2(i^2)\rceil$ and define
$$
 g(x)=\frac1{32}\sum_{i\ge4}
       \min\{1,\max\{0,(x-i^2)/w_i\}\},\quad
 D(y)=2^{-g(\log_2(1+y))},\quad R(n)=\lceil nD(n)\rceil .
$$
The ramps are disjoint since $w_i<2i+1$. Their slopes are at most $1/128$ and tend to zero. Consequently $D$ decreases weakly, $yD(y)$ increases (differentiate on each smooth piece), and $R$ is nondecreasing and subadditive, with increments zero or one. Also $g(x)=\sqrt x/32+O(1)$. In particular $R(n)=n^{1-o(1)}$, fixed-ratio density changes tend to zero, and the analogue of (152) holds because $\sqrt{x+m}-\sqrt x\le\sqrt m$ and rounding costs at most a bounded factor.

Even $R(2mn)\ge R(m)R(n)$ holds. Write $x=\log_2(1+n)$ and $y=\log_2(1+m)$. At most one ramp has started but not finished at $x$, and at most $\sqrt{y+1}+1$ new squares occur up to $x+y+1$. Since $32g(y)\ge\sqrt y-5$, this gives $g(x+y+1)\le g(x)+g(y)+1/4$. Use $\log_2(1+2mn)\le x+y+1$. Each input rounding costs at most $2^{1/4}$ since $R(n)=n$ through 16 and $nD(n)\ge16$ thereafter. The factor two absorbs the exponent $1/4+2/4$.

**A single step profile for all moduli.** At large $N$ put
$$
 P=\lceil\log_2(2N)\rceil^4,\quad 
 m=\lfloor ND(\lceil N/P\rceil)\rfloor,\quad
 L=\min\{m,\lfloor N/4\rfloor\},\quad c=\lceil 2Pm/L\rceil,\quad e=cL .
$$
Take $c$ formal triples for each step $1,\dots,L$. Define the score $S_v(N)=\max\{R(N),m-e/v\}$, using just $R(N)$ for the finitely many small lengths with $P>L$. This is a maximum of two lines in reciprocal price, with $S_1=R$ and $H=8P^2$. For each $1\le q\le N$ let $B_q$ be the sum of $R$ applied to the actual lengths of the $q$ residue classes of $[N]$. Then
$$
 m\le B_q+c\lfloor L/q\rfloor .                                  \tag{157}
$$
For $q\le P$, the last term alone is at least $cL/(2q)\ge m$. For $q>P$ every row has length at most $\lceil N/P\rceil$, so its rank is at least its length times $D(\lceil N/P\rceil)$. Summing proves (157). The free branch satisfies $R(N)\le B_q$ by subadditivity. Summing over primes gives exactly the analogue of (146) with the same edge counts, since each step is counted once per prime divisor in the list. Furthermore, if $N/n\ge(21/13)H\log N$ then $S_H(N)\le(1+o(1))(N/n)R(n)$ by monotonicity of $D$ and the negligible rounding of $R(N)$. This supplies B1's first comparison for the model.

#### AI.3 · The minimizer can stay inside every exceptional cluster

Choose any large $i$, $w=w_i$, and every integer
$$
             i^2+\lceil w/2\rceil\le j\le i^2+\lfloor3w/4\rfloor .
$$
Take $M_0=2^j$ and $a=2^{1/128}$. Since $\log_2 P=4\log_2(j+1)=4w+O(1)$, the argument $\log_2(1+\lceil M_0/P\rceil)$ lies before the ramp. The gain in $g$ up to $\log_2(1+M_0)$ is at least $1/64$. Also $e/(Hm)\le 1/(4P)+L/(Hm)=o(1)$ since $L\le m$. Thus $S_H(M_0)/R(M_0)\ge 2^{1/64}-o(1)>a$.

Set $T=(21/13)H(M_0)\log M_0$ and choose $B=a$ for large $i$. This is permitted directly by the density gain just proved for all $n\le M_0/T$, since $T>P$ and $R(n)/n\ge D(n)$. The proof also works for $B=a-o(1)$ from below. Put $\sigma=\log B/(2\log T)$. Every eligible competitor $\ell\ne M_0$ in B1 has $M_0/T<\ell\le M_0/2$, since $M_0$ is even and $K>2$. Write $z=\log_2(M_0/\ell)$, so $1\le z<\log_2 T=9w+O(1)$. Across the current ramp alone,
$$
 \log_2\frac{R(\ell)/\ell}{R(M_0)/M_0}
 \ge \frac1{32}\min\{z/w,1/2\}-o(1/w).
$$
Indeed replacing either log length by $\log_2(1+\text{length})$ costs $O(T/M_0)$, and rounding at $M_0$ costs $O(1/(M_0 D(M_0)))$. These errors are uniform. If $z\le w/2$, the main term $z/(32w)$ dominates $\sigma z\le z/(256\log_2 T)$. Otherwise $1/64$ dominates $\sigma z\le1/256$. Therefore $\ell^\sigma R(\ell)/\ell$ is strictly larger than the objective at $M_0$. The B1 rule selects $N=M_0$ itself, and the final halving lies inside the ramp with log-density gain $(1+o(1))/(32w)$ in base two. This is an exceptional block at the AH.3 cutoff, including the rounding of the rank.

There are $\gg\sqrt J$ whole such ramps with $J\le i^2$ and $i^2+w_i<2J$, each contributing $\gg\log J$ distinct selected blocks. Thus the order $\sqrt J\log J$ in AI.1 is attained by the model. This shows why a sharper conclusion needs information beyond these numerical tests. In particular the model supplies no common subset of the interval whose actual progressions realize (157), no mixed-row structure and no proof of optimality against arbitrary subset exchanges. It is not a counterexample to A1.


### AJ. Shared sites in sliding residue windows

**Result.** The same occupied site tested against many residue partitions forces a deficit that AI's aggregate row counts miss. This excludes the exact AI rank profile on arbitrarily large intervals. A perturbation of at most two in each numerical rank shows why the inequality alone cannot eliminate all exceptional blocks.

#### AJ.1 · A finite inequality for a single set

Fix $k\ge3$, $B\subseteq[N]$, $m=|B|$, $\delta=m/N$, and integers $Q,\ell\ge1$ with $4Q\ell<N$. Write
$$
 I=B\cap[2Q\ell,N-2Q\ell),\quad
 D=(r_k(\ell)-\delta\ell)_+,\qquad
 E=\max_{\ell\le t<2\ell}(r_k(t)-\delta t)_+ .
$$
Let $e_\ell$ count progressions of $B$ whose positive step is divisible by $\ell$. For $1\le q\le Q$ let $s_q$ be the minimum number of sites to delete from $B$ to hit all progressions with step $d$ satisfying
$$
          q\mid d,\qquad (k-1)d\le(2\ell-2)q .
$$
The number $t_q$ of these progressions is an upper bound on $s_q$. Then
$$
 \boxed{\displaystyle
 |I|(Q-r_k(Q))\le Q e_\ell+NQD+\ell Q(Q+1)E+
                         (\ell+1)\sum_{q=1}^Q s_q .}             \tag{158}
$$
When $B$ is free both edge terms vanish. In particular, taking a maximum free set gives
$$
 \boxed{\displaystyle
 (r_k(N)-4Q\ell)_+\big(1-r_k(Q)/Q\big)
                 \le ND+\ell(Q+1)E ,}                          \tag{159}
$$
where $\delta=r_k(N)/N$.

**First count, with a common site.** Count pairs $(x,q)\in I\times\{1,\ldots,Q\}$ for which $x+q\ell\notin B$. For each fixed $x$ the complementary indices form a set $H_x\subseteq\{1,\ldots,Q\}$. Deleting one site per progression gives $|H_x|\le r_k(Q)+e_k(H_x)$. Every progression in $H_x$ maps to one in $B$ with step divisible by $\ell$. A fixed image has at most $Q$ preimages across all $x$, since specifying the first index determines $x$ and all other indices. Thus there are at least $|I|(Q-r_k(Q))-Qe_\ell$ missing pairs. This uses the original $B$ at every stride.

**Second count, with a moving window.** Fix $q$ and remove a minimum cover of size $s_q$, leaving $U_q$. Every segment of at most $2\ell-1$ consecutive positions along any row modulo $q$ is free in $U_q$ after rescaling. At most $s_q$ missing pairs for this stride have a deleted starting site. For every other missing pair compare the two windows of length $\ell$ starting at $x$ and $x+q$ in the row. The latter loses $x$ and gains no site at $x+q\ell$. It therefore has at most $r_k(\ell)-1$ sites. Distinct $x$ charge distinct windows at this stride.

For each $a=0,\dots,\ell-1$, partition every row into a prefix of length $\ell+a$, as many full middle windows of length $\ell$ as possible while reserving at least $\ell$ positions, and a suffix of length between $\ell$ and $2\ell-1$. Each row has at least $4\ell$ positions. Every charged window occurs as a middle window in exactly one partition. Indeed its row start $y$ is at least $2\ell$ and satisfies $y+2\ell\le n_q$, where $n_q$ is that row's length. Its unique phase is $a=(y-\ell)\bmod\ell$.

In one partition with $z$ middle windows and total end length $t$, the ends contain at most $\delta t+2qE$ sites. Since $z\ell+t=N$, the sum of the nonnegative middle deficits is at most
$$
 z r_k(\ell)-(m-s_q)+\delta t+2qE
 \le zD+s_q+2qE .
$$
Sum over the $\ell$ phases, using $z\le N/\ell$ in each. Restore the cost of missing pairs with deleted starting sites. This bounds missing pairs at stride $q$ by $ND+(\ell+1)s_q+2q\ell E$. Summing and comparing with the first count proves (158). In particular the deletions need not agree across strides. Counting complementary indices in the varying $U_q$ instead of $B$ would require a different proof.

#### AJ.2 · Exclusion of the exact AI profile

For triples use the function $R$ in AI.2. Suppose it agrees with the true ranks throughout a sufficiently large plateau preceding the ramp at $i^2$. Write $\alpha=2^{-(i-4)/32}$. Throughout
$$
       (i-1)^2+w_{i-1}\le\log_2(1+t)\le i^2
$$
the prescribed rank is $\lceil\alpha t\rceil$. Set $N=2^{i^2-1}$, $A=2^{i^2-i}$. For large $i$ both $N$ and the entire interval $[A,4A]$ are in the plateau. We show that even this subset of the prescriptions is impossible.

Choose an integer $\ell\in[A,2A]$ with
$$
                    \lceil\alpha\ell\rceil-\alpha\ell\le\alpha/4.
$$
Here are the rounding details. Set $H=\lceil 8/\alpha\rceil$. Among $H+1$ fractional parts of $j\alpha$, $0\le j\le H$, two lie in the same one of $H$ equal subintervals. Thus for some $1\le h\le H$ and integer $p$ we have $\beta=|h\alpha-p|\le1/H$. If $\beta=0$ take a multiple of $h$ in the required interval. Otherwise
$$
 \beta\ge\frac{2^{-(i-4)}}{32\cdot 10^{31}},
$$
since $(h\alpha)^{32}-p^{32}$ is a nonzero integer multiple of $2^{-(i-4)}$ and $0\le h\alpha,p\le10$. The fractional parts of $\alpha(A+jh)$ for $0\le j\le\lceil1/\beta\rceil$ move by signed steps of size $\beta$ through at least one turn. One lies at zero or within $\beta$ below one, for either direction. Their indices are at most $A+2^{O(i)}\le2A$ for large $i$. This proves the choice.

Apply (159) with **fixed** $Q=9$. The genuine rank $r_3(9)\le6$ by three disjoint triples, independent of the large-length prescriptions. We have $\delta\ge\alpha$, $D\le\alpha/4$ and $E\le1$. Hence
$$
          (\alpha N-36\ell)/3\le N\alpha/4+10\ell,
          \qquad\text{so}\qquad \alpha N\le264\ell .
$$
But $\alpha N/\ell\ge 2^{i-2-(i-4)/32}\to\infty$. This contradiction uses only the large prescribed ranks and an actual small rank bound. It applies before every sufficiently late AI.3 ramp. It excludes that particular pattern of ranks, not the B1 hypotheses in general.

#### AJ.3 · Sensitivity to additive errors

Here is a precise negative test. Replace the numerical profile by $R^+(n)=\min\{n,R(n)+2\}$, leaving the large-length integer step profile unchanged. The new sequence is nondecreasing with increments at most one. For subadditivity, if either input is capped at its length use this increment bound, and otherwise use subadditivity of $R$. The product comparison still holds, since for $n\ge16$ the input factor is at most $1+3/16<2^{1/4}$ relative to $nD_{\rm AI}(n)$, where $D_{\rm AI}$ denotes the decreasing function in AI.2. For $n<16$ the factor is one. AI.2's product proof therefore applies. All lower row-capacity tests in (157) persist. The B1 objective gaps in AI.3 dominate the new rounding error, at most $O(1/R(\ell))$ in the log density on its range. Thus the selected blocks and fixed excess persist with the free branch changed to $R^+$.

For a numerical free branch of mass $m=R^+(N)$ and $\ell<N/(4Q)$, the middle deficit allowance in (159) is already at least $m/N$ for all large $N$. Indeed, if the length cap at $\ell$ is inactive,
$$
 R^+(\ell)-\ell m/N\ge2-3\ell/N>1 .
$$
If it is active, $\ell(1-m/N)\ge1$ for $\ell\ge2$ eventually. At $\ell=1$ it is $1-m/N$, which still exceeds $m/N$ eventually. Thus the precise statement is $ND\ge m$ in all cases, and (159) gives no exclusion, even with the true small $r_3(Q)$ in the left factor.

The numerical score branch also passes the **weaker version of (158) with $s_q$ replaced by $t_q$**. For $\ell\le\lceil N/P\rceil$, $m/N\le D_{\rm AI}(\lceil N/P\rceil)$ gives $ND\ge m$ as above. For larger $\ell$, $Q<P/4$ and $t_q=c\min(\lfloor L/q\rfloor,\ell-1)$ for the prescribed triple steps. Both factors after multiplication by $c$ are at least $m$, by (157)'s small-modulus argument and $c\ge2P$, $\ell-1\ge N/P$. Thus the right side is sufficient. There is no assigned common site set in this test, so it does not address the minimum covers $s_q$ or assert the modified ranks are realizable.

**Remaining implication.** The shared-site loss in (159) is at most $r_k(N)$, and one unit of allowed rank error at the window length already contributes $N$ on the right. To rule out exceptional blocks by these counts would require accumulating losses beyond that precision or using additional information about common placements. Neither AI nor B1 forces the exact ceilings used in AJ.2.

### AK. Squared window deviations overcome bounded additive errors

**Conclusion.** On a long enough interval of scales, the largest additive rank excess above the density at the top must grow. This rules out the two-site modification in AJ.3, even allowing any fixed additive error there. The result also applies to genuine optimizers at a single fixed price. It does not exclude B1 sequences in general.

#### AK.1 · A one-sided inequality across all strides

Use $[N]=\{0,\dots,N-1\}$. Let $K,L$ be positive integers, $Q=4K$, and assume $N\ge4Q^2(L+K)$. Take any real function $f$ on $[N]$ of sum zero. Suppose
$$
 \sum_{x\in P}f(x)\le E
$$
for every arithmetic progression $P\subseteq[N]$ with positive step at most $Q$ and at least $L$ terms, where $E\ge0$. Write $g$ for $f$ restricted to $[QL,N-QL)$ and extended by zero on all other integers. Then
$$
 \boxed{\displaystyle Q\sum_x g(x)^2\le96NE^2.}                 \tag{160}
$$
The hypothesis bounds sums from above only. A long negative deviation in one residue row need not have size at most $E$.

**Lower bound from a common function.** For $1\le q\le Q$ put $W_q(x)=\sum_{i=0}^{K-1}g(x+iq)$, with $x$ ranging over all integers. Write $\widehat g(\theta)=\sum_xg(x)e^{2\pi i x\theta}$. Orthogonality of the exponentials on $[0,1]$ gives
$$
 \mathcal W:=\sum_{q=1}^Q\sum_x W_q(x)^2
 =\int_0^1|\widehat g(\theta)|^2
         \sum_{q=1}^Q\left|\sum_{i=0}^{K-1}e^{2\pi i iq\theta}\right|^2d\theta .
$$
For each $\theta$, two of the $Q+1$ fractional parts of $j\theta$, $0\le j\le Q$, lie in a common interval of the partition into $Q$ equal half-open intervals. Their index difference gives $1\le q\le Q$ with distance of $q\theta$ to an integer at most $1/Q$. The $K$ phases for that $q$ span an arc of angle at most $2\pi(K-1)/Q\le\pi/2$. Rotate its midpoint to 1. Every real part is at least $1/\sqrt2$. A second use of orthogonality gives
$$
             \mathcal W\ge (K^2/2)\sum_x g(x)^2 .
$$
This step needs the same $g$ for every stride. Separate sets chosen for the individual moduli do not yield this bound.

**Upper bound by overlapping intervals.** Fix $q$ and one of its rows. Let $T$ be the sum of $f$ over that whole row. It has at least $L$ positions, so $T\le E$. Index the row by consecutive integers. Each window intersecting the retained interior is a segment there of length at most $K$, whose sum of $f$ equals its sum of $g$ on the full window. There are at least $L$ positions of the original row before and after that segment because the trim at either end is $QL$ sites.

Group the starts in row coordinates modulo $L+K$. In one group any two such segments have a gap of at least $L$ positions. Write their sums as $s$. In each group we claim
$$
              \sum_s(s-E)_+\le E-T,\qquad
              \sum_s(-s-E)_+\le E-T .
$$
For the second bound take just the $b$ segments with $s<-E$. Their complement in the full row consists of $b+1$ gaps each of length at least $L$, so $T-\sum s\le(b+1)E$. For the first bound take just the $b$ segments with $s>E$. If $b>0$, cover the row from its start through the end of the first segment, from the start of each selected segment through the end of the next, and from the start of the last through the row end. These $b+1$ intervals each have length at least $L$. They cover each selected segment twice and everything else once, so $T+\sum s\le(b+1)E$. Empty selections use $T\le E$.

Set $w=(|s|-E)_+$. By summing squares separately for the two signs, $\sum w^2\le2(E-T)^2$ within a group. Also $s^2\le2E^2+2w^2$. For the $q$ rows the nonnegative quantities $E-T$ sum to $qE$ by centering. Thus their squares sum to at most $q^2E^2$. For a given $q$, at most $N+(K-1)q$ starting integers can contribute, including windows starting outside $[N]$. Hence
$$
 \mathcal W\le 2Q(N+KQ)E^2+4(L+K)E^2\sum_{q=1}^Q q^2
 \le 3NQE^2 .
$$
Indeed $KQ\le N/16$ and $\sum q^2\le Q^3/2$ for $Q\ge4$. Compare with the lower bound and use $K=Q/4$ to get (160).

#### AK.2 · Consequences for actual ranks and scores

Take either $F(t)=r_k(t)$ with $a=1$, or $F(t)=C_v(t)$ with $a=1-1/k$ and **the same** $v>0$ at every length. Set $\delta=F(N)/N$, assume $\delta\le a/2$, and define
$$
 E_L(F,N)=\max_{L\le t\le N}\{F(t)-\delta t\}.
$$
For the size conditions of AK.1,
$$
 \boxed{\displaystyle E_L(F,N)^2\ge Q\delta(a-\delta)/192.}       \tag{161}
$$

For the rank take the indicator $u$ of a maximum free set. For the score take a maximizing set $B$ at $v$ and on each occupied site set $u(x)=1-\deg_B(x)/(kv)$, with zero elsewhere. Removing a single site gives $\deg_B(x)\le v$. Thus in both cases every nonzero value belongs to $[a,1]$ and $\sum u=F(N)$. On a progression of length $t$ the mass of $u$ is at most $F(t)$. In the score case each internal edge has all $k$ of its charges in the progression, and all additional charges only decrease mass. The affine pullback preserves all internal progressions. Consequently $f=u-\delta$ satisfies AK.1 with $E=E_L(F,N)$, which is nonnegative at $t=N$.

Write $V=\delta(a-\delta)$. Since $u^2\ge au$, we have
$$
 f^2\ge V+(a-2\delta)f.
$$
Each discarded end interval has length $QL\ge L$, hence sum of $f$ at most $E$. The interior sum of $f$ is therefore at least $-2E$. Using $0\le a-2\delta\le1$ and $2QL\le N/4$ gives $\sum g^2\ge3NV/4-2E$. If $E\le NV/8$, (160) now gives (161). Otherwise $E^2>N^2 V^2/64\ge QV/192$, since $NV=F(N)(a-\delta)\ge1/3$ by the singleton test and $Q\le N$.

#### AK.3 · Applying the bound to the two-site perturbation

Use the pre-ramp interval of AJ.2. Set $N=2^{i^2-1}$, $L=2^{i^2-i}$ and $\alpha=2^{-(i-4)/32}$. For all sufficiently large $i$, every $t\in[L,N]$ lies on the same AI plateau. Suppose actual triple-free ranks there satisfy $|r_3(t)-\alpha t|\le B_i$. Then
$$
 E_L(r_3,N)\le 2B_i,\qquad |\delta-\alpha|\le B_i/N .
$$
Take $K=\lfloor 2^{i/2}/32\rfloor$, $Q=4K$. We have $K\le L$ and $4Q^2(L+K)\le N$ eventually. If $B_i\le\alpha N/2$, then $\alpha/2\le\delta\le 3\alpha/2\le1/2$, so (161) forces
$$
                 B_i\gg\sqrt{Q\alpha}\gg 2^{15i/64}.            \tag{162}
$$
The same conclusion is immediate when $B_i>\alpha N/2$. The exponent follows from $(1/2-1/32)/2=15/64$. In particular AJ.3 has $B_i\le3$ on these intervals and cannot be the rank function of actual sets. This conclusion also tolerates growing errors $o(2^{15i/64})$. The argument requires no special fractional part of $\alpha L$.

#### AK.4 · Why the remaining implication is different

The maximum in (161) is an **additive** deviation, not a relative upper bound on the density change. B1 already demands a positive relative change at halving. More precisely, whenever $N$ is a late B1 selected length, $L\le\lceil N/2\rceil$ and $n=\lceil N/2\rceil$, B1 gives
$$
 E_L(r_k,N)\ge r_k(n)-(n/N)r_k(N)
            \gg_{k,a_0} r_k(N)/\log\log N ,
$$
where $a_0>1$ denotes the original fixed excess. This greatly exceeds the right scale of (161), which requires at most order $N^{1/6}$ in additive error because $Q^3\le N$. Thus (161) at the selected length points in a direction compatible with B1. AK.3 instead exploits the earlier plateau, whose existence B1 does not require.

**Numerical stress test for the rank conclusion.** In the notation of AI.2 take
$$
 R_*(n)=\min\{n,\lceil nD(n)+n^{1/3}\rceil\},\quad R_*(0)=0.
$$
This is only a numerical profile. It still increases by zero or one. Indeed the real expression before rounding, capped at $n$, is increasing and has derivative at most one where uncapped, since $D(n)+n^{-2/3}\le1$ there and $D$ is nonincreasing. On bounded intervals the expression is piecewise smooth with the cap changing at most once. Its density before rounding is nonincreasing, giving subadditivity, which survives taking ceilings. The correction is a vanishing relative error $n^{-2/3+o(1)}$. Keeping the AI step profile and changing its free branch to $R_*$ preserves the row lower-capacity tests and the AI.3 selection gaps since the correction is uniformly $o(1/w_i)$ over that selection range.

For $n=\lfloor N/2\rfloor$ and all large $N$, the caps are inactive. By monotonicity of $D$,
$$
 R_*(n)-(n/N)R_*(N)
 \ge n^{1/3}-(n/N)(N^{1/3}+1)\gg N^{1/3}.
$$
This passes the rank inequality (161) at every admissible $L,Q$ eventually. It makes no claim about realizability, the full window constraints in AK.1 or the simultaneous score inequalities at all prices. The test isolates what is lost by retaining just the largest rank deviation. A proof excluding all B1 sequences must also handle nonflat profiles.

### AL. One set of residue tests for the entire price interval

**Result.** This argument applies at each length whatever the shape of the rank profile. It excludes the two-line scores attached to AI and AK.4, even if one changes the step assignments. A different numerical score curve passes the resulting comparison. No conclusion excluding all B1 sequences follows yet.

#### AL.1 · A price comparison with a common divisibility bound

Fix $N\ge k\ge3$, $H>1$ and a real factor $t\ge1$. Write $F(v)=C_v(N)$, $r=r_k(N)$, and $\Delta=F(H)-r$. For $2\le q\le N$ let $n_{qi}$ be the actual lengths of the residue rows modulo $q$ in $[N]$. Define
$$
 G_q(v)=\sum_{i=0}^{q-1} C_{v/t}(n_{qi}),\qquad
 D_q=\max_{1\le v\le H}\big(F(v)-G_q(v)\big)_+ .
$$
Let $\lambda_q\ge0$ be arbitrary, and put
$$
 b=\max_{1\le d\le\lfloor(N-1)/(k-1)\rfloor}
              \sum_{q\mid d,\ q\ge2}\lambda_q .
$$
Then
$$
                  \boxed{\sum_q \lambda_q D_q\le tb\Delta.}       \tag{163}
$$
In particular the worst price can be chosen **separately** at each modulus. A bound on the sum at one common price would not justify interchanging the sum and the maxima.

**Proof.** At $v=1$, $F(1)=r$ by deleting a site per edge. The same reasoning at $1/t$ and restriction of a free maximum to the rows give $G_q(1)\ge r$. All score functions are maxima of finitely many affine functions of $1/v$. In particular they are continuous and piecewise affine in that coordinate.

Choose a common finite mesh $1=v_0<\cdots<v_s=H$ including all score breakpoints and a maximizing price for each $D_q$. On $[v_{j-1},v_j]$ fix one full-interval optimizer active on the entire segment, including the endpoints by continuity. Write $m_j,e_j$ for its size and edge count, and $e_{qj}$ for the count with step divisible by $q$. Use this same optimizer for all moduli. With $h_j=1/v_{j-1}-1/v_j$,
$$
 F(v_j)-F(v_{j-1})=e_j h_j,\qquad
 G_q(v_j)\ge m_j-t e_{qj}/v_j .
$$
The second comparison uses the actual sites in each row. An ordinary progression is internal to one row if and only if its step is divisible by $q$.

If the gap is positive at the right endpoint then $e_j<t e_{qj}$. Because $G_q$ is nondecreasing, the increase of the positive gap across this segment is at most $e_jh_j$. If the gap ends at zero, there is no positive increase. Therefore
$$
 D_q\le\sum_{j:e_j<t e_{qj}} e_jh_j
       \le t\sum_j e_{qj}h_j .                                  \tag{164}
$$
Indeed one sums up to the maximizing endpoint and can then extend the nonnegative upper bound to the entire mesh. For each segment $\sum_q\lambda_q e_{qj}\le b e_j$ by charging each step once with its total divisor weight. Summing and telescoping proves (163). The argument is valid for any choices of ties active on each segment. If $t=1$, direct restriction gives zero gap for every modulus.

#### AL.2 · Consequences for every B1 length, including nonflat profiles

For $t=2$, a positive gap requires **more than half** of the active progressions to have step divisible by $q$. For prime moduli use weights $\log p$, giving $b\le\log N$. For any $P\le N$, if $\Delta>0$ and $\eta>0$, all but at most
$$
                 \frac{2t\log N}{\eta\log P}                     \tag{165}
$$
primes in $[\sqrt P,P]$ satisfy **simultaneously** for every $1\le v\le H$
$$
             \sum_i C_{v/t}(n_{pi})\ge C_v(N)-\eta\Delta .
$$
This follows by summing the weights of primes with $D_p>\eta\Delta$. In particular, for fixed $\epsilon>0$, take $P=(\log N)^{1+\epsilon}$, $t=(\log N)^{\epsilon/3}$ and $\eta=(\log N)^{-\epsilon/3}$. Only a vanishing fraction is exceptional by the elementary prime count in AG.2.

A useful exact test for nonflat profiles uses
$$
 A_p=\sum_i r_k(n_{pi})-r,\qquad
 B_p(v)=\sum_i\big(C_{v/t}(n_{pi})-r_k(n_{pi})\big).
$$
Both are nonnegative. At every good prime, $A_p+B_p(v)\ge F(v)-r-\eta\Delta$. In particular if $A_p\le(1-2\eta)\Delta$, then $B_p(H)\ge\eta\Delta$. At least one row length has score ratio at price $H/t$ at least $1+\eta\Delta/(r+A_p)$ by weighted averaging. If the rank already gained nearly all of $\Delta$, this propagation need not occur. This distinction matters for B1, which imposes lower bounds on the shorter densities.

**A sufficient contradiction.** It suffices to force, on the required hypothetical sequence, primes of total log weight greater than $t\log N/\eta$ for which at some individually chosen $v_p$,
$$
         A_p+B_p(v_p)<F(v_p)-r-\eta\Delta .                      \tag{166}
$$
Equation (163) then fails. This is a test, not a conclusion that such primes exist.

#### AL.3 · The earlier nonflat model fails the joint test

Take the triples model in AI with the growing correction $R_*$ in AK.4 and scores $S_v(n)=\max(R_*(n),m_n-e_n/v)$ from AI.2. Use $P_n=\lceil\log_2(2n)\rceil^4$. Eventually $L_n=m_n$, $e_n=2P_nm_n$. The following two conclusions have different hypotheses.

**At the selected ramp lengths with the prescribed step counts.** Take $N=2^j$ from AI.3, $P=P_N$, $v=1024P$, $t=2$. This is below $H(N)=8P^2$ for large $j$. For $n=N,N/2$, both arguments $\lceil n/P_n\rceil$ are on the plateau immediately before the ramp. Write its density as $\alpha$. Thus $m_n=\alpha n+O(1)$ and $P_{N/2}/P=1+o(1)$. At these two lengths $R_*(n)/(\alpha n)\le2^{-1/64}+o(1)$, since the shift of one dyadic index changes $g$ by $O(1/w_i)$. As $2^{-1/64}<1-1/256$, the high branches win at the indicated prices. Consequently
$$
 S_v(N)-2 S_{v/2}(N/2)=(1/512+o(1))\alpha N>0 .
$$
The strict test $e<2e_2$ is impossible for the prescribed uniform step counts, since $e_2=2P\lfloor m_N/2\rfloor\le e/2$. This rejects that joint assignment at the selected lengths themselves.

**Without any prescribed step counts.** To test the entire numerical score family choose different lengths $N=2^j$, $j=i^2+3w_i$, $w_i=\lceil\log_2(i^2)\rceil$. These are original excess lengths of the model, not asserted to be B1 minimizers. Put $P=P_N$, $v=1024P$, $t=2$ again. Consider every prime $p\in[j^{3/4},j^{3/2}]$. For $n=N$ and for every actual row length $n=n_{pi}$ we have uniformly
$$
 i^2+\tfrac32 w_i-O(1)\le\log_2 n\le i^2+3w_i,\qquad
 \log_2 P_n=4w_i+O(1),\qquad P_n/P=1+o(1).
$$
Hence $n$ is after the ramp but before the next, and $\lceil n/P_n\rceil$ is before the ramp but after the preceding one. With $\alpha=2^{-(i-4)/32}$,
$$
 R_*(n)=(2^{-1/32}+o(1))\alpha n,\qquad
 m_n=(1+o(1))\alpha n .
$$
The errors are uniform since $n$ is exponential in $i^2$ and $\alpha=2^{-O(i)}$. Again the high branches win. Since the row lengths sum to $N$, each prime gives
$$
 S_v(N)-\sum_i S_{v/2}(n_{pi})=(1/512+o(1))\alpha N .
$$
But $\Delta\le (1+o(1))\alpha N$ in the model. The total prime log weight is $\gg j^{3/2}$ by AG.2, whereas (163) permits only $O(\log N)=O(j)$. This contradiction does not depend on how any steps were assigned. It rules out the numerical **score family** as an interval score, including errors $o(\alpha n)$ at the tested lengths and prices if $\Delta=O(\alpha N)$ persists. It does not rule out the rank formula $R_*$ by itself. The second test uses a common price, so even the pointwise version suffices for this example.

#### AL.4 · Why B1 alone has not given (166)

The following stress test keeps $R_*$ and changes the numerical scores. It checks the scope of (163), without asserting any underlying progression set. Put $d(y)=\min(1,D(y)+y^{-2/3})$ for real $y>0$, where $D$ is AI.2's decreasing function. Then $R_*(n)=\lceil nd(n)\rceil$ for $n\ge1$. Define
$$
 U_v(n)=\max\left\{R_*(n),\ \sup_{u\ge1} n d(n/u)(1-u/v)\right\}.
$$
This is increasing weakly in price, convex in reciprocal price and equal to $R_*(n)$ for $v\le1$. It never exceeds $n$. The AI.3 selected lengths retain fixed excess by taking $u=P_N$ at $v=8P_N^2$. The rank minimization is unchanged, and for $n\le N/((21/13)H\log N)$ one has $U_H(N)/N\le R_*(n)/n+1/N$ since positive branches use $u<H$. The additive $1/N$ is negligible relative to the density. Subadditivity of $R_*$ follows from the decreasing density before rounding.

**Test against (163).** For $H=H(N)$, let $t'=\min(t,H)$, which leaves all shorter scores at the tested prices unchanged if $t>H$. If $q\ge\lfloor t'\rfloor+2$, every row length $s$ satisfies $t's\le N$ eventually, uniformly since $H(H+1)=o(N)$ and $s\le N/q+1$. For any positive branch indexed by $u\ge t'$, use $u/t'$ on each row at price $v/t'$ to get
$$
 \sum_i U_{v/t'}(n_{qi})\ge N d(N/u)(1-u/v).
$$
Indeed $n_{qi}t'/u\le N/u$. If $u<t'$ use the free branch of each row instead. Subadditivity handles the full free branch. Thus $D_q=0$ for these moduli. At the remaining at most $\lfloor t'\rfloor$ moduli we have $D_q\le\Delta$ since all row sums dominate $R_*(N)$. Each remaining modulus is below the largest possible step for large $N$, hence $\lambda_q\le b$. This proves (163) for this numerical family for every choice of weights and reduction factor at large $N$.

Only the aggregate test has been passed. This construction does not supply an integer edge realization, an actual optimizer, the segment-by-segment incidence assignment in (164), or the full collection of earlier necessary conditions. Excluding all nonflat B1 profiles still requires an additional argument.

### AM. An exact threshold for (166)

**What is proved.** For each individual prime we can determine exactly when (166) holds for some allowed price. A sampling argument gives a sufficient condition without computing the shorter score curves. Integrating the critical thresholds gives a necessary inequality involving only the full score and shorter free ranks. These results do not establish the required lower bound on the total weight of qualifying primes.

#### AM.1 · Separate the individual test from the contradiction

Fix $N\ge k\ge3$, $H>1$, $F(v)=C_v(N)$, $r=r_k(N)$, $U=F(H)$ and $\Delta=U-r>0$. For a modulus $2\le q\le N$ let $R_q=\sum_i r_k(n_{qi})$ and $J_q(w)=\sum_i C_w(n_{qi})$ on the actual residue rows. Thus $R_q\ge r$. Fix $0<\eta<1$, put $c=\eta\Delta$, and let $t\ge1$. The local statement (166) at $q=p$ is
$$
         \exists v\in[1,H]\qquad J_q(v/t)<F(v)-c.                \tag{167}
$$
Indeed the left side of (166) before its inequality sign is $J_p(v/t)-r$. Necessarily $R_q<U-c$. At $t\ge H$ this necessary condition is sufficient by taking $v=H$. It does not follow from a strict excess alone. For example with $N=k=3$, $r=2$ and $U=3-1/H$, every residue partition with $q\ge2$ has $R_q=3$. There is no qualifying prime at these parameters. This finite example is not a B1 sequence.

For primes with (167), (163) gives
$$
       \eta\Delta\sum_{p\ {\rm qualifying}}\log p
        \ \le\ t\Delta\log\!\left\lfloor\frac{N-1}{k-1}\right\rfloor .
$$
The inequality is strict for a nonempty qualifying family by the strict gap. Thus the requested total log weight above $t\log N/\eta$ is impossible at any genuine finite instance. A proof that the B1 failure assumption forces it would constitute a contradiction to that assumption. The local statement and the weighted assertion must not be conflated.

#### AM.2 · Eliminate the price search

Let $g_j$ be the fewest ordinary edges on a $j$-subset of $[N]$, and $h_j$ the fewest edges with step divisible by $q$ on a $j$-subset. The latter minimum counts exactly the edges internal to the rows. It can also be found by minimizing the sum of the shorter ordinary minima over all allocations of $j$ sites among the rows. With $x=1/v$,
$$
       F(v)=\max_j(j-xg_j),\qquad J_q(v/t)=\max_j(j-txh_j).
$$
For either minimum table $b$, let $r_b=\max\{j:b_j=0\}$ and define
$$
         L_b(z)=\max_{j:b_j>0}\frac{j-z}{b_j},
                    \qquad r_b\le z<N .
$$
This is used only if $r_b<N$. It is positive by testing $j=N$. For $z\ge r_b$ the corresponding score at reciprocal price $x$ is at most $z$ exactly when $x\ge L_b(z)$. Equality holds at $x=L_b(z)$, and for $z>r_b$ strict inequality is equivalent to $x>L_b(z)$. These statements follow line by line, with the zero-edge lines handled by $r_b$.

Define $\theta_q(\eta)=0$ if $R_q\ge U-c$. Otherwise put
$$
 \theta_q(\eta)=\max_{R_q\le z\le U-c}
                  \frac{L_g(z+c)}{L_h(z)} .
 \qquad
 \boxed{\text{(167) holds exactly when }t\theta_q(\eta)>1.}      \tag{168}
$$
In particular equality at the threshold does not qualify. The ratio is at most one because $h_j\le g_j$ and only indices $j>z+c>R_q$ can maximize the positive numerator.

**Proof.** If (167) holds, set $z=F(v)-c>R_q$. Since $z+c>r$, $1/v=L_g(z+c)$, and the strict row comparison yields $tL_g(z+c)>L_h(z)$. Conversely take a point where this last strict inequality holds. If the point is $R_q$, continuity gives a point just to its right with the same strict inequality because the interval has positive length. Now $x=L_g(z+c)$ belongs to $[1/H,1]$ by monotonicity and the endpoint scores. At $v=1/x$ the full score is $z+c$ and the row sum is strictly less than $z$. This proves both directions.

Only finitely many tests are needed. Take the two endpoints and every change of active line in either $L_g(z+c)$ or $L_h(z)$. On a common linearity interval the numerator and denominator interpolate their endpoint values with the same coefficients. The denominator is positive, so their ratio lies between the endpoint ratios. No numerical optimization of a continuous function is required.

#### AM.3 · Proving (166) from rank data in a specified regime

For $R_q<z<N$, retain each site of a $j$-set minimizing $h_j$ independently with probability $s=R_q/z$. Delete at most one point per surviving internal edge. The surviving free rows together have at most $R_q$ points. Taking expectations gives
$$
                 sj-s^k h_j\le R_q=sz .
$$
Thus $h_j\ge(z/R_q)^{k-1}(j-z)$, so $L_h(z)\le(R_q/z)^{k-1}$. Evaluating (168) at $z=U-c>R_q$ and using $L_g(U)=1/H$ proves
$$
 \theta_q(\eta)\ge\frac1H\left(\frac{U-c}{R_q}\right)^{k-1}.
$$
Consequently a sufficient condition for (166) at a prime $p$ is
$$
 \boxed{\displaystyle
 R_p<U-\eta\Delta,\qquad
 t>H\left(\frac{R_p}{U-\eta\Delta}\right)^{k-1}.}                 \tag{169}
$$
In fact $v_p=H$ works in this regime. Replacing $U,H$ in the two tests by $F(v),v$ for any $1\le v\le H$, while **keeping the original** $c=\eta\Delta$, gives a sufficient test at that $v$ by the same proof.

**An exact interior example at the notebook price.** Take $N=5,k=3$, $H=8\cdot4^8$, $p=2$, $\eta=1/2$ and $t=10$. The full interval has four triples and free rank four by deleting its middle site. The parity rows have ranks two and two and only one internal triple. Hence $F(v)=\max(4,5-4/v)$ and $J_2(v/10)=\max(4,5-10/v)$. At $v=10$ the gap is $3/5>\Delta/2$, so (166) holds for this prime with a genuine full-set optimizer. At $v=H$ the gap is $6/H<\Delta/2$. This also gives $\theta_2=(1-\Delta/2)/4$ by (168). It refutes testing only the endpoint for necessity.

#### AM.4 · A simultaneous bound across all tolerances

Use the divisor budget $b$ and weights $\lambda_q$ of AL.1. Then
$$
 \boxed{\displaystyle
 \sum_q\lambda_q\int_0^1\theta_q(\eta)\,d\eta\le b .}             \tag{170}
$$
For clarity use $D_q(t)$ for AL.1's maximum gap with reduction factor $t$. For $0<u\le1$ and $0<\eta<1$,
$$
       u<\theta_q(\eta)
       \quad\Longleftrightarrow\quad D_q(1/u)>\eta\Delta .
$$
Integrating the indicator over the unit square gives
$\Delta\int_0^1\theta_q(\eta)\,d\eta=\int_0^1D_q(1/u)\,du$ since $0\le D_q\le\Delta$. The functions are monotone in their respective parameters. Endpoints have measure zero.

Fix the full-score segments and their optimizers once, independently of $u$. Use $h_j'$ for their reciprocal-price widths, $e_j$ for edge counts and $e_{qj}$ for internal counts. The first bound in (164) gives
$$
 D_q(1/u)\le\sum_{j:e_j>0} e_j h_j'\,{\bf1}_{u<e_{qj}/e_j}.
$$
One may refine the mesh separately for each $u$ while keeping the same full optimizer on each subsegment. The total widths add back to $h_j'$. Integrating gives at most $\sum_j e_{qj}h_j'$. Summing with weights and using the divisor constraint gives $b\sum_j e_j h_j'=b\Delta$, proving (170). This integrates the strict trigger, avoiding the divergent integral of $1/u$ that would arise from the coarser last bound of (164).

Substitute the lower bound from AM.3 over $0<\eta<(U-R_q)_+/\Delta$. This yields a necessary inequality without shorter score curves,
$$
 \boxed{\displaystyle
 \sum_q\lambda_q\frac{(U^k-R_q^k)_+}{kH R_q^{k-1}}
                   \le b\,(U-r).}                               \tag{171}
$$

#### AM.5 · The outstanding B1 implication

The exact missing assertion for this strategy is that B1 would force some $t\ge1$ and $0<\eta<1$ for which
$$
              \sum_{p:\ \theta_p(\eta)>1/t}\log p
                         > t\log N/\eta .
$$
No such implication has been derived. In particular (169) needs an upper bound on shorter ranks. B1 supplies lower density gains. Even the new integrated constraint (170) for prime log weights is compatible with AL.4's numerical curve, interpreted via its gap areas. Indeed for $p\ge3$ its gap is zero when $\min(t,H)\le p-2$, as shown in AL.4. Thus only primes $p<H+2$ can contribute, each normalized area at most $\min(1,1/(p-2))$, with the prime 2 charged at most one. Bounding by the sum over integers gives $O((\log H)^2)=o(\log N)$ at the prescribed polylogarithmic $H$. For these prime weights the available budget is of order $\log N$ by taking a prime between $\sqrt{\lfloor(N-1)/(k-1)\rfloor}$ and $\lfloor(N-1)/(k-1)\rfloor$ as the step, using AG.2. This compatibility test uses no claim of actual optimizer realization. Further information about genuine simultaneous step assignments is needed.

### AN. How one short interval can supply many primes

**Scope.** We give a lower bound for the total qualifying weight from a single shorter score, then test the missing hypothesis. Even integer step counts consistent with further subdivision at every modulus allow the B1 numerical conditions and too little qualifying weight. This leaves the question for actual sets open.

#### AN.1 · A lower bound with no prime-row optimizations

Use AM.1 with $0<\eta<1$, $t\ge1$. Write $W$ for the log weight of all primes satisfying (167), and $\vartheta(x)=\sum_{p\le x}\log p$. Take any integer $1\le n\le N$, set $Q=N/n$, and suppose for some $1\le v\le H$ and $0<\epsilon<1$ that
$$
          (1+\epsilon)Q C_{v/t}(n)< F(v)-\eta\Delta.          \tag{172}
$$
Then with $L=\lfloor1/\epsilon\rfloor$,
$$
 W\ \ge\ \vartheta(\epsilon Q)
  +\sum_{j=1}^{L}\big[\vartheta((1+\epsilon)Q/j)-\vartheta(Q/j)\big]
  \quad\text{if }(1+\epsilon)Q\le N.                           \tag{173}
$$
**Proof.** Partition each $p$-row into at most $\lceil Q/p\rceil$ consecutive pieces of length at most $n$. This many suffice since $n\lceil Q/p\rceil\ge\lceil N/p\rceil$. Discarding crossing edges can only increase the score, and each piece scales to an interval. Thus
$$
 J_p(v/t)\le p\lceil Q/p\rceil C_{v/t}(n).
$$
For $p\le\epsilon Q$, the multiplier is strictly below $Q+p$. On $Q/j<p\le(1+\epsilon)Q/j$ it is at most $pj$. This proves qualification. The intervals are disjoint because $j\epsilon\le1$ implies $(1+\epsilon)/(j+1)\le1/j$, and $Q/L\ge\epsilon Q$. Sum their weights. In fact the same proof permits $Q/j$ itself whenever it is prime. For several witnesses at the same $t,\eta$, take the union of the prime sets before counting, even if the prices $v$ differ.

For fixed $\epsilon$ and $Q\to\infty$, the prime number theorem in the form $\vartheta(x)\sim x$ used in B3 gives
$$
 W\ge (\epsilon(1+\textstyle\sum_{j=1}^L1/j)+o(1))Q.             \tag{174}
$$
Only finitely many endpoints are involved and a prime at an endpoint costs $O(\log Q)$. This yields a factor of order $\log(1/\epsilon)$ over using only the initial segment as the **fixed** tolerance is chosen smaller. No uniform asymptotic in shrinking $\epsilon$ is needed.

**Application to B1.** At selected lengths let $U/r\ge b>1$ eventually, for instance $1<b<\sqrt a$. Set $t=v=H$. If a shorter length $n\ge2$ has
$$
 \frac{\rho_k(n)}{\rho_k(N)}
 < \frac{1+(1-\eta)(b-1)}{1+\epsilon},
 \qquad
 \liminf \frac{Q}{H\log N}>
 \frac{1}{\eta\epsilon(1+\sum_{j=1}^L1/j)},                     \tag{175}
$$
along a subsequence for fixed $\eta,\epsilon$, then (172) follows from $C_1(n)=r_k(n)$ and (174) contradicts AM.1. For $t<H$ the same conclusion holds with $H$ in the liminf replaced by $t$ and $\rho_k(n)$ in the numerator replaced by $C_{H/t}(n)/n$. The latter version can use much longer intervals. These are conditional tests. In the free case B1 already has a strong mixed-prime bound. Its shorter-density inequalities have the wrong direction to provide (175).

#### AN.2 · Integer step counts consistent across all subdivisions

Here is a stronger test of that missing inference than checking (163) in isolation. Use the triples profile $d$ and $R_*(n)=\lceil nd(n)\rceil$ from AL.4, including $R_*(0)=0$. At each length take a free option of size $R_*(n)$ and zero cost. For every even integer $h\ge32$ with $h<n$, add an option of size and step counts
$$
 m(n,h)=\lceil n d(h)\rceil,\qquad
 a_s(n,h)={\bf1}_{hs<n}\lfloor (n-2s)d(h)\rfloor
 \quad(s=1,2,\ldots).                                          \tag{176}
$$
Write $e(n,h)=\sum_s a_s(n,h)$ and $S_v(n)$ for the largest size minus cost divided by $v$, with cost $e$ on these options. Use $a_s(n,h)=0$ also when $n\le h$. Counts are nonnegative, integral, nonincreasing in step and at most the number of possible triples at each supported step. At $n>h$, $a_1\ge m-3$ by rounding and $d(h)\le1$. Since $R_*(n)\ge3$ there, $S_v(n)=R_*(n)$ for $0<v\le1$.

For every modulus $2\le q\le n$, let $l_i$ be the actual row lengths. In row $i$ choose option $h$ if $l_i>h$, and the free option otherwise. Their sizes sum to at least $m(n,h)$ by monotonicity of $d$ and rounding. **For every step separately**,
$$
              \sum_i a_s(l_i,h)\le a_{qs}(n,h).                 \tag{177}
$$
Indeed if any row contributes then $\lceil n/q\rceil>hs$, so $n>qhs$. The capacities $(l_i-2s)_+$ sum to $(n-2qs)_+$ by counting possible triples of step $qs$. Multiply by $d(h)$, drop inactive rows and round down termwise. The free option at the parent uses just subadditivity of $R_*$. This comparison can be repeated down any tree of row subdivisions since the child options belong to the same tables.

Consequently with $e_q=\sum_{s\ge1}a_{qs}(n,h)$,
$$
 \sum_i S_w(l_i)\ge m(n,h)-e_q/w,\qquad q e_q\le e(n,h).        \tag{178}
$$
The second inequality groups consecutive blocks of $q$ decreasing counts. For $q\ge t$, taking $w=v/t$ and maximizing gives $\sum_i S_{v/t}(l_i)\ge S_v(n)$ at **every** price. Thus every qualifying prime is strictly below $t$. Uniformly in $t\ge1$ and $0<\eta<1$,
$$
                      W\le\vartheta(t^-)=O(t)=o(t\log n/\eta).
                                                                    \tag{179}
$$
The elementary upper bound follows by bounding the prime product on $(m,2m]$ by $\binom{2m}m\le4^m$ and summing over dyadic intervals. Moreover the first inequality in (178) supplies the actual numerical comparison used in (164) on each price segment with the same integer step table for all moduli. It also implies (146) by taking $w=1$ and summing over primes.

#### AN.3 · Checking persistent excess and selection

For $n>h$ each supported count is at least $(1-2/h)nd(h)-1\ge m(n,h)/2$ since $nd(h)\ge h d(h)\ge 16$. There are $\lceil n/h\rceil-1\ge n/(2h)$ supported steps. Hence a positive score at price $H$ requires $h>n/(4H)$. For $l\le n/((21/13)H\log n)$ and large $n$, every winning size is therefore at most $nd(l)+1$, including the free option. This gives the first B1 comparison since $1/n=o(d(n))$.

Now take $n=2^j$ in AI.3, $P=(j+1)^4$, $H=8P^2$, and $h=2\lceil n/(2P)\rceil$. This is an allowed option eventually. Its argument $\log_2(1+h)=j-4\log_2(j+1)+o(1)$ is before the current ramp. The gain in $g$ to length $n$ is at least $1/64$, and the correction in $d$ and the rounding at $n$ give vanishing relative errors. Since $e\le Pm$,
$$
             S_H(n)/R_*(n)\ge 2^{1/64}-o(1)>2^{1/128}.
$$
The rank function is unchanged from AK.4. In AI.3 the relative correction is $o(1/w_i)$ uniformly over the selection range, preserving the strict minimizer and the shorter-density bounds with $B=a=2^{1/128}$ (the latter for $l\le n/T$ also follow directly from $d(l)\ge D(h)$). Thus (179) holds even at the selected lengths.

**Limit.** These options can have slack in both size and step counts upon subdivision. They do not specify a subset whose restrictions give exact occupancies and exact triples simultaneously. The scores need not be optimal over actual subsets or satisfy every inequality derived by exchanging sites. The construction rules out deducing the required weight just from these numerical B1 and row comparisons. It does not refute A1 or exclude genuine B1 sequences.


### AO. Shared occupied runs and the cost of a qualifying prime

**Result.** Exact occupancy excludes the high step counts in AN, even after substantial perturbation. For genuine optimizers a decomposition by occupied runs gives a smaller prime budget than charging every prime divisor of every step separately. It can lower the sufficient weight for a contradiction. The missing direction is still to force that weight.

#### AO.1 · A high count forces its multiples

Let $B\subseteq[N]$ have size $m>0$ and let $a_s$ count its increasing $k$-term progressions of step $s$. Fix $s\ge1$. In the residue rows of stride $s$, split the occupied positions into maximal consecutive runs, of lengths $l_1,\ldots,l_b$. For every integer $j\ge1$,
$$
 a_{js}\ge \sum_i(l_i-(k-1)j)_+
          \ge \big(m-j(m-a_s)\big)_+.                            \tag{180}
$$
The first count uses only progressions inside individual runs. At $j=1$ it is exact, so $m-a_s=\sum_i\min(l_i,k-1)$. Use $\min(l_i,(k-1)j)\le j\min(l_i,k-1)$ and nonnegativity for the second inequality. With $e=\sum_s a_s$ this gives
$$
                 m-a_s\ge \frac{m^2}{2e+m}.                      \tag{181}
$$
Indeed $b'=m-a_s>0$. The integral of the convex function $(m-b'x)_+$ on $[0,\infty)$ is $m^2/(2b')$. Integrating its secant on each unit interval bounds this by $m/2+\sum_{j\ge1}(m-jb')_+\le m/2+e$.

**Application to AN.** Option (176) has $m-a_1\le3$ and $a_{\lceil n/h\rceil}=0$. Hence it cannot be realized if $m>3\lceil n/h\rceil$. More generally any set of the indicated size with $e\le Hm$ needs $m-a_s\ge m/(2H+1)$ for every $s$. At the selected lengths the full nonfree maximizing options of (176) have $e<Hm$ and $m\ge R_*(n)=n^{1-o(1)}$, whereas $H$ is polylogarithmic. Even deviations $o(m/H)$ in the first count and size with total cost $O(Hm)$ do not resolve this obstruction.

#### AO.2 · Accounting for edges shared by runs

Work at one length and one price segment from AL.1. Use an actual optimizer $B$ active there. A run here may be any arithmetic progression of $l\ge k$ occupied sites of step $s$, including a subrun. Its internal edges at step $js$ number $(l-(k-1)j)_+$. Assign nonnegative weights to runs so that **each actual edge** receives weight at most one from the runs containing it. Complete each edge to weight one with its own length-$k$ run. For example one may use all maximal runs for a fixed $s$, of length at least $k$, with unit weights, and then complete the uncovered edges. Different steps may be combined subject to the same edge constraints. There is always the choice of counting every edge alone.

Let $E_l=\sum_{j\ge1}(l-(k-1)j)_+$. For a prime $p$ write
$$
     b_p=\sum_{R:\ p\mid s_R} w_R E_{l_R},\qquad
     \sum_R w_R E_{l_R}=e .
$$
Here $s_R$ is the generating step of the run. If $p\nmid s_R$, an internal edge of the run has step divisible by $p$ exactly when $p\mid j$. Grouping the nonincreasing counts in blocks of $p$ gives at most $E_{l_R}/p$ such edges. Otherwise every internal edge contributes. Thus for the true count $e_p$,
$$
                 e_p\le e/p+(1-1/p)b_p .                         \tag{182}
$$
This also holds for a decomposition of the step table into nonnegative sums of the same run profiles. Occupied runs give a certificate without solving that numerical decomposition problem.

#### AO.3 · A bound simultaneous in primes and prices

Use $U=C_H(N)$, $\Delta=U-r>0$, $t\ge1$ and $D_p=D_p(t)$ of AL. Define $c=(k-1)/U$, $\alpha_p=1-t/p$ and
$$
 \Phi_p(x)=\int_0^x(\alpha_p+cy)_+\,dy
       =\frac{(\alpha_p+cx)_+^2-(\alpha_p)_+^2}{2c}\quad(x\ge0).
$$
On each mesh segment $j$ of AL.1 choose the preceding decomposition independently. Denote its prime masses by $b_{pj}$ and its reciprocal-price width by $h_j$. Then
$$
       \boxed{\displaystyle
       \Phi_p(D_p)\le t(1-1/p)\sum_j h_j b_{pj}.}                 \tag{183}
$$
For $p\ge t$ the left side is $(1-t/p)D_p+(k-1)D_p^2/(2U)$, including a positive quadratic cost at $p=t$.

**Proof.** Use a mesh containing all maxima. At its vertices let $y$ be the positive part of $F(v)-J_p(v/t)$. On a segment with increase from $y_-$ to $y_+>y_-$ and right endpoint $v$, one has $y_+-y_-\le e_j h_j$. By restriction of the segment optimizer and (182),
$$
 v y_+\le t e_{pj}-e_j
    \le t(1-1/p)b_{pj}-\alpha_p e_j .
$$
Deleting one site shows its degree is at most $v$, since a larger degree would improve the score. Therefore $ke_j\le v m_j$ and $(k-1)e_j\le v F(v)\le vU$. Consequently $(\alpha_p+c y_+)_+e_j\le t(1-1/p)b_{pj}$. Multiply by $h_j$ and use the increasing integrand to bound the increment of $\Phi_p$. Nonincreasing segments require no payment. Start at $y=0$ at price one, sum up to a maximum, and extend the nonnegative charges to the entire mesh. This proves (183).

For a chosen prime set $\mathcal P$ and nonnegative weights $\lambda_p$ set
$$
  \mathcal B=\frac1\Delta
    \sum_j h_j\sum_R w_{jR}E_{l_R}
                      \sum_{\substack{p\in\mathcal P\\p\mid s_R}}\lambda_p .
$$
For $d_0=\eta\Delta$ and qualifying primes $\mathcal Q=\{p:D_p>d_0\}$,
$$
 \sum_{p\in\mathcal P\cap\mathcal Q}
          \frac{\lambda_p\Phi_p(d_0)}{(1-1/p)\Delta}
                       \le t\mathcal B .                         \tag{184}
$$
This follows by summing (183). For $p\ge t$ with positive weight the substitution is strict on a qualifying prime. With $\lambda_p=\log p$, $\mathcal B$ is at most $\log\lfloor(N-1)/(k-1)\rfloor$ since $\sum_j e_jh_j=\Delta$. Each run pays for primes of its generating step only. One can minimize its segment cost over all permitted decompositions and tied optimizers.

**Using the result.** Restrict $\mathcal P$ to $p\ge ut$ for $u\ge1$. The qualifying weight in that range satisfies
$$
 \sum_{p\in\mathcal Q\cap\mathcal P}\log p
 \le\frac{t\mathcal B}
  {\eta(1-1/u)+(k-1)\eta^2\Delta/(2U)}.                          \tag{185}
$$
Use the smaller of this bound and AL's original upper bound. With $u=1$ the denominator is bounded below for fixed $\eta$ along B1 selected lengths since $\Delta/U$ is bounded away from zero. If all nonzero segment costs are covered by runs with steps at most $N^{o(1)}$ uniformly, this gives $o(t\log N)$ there. If they are all covered by step-one runs, (183) even gives $D_p\le (t/p-1)_+/c$ for every prime. No such decomposition is assumed for general optimizers.

AN.1 can now be tested against (184) by using its certified prime ranges as a subset of $\mathcal Q$. One must establish (172) or another source of qualifying primes independently. The improvement is on the upper bound and does not establish that missing input.

### AP. Exact row restrictions still leave a gap

**Theorem.** For each fixed $k\ge3$ there are nonempty families $\mathcal F_n\subseteq 2^{[n]}$ of actual sets with the following properties. Denote their free ranks by $R(n)$ and their score maxima by $S_v(n)$. All progressions and all costs are the ordinary ones on the integer interval.

1. The families are closed under subsets and **all complete residue rows**, rescaled to start at zero. At every node one may subdivide again. The rank is subadditive with increments zero or one. It agrees with the ordinary rank on any prescribed finite initial range and is $n\exp(-O_k(\sqrt{\log n}))$ or larger for all large $n$.
2. The first comparison of B1 holds with $S,R$. There are infinitely many starting lengths with fixed excess where B1 selects the starting length itself, with the required simultaneous density gains.
3. At each of these selected lengths, for every $t\ge1$ and $0<\eta<1$, **every** qualifying prime is less than $t$. In particular $W=O(t)$ uniformly. The same set gives the full score throughout its nonfree branch, and all of its row sizes, occupied pairs, internal progressions and intersections across moduli are exact.

The restriction is on which sets may compete. This is a separation of hypotheses, not a claim that $R=r_k$ at large lengths. In fact the construction deliberately leaves much better unrestricted competitors. It tests whether arguments using only the listed hypotheses could force the prime weight. It improves on the separate numerical step tables in AN.

#### AP.1 · A rank with small but persistent drops

Use base-two logarithms in the construction. Choose a fixed $A$ sufficiently large as specified below. For real $x\ge1$ put $z=\log_2 x$ and set
$$
 f(z)=\frac1{16}\sum_{i\ge8}
 \min\{1,\max\{0,(z-2^i+i/2)/(i/2)\}\},\qquad
 D(x)=2^{-A\sqrt z-f(z)}.
$$
The disjoint ramps have widths $i/2$ and end at $2^i$. Thus $f(z)=O(\log(2+z))$, $D$ is nonincreasing and $xD(x)$ increases with derivative at most one eventually. Indeed the slope of $A\sqrt z+f(z)$ lies between zero and one there, with one-sided derivatives at the corners. The digit construction of N.1 gives $r_3(l)\ge l\,2^{-C\sqrt{\log_2 l}}$ for all integers $l\ge2$ after increasing $C$. Choose $A$ so large that
$$
                A(1-\sqrt{15/16})>2C+2.
$$
In particular $lD(l)\le r_k(l)$ for every positive integer $l$. Take a sufficiently large fixed cutoff $n_0$ and define
$$
 R(n)=
 \begin{cases}
 r_k(n)&0\le n\le n_0,\\
 \max\{r_k(n_0),\lceil nD(n)\rceil\}&n>n_0 .
 \end{cases}
$$
The derivative bound gives increments zero or one including the join. For $a+b>n_0$, $R(a)+R(b)$ dominates $\lceil(a+b)D(a+b)\rceil$ by the decreasing density, omitting zero terms. It also dominates $r_k(n_0)$ by monotonicity and ordinary subadditivity applied to a split of $n_0$ between the two lengths. This proves subadditivity. The constant branch eventually ends.

#### AP.2 · Building separated blocks with simultaneous row bounds

For large $n$, let $1\le L\le 2\log_2 n$ be integral. Let $J$ be a positive integer satisfying
$$
              \tfrac12 nD(n)\le JL\le 2nD(n).
$$
We will place $J$ intervals of $L$ consecutive sites in $[n]$ with no ordinary $k$-term progression meeting two intervals. Write $B$ for their union, $m=JL$. In every row of stride $2\le q\le n$ and length $l$ we ensure
$$
 \begin{array}{ll}
 |B\cap\text{row}|\le (1+O((\log n)^{-2}))m/q,
       & q\le n^{1/16},\\
 |B\cap\text{row}|\le\lceil lD(l)\rceil,
       & q>n^{1/16}.
 \end{array}                                                     \tag{AP1}
$$
The constants are independent of $q,L,J$. The first estimate is an upper bound for each row, with a simultaneous choice of the blocks.

**Placement.** Put $b=\lfloor n D(2n^{15/16})/8\rfloor$. Choose a prime $P$ between $b/(16L)$ and $b/(8L)$, possible by the prime number theorem. In $[\lfloor P/4\rfloor]$ take a triple-free set of $J$ labels. Indeed the base-two log of the ratio of the digit lower bound there to $2nD(n)/L$ is at least
$$
     (A(1-\sqrt{15/16})-C-o(1))\sqrt{\log_2 n},
$$
by the bound on $f$ and $\log_2 P\le\log_2 n$. There are no nonconstant modular midpoints among the labels since the integer discrepancy is smaller than $P$ in absolute value. Apply the same uniformly random map $x\mapsto ux+v\bmod P$, with $u\ne0$, to every label. Distinct labels have images uniformly distributed on ordered pairs of distinct residues by solving for $u,v$. Take representatives $0\le y<P$, set $d=\lceil n^{1/8}\rceil$ and start the corresponding block at
$$
                  h(y)=4Ly+\lfloor y/d\rfloor.
$$
The blocks are disjoint and lie in $[b]$, since $h(y)+L\le(4L+1)P+L\le b$ for large $n$. Each point equals $(4L+1/d)y$ plus an error in $(-1,L-1]$. For three points in progression the error in their second difference is at most $2L$, forcing the integer second difference of their labels to vanish. The modular midpoint property makes all three labels equal. Apply this to consecutive triples of a longer progression. A row with $q>n^{1/16}$ has $l\le2n^{15/16}$ and $n/q\le2l$, so its intersection with $[b]$ has size at most $\lceil b/q\rceil\le\lceil lD(l)\rceil$.

**Simultaneous small strides.** For $q\le n^{1/16}$ the number of $0\le y<P$ with $h(y)$ in a particular residue class is at most
$$
          (P/q)(1+q/d+q^2d/P).
$$
In each full period of $qd$ inputs write $y=ad+r$ with $0\le r<d$. For fixed $r$ the start is $(4Ld+1)a+4Lr$. Put $g=\gcd(4Ld+1,q)$. The desired residue is hit $g$ times as $a$ traverses $q$ consecutive values if $4Lr$ matches modulo $g$, and zero times otherwise. Since $\gcd(4L,g)=1$ there are at most $d/g+1$ such $r$. This gives $d+q$ hits per period and the remaining part costs at most $qd$. The tilt $1/d$ prevents a fixed divisor of the block spacing from concentrating the starts.

Let $X$ be the number of selected starts in a class. Its expectation is at most $(1+o((\log n)^{-2}))J/q$ and its variance at most its expectation. Indeed the indicators for two labels have nonpositive covariance by the ordered-pair law. Chebyshev's inequality bounds the probability of $X>(1+2(\log n)^{-2})J/q$ by $O(q(\log n)^4/J)$. Summing over all classes and moduli costs $O(n^{3/16}(\log n)^4/J)=o(1)$ since $J=n^{1-o(1)}$. Fix a successful map. Summing the start bounds over the $L$ possible offsets proves (AP1).

#### AP.3 · Generators and closure

Choose $n_0$ large enough that the construction in AP.2 is available beyond it. First include all free sets at lengths at most $n_0$. At $n>n_0$ with $R(n)=r_k(n_0)$, include a maximum free set of $[n_0]$ embedded in $[n]$. At each remaining $n$ include the free set in AP.2 with $L=1,J=R(n)$. All these generators and their complete rows have sizes at most the prescribed ranks at their respective lengths. For the embedded set use its total size at lengths above the cutoff and ordinary freeness below. For the last construction only small strides need checking. Uniformly there $l=n/q+O(1)$ and $l\le\lceil n/2\rceil$, so
$$
   D(l)/D(n)\ge 2^{A(\sqrt{\log_2 n}-\sqrt{\log_2\lceil n/2\rceil})}
                    \ge 1+c_A/\sqrt{\log n}
$$
for large $n$. This absorbs the relative error in (AP1), the one-site rounding in $J$ and the $O(q/n)$ relative length error.

At $N=N_i=2^{2^i}$ for all sufficiently large $i$, use a further generator from AP.2 with
$$
 L=2^i,\qquad \gamma=1/(16k),\qquad
 J=\left\lceil(1+\gamma)R(N)/L\right\rceil .
$$
Denote it by $B_i$. Here $m=JL=(1+\gamma+o(1))R(N)$. Every **free subset** of every complete row has size at most its prescribed rank. For $q>N^{1/16}$ this is (AP1). For $\sqrt L\le q\le N^{1/16}$, $\log_2 l\le 2^i-i/2+o(1)$, so the last ramp gives $D(l)/D(N)\ge 2^{1/16-o(1)}>1+\gamma$. Again (AP1) suffices. For $1\le q<\sqrt L$ each block contributes a consecutive segment of the scaled row of length at least $\lfloor L/q\rfloor$. Disjoint consecutive groups of $k$ sites in each segment force any free subset to omit at least a fraction $1/k-O_k(1/\sqrt L)$ of its sites. Since $(1-1/k)(1+\gamma)<1$, (AP1) and $D(l)\ge D(N)$ suffice. At $q=1$ use the exact size $m$. In particular even the whole generator has internal free rank below $R(N)$.

Define $\mathcal F_n$ to consist of all subsets of all such generators and their complete rescaled rows of length $n$, including the unsplit generators. One may also include their reflections. A row of a row is a complete row at the product stride, since the indices have the form $a+q(b+sj)$ over their entire allowed range. Reflection permutes the rows and reverses their order internally. Thus these families have the asserted closure. The preceding bounds and the free generators prove that their free ranks are exactly $R(n)$.

#### AP.4 · The active price curves and the weight

No later $B_j$ can contribute a nonfree row at $N_i$. Such a row would have stride $q>N_j/(N_i+1)>2^j$ for $j>i$ and $i$ large, whereas every edge of $B_j$ is inside a length-$2^j$ block. At $N=N_i$ the only nonfree possibilities therefore come from subsets of $B_i$ or its reflection. Put $E_L=e_k([L])$, $e=JE_L$. Then **at every price**
$$
                    S_v(N)=\max\{R(N),m-e/v\}.                   \tag{AP2}
$$
Indeed every site has degree at most $k(L-1)/(k-1)<2L$ within its block by counting roles and possible steps. For $v\ge2L$ adding any missing site inside $B_i$ strictly improves the score there. At $v=2L$ the full block union scores below $R(N)$ since
$$
 E_L=\sum_{s\ge1}(L-(k-1)s)_+
     =L^2/(2(k-1))+O_k(L),\qquad
 (1+\gamma)(1-1/(4(k-1)))<1.
$$
Monotonicity handles all smaller prices. This establishes (AP2) against every allowed competitor, including arbitrary partial blocks.

At step $s$ the exact count is $a_s=J(L-(k-1)s)_+$. It decreases, so $p e_p=p\sum_{s\ge1}a_{ps}\le\sum_s a_s=e$. If $p\ge t$, restricting the **same** $B_i$ to its $p$ rows gives
$$
       \sum_j S_{v/t}(n_{pj})\ge m-t e_p/v\ge m-e/v .
$$
Restricting the free generator also gives at least $R(N)$. This proves the assertion on $W$ by (AP2) and the elementary estimate in (179). There is no rounding slack in the restrictions of $B_i$ and no incompatibility across different primes.

#### AP.5 · All B1 checks

At $N_i$, $e/(H m)=O_k(L/H)=o(1)$, so $S_H(N_i)/R(N_i)\to1+\gamma$. In fact the first comparison of B1 holds at all sufficiently large lengths $n$. If $S_H(n)=R(n)$, use subadditivity and monotonicity to get $R(n)\le\lceil n/l\rceil R(l)$ for $l\le n/T(n)$, where $T(n)=(21/13)H(n)\log n$. Otherwise a nonfree winner comes from $B_i$ at some stride $q\le L$, hence $n=N_i/q+O(1)$ and
$$
       S_H(n)/n\le (1+\gamma+o(1))D(N_i)
$$
by (AP1) or by the total size. Uniformly $\log_2 T(n)=(4k-3)i+O_k(1)$, so $l\le n/T(n)$ places $l$ before the final ramp and $R(l)/l\ge 2^{1/16}D(N_i)$. This proves the comparison.

Choose $a=1+\gamma/2$ and $B=a$ in B1 starting at $N=N_i$. Put $T=T(N)$ and $\sigma=\log a/(2\log T)$. Every eligible rival $l$ is at most $N/2$. If $1\le z=\log_2(N/l)\le\log_2 T$, then
$$
  \log_2\frac{R(l)/l}{R(N)/N}
       \ge \frac1{16}\min\{2z/i,1\}-o(1/i)>\sigma z .
$$
For $z\le i/2$ compare the slopes using $\log_2 T=(4k-3)i+O_k(1)$, and for $z\ge i/2$ use $\sigma z\le(\log_2 a)/2<1/16$. The error comes only from rounding at $N$. For $l\le N/T$ the preceding full-ramp gain exceeds $a$ eventually after rounding. This verifies the strict minimizer and every required shorter-density comparison of B1.

**Why this falls short of a genuine counterexample.** The restriction to a short prefix was used to control large strides. For example every $B_i$ lies inside $[N_i/8]$, so appending the last site creates no ordinary progression. It would improve the score at every price. The unrestricted free rank also exceeds the assigned rank eventually by the very digit lower bound used to choose $A$. Thus optimality against sites outside the family is essential to distinguish this example. The model proves no impossibility for arguments that use full interval optimality, or even the availability of all shorter consecutive subintervals as separate competitors.

### AQ. Testing a qualifying prime against every full optimizer

**Result.** One prime witnessing (166) at one price imposes inequalities on every other optimizer. Integrating these inequalities gives a strict improvement on the upper bound (163) for the qualifying family, without assuming long runs. A second calculation expresses the missing lower bound in terms of the exact price of reducing internal edges while keeping the size high.

#### AQ.1 · The simultaneous bound

Fix $U=C_H(N)$, $r=r_k(N)$, $\Delta=U-r>0$, $c=\eta\Delta$ for $0<\eta<1$. Use reciprocal price $x\in[h,1]$, $h=1/H$, and write
$$
 F_*(x)=C_{1/x}(N),\qquad G_p(x)=\sum_i C_{1/x}(n_{pi}).
$$
On each linearity segment of $F_*$ take a fixed optimizer of size $m(x)$ with $e(x)$ edges and $e_p(x)$ edges of step divisible by $p$. At vertices choose an adjacent segment optimizer. Thus $F_*=m-xe$, $F_*'=-e$ off the vertices, and $e$ is nonincreasing. Put
$$
 A_p=\int_h^1 e_p(x)\,dx,\quad B_p=h e_p(h),\quad
 d_H=h e(h),\quad d_*=\sup_{h\le x\le1} x e(x).
$$
Here $\int_h^1 e(x)\,dx=\Delta$, and $0<d_H\le d_*\le U/(k-1)$ by the degree bound. Let $\theta_p(\eta)$ be the threshold of AM. Then
$$
 \boxed{\displaystyle
 (2c+c^2/d_*)\theta_p(\eta)
            \le A_p+\frac{c B_p}{d_H+c}.}                        \tag{186}
$$
All primes use the same full optimizers. Their witnessing prices and reduction factors may differ.

**Proof.** Suppose $F_*(x_0)-G_p(t x_0)>c$. Set $z=F_*(x_0)-c$ and $q=h/x_0$. Here $r\le R_p<z$ and $0<q\le1$. For **every** $x$ the actual rows of its chosen optimizer give
$$
               t x_0 e_p(x)>m(x)-z=F_*(x)-z+xe(x).             \tag{187}
$$
Choose $x_1>x_0$ with $F_*(x_1)=z$. Integrating (187) from $h$ to $x_1$ and integrating the piecewise affine function by parts gives
$$
 t x_0 A_p>2\int_h^{x_1} x e(x)\,dx-h(U-z).
$$
The minus sign is important. On $[h,x_0]$ the integral without the factor two is at least $h(U-F_*(x_0))$. On $[x_0,x_1]$ the mass of $e$ is $c$, with density at most $e_0=e(x_0)>0$. Therefore
$$
       \int_{x_0}^{x_1} x e(x)\,dx\ge x_0 c+c^2/(2e_0).
$$
Indeed compare with density $e_0$ on the first interval of width $c/e_0$ and zero thereafter. The difference has integral zero and, after multiplication by $x-x_0-c/e_0$, is nonnegative pointwise. Substitution gives
$$
 t A_p> 2c+\frac{c^2}{x_0 e_0}+q(U-F_*(x_0)-c)
                   \ge 2c+c^2/d_*-qc.
$$
At $h$ itself (187) implies $t B_p>q(d_H+c)$. This pays for the endpoint term. Thus the right side of (186) times $t$ strictly exceeds $2c+c^2/d_*$. By AM the qualifying factors are exactly $t>1/\theta_p$ when $\theta_p>0$ (at $t=1$ restriction precludes a gap). Let $t$ decrease to that boundary. A zero threshold is immediate.

#### AQ.2 · Consequences for the required weight

For any nonnegative weights $\lambda_p$ put $b=\max_{1\le s\le\lfloor(N-1)/(k-1)\rfloor}\sum_{p\mid s}\lambda_p$. Weighting each edge by its own prime divisors gives $\sum_p\lambda_p A_p\le b\Delta$ and $\sum_p\lambda_p B_p\le b d_H$. Consequently
$$
 \sum_p\lambda_p\theta_p(\eta)
 \le \frac{b}{\eta}\,
       \frac{1+\eta d_H/(d_H+c)}{2+c/d_*}
 \le \frac{b}{\eta}\,
       \frac{1+\eta/(1+(k-1)c/U)}{2+(k-1)c/U}.                  \tag{188}
$$
With weights $\log p$, $b\le\log N$. At any common $t$, each qualifying prime has $t\theta_p>1$. Thus for a nonempty qualifying family
$$
 W<\frac{t\log N}{\eta}\,
       \frac{1+\eta/(1+(k-1)c/U)}{2+(k-1)c/U}.                  \tag{189}
$$
In particular the factor multiplying the old target is strictly less than $(1+\eta)/2$. At B1 lengths one may replace $c/U$ in (189) by $\eta(1-1/b_0)$ for any eventual lower bound $U/r\ge b_0>1$. The factor decreases as $c/U$ increases. A lower bound meeting (189) would already suffice. This is an upper bound, not evidence that the lower bound holds.

A second version uses $e_0\le e(h)$, hence $1/(x_0e_0)\ge q/d_H$. The same calculation yields
$$
          2c\,\theta_p(\eta)\le A_p+
             \frac{c(1-c/d_H)_+}{d_H+c} B_p.                    \tag{190}
$$
For $c\ge d_H$ this halves the old weight target. Equations (186) and (190) may be minimized prime by prime. For an actual set the two sums of weighted charges can be evaluated directly in place of $b\Delta$ and $bd_H$.

**A consequence for one short witness.** In AN.1 let $K_\epsilon=\epsilon(1+\sum_{j=1}^{\lfloor1/\epsilon\rfloor}1/j)$. At selected lengths with $U/r\ge b_0$, if (172) holds and $Q\to\infty$, then necessarily
$$
 \limsup\frac{Q}{t\log N}
 \le\frac{1+\eta/(1+\delta)}{\eta K_\epsilon(2+\delta)},\qquad
              \delta=(k-1)\eta(1-1/b_0),                        \tag{191}
$$
for fixed $\eta,\epsilon$ and $n\ge2$. Combine (174) with (189). The same argument applies to a union of certified prime ranges counted without duplication. The existence of a violating witness is open.

#### AQ.3 · Exact cost of the row reoptimization

For a real size $y\le N$ define the internal cost at a price cap $P>0$ by
$$
 {\cal H}_{p,P}(y)=
  \min_{\mu}\left\{\mathbb E_\mu e_p(Y)+
                P(y-\mathbb E_\mu|Y|)_+\right\},
$$
where $\mu$ ranges over distributions on subsets $Y$ of the full interval. The sites in each sample are shared by all its rows. In this minimum a different distribution is allowed for each prime. Then
$$
 {\cal H}_{p,P}(y)=\max_{0\le w\le P}
       \{wy-\max_Y(w|Y|-e_p(Y))\}.                              \tag{192}
$$
For a fixed $w$ the right side is bounded above by the cost of any distribution, since $0\le w\le P$. Conversely maximize the piecewise linear concave expression in braces. At an interior maximum the active sizes bracket $y$ by the two one-sided slopes. Mix two such active sets to give mean $y$. At $w=0$ choose an active size at least $y$ by the right slope. At $w=P$ choose an active size at most $y$ by the left slope. In each case equality holds. For $w>0$ the inner maximum is $wJ_p(w)$ by independent optimization in the rows.

Let $(m_j,e_j)$ be the full segment sizes and edge counts from AQ.1. For fixed $t\ge1$ one has the exact test
$$
 p\text{ qualifies}\quad\Longleftrightarrow\quad
      \exists j:\quad t{\cal H}_{p,H/t}(m_j-c)>e_j.              \tag{193}
$$
Indeed substitute $v=tw$ into (167) and multiply by $w$. One full line suffices for a strict gap and at a witnessing price some segment line is active. A positive witness in (192) cannot come from $w=0$, or from $tw\le1$ since $F(tw)=r\le J_p(w)$. This proves both directions including the price cap.

For example let $B_j$ be an optimizer on a segment, and compute $e_{pj}=e_p(B_j)$. The nonnegative saving
$$
       L_{pj}=e_{pj}-{\cal H}_{p,H/t}(m_j-c)
$$
is the best improvement over using that very set in the minimum. Qualification requires and suffices that $t(e_{pj}-L_{pj})>e_j$ on some segment. Measuring only the internal edges of the full optimizer gives an upper bound on the minimized cost. To use this identity for a lower bound one must limit the saving against **all** competing row assignments, including mixtures. This identifies the missing quantifier without assuming that a full optimizer is row-optimal.

#### AQ.4 · A factor of four away from the upper endpoint

There is a further saving by retaining the optimizer **sizes** on the earlier part of the reciprocal-price interval. With the notation of (186),
$$
 \boxed{\displaystyle
  4c\,\theta_p(\eta)\le
      A_p+\min\{1,3c/(d_H+c)\} B_p .}                            \tag{AQ4}
$$
In particular if $d_H=o(\Delta)$, the sufficient weight for a contradiction becomes at most $(1/4+o(1))t b/\eta$. The small endpoint cost is an extra hypothesis for that asymptotic statement. The finite bound holds without it.

**Proof.** At the witness $x_0$ from (187) put $d_0=x_0 e_0>0$. For $x<x_0$ the two optimality inequalities give $e(x)\ge e_0$ and $m(x)\ge m(x_0)$. Thus the portion $[h,x_0]$ pays at least $(1-q)(c+d_0)$ in $t A_p$, and $t B_p\ge q(c+d_0)$ (at $h=x_0$ take the same optimizer). The interval $[x_0,x_1]$ pays at least $c+c^2/d_0$ by the moment bound of AQ.1. For a discrete verification, on a segment $[x,y]$ of slope $-e'$ put $u=F_*(x)-z$, $w=F_*(y)-z$. Then $u-w=(y-x)e'$, $0\le w\le u$ and
$$
 (y-x)(u+xe')=xu-yw+(y-x)(u+w)
                 \ge xu-yw+(u^2-w^2)/e_0.
$$
Use (187) and telescope. Therefore
$$
 tA_p\ge (1-q)(2c+d_0+c^2/d_0)+q(c+c^2/d_0)\ge (4-3q)c.
$$
The last step uses $(d_0-c)^2\ge0$. Paying $3qc$ by $3ct B_p/(d_H+c)$ gives one bound. Alternatively add $t B_p\ge q(c+d_0)$ directly to the two original portions to obtain $t(A_p+B_p)\ge 2c+d_0+c^2/d_0\ge4c$. Pass to the threshold as before. This proves (AQ4).

For any nonempty qualifying family with weights $\log p$ this gives
$$
 W<\frac{t\log N}{4\eta}
       \left(1+\min\{1,3c/(d_H+c)\}\frac{d_H}{\Delta}\right).
$$
Use the smaller of this and the earlier bounds. The endpoint term cannot just be discarded. For instance, when $k=3$, $N=6$, $H=3$, $p=2$, $\eta=4/5$, the full score on $[1,3]$ is $\max(4,5-2/v)$ and the row score is $\max(4,6-2t/v)$. Here $\theta_2=11/30$ by the threshold test, $c=4/15$, and every winning five-site mask has exactly one step-two triple. Hence $A_2=1/6<4c\theta_2$. Indeed $\{0,1,3,4\}$ is free, and a single deletion from the six-site interval destroys at most four of its six triples, with equality at 2 or 3. The arithmetic gives $U=13/3$ and the critical reduction factor $30/11$ at $v=3$.

### AR. A lower bound from a joint choice of length and price

**What changes.** B1 failure alone gives, after a further selection, an explicit family of primes that must qualify. Membership uses shorter **free ranks** even when the reduced price is well above one. The same argument forces a negative moment bound on these ranks using the actual steps in one optimizer. The number of primes in the family remains uncontrolled from below.

#### AR.1 · The selection

Suppose $C_{H(M)}(M)\ge a r_k(M)$ along unbounded $M$, for some fixed $a>1$. Fix $\nu>0$ and $1<b<a^{1/(1+\nu)}$. In this section $\rho(l)=r_k(l)/l$. One can choose unbounded starting lengths $M$, with
$$
 T=(21/13)H(M)\log M,\quad K=\lceil\log\log M\rceil,\quad
 s=\frac{\nu\log b}{\log H(M)},\qquad
 \sigma=\frac{\log b}{2\log T},
$$
an eligible length $M/T<N\le M$, and $1<v\le H(N)$ with $F=C_v(N)>\sqrt b\,r_k(N)$. Here eligibility means $l\le M/K$ or $l=\lceil M/i\rceil$ for some positive integer $i$. For every eligible $M/T<l\le M$ and $1\le w\le v$,
$$
 \boxed{\displaystyle
   \frac{C_w(l)}F\le
   \left(\frac{l}{N}\right)^{1+\sigma}
   \left(\frac{\rho(l)}{\rho(N)}\right)^2
   \left(\frac wv\right)^s.}                                    \tag{194}
$$
For $l\le M/T$, $\rho(l)>\sqrt b\,\rho(N)$. The length is chosen by a new objective, not presumed to be the minimizer of B1 or the contact in B3.

**Proof.** Put
$$
 P(l)=\max_{1\le w\le H(l)}
       \frac{C_w(l)}{r_k(l)w^{s_l}},
 \qquad s_l=\nu\log b/\log H(l).
$$
The limsup of $P$ is at least $a/b^\nu>b$. Choose $b'$ strictly between $b$ and that lower bound. Along a sequence of $M$ one has $P(M)>b'$ and
$$
         \sup_{M/T<l\le M}P(l)\le(1+o(1))P(M).
$$
For a finite limsup take a sequence approaching it, since $M/T\to\infty$. For an infinite limsup take successive records. Throughout the range $H(l)/H(M)=1+o(1)$ uniformly. Freeze $h=H(\lfloor M/T\rfloor)$ and set
$$
       A(l)=\max_{1\le w\le h} C_w(l)/(r_k(l)w^s).
$$
Then $A(l)\le(1+o(1))P(l)$, since $0\le (s_l-s)\log w=o(1)$. Also $A(M)\ge(1-o(1))P(M)$. Indeed if the winning price exceeds $h$, sampling at retention probability $(h/w)^{1/(k-1)}$ gives $C_h(M)\ge(h/w)^{1/(k-1)}C_w(M)$. The frozen cap ensures the selected price is allowed at $N$.

Maximize
$$
                   \frac{A(l)}{\rho(l)}(M/l)^\sigma
$$
over the eligible lengths in $(M/T,M]$. Take $N$ attaining the maximum and $v$ attaining $A(N)$. By partition into consecutive pieces, $\rho(l)\ge(1-o(1))\rho(M)$ uniformly for eligible lengths in this range. For $l\le M/K$ the factor is at least $1/(1+1/K)$. For $l=\lceil M/i\rceil$ use $i$ pieces and $il/M\le1+i/M$ with $i=O(T)$. Comparing to $M$ now gives
$$
 \frac{\rho(N)}{\rho(M)}
 \le\frac{A(N)}{A(M)}(M/N)^\sigma\le(1+o(1))\sqrt b,\qquad
 A(N)\ge(1-o(1))b'/\sqrt b>\sqrt b.
$$
In particular $v>1$. B1's mixed-prime estimate gives $\rho(l)\ge(1-o(1))b'\rho(M)$ for $l\le M/T$ since $C_{H(M)}(M)\ge P(M)r_k(M)$. This proves the claim outside the selection range. Comparing the objective at $l$ with the one at $N$ and expanding the definition of $A$ gives (194) with no error term.

#### AR.2 · A family of qualifying primes computable from ranks

Fix this $N,v$ and **one** optimizer $B$ at $v$ of size $m$ and edge count $e$. Put $d=e/v=m-F>0$ and $\Delta=C_{H(N)}(N)-r_k(N)$. For $2\le q\le N$ write
$$
 n_q=\lceil N/q\rceil,\quad Q_q=N/n_q,\quad
 u_q=\frac{q r_k(n_q)}{r_k(N)},\qquad
 L_q(t)=\min\{\sqrt b,\ Q_q^{\sigma/2}t^{s/2}\}.
$$
Take any $t\ge1$, $0<\xi<1-1/\sqrt b$, and $\eta=\xi F/\Delta\in(0,1)$. Then
$$
 \begin{split}
 \mathcal P(t,\xi)&=\{p\le N:\ p\text{ prime},\
                           u_p<(1-\xi)L_p(t)\},\\
 \boxed{\displaystyle
 W(t,\eta)&\ge\sum_{p\in\mathcal P(t,\xi)}\log p .}               \tag{195}
 \end{split}
$$
Every member qualifies at the **same price** $v$.

**Proof.** The rounded lengths $n_q$ are eligible since $\lceil\lceil M/i\rceil/q\rceil=\lceil M/(iq)\rceil$ and taking a row cannot increase length. If $n_q\le M/T$, then $u_q\ge\rho(n_q)/\rho(N)>\sqrt b$ and the test is empty. Otherwise for $1\le t\le v$, monotonicity in length and (194) imply
$$
 \frac{J_q(v/t)}F\le \frac{q C_{v/t}(n_q)}F
 \le \frac{Q_q}{q}\,\frac{u_q^2}{Q_q^\sigma t^s}
 \le \frac{u_q^2}{Q_q^\sigma t^s}.                              \tag{196}
$$
The rank test makes this strictly smaller than $(1-\xi)^2$. If $t>v$, then $J_q(v/t)=R_q\le u_q r_k(N)<(1-\xi)F$. This proves (195). In particular $t$ need not be as large as the original $H(N)$.

**A sufficient contradiction threshold with the actual divisor cost.** Write $a_j$ for the number of step-$j$ progressions of $B$ and $e_q=\sum_{q\mid j}a_j$. Restricting $B$ to the same rows gives $J_p(v/t)\ge m-t e_p/v$. Consequently a nonempty certified family must satisfy
$$
 \sum_{p\in\mathcal P(t,\xi)}\log p
 < \frac{t d}{d+\xi F}
      \sum_j\frac{a_j}{e}
            \sum_{\substack{p\mid j\\p\in\mathcal P(t,\xi)}}\log p
 \le\frac{t\log N}{1+(k-1)\xi}.                                  \tag{197}
$$
Every prime on the left requires $t e_p/e>1+\xi F/d$ and $d\le F/(k-1)$ by the degree bound. If $v<h$ then $d/F=s$ since the smooth branch $(m-e/w)w^{-s}$ has an interior maximum at $v$. In that case the first multiplier is just $ts/(s+\xi)$. No derivative equality is assumed at the cap. Because all the primes use the same price, (197) can require far less weight than the general all-price estimate.

#### AR.3 · A joint constraint on the same occupied progressions

Whenever $u_q<\sqrt b$, necessarily $e_q>0$ and
$$
 \boxed{\displaystyle
       \frac{e_q}{e}\ge Q_q^{\sigma/s} u_q^{-2/s}.}               \tag{198}
$$
Indeed if $e_q=0$ the rows are free and $u_q r_k(N)\ge m>F$, impossible. Otherwise put $t=e/e_q$. Restriction gives $J_q(v/t)\ge F$. If $t>v$ this again contradicts the rank cap. Thus (196) applies and gives (198). This argument has no tolerance or exception set. With $\operatorname{rad}(j)$ the product of distinct prime divisors of $j$, it implies
$$
 \sum_{\substack{p\le N\\ u_p<\sqrt b}}
        (\log p) Q_p^{\sigma/s}u_p^{-2/s}
 \le \sum_j\frac{a_j}{e}\log\operatorname{rad}(j)
 \le\log\left\lfloor\frac{N-1}{k-1}\right\rfloor.                 \tag{199}
$$
Here and in the sum on the left $p$ denotes a prime, with $\operatorname{rad}(1)=1$. One can instead sum over all prime powers $q=p^a$ with weight $\log p$ and replace $\log\operatorname{rad}(j)$ by $\log j$. For each fixed $q$, (198) and $e_q\le e$ already force
$$
 \liminf(\log\log N)\log\frac{\rho(\lceil N/q\rceil)}{\rho(N)}
       \ge \frac{\log b\,\log q}{4(4k-3)} .
$$
Indeed $Q_q=q+O_q(1/N)$ and $u_q=(q/Q_q)\rho(n_q)/\rho(N)$, with the alternative $u_q\ge\sqrt b$ stronger. If step-one runs cover the entire cost, then $e_q/e\le 1/q$ by decreasing counts and the same argument gains another $\nu\log b\,\log q/(8(k-1))$ up to the cap. Even without such a cover, (182) and (198) require actual mass in runs whose generating steps carry the prime whenever the right side of (198) exceeds $1/p$.

#### AR.4 · A bound on all shorter lengths at the same selection

Fix $y>1$ and take **any** integers $n\le N/(\log N)^y$. Uniformly along the selected lengths,
$$
 \frac{\rho(n)}{\rho(N)}
 \ge b^{\min\{1/2,\ y/(4(4k-3))+\nu(y-1)/(8(k-1))\}}-o(1).     \tag{200}
$$
For $n\le M/T$ this follows from AR.1. Otherwise $n$ is eligible eventually, $Q=N/n\ge(\log N)^y$, and $Q\le T$. Let $P=Q/(\log\log N)^2$. Since $\sum_{p\le P}e_p\log p\le e\log N$, some prime $p\le P$ has $e_p/e\le\log N/\vartheta(P)$. Set $t=\vartheta(P)/\log N>1$ eventually. As in AN.1,
$$
 F\le J_p(v/t)\le p\lceil Q/p\rceil C_{v/t}(n)
      \le (1+(\log\log N)^{-2})Q C_{v/t}(n).
$$
If $t>v$, this gives $\rho(n)/\rho(N)\ge\sqrt b-o(1)$. Otherwise (194) gives at least $(1-o(1))Q^{\sigma/2}t^{s/2}$. Now $\log T=(4k-3+o(1))\log\log N$ and $\log t\ge(y-1-o(1))\log\log N$ by the prime number theorem. Substitution proves (200). In contrast to using separate selections, the fixed subdivisions, (195), (198) and (200) all concern one length and one price.

#### AR.5 · Local changes at every residue, with the same occupied sites

The scalar estimate (198) loses information on where the sites actually are. Here is a refinement. It allows the row price, the set of deletions and the set of additions to depend on **both** the modulus and the residue. At a tight bound the rows must pass full optimality tests even on the unoccupied sites.

Keep $u_q<\sqrt b$ and abbreviate
$$
 \Lambda_q=(Q_q/q)u_q^2Q_q^{-\sigma},\qquad
 \beta=d/F,\qquad z_{qi}=q m_{qi}/m,\qquad f_{qi}=q e_{qi}/e,
$$
where $m_{qi},e_{qi}$ count the occupied sites and edges in row $i$ of $B$ modulo $q$. Then $\sum_i z_{qi}=q$ and $\sum_i f_{qi}=q e_q/e$. Put
$$
 D_q(t)=\min\{\Lambda_q t^{-s},u_q r_k(N)/F+(1-t/v)_+\,q n_q/F\}
 \qquad(1\le t\le v).
$$
In fact $qC_{v/t}(n_q)/F\le D_q(t)$. The first bound is (196). For the second, $e(Y)\ge |Y|-r_k(n_q)$ by deletion, so the sharper expression $[t u_q r_k(N)/v+(1-t/v)q n_q]/F$ also works.

For any row let $D_x$ count the progressions in that row involving $x$ for which all other sites are occupied. This counts both the degree of a selected site and the cost of adding a vacancy. At price $w$ define
$$
 L_{qi}(w)=\max_S \sum_{x\in S}
 \begin{cases}
 D_x-w & x\in B,\\
 w-D_x & x\notin B ,
 \end{cases}
$$
where $S$ ranges over sets of sites in the row with no two in a common potential progression in the row. The empty set is allowed. Toggling membership on $S$ changes the profit $w|Y|-e(Y)$ by exactly this sum, since no edge can be affected twice. In particular $L$ dominates every positive single-site gain. One may also allow any simultaneous change and use its actual profit gain, including interactions, in place of this lower bound.

Define
$$
 \begin{split}
 g_q(z)&=\max_{1\le t\le v}
       \frac{((1+\beta)z-D_q(t))_+}{\beta t},\\
 G_{qi}&=\max_{1\le t\le v}
 \left(\frac{(1+\beta)z_{qi}-D_q(t)}{\beta t}
                      +\frac q e L_{qi}(v/t)\right)_+ .
 \end{split}
$$
Then for **every** array of nonnegative weights $\lambda_{qi}$ supported on the indicated moduli,
$$
 \boxed{\displaystyle
  \sum_{q,i}\frac{\lambda_{qi}}q G_{qi}
   \le\frac1e\sum_{(x,j)}\sum_{q\mid j}\lambda_{q,x\bmod q}.}     \tag{AR5}
$$
The outer sum at right runs over actual progressions of $B$ by start and step. In particular one can put extra weight on a residue only at the expense of charging edges **starting there**. Indeed
$$
    w m_{qi}-e_{qi}+L_{qi}(w)
        \le w C_w(n_q)\le w F D_q(t)/q,\qquad w=v/t.
$$
Rearrange to obtain $f_{qi}\ge G_{qi}\ge g_q(z_{qi})$. Each edge divisible in step by $q$ lies in exactly the row of its start, proving (AR5). The change used at one row is a comparison with its optimum. Such changes never have to coexist in a single new subset of $[N]$.

For example, taking $\lambda_{pi}=\log p$ gives the left side of (199) with each inverse power replaced by $q^{-1}\sum_i G_{qi}$ at $q=p$. The improvement follows from
$$
 \frac1q\sum_i G_{qi}\ge\frac1q\sum_i g_q(z_{qi})
      \ge g_q(1)\ge\Lambda_q^{-1/s}\ge Q_q^{\sigma/s}u_q^{-2/s}.
$$
The second inequality is convexity. For the third, $\Lambda_q\ge1$ by testing $t=1$ on the full restriction. If $t_0=\Lambda_q^{1/s}\le v$ use $t=t_0$. Otherwise use $t=v$ and $D_q(v)<1$. In particular when $t_0\le v$ we have the direct estimate
$$
 \frac{e_q}e-\Lambda_q^{-1/s}
       \ge \frac1e\sum_i L_{qi}(v/t_0).
$$
Equality $e_q/e=\Lambda_q^{-1/s}$ requires every actual row to attain $C_{v/t_0}(n_q)$, even a row shorter than $n_q$. Indeed the row scores sum to $F$ and each is bounded above by $F/q$. This forces all occupied degrees to be at most $v/t_0$ and all vacant degrees at least $v/t_0$. If $1<t_0<v$, every row also satisfies $m_{qi}=m/q$ and $e_{qi}=e_q/q$. To see this, the affine function $q(m_{qi}-t e_{qi}/v)/F$ touches $\Lambda_q t^{-s}$ from below at $t_0$. Their derivatives agree, giving $q t_0 e_{qi}/(vF)=s$. Summing gives $\beta=s$, and substitution gives both equalities. Thus a nonintegral mean row size already precludes exact equality at an interior contact.

#### AR.6 · Stability when the divisor bound is nearly attained

This also gives a quantitative test on *nonuniform* rows. Let $t_0=\Lambda_q^{1/s}\in(1,v)$, $s\le1$, and set
$$
 X_i=(1+\beta)z_{qi},\qquad Y_i=\beta t_0 f_{qi},\qquad
 \epsilon=\beta(t_0 e_q/e-1),\qquad
 A=\frac1q\sum_i |X_i-(1+s)|.
$$
For $0<h\le\min(1/2,t_0-1,1-t_0/v)$ define $\delta_i=h$ if $X_i\ge1+s$ and $\delta_i=-h$ otherwise. Then
$$
 \boxed{\displaystyle
 \epsilon\ge h A-2s h^2+
          \frac{t_0}{vF}\sum_i L_{qi}\big((1+\delta_i)v/t_0\big).}
                                                                  \tag{AR6}
$$
Indeed apply the changed row bound at $t=t_0/(1+\delta_i)$. After multiplication by $1+\delta_i$ it gives
$$
 Y_i\ge (1+\delta_i)X_i-(1+\delta_i)^{1+s}
                 +\frac{q t_0}{vF}L_{qi}\big((1+\delta_i)v/t_0\big).
$$
The second derivative of $u^{1+s}$ on $[1/2,3/2]$ is at most $4s$. Use the upper Taylor bound at one and average, noting that the mean of $Y_i-X_i+1$ is $\epsilon$. This proves (AR6). In particular $|\beta-s|\le A$ and
$$
 \frac1q\sum_i |X_i-(1+\beta)|\le 2A,\qquad
 \frac1q\sum_i |Y_i-s|\le A+\epsilon .
$$
For the latter use $Y_i-(X_i-1)\ge0$ at $t=t_0$ and its mean $\epsilon$.

As an example, along any sequence with $t_0-1$ and $1-t_0/v$ bounded below by positive constants, $t_0 e_q/e=1+o(1)$ forces $\beta/s\to1$, $A=o(s)$ and mean absolute deviation of $z_{qi}$ from one equal to $o(s)$. In fact for any sufficiently small fixed $h>0$ we have $h|\beta-s|\le o(\beta)+2s h^2$, first giving $\beta=O(s)$ and then $\limsup A/s\le 2h$. Let $h$ decrease to zero. This conclusion applies even if the parent price was selected at the cap. The hypothesis of near equality has not been deduced from failure.

**Unresolved.** Equation (195) is a lower bound with a possibly empty right side. The failure hypothesis supplies a simultaneous comparison of shorter score curves with shorter ranks, but no proof yet makes enough of those ranks fall below the threshold. A violation of (197) or (199) for every such selected sequence would give a contradiction. The stronger rank gains in (200) do not themselves imply such a violation.

### AS. When row reoptimization removes a prime entirely

The comparison below uses actual occupied pairs. It proves **nonqualification** in a range and tests the approach for every real price in the finite tables. In particular a large internal edge count on the parent by itself does not yield a qualifying prime.

#### AS.1 · A finite criterion for every price

Write $G_q^*(j)$ for the minimum mean number of internal edges among distributions on subsets of mean size $j$. It is the lower convex envelope of the internal cost table $h_j$ of AM. Equivalently, mix the two bracketing vertices of its lower hull. The graph lies below the table by using individual sets, and no distribution can give a point below the hull since expectations are convex combinations. Let $(m_i,e_i)$ run through the vertices of the ordinary lower hull from the free maximum up to $N$.

For any $t\ge1$,
$$
   C_v(N)\le J_q(v/t)\ \text{for every }v>0
       \quad\Longleftrightarrow\quad
   tG_q^*(m_i)\le e_i\ \text{for every }i .                      \tag{201}
$$
For sufficiency use the distribution attaining the row minimum to match the score of each full line in expectation. For necessity, a strict reverse inequality at $m_i$ gives $G_q^*(m_i)>0$. At this point take a positive supporting slope $w$ of the row hull, possible also at the right endpoint. Then $J_q(w)=m_i-G_q^*(m_i)/w$, and the full line at $v=tw$ beats this value. The free vertex always passes by restriction. At integer $m_i$ the lower hull can genuinely require mixing, so replacing it by the raw table needs justification.

If (201) holds at $t=q$, no factor $t\le q$ can qualify the modulus, by monotonicity in row price. The property for composite moduli follows recursively from the prime versions at the parent and the appropriate shorter lengths by subdividing complete rows again.

**Example.** For triples in $[8]$, $B=\{0,1,3,4,6,7\}$ has two edges, both internal modulo three. It is optimal at price 2, as is seen by enumerating the 256 masks. The ordinary hull vertices from rank up are $(4,0),(6,2),(7,6),(8,12)$. The internal hull from rank up is the line from $(6,0)$ to $(8,2)$. Charging the original set gives $3\cdot 2=6>2$, yet the optimized row cost at size six is zero. The modulus never qualifies at $t\le3$.

#### AS.2 · All triples with at most seven sites per row

**Theorem.** For $k=3$, $2\le q\le N\le7q$ and all $v>0$ one has $C_v(N)\le J_q(v/q)$. We prove the stronger integer comparison
$$
                 e_3(B)\ge q h_m,\qquad m=|B|,                  \tag{202}
$$
where $h_m$ is the minimum internal count at size $m$.

**Two bounds from the same endpoints.** Write $b=N-m$ for the number of holes. Among pairs of selected sites of equal parity, at most $\lfloor m/2\rfloor$ can have any given missing midpoint since the pairs at that midpoint are disjoint. Balancing the two parity sizes minimizes their total number of pairs. Hence
$$
             e_3(B)\ge \lfloor m/2\rfloor(\lceil m/2\rceil-1-b).
                                                                  \tag{203}
$$
For a parity class of size $a$, order the sites and consider its triangular array of pairs $i<j$. Take the first row followed by the last column, counting their common entry once. Repeat with both outer sites removed. The $l$-th path has $2a-4l+1$ entries when positive and strictly increasing midpoints. At most $b$ are missing. If the two class sizes are $a,a'$ this proves
$$
 e_3(B)\ge\sum_{u\in\{a,a'\}\ {\rm with\ multiplicity}}\,
           \sum_{l\ge1}(2u-4l+1-b)_+
       \ge\frac{(2m-N-1)^2}{4}-1 \quad(2m\ge N+1).                \tag{204}
$$
For the last inequality keep the first $j$ terms in each class without taking positive parts to get $2j(2m-N-1-2j)$. Round $(2m-N-1)/4$ to the nearest integer. The expression loses at most one. The first sum is minimized by the balanced parity split by convexity.

**Row costs.** For lengths 2 through 7 the following table gives the free rank and successive cost increments above it. They follow by checking at most 128 subsets, also reproducible by the exact count in the companion check.

| Length | Rank | Increments |
|---|---|---|
| 2 | 2 | none |
| 3 | 2 | 1 |
| 4 | 3 | 2 |
| 5 | 4 | 4 |
| 6 | 4 | 2, 4 |
| 7 | 4 | 1, 3, 5 |

All increments on each row are nondecreasing. To minimize the sum, first fill to the row ranks and then take the smallest available increments, in increasing order. Below the summed rank there is nothing to prove. We now assume $d=m-R_q>0$.

* If $N\le2q$ all rows are free. For $2q<N\le3q$, $m=2q+d$, $b\le q-d$ and $h_m=d$. The two factors in (203) are at least $q$ and $d$.
* If $N=3q+r$, $1\le r\le q$, then $m=2q+r+d$, $b=q-d$ and $h_m=d+(r+d-q)_+$. The second factor of (203) is $d+\lceil(r+d)/2\rceil-1$, at least $h_m$ when $r+d\le2q-1$. The first factor is at least $q$. At $r+d=2q$ the set is full, with $2q(2q-1)\ge2q^2$ edges.
* If $N=4q+r$, $1\le r\le q$, then $m=3q+r+d$, $b=q-d$, $1\le d\le q$, and $h_m=2d+2(r+d-q)_+$. For $r+d\le q$ the second factor of (203) is $d+\lceil(q+r+d)/2\rceil-1\ge2d$ since $q+r>d$. Otherwise the first factor is at least $2q$ and the second at least $d+q$.
* If $N=5q+r$, $1\le r\le q$, then $m=4q+d$, $b=q+r-d$ and $h_m=2d+2(d-r)_+$. For $d\le2q-1$ the second factor is $d+q-r+\lceil d/2\rceil-1\ge d+(d-r)_+$ since $r\le q$ and $\lfloor d/2\rfloor\le q-1$. The first factor is at least $2q$. At $d=2q$ the full set has $3q(3q-1)\ge6q^2$ edges.

Finally let $N=6q+r$, $1\le r\le q$. Here $m=4q+d$, $S=2m-N=2q-r+2d$ and
$$
       h_m=d+(d-r)_++(d-q)_++(d-q-r)_++(d-2q)_+ .
$$
For $q=2$, subtracting $qh_m$ from the balanced path sum in (204) gives, in order of increasing positive $d$, the lists $(2,2,4,4,6)$ at $r=1$ and $(0,2,2,4,4,6)$ at $r=2$. For $q\ge3$ compare $(S-1)^2/4-1$ with $qh_m$.

| Range | Comparison |
|---|---|
| $d\le r$ | $S\ge q+2d$ and $h_m=d$. The difference is at least $(q-1)^2/4-1+d(d-1)\ge0$. |
| $r<d\le q$ | $S-1\ge2q+d$ and $h_m\le2d$. The difference is at least $(q-d/2)^2-1\ge0$. |
| $q<d\le q+r$ | $S\ge q+2d$ and $h_m=3d-r-q\le2d$. The difference is at least $(d-(q+1)/2)^2-q-1\ge0$. |
| $q+r<d\le2q$ | $h_m=2S-6q$. Completing the square gives a difference at least $2q^2-2q-1$. |
| $2q<d\le2q+r$ | $h_m=2S-8q+d\le2S-5q$. The difference is at least $q^2-2q-1$. |

This proves (202). These are large moduli. The argument supplies no such result for arbitrary polylogarithmic moduli, the scale relevant to B1.

#### AS.3 · What changes under full reoptimization in the finite tables

At $t=q$ all 83,075 comparisons on positive-cost hull vertices passed (201) on the [recorded tables](../erdos142-occupancy-2026-12-26/scaling.log). For 969 of those same comparisons, charging the actual internal edges of the stored parent optimizer would instead give $q e_q>e$. For instance at $k=3$, $N=48$, $q=15$, the stored 17-site witness has one edge, which is internal. Optimizing the rows at the same size has zero cost. The conclusion for the listed tables holds at every real price by (201). Beyond the small exhaustive cases it depends on the correctness of the minima tables. It gives no general $t=q$ theorem.

### AT. All affine restrictions and zero qualifying weight

**A second separation result.** AP used only complete residue rows, with gradual density changes and the sphere order as a rank lower bound. Here we impose closure under **arbitrary affine restrictions and embeddings**, including all shorter consecutive intervals. We obtain zero qualifying weight at the selected lengths. The rank lower bound has an additional $\sqrt{\log\log n}$ in the exponent and the halving gains can now be bounded away from zero.

For each fixed $k\ge3$ there is a single sequence of hereditary families $\mathcal A_n$ of subsets of $[n]$ with these properties.

* If $Y\in\mathcal A_n$, $Y'\subseteq Y$, and $x\mapsto ux+v$ is a rational affine map with $u\ne0$ taking $Y'$ into $[l]$, its image belongs to $\mathcal A_l$. Thus arbitrary arithmetic windows, not only a particular partition, are allowed.
* Ordinary increasing progressions are counted without editing any edge. The restricted free rank $R$ is subadditive, has increments zero or one and can agree with the ordinary rank on any prescribed finite initial range. For large $n$ it satisfies
$$
             R(n)\ge n\exp(-O_k(\sqrt{\log n\log\log n})).
$$
* The score maxima $S_v$ and ranks $R$ satisfy the first comparison of B1, including along all intermediate lengths. B1 selects infinitely many of the starting lengths themselves. There, $S_H/R\to k/(k-1)$, yet no prime satisfies (166) at **any** $t,\eta$.

The families do not contain every subset of every interval. In particular they do not allow all one-site additions. We give the construction to identify where the full optimization hypothesis must be used.

#### AT.1 · A supply of separated clusters

Write $f(n)=\sqrt{\log n\log\log n}$ for large $n$, $D=\lceil(\log n)^4\rceil$, and $P=4k(D+1)$. For $L\in\{1,k\}$ one can place at least $n\exp(-C f(n))$ disjoint length-$L$ intervals in $[n/4]$ (meaning the first $\lfloor n/4\rfloor$ sites), with the following properties. Every ordinary $k$-term progression in the union is inside one interval. Every arithmetic progression window of at most $D$ terms meets the union in at most $k$ sites.

**Proof.** Use starts $Pa$ for labels $a$ in $[M]$ with $M=\lfloor n/(8P)\rfloor$. For positive integers $i,j$ with $i+j\le D$ require that
$$
                   ia+jc=(i+j)b\quad\Longrightarrow\quad a=b=c
                                                                   \tag{205}
$$
among these labels. To obtain them, take $d=\lceil\sqrt{\log M/\log(2D)}\rceil$ digits in base $B=\lfloor M^{1/d}\rfloor$ from $[u]$ with $u=\lfloor B/(2D)\rfloor$. Take a largest level of the sum of digit squares. There are no carries in (205). A strict convex combination of two distinct equal-norm vectors has smaller squared norm. This proves (205). The level has at least $u^d/(1+du^2)$ members, whose logarithm is at least
$$
       \log M-O(d\log(2D)+(\log M)/d+\log(2d))
                  \ge\log n-C f(n)
$$
for a constant $C=C(k)$, since eventually $u\ge M^{1/d}/(8D)$.

Three occupied terms of a window of length at most $D$ satisfy a relation of the form (205) with positive coefficients of sum at most $D$, by their indices in the window. The within-block offsets give an error of absolute value at most $D(k-1)<P$. The label discrepancy is a multiple of $P$ after scaling, so is zero. All three labels therefore agree. If there are more than three occupied terms, use overlapping triples of them. The same reasoning applies to each consecutive triple of an ordinary $k$-term progression. This proves both properties, also when $L=1$.

#### AT.2 · Simultaneous protection of the earlier lengths

Choose $C$ as above, $A>4(C+1)$ and $B_0>A+C+2$. Fix a sufficiently large integer $N_1$ and put $N_{i+1}=N_i^{16}$. At $n=N_i$ we will take
$$
          J_i=\lfloor n\exp(-A f(n))\rfloor,\qquad R_i=(k-1)J_i
$$
and use $J_i$ clusters of length $k$ as a generator $B_i$. Thus $R_i$ is its internal free rank. The $kJ_i$ total sizes are less than $R_{i+1}$ for large enough $N_1$. At every $n\ge N_1$ also take a free generator $F_n$ of $\lfloor n\exp(-B_0 f(n))\rfloor$ singletons. This size increases weakly with $n$ eventually, and at $N_i$ it is at most $R_i$.

For either generator at length $n$, we can ensure that for each earlier $N_j<n$ every arithmetic progression window in $[n]$ of **at most** $N_j$ terms meets the generator in at most $R_j$ points. If $N_j\le D$ this follows from AT.1 and $R_j\ge k$. For the others sample the required number $J$ of clusters uniformly without replacement from the $M'$ available in AT.1. At any earlier protected length, for all large $N_1$,
$$
                    J/M' \le R_j/(100k N_j).                    \tag{206}
$$
Indeed for $B_i$, $N_j\le n^{1/16}$, so $f(N_j)\le f(n)/4$ and $A-C>A/4$. For $F_n$, use $f(N_j)\le f(n)$ and $B_0-C>A$. These margins absorb all fixed factors and rounding.

A fixed window touches at most $N_j$ of the available clusters. To contain more than $R_j$ selected sites it must touch at least $l=\lfloor R_j/k\rfloor+1$ selected clusters. A specified $l$-tuple of distinct clusters is included with probability at most $(J/M')^l$ by sequential sampling. Thus the probability of a violation is at most
$$
                 \binom{N_j}{l}(J/M')^l\le(\mathrm e/100)^l .
$$
Here $\mathrm e$ is the base of natural logs. Since $R_j\ge\sqrt{N_j}$ eventually, when $N_j>D$ one has $l>(\log n)^2/k$. There are at most $n^3$ windows (allow the singleton case separately if needed) and at most $n$ earlier lengths. The union bound is less than one for all large $n$. Choose a successful sample at every length, for instance the first in a fixed order. This argument requires no probabilistic independence across lengths.

#### AT.3 · Full affine closure and ranks

Take as sources the generators just constructed and all subsets of intervals in the prescribed finite initial range. Choose $N_1$ large enough that the sizes of the initial sources are below $R_1$. Let $\mathcal A_l$ consist of all rational affine images of subsets of individual sources that land in $[l]$, using nonzero slope. The family has the stated closure by composition and taking preimages of subsets. Since affine injections preserve and reflect progressions, the rank is nondecreasing by inclusion into a larger interval and has increments at most one by removing the last site. Splitting an interval shows subadditivity. The sets $F_n$ give the lower bound at every large length.

A later source cannot put more than $R_i$ sites into $[N_i]$. Indeed the integers in the source interval whose images are integral in $[N_i]$ form a single finite arithmetic progression, possibly empty or a singleton. Integrality is a single linear congruence after clearing denominators, and the interval condition is a real interval even for negative slope. Injectivity bounds the number of terms by $N_i$. Apply AT.2. Every source at a smaller length has size at most $R_i$ by the size choices. These arguments include maps that expand gaps as well as maps that compress them.

At $N_i$ only $B_i$ can contribute more than $R_i$ sites, and its induced progressions are exactly $J_i$ disjoint $k$-tuples. A maximum free subset omits one site per tuple. Within one tuple the best score is $\max(k-1,k-1/v)$. Consequently
$$
             R(N_i)=R_i,\qquad S_v(N_i)=J_i\max(k-1,k-1/v).
                                                                  \tag{207}
$$
This uses the genuine optimization over all allowed images and subsets.

#### AT.4 · B1 holds and every candidate prime fails

For large $n$, a score winner can be chosen either free or from the cluster sources. Indeed the finitely many initial sources are eventually smaller than $R(n)$. Every progression of a nonfree image then has the **same** step $s<n$, since all source progressions have step one. Choose a prime $p\le(\log n)^2$ not dividing $s$, possible since $\vartheta((\log n)^2)>\log n$ eventually. For a free winner take $p=2$. Its $p$ rows are all free. Partition them into pieces of length at most $l$ and rescale. By closure,
$$
                  S_v(n)\le(n/l+p)R(l).
$$
For $l\le n/((21/13)H(n)\log n)$ this is the mixed-prime comparison of B1 with relative error $o(1)$, uniformly in price.

Now set $N=N_i$, $m=kJ_i$ and $a$ any fixed number strictly between one and $k/(k-1)$. By (207) the starting score exceeds $aR_i$ eventually. For every $q\ge2$ the $q$ rows of $B_i$ itself are free, since no edge has step divisible by $q$. Thus $qR(\lceil N/q\rceil)\ge m$. For $l\le N/K$, $K\to\infty$, take $q=\lceil N/l\rceil$ to get
$$
       \frac{R(l)/l}{R_i/N}\ge\frac{k}{k-1}\frac{N}{ql}
                       \ge \frac{k}{k-1}(1+1/K)^{-1}.
$$
For the other eligible rivals $l=\lceil N/q\rceil>N/T$, $q\ge2$, use $q=O(T)$ to obtain the same lower limit uniformly. These bounds exceed $a$ eventually. With $B=a$ in B1, the competing power factor is at most $T^\sigma=\sqrt a$. Therefore $N$ is the strict minimizer, and all required shorter-density gains hold. Finally, for every prime $p\le N$,
$$
         \sum_j S_{v/t}(n_{pj})\ge \sum_j R(n_{pj})\ge m\ge S_v(N)
$$
at every $v,t>0$. Hence $W=0$.

**What the example proves.** Exact sites, every arithmetic window, subadditivity, unit rank increments and the numerical B1 comparisons still do not force even one prime in this restricted optimization problem. It does not satisfy arbitrary insertions. For example $B_i$ is inside the first quarter, and appending $N_i-1$ creates no progression since two earlier terms of any progression ending there would force its last site below $N_i/2$. This gives an immediate unrestricted score improvement. In particular (207) is not an interval optimum among all subsets. One should not apply AT as a counterexample to A1.

### AU. What full interval optimality forces at a cluster boundary

For triples we can separate the freedom to change a genuine optimizer from the requirement to keep using the same sites in all its rows. The first test excludes an infinite class of configurations even if their clusters span the whole interval. The second shows a limitation of a possible construction of free competitors.

#### AU.1 · Exact counts at vacancies

Let $L\ge3$, $Q=2L-1$ and $B=\bigcup_{a\in A}(a+[L])\subseteq[N]$. Suppose the starts satisfy
$$
            |a+c-2b|\ge Q\quad (a,b,c\in A\text{ not all equal}).
                                                                  \tag{208}
$$
Repeated starts are included. Thus distinct starts are separated by at least $Q$. Every triple in $B$ lies in a single block because the offsets have second difference at most $2(L-1)$. Let
$$
  E_a(h)=\#\{(b,c)\in A^2:a+c-2b=h\},\qquad
  M_a(h)=\#\{\{b,c\}\subset A:b<c,\ b+c-2a=h\}.
$$
Write $d_B(x)$ for the number of triples created by inserting the vacant site $x$. Whenever the indicated site lies in the interval,
$$
 \begin{aligned}
 d_B(a+L)&=\lfloor L/2\rfloor+E_a(-Q)+2M_a(Q)+M_a(Q+1),\\
 d_B(a-1)&=\lfloor L/2\rfloor+E_a(Q)+2M_a(-Q)+M_a(-Q-1).
 \end{aligned}                                                   \tag{209}
$$

**Proof.** With $a+L$ as an endpoint and partners $b+v$ at the midpoint and $c+u$ at the other endpoint, $a+c-2b=-L-u+2v$. In the same block there are $\lfloor L/2\rfloor$ choices. Otherwise the only possibility is $-Q$, attained just at $u=L-1,v=0$. These give distinct sites. With $a+L$ as midpoint, the two partner starts have discrepancy $2L-u-v$ from twice $a$. Only $Q,Q+1$ are possible. The starts must differ since equal starts would have to be at distance $L$ or a half-integer from $a$. There are two offset choices in the first case and one in the second. Reflect for the other site.

**An unconditional exclusion for genuine optimizers.** Suppose $|A|\ge2$ and all the starts are congruent modulo a common integer $P\ge2L$. Then $B$ cannot optimize $C_v(N)$ at any $v>\lfloor L/2\rfloor+1$. Take the second smallest start $a$. The site $a-1$ is available even if both extremes of $B$ touch the boundary. The terms at $Q,-Q$ vanish by divisibility. In $M_a(-Q-1)$ at least one partner is below $a$, so that partner must be the smallest start and the other is determined. Equation (209) gives $d_B(a-1)\le\lfloor L/2\rfloor+1<v$. Inserting the site strictly improves the score. In particular this excludes the separated generators in AT with $k=3$ at the original large price without using their prefix placement. It also excludes general common spacings $P\ge2L$ when $L=o(v)$.

**Without a common spacing.** If $a$ is the $j$-th start in increasing order, $j\ge2$, each negative $M_a$ in (209) has at most $j-1$ pairs. Therefore every genuine optimizer of this shape must have
$$
                 E_a(Q)\ge v-\lfloor L/2\rfloor-3(j-1).          \tag{210}
$$
If the previous gap is strictly less than $2Q$, replacing $a$ in an $E_a(Q)$ solution by its predecessor makes the discrepancy strictly between $-Q$ and $Q$. By (208) all three resulting starts coincide, leaving at most one such pair. Thus for $3(j-1)<v-\lfloor L/2\rfloor-1$ the previous gap is at least $2Q$. The reflected statement holds at the upper end. For every divisor of $Q$ the pairs in (210) satisfy the same midpoint congruence simultaneously. For fixed $a$, each partner belongs to at most two ordered pairs, since either role determines the other. The requirements are pointwise. They do not assert that a general optimizer is a block union.

#### AU.2 · A sharp obstruction to periodic replacements

One might try to replace each three-site block by a free pattern chosen by its start modulo $P$. There is a sharp limitation independent of the period. Take $L=3$, $Q=5$ in (208). To each residue $i\bmod P$ assign a finite integer offset set $T_i$. Suppose that for **every** finite set of starts satisfying (208), the union of $a+T_{a\bmod P}$ is triple-free on the integer line. Then
$$
                         \sum_{i\bmod P}|T_i|\le2P.             \tag{211}
$$
The constant is attained by $T_i=\{0,1\}$ for all $i$. Thus no universal rule of this type has mean output exceeding the two sites available by ordinary deletion, even before clipping to an interval.

**Proof.** Group the displacements by the target residue instead of the start. Let $O_r=\{u:u\in T_{r-u}\}$, indices taken modulo $P$. This rearranges the individual entries bijectively. For $r+s=2t\bmod P$ and $u\in O_r,w\in O_s,v\in O_t$ one must have
$$
                           |u+w-2v|\le4.                         \tag{212}
$$
Otherwise take a target triple of residues $r,t,s$ with arbitrarily large positive step in the class $t-r\bmod P$. Subtract $u,v,w$ respectively to get three starts. The indicated ordering has discrepancy at least five, the other two choices of midpoint have discrepancies tending to infinity, and repeated-start discrepancies also tend to infinity. The resulting starts satisfy (208) but their images include the target triple.

Each nonempty $O_r$ has diameter at most two by (212) with equal residues and repeated choices. Write $z$ for the number of empty columns. If $z\ge P/3$ the bound follows. Otherwise let $D$ be the diameter of all displacements together. If $D\le2$ each original $T_i$ is a free subset of at most three consecutive sites, giving the result. Assume $D\ge3$. Translate the displacements for the following calculation so the minimum is zero. For nonempty columns write $l_r,h_r$ for their extremes. Reflect residues about a column containing $D$. At least $P-2z$ residues and their reflections are both nonempty, and on those pairs (212) gives $l_r+l_{2t-r}\ge2D-4$. Hence $\sum l_r\ge(P-2z)(D-2)$. Reflecting about a column containing zero likewise gives $\sum(D-h_r)\ge(P-2z)(D-2)$. Both sums are over the nonempty columns. Therefore
$$
 \sum_r|O_r|\le(P-z)(1+D)-2(P-2z)(D-2)
               =2P-(D-3)(P-3z)\le2P .
$$
This rules out a universal replacement rule. It allows a construction that uses additional structure of the particular starts or changes different clusters jointly.

#### AU.3 · A separate obstruction for starts divisible by five

For the critical spacing in AV one can restrict the input much more than in AU.2. Suppose that for every finite triple-free $A\subset\mathbb Z$ the union of $5a+T_{a\bmod m}$ over $a\in A$ is triple-free, with fixed period $m\ge1$ and finite integer offset sets. Then
$$
                      \sum_{i\bmod m}|T_i|\le 8m/3 .           \tag{AU3}
$$
In particular no such universal periodic rule can retain three sites per start on average, even under this restricted hypothesis. The bound is not claimed sharp.

**Proof.** Give entry $(i,u)$ the target residue $5i+u\bmod 5m$. Whenever three entries have target residues $r,t,s$ with $r+s=2t\bmod 5m$, their offsets must satisfy $u+w=2v$ in the integers. Otherwise choose a target progression with those residues and arbitrarily large step, subtract the offsets and divide by five. The resulting labels are integers of the prescribed classes. They are increasing for a large step and do not form a progression, a contradiction. Repetitions of entries are allowed in the argument. In particular equal target residues force equal offsets by taking equal endpoints. Equal offsets at the same target force equal labels modulo $m$. Thus each occupied target has a unique entry.

For each digit $j\bmod5$ let $y_j$ be the number of occupied targets in that digit divided by $m$. Write $S=\sum y_j$ and assume $S>8/3$. Within a single digit of density $y$, reflect its targets about one having the smallest offset there. At least $(2y-1)m$ occupied targets have occupied reflections in this digit. All of them must have that smallest offset by the midpoint identity. Repeating with the largest offset shows that if the two differ then $2(2y-1)\le y$. Thus every digit with density greater than $2/3$ has a unique offset.

Let $u$ and $w$ be the overall minimum and maximum offsets. They differ, since one offset allows at most $m$ entries. For the digit $j$ of either extreme, reflect about a target with that extreme offset. The other four digits pair off into two pairs, each of combined density at most one. Indeed any two reflected occupied partners must both have the extreme offset and hence digit $j$. So $y_j\ge S-2>2/3$ and this digit has a unique offset. The two extremes therefore lie in distinct digits.

Let $t$ be the digit halfway between them modulo five. Any occupied target of digit $t$ reflects the two extreme digits into one another. Their densities sum to more than one, so some occupied pair is matched. This forces its midpoint offset to be $(u+w)/2$. Also $y_t\ge S-2$ because the two reflections about the extremes pair each extreme digit with a different one of the remaining two digits other than $t$, each pair of combined density at most one. The three digits just found all have density greater than $2/3$. But a single label class cannot contain all three offsets $u,(u+w)/2,w$, by applying the hypothesis to one label. Counting entries over the $m$ classes gives at most $2m$ in these three digits, a contradiction.

### AV. The initial price range supplies no primes

#### AV.1 · A uniform obstruction at the original B1 minimizers

Return to B1's original $N,M_0,T,B,\sigma,K$ with starting excess $a>1$. Write $r=r_k(N)$ and $R_q$ for the sum of the free ranks of the actual rows. Uniformly for **all** $2\le q\le N$,
$$
              R_q\ge r\min(q,T)^\sigma-O_a(T).                  \tag{213}
$$
For $q\le2T$, put $n=\lceil N/q\rceil$. Every row has rank at least $r_k(n)-1$ by unit increments. The B1 bound on the rounded subdivision gives
$$
 R_q\ge q r_k(n)-q
 \ge r\frac{qn}N \min(N/n,T)^\sigma-q
 \ge r\min(q,T)^\sigma-q .
$$
For the last step use $qn/N\ge1$ and $\sigma\le1$. If $q>2T$, every row length is at most $N/T$ eventually since $N/T\to\infty$. Each is covered by the small-length part of B1 since $T>K$. Sum the density bound on the actual lengths. This proves (213).

For every fixed
$$
        0<c_0<\frac{\log a\,\log2}{2(4k-3)}
$$
one has $R_q>r+c_0 r/\log\log N$ simultaneously for all $q$ eventually. Indeed $2^\sigma-1\ge\sigma\log2$, $\log T\sim(4k-3)\log\log N$, $B\to a$, and $T=o(r/\log\log N)$ by the digit lower bound. Thus for every $t\ge1$ no price $v$ satisfying
$$
       C_v(N)\le r+\eta\Delta+c_0 r/\log\log N
$$
can witness (166) even at a single prime. This is a deduction under the failure hypothesis itself.

There is also an upper cutoff on the moduli. If at a witnessing price
$C_v(N)-\eta\Delta\le u r$ for a fixed $1<u<\sqrt a$, then (213) implies
$$
             p\le(\log N)^{2(4k-3)\log u/\log a+o(1)}.           \tag{214}
$$
Indeed $T^\sigma=\sqrt B\to\sqrt a$, so the cutoff $T$ cannot be active. Take logarithms of $p^\sigma\le u+O_a(T/r)$. In particular if $u<a^{1/(2(4k-3))}$, all such prices together can supply only $o(\log N)$ prime weight. One price for each prime is allowed. A proof of the required lower bound has to reach outside that range.

#### AV.2 · A genuine interval example with zero weight

For $k=3,N=23$ take
$$
                   B=\{0,5,15,20\}+\{0,1,2\}.
$$
The four starts satisfy (208) with $L=3$. The only progressions are the four blocks themselves. At price 4 the set is a genuine full-interval optimizer of score $12-4/4=11$, and $r_3(23)=9$. For any modulus $q\ge2$ every row is free, giving $R_q\ge12$. Thus **none** of the prices $1\le v\le4$ and **none** of the reduction factors $t\ge1$ gives a strict gap. Moreover every shorter free density satisfies
$$
               \rho_3(l)/\rho_3(23)>(23/l)^{1/5}
                          \qquad(1\le l<23).
$$
This example has positive excess and strong density gains. It uses the finite cap 4, not $H(23)$, and gives no unbounded sequence.

**Exhaustive proof.** For an indicator mask $X$ of 23 bits, sum the numbers of set bits in $X\mathbin{\&}(X\gg d)\mathbin{\&}(X\gg2d)$ for $1\le d\le11$. Each set bit counts one increasing progression by its first position. Iterate over $0\le X<2^{23}$, keeping the minimum at each population count. The minima through size nine are zero. For sizes 10 through 23 they are
$$
       1,2,4,8,12,17,23,31,40,51,64,81,100,121.
$$
The largest $4|X|-e_3(X)$ is 44. Among masks of zero count keep the largest size by last occupied position and then take prefix maxima. For lengths 1 through 23 the ranks are
$$
         1,2,2,3,4,4,4,4,5,5,6,6,7,8,8,8,8,8,8,9,9,9,9.
$$
For each $l<23$ the integer inequality $l(23r_3(l))^5>23(9l)^5$ verifies the density assertion. The [independent program](../erdos142-occupancy-2026-12-26/verify23.cpp) checks all $8,388,608$ masks and the bound on every exterior one-site addition. Here the common spacing of the starts is exactly $2L-1$. Hence replacing $2L$ by $2L-1$ in AU.1's exclusion would fail even on a full optimizer.

### AW. A sharp partition bound for mixed prime strides

This improves the B1 comparison constant from $21/13$ to $4/3$. The word sharp concerns the partition weights with a capacity at each position and width, as defined below. It does not assert a sharp constant for progression-free ranks. There is also an exact finite version that counts only edges that can actually fit in a common block.

#### AW.1 · A weighted family of interval partitions

Take $D=2^l\ge2$ unit slots in $[0,D)$. Give half-open integer blocks $[i,j)$ nonnegative weights $f_{ij}$. Require incoming and outgoing weight to agree at every interior boundary. Write $V$ for the outgoing weight at zero. These weights are a sum of weighted partitions, since one can follow positive arcs from zero to $D$, subtract the minimum weight on that path and repeat until no arc remains. For each width $h$ and slot $x$ require
$$
        \sum_{i:\ i\le x<i+h} f_{i,i+h}\le1.                    \tag{215}
$$
The maximum possible $V$ is exactly
$$
                    V_D=3D/4+1/2.                              \tag{216}
$$
There is a maximizer with $\sum f_{ij}=O(D\log(2D))$.

**Upper bound.** Count the first and last blocks, with a single-block partition counted twice. Each width at most $D/2$ contributes at most two by the two endpoint capacities. For $D/2<h<D$ the two blocks at the ends overlap and thus contribute at most one together. Width $D$ contributes at most two. This gives $2V\le D+(D/2-1)+2$.

**Construction.** Give the full block weight one. Give each prefix and suffix of positive width at most $D/2$ weight one, and each of width strictly between $D/2$ and $D$ weight $1/2$. This has the required total at both endpoints. The excess incoming weight at each interior cut strictly to the left of the center is $1/2$. At each cut strictly to the right it is $-1/2$.

On every dyadic interval $[a,a+L)$ in the usual bisection of $[0,D)$ with $L\ge4$, let $c=a+L/2$. For each integer $1\le h\le L/4$ add both $[c-h,c)$ and $[c,c+h)$ with weight one if $h<L/4$, and weight $1/2$ at $h=L/4$. These internal blocks have net **outgoing** weight $1/2$ at all cuts left of the center and $-1/2$ at all cuts right of it, excluding the two endpoints. Indeed this is vacuous for length two. For the induction, the first quarter keeps the left child's $1/2$, its center gets $1/2$, and the second quarter changes from $-1/2$ to $1/2$ by the added unit. The center balances and the right side reflects. This proves conservation.

For fixed $h$, all internal blocks lie outside the two end blocks of width $h$, since each is at least $h$ from both ends of its own dyadic interval. Let $P$ be the smallest power of two at least $2h$. Every such center is a multiple of $P$ since $L/2\ge 2h$ and $L/2$ divides the center. Distinct dyadic nodes have distinct centers, so the intervals $[c-h,c+h)$ are pairwise disjoint. The prefix and suffix themselves satisfy (215), including when each has weight $1/2$. This proves feasibility. Each dyadic level adds at most $D/2$ total weight, proving the size bound.

#### AW.2 · Exact use of shared occupancy

Let $Q=N/n$, $1\le n\le N$ integral. Map slot boundary $i$ to $b_i=\lfloor iN/D\rfloor$. Give a width $h$ the prime set and weight
$$
 \mathcal I_h=\{p\text{ prime}: hQ/D\le p<(h+1)Q/D\},
 \qquad Z_h=\sum_{p\in\mathcal I_h}\log p.
$$
Take $Z=\min_{1\le h\le D}Z_h>0$. Even the full-width block uses the bin starting at $Q$. A mapped block of width $h$ has length at most $\lceil hN/D\rceil\le pn$ for every prime in its bin. Subdivision into $p$ rows gives at most $p$ nonempty arithmetic windows of length at most $n$.

For a set $B\subseteq[N]$ write $\mathcal E(B)$ for its increasing progressions by first site $x$ and step $j$. Define
$$
 \begin{aligned}
 R_D&=\frac1{V_D}\sum_{i,h} f_{i,i+h}
                    \sum_{p\in\mathcal I_h}\frac{p\log p}{Z_h},\\
 \omega_D(x,j)&=\frac1{V_D}\sum_h
   \frac{\sum_{p\in\mathcal I_h,\ p\mid j}\log p}{Z_h}
   \sum_{i:\ b_i\le x,\ x+(k-1)j<b_{i+h}} f_{i,i+h}.
 \end{aligned}
$$
All arc indices in these sums must be valid. For every $w>0$,
$$
 \boxed{\displaystyle
 |B|\le R_D C_w(n)+\frac1w
                 \sum_{(x,j)\in\mathcal E(B)}\omega_D(x,j).}     \tag{217}
$$
Indeed choose a partition proportionally to its weight, then a prime in each block proportionally to its log weight. The occupied sites are counted once. An edge is counted precisely if both extremes lie in the block and its step is divisible by the chosen prime. Apply the score inequality in every row and take expectations. Equivalently this follows just by summing over arcs, with no independence required.

The capacity (215) at the first occupied site bounds each inner sum by one. The bins are disjoint. Thus
$$
 \omega_D(x,j)\le \frac{\log\operatorname{rad}(j)}{V_D Z},
 \qquad
 R_D\le Q\left(1+\frac{\sum f_{ij}}{D V_D}\right).               \tag{218}
$$
Here $\sum_{i,h} h f_{i,i+h}=DV_D$ by covering the slots. Retaining both ends in (217) discards a charge whenever that particular edge would cross a block boundary.

#### AW.3 · The comparison and the B1 consequence

As $Q\to\infty$ take $D$ dyadic tending to infinity sufficiently slowly. For fixed $D$ the prime number theorem gives $Z_h=(1+o(1))Q/D$ uniformly over its finitely many bins. For each successive $D$ choose an increasing cutoff beyond which the relative errors are at most $1/D$ and $Q\ge D^2$, switching to that $D$ at its cutoff. This suffices uniformly in $N,n$ with no prime theorem for shrinking intervals. Thus $R_D\le(1+o(1))Q$ and $1/(V_D Z)\le(4/3+o(1))/Q$. If $v,w>0$ satisfy
$$
                   Q\ge(4/3)(v/w)\log N ,
$$
then
$$
                      C_v(N)\le(1+o(1))Q C_w(n).                \tag{219}
$$
Indeed apply (217) to a genuine optimizer and subtract $e/v$. The possible remainder is at most $o(1)e/v$, which is $o(C_v(N))$ by $k e\le v|B|$. This treatment of the remainder allows equality in the displayed cutoff. The errors depend only on $Q$ for fixed $k$.

In B1 take $v=H(M_0)$ and $w=1$. One may therefore use $T=(4/3)H(M_0)\log M_0$ in the mixed-prime comparison and subsequent minimization. The proof of AR also works with this choice of $T$. Keeping the former value in those sections makes their original quantifiers explicit. The leading coefficient in (200) does not change.

There is an additional quantitative test. For a fixed optimizer at $v$ with $e>0$, put $F=C_v(N)$, $d=e/v$, $t=v/w$ and $\overline\omega=e^{-1}\sum_{\mathcal E(B)}\omega_D$. For $0<\xi<1$,
$$
 R_D C_{v/t}(n)<(1-\xi)F
 \quad\Longrightarrow\quad
 t\overline\omega>1+\xi F/d.                                    \tag{220}
$$
This is (217) with the costs retained. In particular the witness on the left requires $Q<(4/3+o(1))t\log N/(1+(k-1)\xi)$ as $Q\to\infty$. The exact right side of (217) can be much smaller than the radical bound. Conversely small overlap forces a high shorter score. This is a restriction on possible witnesses, not a proof that enough of them exist.

#### AW.4 · Even partitions chosen after seeing an occupied set

There is a matching obstruction for the **mean actual edge charge** in this class of partitions. This time no positionwise bound such as (215) is assumed. Fix $k$ and let
$$
     Q=N/n,\quad Q/\log N\to\infty,\qquad Q\le(\log N)^C
$$
for fixed $C$. A permitted partition cuts $[N]$ into consecutive blocks. A block labeled by a prime $p$ has length at most $pn$ and costs $p$ rows. A progression is charged if it lies wholly in a block and its step is divisible by that block's label. Let $P$ be the total row cost. For fixed $0<\delta<1/20$ there are sets $B$ of size at least $N\exp(-O_{C,k,\delta}(\sqrt{\log N}))$ such that **simultaneously for every partition with $P\le(1+\delta)Q$**,
$$
  \frac{\#\{\text{charged progressions of }B\}}{e(B)}
          \ge \left(\frac{2}{3/2+8\delta}-o(1)\right)
                                  \frac{\log N}{Q}.              \tag{221}
$$
They satisfy every deletion comparison at price $H$ and $e(B)/|B|\sim H/(4(k-1))$. Partitions may depend on the entire set. The sets fail the insertion test for full optimality.

**Three regions.** Use the leftmost and rightmost $\lfloor\delta N\rfloor$ sites and a central region of the same length centered up to rounding. Form three lists of primes. The two end lists are identical, each containing
$$
              p\le(1/2+3\delta)Q
       \quad\text{or}\quad (1-3\delta)Q\le p\le(1+\delta)Q .
$$
The center list contains the intervening primes. In a permitted partition with the indicated cost, the total excess of the nominal lengths $pn$ over actual lengths is at most $\delta N$, since the lengths sum to $N$. Thus a block labeled by a center prime has length greater than $(1/2+2\delta)N$ and less than $(1-3\delta)N$. There is at most one. It contains the whole central region and cannot touch both end regions. If it exists the center and at least one entire end region have their own listed labels at every point. Otherwise both end regions have this property. These assertions allow all rounding for large $N$.

**Grouping the primes.** Put $L=\lfloor H/2\rfloor$ and $J=\lceil Q^2\rceil$. Divide each region into $J$ consecutive cells of lengths differing by at most one. Group each prime list in batches of
$$
       b=\left\lfloor
       \frac{\log(N/(\log N)^A)}{\log((1+\delta)Q)}
       \right\rfloor
$$
primes, allowing one final smaller nonempty group per list. The fixed $A$ will be taken sufficiently large in terms of $C,k$. Every group product is at most $N/(\log N)^A$. Since $b\sim\log N/\log Q$ and $Q/\log N\to\infty$, the total number of groups, including the repeated end list, is
$$
             G=(3/2+8\delta+o(1))Q/\log N
$$
by the prime number theorem. For each group and each cell of **its own region** we will put the same positive number of runs of $L$ sites inside that cell. Their step will be divisible by every prime of that group. All edges will be inside individual runs.

Assuming the placement, a region covered by its own labels has at most $P$ cells split by block boundaries. In every unsplit cell at least the runs of the group containing the actual block label are charged in full, including edges at all multiples of their generating step. There are $GJ$ group-cell pairs altogether. Each pair has the same number of edges. The two guaranteed regions therefore give a fraction at least $2(J-P)/(GJ)$, proving (221).

**Exact placement.** There are $GJ=O(Q^3)$ pairs. Assign them distinct residues modulo $R=3^d$, with $d=\lceil\log_2(GJ)\rceil$, using ternary digits zero and one. These residues have no nonconstant modular midpoint triple. Indeed the maximum representative is $(R-1)/2$, so a modular midpoint lifts to equality, and digit addition has no carries. Thus any ordinary progression of occupied sites stays within a single pair, by applying this argument to consecutive triples. Here $R=O(Q^5)$.

Within its cell the assigned residue gives a consecutive interval in the rescaled coordinate of length at least $\delta N/(2RJ)$ eventually. Set
$$
                D_0=\left\lfloor\frac{\delta N}{20RJL}\right\rfloor .
$$
Choose $A>7C+4(k-1)+5$ so each group product is at most $D_0$ eventually. For each pair take a multiple $d'$ of the product in $[D_0,2D_0]$. Starting at the first rescaled position, use runs $a+d'[L]$ with $a$ in a common triple-free subset of $[\lfloor D_0/4\rfloor]$. These fit. The digit sphere argument with bounded coefficients in AT.1 (take the coefficient bound two) supplies at least $D_0\exp(-O(\sqrt{\log D_0}))$ starts. In a midpoint equation the discrepancy of the three starts is a multiple of $d'$ of absolute value less than $d'$. Hence it vanishes and the starts agree. All edges are therefore exactly internal to single runs. This also proves the asserted size bound since $D_0=N/(\log N)^{O_{C,k,\delta}(1)}$ up to constant factors.

In each run the number of edges is $L^2/(2(k-1))+O_k(L)$. Each site has degree at most $k\lfloor(L-1)/(k-1)\rfloor<H$. Deleting any nonempty collection strictly decreases the score, since the number of edges removed is bounded by the sum of these degrees. In contrast a site nearest $N/8$ lies in no triple with two occupied sites for sufficiently small $\delta$, for instance $\delta<1/40$. In normalized coordinates the occupied sites are within $\delta+O(1/N)$ of $\{0,1/2,1\}$. A midpoint or an extrapolation of two of them is within $3\delta+O(1/N)$ of a multiple of $1/4$. A new $k$-term progression would include a consecutive triple through the new site. Thus insertion strictly improves the score.

**Interpretation.** For random partitions of expected cost $(1+o(1))Q$ the same bound on the mean charged fraction follows with $o(1)$ adjusted. Indeed $P\ge Q$ always, so $\Pr(P>(1+\delta)Q)=o(1)$ at fixed $\delta$. Letting $\delta$ be arbitrarily small shows that no constant below $4/3$ works uniformly for this charge even with the deletion property and adaptive randomization. Conversely (217)–(218) achieve $4/3+o(1)$ for every occupied set with positive edge count. The obstruction concerns charging entire internal progressions. It leaves open using a cheaper cover of the charged edges, changing the class of partitions, or exploiting unrestricted optimality.

### AX. An improvement using the end occupancies of a genuine optimizer

The constant obstruction in AW.4 can be bypassed for a full optimizer with a positive lower bound on its penalty as a fraction of its score. We use additional partitions of a **middle interval** whose retained blocks fit in the unused capacities of AW.1. The sites left out have a cost controlled by the availability of unrestricted competitors.

#### AX.1 · The estimate

Fix $k$, a positive integer $r$ and define
$$
 a_r=\lfloor r\log_3 2\rfloor,\qquad
 \alpha_r=\frac{2k}{(k-1)2^{a_r}},\qquad
 \gamma_r=\frac1{32\cdot4^r}.
$$
Here $r$ is a construction parameter. Write $Q=N/n\to\infty$, $v,w>0$, $F=C_v(N)$, $d=e(B)/v$ for any actual optimizer $B$ attaining $F$. Then
$$
 \boxed{\displaystyle
 (3/4+\gamma_r)(1+o(1))Q C_w(n)
 \ \ge\ (3/4+\gamma_r)F+
    \left(3/4+\gamma_r-(1+o(1))\frac{v\log N}{w Q}\right)d
           -\gamma_r\alpha_r F .}                              \tag{222}
$$
The errors are uniform in the prices for fixed $r,k$. In particular for any fixed $\beta_0>0$ choose $r$ with $\alpha_r\le\beta_0/4$. If $d\ge\beta_0 F$ and
$$
                Q\ge\frac{(v/w)\log N}{3/4+\gamma_r/2},
$$
then
$$
 \frac{Q C_w(n)}F
    \ge 1+\frac{\gamma_r\beta_0}{4(3/4+\gamma_r)}-o(1).         \tag{223}
$$
Thus for such optimizers the sufficient scale is strictly below $4/3$ times $(v/w)\log N$ and the comparison also gives a fixed gain. At the original $4/3$ scale, asymptotic equality $Q C_w(n)/F\to1$ requires $d/F\to0$ for every choice of optimizers. These conclusions follow by substitution into (222).

#### AX.2 · Extra paths through the unused widths

Use sufficiently large dyadic $D$ in AW.1. For each integer $1\le u\le\gamma_rD$ put
$$
 x_j=\left\lfloor D/(3\cdot2^j)\right\rfloor+2^j u,
                       \qquad 0\le j\le r .
$$
Add a unit-weight path with boundaries
$$
 x_r,x_{r-1},\ldots,x_0,D-x_0,\ldots,D-x_{r-1},D-x_r .
$$
We verify (215) for the combined collection. The central block has width $h=D-2x_0$ strictly between $D/4$ and $D/3$ for large $D$. It misses the prefix and suffix of width $h$ because $x_0\ge h$. No old internal block has this width. The central widths are distinct as $u$ varies.

For $j<r$ put $L=D/2^j$ and $h=x_j-x_{j+1}$. Then
$$
   L/8<h<L/4,\qquad x_{j+1}\ge h,\qquad x_j+h\le L/2.             \tag{224}
$$
Indeed $h=L/6-2^j u+O(1)$ and $2^j u/L\le1/128$. The second inequality follows from $\lfloor L/3\rfloor-2\lfloor L/6\rfloor\le1$ and $u\ge1$. For the last, the terms in $u$ cancel and $2\lfloor L/3\rfloor-\lfloor L/6\rfloor\le L/2$, as is seen by considering $L\bmod 6$ for even $L$.

At this width any previous internal block comes from a dyadic node of length at least $4h>L/2$, hence at least $L$. Its center is at least $L/2$ from the left endpoint and at least $L/2$ from the right endpoint of the whole interval. Thus $[x_{j+1},x_j)$ fits between the old prefix and the first possible old internal block. Its reflection fits on the right. They are disjoint. The ranges $(L/8,L/4)$ are disjoint at different levels, and at the same level the widths decrease strictly with $u$. This proves (215). No weight on the omitted end intervals is needed.

#### AX.3 · Paying for missing sites by competing in the full interval

Each omitted end, after taking physical boundaries $b_i$, has length at most $\lceil x_r N/D\rceil$, which is at most $\lfloor N/3^{a_r}\rfloor$ for all sufficiently large $N$. Indeed $x_r/D\le(1/3+1/32)2^{-r}$ and $3^{a_r}\le2^r$.

For any interval $I$ of that size the degree bound on $B$ gives
$$
 \frac{k-1}{k}|B\cap I|\le |B\cap I|-e(B\cap I)/v
                                  \le C_v(|I|).
$$
One can place $2^{a_r}$ copies of an optimizer on $I$ in the full interval, in distinct rows modulo $3^{a_r}$ using all ternary residues with digits zero and one. As in AW.4 no progression crosses between them. Thus $2^{a_r} C_v(|I|)\le F$. This is where full interval optimality enters. Summing over the two ends bounds the number of omitted sites on each extra path by $\alpha_r F$.

Finally sum the row estimates from (217) before division by total path weight. Write $V'=V_D+\gamma_rD$. The site count on the left is at least $V'|B|-\gamma_r D\alpha_r F$. The expected total number of rows on the right is at most
$$
                V' Q+ O_r(Q\log(2D)),
$$
since each path covers at most $D$ slots and the combined arc mass is $O_r(D\log(2D))$. The total edge term is at most $e(B)\log N/(w Z)$, by (215), **without** multiplying by $V'$. Divide by $D$, use $|B|=F+d$, $V'/D=3/4+\gamma_r+1/(2D)$ and $DZ=(1+o(1))Q$ as in AW.3. Dropping $(F+d)/(2D)$ on the lower side proves (222).

**Scope for B1.** At $w=1$ the conclusion applies to shorter free ranks. At arbitrary $w$ it tests shorter scores. To use (223) on a given sequence one needs a uniform lower bound for $d/F$ there. Even a fixed gap between $F$ and the free rank does not by itself give that lower bound by the elementary deletion inequality, which only gives $d/F\ge (1-r_k(N)/F)/(v-1)$ when $v>1$. Moreover a higher lower bound for shorter ranks still has the opposite direction from the small-rank test (195).

### AY. A prime-weight test on one actual shorter optimizer

This gives a lower bound in the requested direction using the **same occupied sites** for an entire union of prime intervals. It also proves a necessary condition on every exceptional B1 sequence. A single cheap repair would now suffice. The proof does not show such a repair exists.

#### AY.1 · A lift with recoverable residue labels

Take any prime $P>3$, $n=\lceil N/P\rceil$ and a positive integer $h$ coprime to $P$. For a residue $0\le i<P$ use least nonnegative representatives and set
$$
       a_i=(i^2\bmod P)+4P(i^3\bmod P),\qquad
       b_i=i+3P a_i,\qquad B_h=P+h\max_i b_i .
$$
In particular $B_h\le P+13hP^3$. Consider the $P(P-1)$ residue sequences $i_j=i_0+jd\bmod P$ with $d\ne0$, $0\le j<k$. Put
$$
 L_j=\frac{b_{i_j}+b_{i_{j+2}}-2b_{i_{j+1}}}{P}
               \qquad(0\le j<k-2).
$$
These integers are bounded in absolute value by $26P^2$. Each $L_j$ is nonzero. More precisely $L_0$ alone recovers the first midpoint label and the unordered pair of its neighbor labels. If $k\ge4$, the first two values recover the whole oriented label sequence.

**Proof.** Let $c=(i_0+i_2-2i_1)/P\in\{-1,0,1\}$. In $L_0=c+3(a_{i_0}+a_{i_2}-2a_{i_1})$ reduction modulo three determines the signed carry, after which $(L_0-c)/3$ determines the integer second difference of $a$. Its square-digit part lies between $-2(P-1)$ and $2(P-1)$, hence is uniquely recoverable modulo $4P$. Subtraction then gives the cube-digit part. Modulo $P$ these two second differences are $2d^2$ and $6i_1d^2$. The former is nonzero, and division of the latter by three times the former recovers $i_1$. This proves nonvanishing and leaves only the two directions for $d$. Applying the same argument to $L_1$ recovers $i_2$ and then $d$ when $k\ge4$.

For $Y\subseteq[n]$ let $D_h(Y)$ count the **ordered** words $(y_0,\ldots,y_{k-1})\in Y^k$ satisfying
$$
         y_j+y_{j+2}-2y_{j+1}=-hL_j\quad(0\le j<k-2)            \tag{225}
$$
for some single sequence of labels as above. Count each word just once even when more than one label sequence works. Repeated sites are allowed. For triples this is a union of signed second differences.

Place the $P$ copies of $Y$ at the integer positions
$$
                      Py+h b_i\quad(y\in Y,\ 0\le i<P).
$$
They are disjoint since reduction modulo $P$ recovers $i$. Every progression with constant label comes from an ordinary one in $Y$, for a total $P e_k(Y)$. Every other progression gives (225) in either orientation. Each ordered word admits at most two label sequences by recovery from $L_0$, and the labels and word together determine every target site. Each actual mixed progression has two distinct oriented descriptions even when its source word is palindromic. Hence the number of mixed progressions is at most $D_h(Y)$, with no multiplicity factor depending on $P$. At most $B_h$ sites are outside $[N]$ since $Pn-N<P$ and all coordinates are nonnegative. Discarding these sites cannot create edges.

#### AY.2 · A sufficient lower bound and its exact quantifiers

Fix $1\le v\le H$, $t\ge1$, $w=v/t$, $F=C_v(N)$, $c=\eta\Delta>0$. Take **any one** genuine optimizer $Y$ of $C_w(n)$. Define the cost of deleting common sites from its copies by
$$
    K_h(Y)=\min_{S\subseteq Y}
                   \left(P|S|+\frac{D_h(Y\setminus S)}w\right).
$$
The lift yields
$$
          P C_w(n)\le C_w(N)+B_h+K_h(Y).                         \tag{226}
$$
Indeed keep $Y\setminus S$ in every copy, count the lost sites and use $P e_k(Y\setminus S)\le P e_k(Y)$. Compare the clipped set with the unrestricted score at $N$ and minimize. One could subtract the ordinary-edge saving from the cost for a stronger test.

Fix $0<\epsilon<1$ and assume $(1+\epsilon)P\le N$. Put
$$
 \mathcal I=\{p\text{ prime}:p\lceil P/p\rceil\le(1+\epsilon)P\}.
$$
Then
$$
 \boxed{\displaystyle
 B_h+K_h(Y)<\frac{F-c}{1+\epsilon}-C_w(N)
 \quad\Longrightarrow\quad
 W(t,\eta)\ge\sum_{p\in\mathcal I}\log p .}                     \tag{227}
$$
In fact all these primes qualify at $v$. Split the rows modulo $p$ into at most $p\lceil P/p\rceil$ pieces of length at most $n$. The optimized row sum is at most $(1+\epsilon)P C_w(n)$ by subadditivity. Use (226). The interval calculation of AN.1 gives the lower bound $(K_\epsilon+o(1))P$ on the right as $P\to\infty$, where $K_\epsilon=\epsilon(1+\sum_{j=1}^{\lfloor1/\epsilon\rfloor}1/j)$.

The common price yields the sharper sufficient contradiction threshold
$$
          \sum_{p\in\mathcal I}\log p\ \ge\
                    \frac{t d_v}{d_v+c}\log N,\qquad
                    d_v=e_k(B)/v,\quad B\text{ optimal at }v .   \tag{228}
$$
Here assume $F>r_k(N)$ so $d_v>0$. Indeed each certified prime would require $t e_p(B)/v>d_v+c$ by restricting $B$. Sum with weights $\log p$ and count divisors on the same steps. Thus when (228) holds the strict premise of (227) is impossible, for **every** optimizer $Y$ and **every** allowed $h$. This argument does not require a single $Y$ to optimize unrelated lengths or a row of $B$ to be optimal.

#### AY.3 · What B1 failure forces in actual shorter sets

At any of the original B1 lengths write $F=C_H(N)$ and choose a fixed $0<\tau<1$ with $r_k(N)\le(1-\tau)F$ eventually. Such a $\tau$ exists by B1. Let $1\le w\le H$ satisfy $C_w(N)\le(1-\tau)F$, for example $w=1$, and put $t=H/w$. Take $\eta=\tau F/(4\Delta)$ and $\epsilon=\tau/4$. For **every** prime $P>3$ with
$$
       2t\log N/K_\epsilon\le P\le(\log N)^A
$$
where $A$ is any fixed constant, (228) holds for large $N$ by AN.1. A sufficiently large $A$ makes this range nonempty. For every optimizer $Y$ of $C_w(\lceil N/P\rceil)$ and every $h$ coprime to $P$ with $B_h\le\tau F/4$ one has
$$
         K_h(Y)\ge\tau F/4,\qquad
 |S|\le\frac{\tau F}{8P}\quad\Longrightarrow\quad
         D_h(Y\setminus S)\ge\frac{\tau w F}{8}
                      \quad(S\subseteq Y).                       \tag{229}
$$
Indeed $(1-\tau/4)/(1+\tau/4)\ge 1-\tau/2$. Take the contrapositive of (227) with (228) and subtract the clipping allowance. The available height interval grows as $N^{1-o(1)}$ since $F\ge r_k(N)=N^{1-o(1)}$ and $P$ is polylogarithmic. At $w=1$ this covers **every maximum progression-free set** on the shorter interval.

There is a joint incidence consequence for each height. Take any inclusion-maximal collection of distinct words (225) in $Y$ in which a site belongs to at most $\lceil wP\rceil$ words, counting it once in a word even when repeated. Its size is at least $\tau w F/(8k)$. Otherwise fewer than $\tau F/(8P)$ sites are saturated since each word uses at most $k$ sites. Remove exactly those sites. Every remaining word was already chosen by maximality, contradicting (229). With cap one the same argument gives at least $\tau F/(8kP)$ disjoint words. The collections for different heights need not be disjoint.

#### AY.4 · Distinct sources for triples and simultaneous tests of many heights

For triples the repeated-site allowance can be removed at almost all heights in **each sufficiently long arithmetic progression of admissible heights**. The exceptional set may depend on that progression and on $Y$. Keep AY.3 and take any arithmetic progression $\mathcal A$ of $M\ge\exp((\log\log N)^{10})$ positive heights satisfying $B_h\le\tau F/4$. Assume they are all coprime to $P$, or the stride is coprime to $P$ and we discard heights divisible by $P$. In the latter case at most $M/P+1=o(M)$ heights are discarded.

For all but $o(M)$ heights there is $Z_h\subseteq Y$ of size $o(F/P)$ such that every word (225) in $Y\setminus Z_h$ has **three distinct sites**. The deletion bound in (229) still holds there for every further deletion of at most $\tau F/(16P)$ sites. In particular any maximal collection of these distinct-site words with site capacity $\lceil wP\rceil$ has size at least $\tau wF/48$, by the saturation argument. This last estimate is uniform for the indicated $w$.

**Proof.** A repeated-site word has two distinct entries $x,y$ since $L_0\ne0$. They satisfy $2(y-x)=jh$ with $0<|j|\le52P^2$. Delete both sites of every such pair for the chosen $h$. Fix $x$ and $j$ and vary $h$ in $\mathcal A$. The integral positions $x+jh/2$ lie in a progression of at most $M$ terms by taking the allowed parity, with each position used once. Its intersection with $Y$ has degree at most $w$ in the triple hypergraph by single-site deletion optimality. A greedy free subset has size at least the intersection size divided by $1+2w$, since one chosen site and all its partners remove at most $1+2w$ sites per round. Rescale the progression and use the [Bloom–Sisask bound for triples](https://arxiv.org/abs/2309.02353) to bound the intersection by
$$
        (1+2w)r_3(M)\le (1+2w) M\exp(-c_1(\log M)^{1/9}).
$$
The same greedy argument gives $|Y|\le(1+2w)r_3(n)\le(1+2w)F$. Consequently the mean number of deleted sites divided by $F/P$ is
$$
 O\!\left(P^3(1+2w)^2 \exp(-c_1(\log M)^{1/9})\right)=o(1).
$$
The exponent dominates $\log\log N$ and $P,w$ are at most polylogarithmic. Markov's inequality gives the asserted simultaneous deletion for each good height. Apply (229) with $Z_h$ included in the deletion. The upper bound here controls repeated sites only. It leaves the main distinct-site count open.

**Many heights without double counting.** For all $k$ let $X=\lfloor\tau F/(128P^3)\rfloor$. Every prime $h\in[X,2X]$ satisfies the clipping condition eventually and exceeds $26P^2$. The word lists for two different such primes are disjoint, since equality of their first defects would imply $h L_0=h' L'_0$ with $0<|L'_0|<h$. Hence for every common deletion $|S|\le\tau F/(8P)$ there are at least
$$
                (1-o(1))\frac{X}{\log X}\frac{\tau w F}{8}
$$
distinct ordered words in $Y\setminus S$ over these primes. For triples the estimate also holds with distinct entries and deletion limit $\tau F/(16P)$. Indeed the displayed exponential error above, applied to the whole integer interval, is $o((\log N)^{-B})$ for every fixed $B$. Markov's inequality with a threshold tending to zero as $1/\log N$ loses only $o(X/\log X)$ heights. At the remaining primes apply (229) to $S\cup Z_h$. This conclusion counts distinct words. It does not require packings at different heights to avoid using the same vertices.

**What remains.** Finding just one admissible height, shorter optimizer and deletion with a cost strictly below (227) at the weight (228) would settle the contradiction on that sequence. Equation (229) quantifies what has to go wrong with such a construction. A progression-free set excludes zero second differences for triples, whereas (225) has prescribed nonzero differences. No upper bound violating (229) for all failure sequences has been established.

### AZ. One odd height at a time and all pairs of shorter optimizers

Instead of the many simultaneous differences of AY, one can pay for successive doublings using just a **single odd height per doubling**. This gives a lower bound on prime weight from repair costs, and a necessary packing theorem for every B1 sequence. The shorter length in the packing theorem is fixed **before** choosing the two optimizers and the height.

#### AZ.1 · The two rows and the gap

Let $l\ge2$, $n=\lceil l/2\rceil$, $w>0$, $A,C\subseteq[n]$ and $h$ a positive odd integer. Use the even and odd copies
$$
                 2A,\qquad 2C+h
$$
on the integer line before clipping. Write $M_h(A,C)$ for the number of increasing progressions of their union using both copies. They have odd step and alternate. In source coordinates $(y_0,\ldots,y_{k-1})$ their signed second differences alternate between $h$ and $-h$, with the first sign positive when the first site is even. Conversely this condition with the prescribed alternating memberships gives a progression on restoring the two copies. Require positive target step, or count both orientations and divide by two. This is an exact count including possible repetitions of a source coordinate in different copies.

Put $f_w(A)=|A|-e_k(A)/w$, $g=C_w(n)$, $g'=C_w(l)$ and $D=2g-g'$. Then $0\le D\le g$ by restriction and inclusion. For any $U\subseteq A$, $V\subseteq C$,
$$
 \begin{split}
 D\le {}&(g-f_w(A))+(g-f_w(C))+\lfloor h/2\rfloor+1\\
       &+|U|+|V|+ M_h(A\setminus U,C\setminus V)/w .             \tag{230}
 \end{split}
$$
Indeed $2A$ fits inside $[l]$ and at most $\lfloor h/2\rfloor+1$ odd sites can fall off the right end. Ordinary edges internal to the two copies can only disappear under deletion and clipping. The surviving set scores at most $g'$. The bound holds with the actual number of lost sites in place of the rounding allowance. Subtracting the internal edge saving divided by $w$ is also valid when counted on the actual surviving two rows.

For clarity the exact minimum with no shift freedom beyond $h=1$ is
$$
 D=\min_{\substack{A,C\subseteq[n]\\2C+1\subseteq[l]}}
       \{(g-f_w(A))+(g-f_w(C))+M_1(A,C)/w\}.
$$
This follows by splitting every full competitor into its two parity rows. Formula (230) is useful because it allows other shifts and tests arbitrary pairs, including two copies of the same set.

#### AZ.2 · A lower bound for the prime weight

Take $v,t,F,w,c$ as in AY.2. For $Q=2^b$, $b\ge1$, put $n_j=\lceil N/2^j\rceil$ and $g_j=C_w(n_j)$, $0\le j\le b$. At step $j$ let $E_j$ be **any** upper bound on $2g_j-g_{j-1}$ obtained from (230), choosing the two sets, the odd height and the deletions separately at each step. Define
$$
   l_j=\min\{1/2,E_j/(2g_j)\},\qquad
   \mathcal I_Q=\{p\text{ prime}:p\lceil Q/p\rceil\le(1+\epsilon)Q\}.
$$
For $0<\epsilon<1$, $(1+\epsilon)Q\le N$ and $F>c$,
$$
 \boxed{\displaystyle
 \sum_{j=1}^b -\log(1-l_j)<\log\frac{F-c}{(1+\epsilon)C_w(N)}
 \quad\Longrightarrow\quad
      W(t,\eta)\ge\sum_{p\in\mathcal I_Q}\log p .}               \tag{231}
$$
The actual fractional losses $\lambda_j=(2g_j-g_{j-1})/(2g_j)$ lie in $[0,l_j]$. Telescoping gives $Q g_b=g_0\prod_j(1-\lambda_j)^{-1}$. Hence $(1+\epsilon)Q g_b<F-c$. Split the $p$ rows into pieces of length at most $n_b$ as in (227). Every indicated prime qualifies at the **same** $v$. Thus the weight on the right reaching (228) is enough for a contradiction. This lower bound uses the original site sets at every two-row test. It does not require the winning sets at different lengths to be nested.

**A positive finite test.** For triples take $N=6$, $v=t=3$, $Q=2$, $\epsilon=1/50$ and $c=1/6$. Here $F=13/3$ by AQ.4, and $c$ is allowed since $\Delta\ge1/3$. Both shorter winners at $w=1$ can be $\{0,2\}$. At $h=1$ their union is $\{0,1,4,5\}$, free with no clipping, hence $l_1=0$ using the actual boundary cost. Now $(1+\epsilon)C_1(6)=102/25<25/6=F-c$. Equation (231) certifies the prime two. Its weight alone is below (228).

#### AZ.3 · A necessary obstruction on every B1 sequence

Take $F=C_H(N)$, $\tau,w,t,\eta,\epsilon$ as in AY.3. Let $Q=2^b$ be the least power of two at least $2t\log N/K_\epsilon$. Then $b=O_k(\log\log N)$ for fixed $\tau$, and AN.1 gives $\sum_{p\in\mathcal I_Q}\log p>t\log N$ eventually. In particular $(1+\epsilon)Q g_b\ge F-c$. Define
$$
 L_\tau=\log\frac{1-\tau/4}{(1+\tau/4)(1-\tau)}>0,
 \qquad \delta_b=1-\exp(-L_\tau/b).
$$
The exact product in AZ.2 implies there is $1\le j\le b$ for which
$$
                  2g_j-g_{j-1}\ge 2\delta_b g_j .              \tag{232}
$$
Indeed if all losses were smaller, $\log(Qg_b/g_0)<L_\tau$, the reverse of the required comparison. One has $\delta_b\gg_{k,\tau}1/\log\log N$.

Fix this $j$ and put $g=g_j$. For **every** pair $A,C\subseteq[n_j]$ with total score deficit at most $\delta_b g/4$, **every** odd $1\le h\le\delta_b g/2$ and **every** deletion of at most $\delta_b g/2$ sites in the two copies combined,
$$
               M_h(A\setminus U,C\setminus V)
                              \ge w\delta_b g/2.                 \tag{233}
$$
Indeed the rounding loss is at most $\delta_b g/2$ eventually as $\delta_b g\to\infty$ by the digit lower bound. Subtract the three allowances in (230) from (232). This leaves at least $3\delta_b g/4$, more than needed. The same argument counts only mixed edges that fit in $[n_{j-1}]$ by using their actual number in the proof of (230).

Consequently any maximal packing of mixed progressions within that interval with degree cap $\lceil w\rceil$ at each target site has at least $w\delta_b g/(2k)$ edges. Otherwise the saturated sites number less than $\delta_b g/2$, and every edge avoiding them is already packed. This contradicts (233). A maximal disjoint packing has at least $\delta_b g/(2k)$ edges by the same proof. At $w=1$ this applies to any two maximum free sets. For a common set $A=C$ the bound on disjoint target edges yields a source-disjoint subfamily of size at least a $1/(k+1)$ fraction. Indeed each target edge conflicts through a shared source with at most $k$ other edges, since each source has just two copies. This allows repeated entries within a word.

**At the first halving itself.** When $w=1$ the original B1 subdivision inequality gives $2r_k(\lceil N/2\rceil)/r_k(N)\ge2^\sigma$ directly. Thus (232)–(233) also hold with $j=1$, $g=r_k(\lceil N/2\rceil)$ and $\delta_b$ replaced by $1-2^{-\sigma}$, which is again of order $1/\log\log N$. This assertion does not require a change of length by the selection in AR.

#### AZ.4 · Almost the full length scale from boundary occupancy

Put $L=\log\log N$. At the length in (232), set $n=n_j$, $g=C_w(n)$ and take any two exact optimizers $A,C$. For each fixed $\zeta>0$, the conclusion (233) and its packing consequences hold for **every odd height**
$$
                     1\le h\le n/L^{1+\zeta}.                   \tag{234}
$$
This also holds at the first free halving with the indicated replacement for $\delta_b$.

Indeed put $q=\lfloor L^{1+\zeta/2}\rfloor$. There are $q^{1-o(1)}$ residues modulo $q$ with no nonconstant modular midpoint triple. Use the digit lower bound for triples inside the first $\lfloor q/3\rfloor$ residues so that a modular equation lifts to an ordinary one. Copying any score winner of length $\lfloor n/q\rfloor$ into these residues shows $C_w(\lfloor n/q\rfloor)\le g/q^{1-o(1)}$. All clipped sites come from a suffix of the odd source of length at most $\lfloor h/2\rfloor+1\le\lfloor n/q\rfloor$. The induced degree bound gives
$$
 \#\{\text{clipped occupied sites}\}
      \le \frac{k}{k-1} C_w(\lfloor n/q\rfloor)
      \le g/L^{1+\zeta/2-o(1)}
      =o(\delta_b g).
$$
Use this in (230). The estimate need not hold for an arbitrary near optimizer with large degrees, which is why the assertion here uses exact ones.

**Distinct triples at the first halving.** Let $k=3$, $n=\lceil N/2\rceil$, $g=r_3(n)$, $\delta=1-2^{-\sigma}$, and take $A=C$ any maximum free set. For every odd $h$ in (234) let $P_h$ count pairs of $A$ at distance $h$. There is a disjoint packing of at least $\delta g/6$ mixed target triples. A repeated source in such a triple must occur in adjacent positions because the two endpoints belong to the same copy. Adjacent repetition makes the target difference $h$ and the third source lies at distance $h$ from the repeated one. There are at most two mixed target triples of this kind per pair. Since
$$
     \sum_{h\ge1}P_h=\binom{g}{2},\qquad
     g/n\le\exp(-c_1(\log n)^{1/9}),
$$
at most $O(g/\delta)=o(n/L^{1+\zeta})$ heights have $P_h>\delta g/24$. The density bound is the [Bloom–Sisask theorem](https://arxiv.org/abs/2309.02353) used in AY.4. At each remaining odd height at least $\delta g/12$ packed triples have three distinct sources. Passing to disjoint sources loses a factor at most four. Thus at almost every such odd height there are at least
$$
                \delta g/48
$$
pairwise site-disjoint triples of distinct elements of $A$ with absolute second difference exactly $h$, ordered by the target positions. They need not be increasing in the source. An ordered word determines its absolute difference, so the lists across heights are disjoint as lists of words. Together they contain $\gg_{a,\zeta}ng/L^{2+\zeta}$ words, for every maximum free set on that half interval. No common disjointness of vertices across heights is inferred.

#### AZ.5 · A common set of sums in every odd residue class

Reflection removes the choice of sign in a related test. Continue with $k=3$, $n,g,\delta,L$ at the first free halving. Put $R=\lfloor n/L^{1+\zeta}\rfloor$ and let $A$ be any maximum triple-free set in $[n]$. For **every** subset $A'\subseteq A$ obtained by deleting at most $\delta g/4$ sites one has the simultaneous inclusion
$$
     \{2(n-1)+h: h\text{ odd},\ |h|\le R\}
                     \subseteq A'+2\cdot A'+A',                 \tag{235}
$$
where $2\cdot A'=\{2y:y\in A'\}$. In particular the right side covers **every class modulo every odd integer $q\le R$**. The same deletion works across all moduli and every combined set of congruences whose odd least common multiple is at most $R$.

**Proof.** Use $C=n-1-A$ in the other copy. For $h>0$ take the even targets $2x$ and odd targets $2(n-1-y)+h$. A mixed triple with even endpoints gives $x+2y+z=2(n-1)+h$ with $x,y,z\in A$. Odd endpoints give the identical sum with the roles interchanged. Delete the sites outside $A'$ from both copies, for a total of at most $\delta g/2$. Equation (233) with (234) leaves at least one mixed triple. To obtain the negative sign apply the same proof with the reflected set in the first copy, then reflect the sum back. The odd offsets in the stated range contain at least $R$ consecutive terms with stride two, which is invertible modulo odd $q$. This proves (235). Repeated sources are permitted here.

For example, after any such deletion no dilation of the remaining set by a unit modulo an odd $q\le R$ can lie in an interval of consecutive residues of size $s$ with $4s-3<q$. Otherwise the dilated sumset would lie in at most $4s-3$ consecutive residues. More generally, for **any** set $T$ of residues with $T+2\cdot T+T$ missing a class, more than $\delta g/4$ occupied sites of $A$ must lie outside $T$ modulo $q$. This test uses actual joint incidence of the same set in every congruence class. It rules out concentration of the specified kind, but many residue patterns cover the full group.

#### AZ.6 · Quantitative form of the common residue test

For triples there is a direct strengthening of (235). For a set $E$ and an integer $s$ let
$$
        R(E,s)=\#\{(x,y,z)\in E^3:x+2y+z=s\}.
$$
Let $n=\lceil N/2\rceil$ and let $h>0$ be odd. In
$$
                    2E\ \cup\ (2(n-1-E)+h)
$$
before clipping, the number of mixed triples is **exactly** $R(E,2(n-1)+h)$. Each unordered pair of endpoints and its middle label give one mixed triple with even endpoints and another with odd endpoints. The pair has distinct members by parity. The two orders counted by $R$ account for exactly those two triples. The two unmixed contributions total $2e_3(E)$. At $N=2n$ and $h=1$ this gives the exact maximum free size among sets invariant under reflection $x\mapsto2n-1-x$ as
$$
     2\max\{|E|: E\subseteq[n],\ e_3(E)=0,\ R(E,2n-1)=0\}.
$$
Indeed a reflection-invariant set is uniquely determined by its even sites, and at this height no clipping is needed.

Return to the first free halving under B1. For every $S\subseteq A$ and every odd $|h|\le R$ the preceding identity gives
$$
 \boxed{\displaystyle
    2|S|+R(A\setminus S,2(n-1)+h)
                      \ge (2-o(1))\delta g .}                   \tag{236}
$$
Here $R$ without arguments is the height bound in AZ.5. Apply the construction to $E=A\setminus S$, reflecting it first if $h<0$. The number of clipped sites is bounded by that for the corresponding full source $A$ or its reflection, which is $o(\delta g)$ by AZ.4. Delete at most one site per remaining mixed triple and use $r_3(N)\le2(1-\delta)g$. This proves (236) with a uniform error. Thus for any fixed $0<\xi<1$ the deletion allowance in (235) may be raised to $(1-\xi)\delta g$ eventually.

For each odd $q\le R$ let $m_i$ count the sites of **this same $A$** in residue $i$ modulo $q$. Every set $T$ of residues with $T+2\cdot T+T$ missing a class satisfies
$$
                       \sum_{i\notin T}m_i\ge(1-o(1))\delta g.
$$
More generally, pick any target class $s\bmod q$ and any nonnegative weights $u_i$ with $u_i+u_j+u_l\ge1$ whenever $i+2j+l=s\bmod q$ and all three classes are occupied. Then
$$
                  \sum_i u_i m_i\ge(1-o(1))\delta g/3 .
$$
Indeed deleting all sites of weight at least $1/3$ removes every representation of the target class, including those with repeated entries. Choose a corresponding height in (236). The same deduction works for a combined congruence modulo any odd least common multiple at most $R$. It does not provide an upper estimate for the minimum such weight among the actual occupancies.

#### AZ.7 · A genuine finite loss from insisting on a maximum source

At $N=30$, the free rank and the reflection-invariant free rank are both 12. Yet starting with a maximum free set of length 15 and deleting sites from that set before the symmetric lift at $h=1$ produces at most **ten** sites.

Indeed $E=\{0,1,4,5,11,13\}$ is free with $29\notin E+2\cdot E+E$, so the symmetric lift has 12 sites. The [exhaustive calculation](../erdos142-occupancy-2026-12-26/symmetric.log) gives $r_3(15)=8$ with four maximizing masks. The minimum number of source deletions to avoid the sum 29 on those masks ranges from three to four. Thus their largest acceptable submask has size $8-3=5$.

**Verification argument.** Scan sites in increasing order. The empty set is free. Appending site $z$ to a free set preserves freeness exactly when there is no $d>0$ with $z-d,z-2d$ both present, because $z$ is the largest site. Branch on every allowed addition and on omission. This visits every free subset exactly once at each completed length. Checking reflection directly gives the two ranks at 30. For each maximum at 15 one can check every submask by forming its union with the reflected copy and testing all steps. Independently, if $x+2y+z=29$ occurs, every successful deletion must remove at least one of the distinct sites among $x,y,z$. Branching on each such choice gives the same minimum. The [source](../erdos142-occupancy-2026-12-26/symmetric.cpp) implements both checks. In (230) a smaller source can give a strictly better final result than restricting both copies to the same maximum and its reflection.

#### AZ.8 · Disjoint representations for each prescribed residue

One can make the distinct-site conclusion simultaneous over individual residue targets. Take the hypotheses of AZ.5 and put $M=\lceil\exp(L^{10})\rceil$. For all large $N$, for **every** odd $q\le R/(4M)$ and **every** class $s\bmod q$, there exists a single positive odd $h\le R$ with $2(n-1)+h\equiv s\bmod q$ such that
$$
                  x+2y+z=2(n-1)+h
$$
has at least $\delta g/6$ pairwise disjoint representations by three distinct sites of $A$. The modulus range is $N^{1-o(1)}$. A target modulo any allowed product of distinct odd primes is included. Heights and packings may depend on the target.

**Proof.** The admissible heights contain a progression of $M$ terms of step $2q$, by invertibility of two modulo $q$ and the bound on $q$. A repeated site must give $3x+z=2(n-1)+h$ since the two endpoints have odd sum. For each fixed $x\in A$, at most $r_3(M)$ of these heights have the required $z\in A$ because those candidates for $z$ form a progression. Thus some one height has at most $g r_3(M)/M=o(\delta g)$ such pairs by the density estimate of AY.4. Remove both sites in every pair at that height. Take a maximal collection of disjoint representations in the remainder. If its size were less than $\delta g/6$, deleting all its sites together with the first deletions would cost at most $\delta g/2+o(\delta g)$ and leave no representation. This contradicts (236).

In fact, after choosing this height any additional deletion of $\delta g/4$ sites still leaves a packing of the asserted size, by the same argument with total cost at most $3\delta g/4+o(\delta g)$. This order of quantifiers permits one common deletion across all targets. It does not assert a disjoint union of all the packings.

#### AZ.9 · A joint obstruction modulo $q$ and $2q$

For a concrete exclusion using two partitions of the same sites, take odd $q\le R$ and write $m_{i,0},m_{i,1}$ for the even and odd populations of $A$ in class $i\bmod q$. Thus each is an actual population modulo $2q$ and $m_i=m_{i,0}+m_{i,1}$. Fix any $c\bmod q$ and any set $T$ of classes with
$$
          i+j=2(c-l),\quad i,j,l\in T\quad\Longrightarrow\quad i=j
                    \qquad(\bmod q).
$$
For example this holds if $T\cup(c-T)$ contains no nonconstant modular midpoint triple. Then
$$
 \boxed{\displaystyle
     \sum_{i\notin T}m_i+\sum_{i\in T}\min(m_{i,0},m_{i,1})
                        \ge (1-o(1))\delta g .}                 \tag{237}
$$
Indeed remove all sites outside $T$ and the less frequent parity in each remaining class, breaking ties arbitrarily. Take an odd height in (235) with $2(n-1)+h\equiv2c\bmod q$. In any surviving representation $x+2y+z=2(n-1)+h$ the two endpoints would be congruent modulo $q$ by the hypothesis on $T$. They would then have the same parity by the deletion. The target is odd, a contradiction. Equation (236) now gives (237) uniformly in $q,T,c$.

**Finite version.** Write $D$ for the left side of (237). One may start with any triple-free set $A\subseteq[n]$, use any odd $q$ and choose an odd $h$ of absolute value at most $q$ in the required class. Such a representative exists since adding $q$ reverses parity. The surviving source $E$ has size $|A|-D$. Reflect $E$ inside $[n]$ first if $h<0$. Form the two complementary copies from AZ.6 at positive height $|h|$. They are free on the whole line by the parity obstruction, so with $b$ the actual number of sites clipped at length $N\in\{2n-1,2n\}$ one has
$$
             2D+b\ge 2|A|-r_3(N).
$$
This gives a direct finite calculation with no unknown asymptotic error. For $q\le R$ on the original sequence one has $b=o(\delta g)$ uniformly by AZ.4.

This can apply even if $T+2\cdot T+T$ contains the target class $2c$. For instance, modulo five take $T=\{0,1\}$ and $c=1$. The reflection preserves $T$, its entire weighted sumset is the group, and both representations of the target using these classes have equal endpoint classes. Thus the test tracks information lost by checking support of the sumset modulo $q$ alone. It excludes any proposed B1 sequence with a maximum half-set violating the displayed lower bound by a fixed relative margin. There is no proof that every failure sequence has such a half-set.

#### AZ.10 · A prime-weight inequality directly in the joint occupancies

For triples take $w=1$, $v=t=H$, $F=C_H(N)$, $0<c=\eta\Delta<\Delta$ and $Q=2^b$ as in AZ.2. For each $j=1,\ldots,b$ take one maximum free $A_j\subseteq[n_j]$. Choose any positive odd $h_j$ and any list of odd moduli. Record for each occupied site its parity and its vector of residues in these moduli. A type has the **actual** number of occurrences in $A_j$. Choose a collection of types to discard, of total population $D_j$. Require that for every three remaining occupied types with opposite endpoint parities there is at least one listed modulus $q$ in which the type entries fail
$$
              i+2l+i'=2(n_j-1)+h_j\bmod q .
$$
Here $i,i'$ are endpoint entries and $l$ the middle entry. A type can be used more than once in this test. There is no restriction on the product of the moduli. The height is fixed before applying all the tests. The single-modulus rule of AZ.9 gives one way to choose discarded types. Using several moduli allows different triples to be excluded by different congruences, with each discarded site paid for only once.

Let $B_j$ be the actual number of clipped sites in the reflected lift of the surviving source into $[n_{j-1}]$. Then
$$
 \boxed{\displaystyle
 r_3(N)+\sum_{j=1}^b2^{j-1}(2D_j+B_j)<\frac{F-c}{1+\epsilon}
 \ \Longrightarrow\
 W(H,\eta)\ge\sum_{p\in\mathcal I_Q}\log p .}                   \tag{238}
$$
Indeed an exact representation of the odd target would pass every congruence with opposite endpoint parities. Thus the lifted set is free by AZ.6 and $2r_3(n_j)-r_3(n_{j-1})\le2D_j+B_j$. Multiply by $2^{j-1}$ and telescope. Splitting each prime row into pieces of length at most $n_b$ completes the proof as in (231).

At an original B1 length with $\tau,\epsilon,\eta$ from AY.3 and $Q$ as in AZ.3 at $w=1$, every allowed choice must therefore satisfy
$$
         \sum_{j=1}^b 2^{j-1}(2D_j+B_j)\ge \tau F/2 .
$$
Indeed the weight would otherwise exceed (228) since $(F-c)/(1+\epsilon)-r_3(N)\ge\tau F/2$. This isolates a concrete joint occupancy quantity whose **upper** bound could yield the desired contradiction. Taking a large product of moduli makes the congruence constraints more precise, but supplies no estimate that the required discarded population is small.

**Finite check.** At the actual cap $H(N)$ and reduction $t=H(N)$, the [joint calculation](../erdos142-occupancy-2026-12-26/joint.py) used $6\le N\le32$, $Q=2,4,8,16$ when admissible, $\epsilon=1/50,1/5,1/2$ and $\eta=1/5,1/2,4/5$. It selected the smallest recorded loss at each step independently, which is legitimate because each step bounds the true difference of the two ranks. The full set wins at the cap since every degree is smaller. Of 804 cases, 146 met (238). All 162 prime occurrences that it certified passed the direct test $J_p(1)<C_H(N)-c$. The same prime may occur in several cases.

**Open implication.** The test (231) would be met by sufficiently cheap choices throughout the chain. At the first free halving even one height admitting total cost $o(g/\log\log N)$ in (230) would contradict B1. Neither the absence of ordinary progressions nor the prime incidence bounds above prove that small cost. In particular (233) gives a necessary condition on genuine sets, not an exclusion of every exceptional sequence.

### BA. Removing repeated sites and extra linear relations at every fixed length

**27 December 2026.** The [OpenAI research summary, §§31 and 38](https://github.com/openai/math/blob/main/reasoning_traces/quasipolynomial-arithmetic-progressions.pdf) motivates keeping the exact equations separate from the estimates used to discard exceptional cases. Here a single deletion pays for all the relevant equations at a given height. The finite lemma below is elementary. The asymptotic applications use the quantitative hypothesis of AG.2, as [stated in the manuscript](https://github.com/openai/math/blob/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/09-consequences.tex). The [Lean scope](https://github.com/openai/math/blob/main/lean/docs/159.md) covers the reciprocal-sum conclusion only.

#### BA.1 · One deletion for all bounded rational differences

Let $Y$ be a finite set of integers with maximum degree at most $w$ in its hypergraph of increasing $k$-term progressions. This holds for every optimizer of $C_w$ by deleting one site. Let $\mathcal A$ be an arithmetic progression of $M$ distinct positive heights. For integer $R\ge1$ put
$$
 \mathcal R_R=\{a/b:1\le |a|\le R,\ 1\le b\le R,\ a,b\in\mathbb Z\}.
$$
For each $h$ remove all $x\in Y$ for which $x+rh\in Y$ for some $r\in\mathcal R_R$. Call the removed set $Z_h$. Then
$$
 \boxed{\displaystyle
 \frac1M\sum_{h\in\mathcal A}|Z_h|
 \le 2R^2(1+(k-1)w)|Y|\,\frac{r_k(M)}M .}                      \tag{239}
$$
For fixed $x$ and nonzero $r$, the integral values of $x+rh$ form an arithmetic progression of at most $M$ terms, possibly empty. Indeed integrality restricts the index to a single congruence class if solvable. The map is injective. In the intersection with $Y$, repeatedly select a site and discard it and all partners on its incident edges in the induced hypergraph. Each round costs at most $1+(k-1)w$ sites and the selected set is free. By rescaling it has size at most $r_k(M)$. Summing over $x$ and at most $2R^2$ rational numbers proves (239). Both signs are included, so this already removes both ends of every offending pair.

#### BA.2 · Which relations can survive

Consider any ordered word on $Y\setminus Z_h$ with
$$
 y_j+y_{j+2}-2y_{j+1}=h c_j,\qquad 0<|c_0|,\quad
 c_j\in\mathbb Z,\quad |c_j|\le C.
$$
Write $d=y_1-y_0$, $u_0=u_1=0$, $u_{j+2}=2u_{j+1}-u_j+c_j$. Then
$$
 y_i=y_0+i d+h u_i,\qquad
 u_i=\sum_{j=0}^{i-2}(i-1-j)c_j,\qquad
 |u_i|\le C\binom{k-1}{2}.
$$
Take $B\ge1$ integral and $R\ge kB\max\{k,C\binom{k-1}{2}\}$. First $d\ne0$, since otherwise $y_2-y_0=h c_0$ would have been removed. For every integer vector $\lambda$ with $\sum_i\lambda_i=0$ and $|\lambda_i|\le B$,
$$
 \boxed{\displaystyle
 \sum_i\lambda_i y_i=0
 \quad\Longleftrightarrow\quad
 \sum_i i\lambda_i=\sum_i u_i\lambda_i=0 .}                     \tag{240}
$$
Indeed, writing the two sums as $a,b$, the equation is $ad+bh=0$. If $a\ne0$ this requires $d/h=-b/a\ne0$, a forbidden ratio by the bounds on $a,b$. When $a=0$, $h>0$ forces $b=0$. The converse is immediate. Applying (240) to a difference of two coordinate vectors proves that all $k$ entries are distinct.

For $k\ge4$ the qualification about forced relations matters. For instance alternating second differences $h,-h$ imply $y_0-y_1-y_2+y_3=0$ identically. The deletion cannot eliminate that relation while keeping a word. Equations (239)–(240) cover every allowed coefficient vector and defect pattern simultaneously without a factor for the number of patterns.

#### BA.3 · Application to the one-optimizer prime test

Assume the hypotheses of AY.3 and $r_k(M)/M\le C_k\exp(-c_k(\log M)^{\varepsilon_k})$ from AG.2. Fix $D>0$, $\gamma>1/\varepsilon_k$, put $B=\lceil(\log N)^D\rceil$ and take any progression of
$$
                         M\ge\exp((\log\log N)^\gamma)
$$
positive heights satisfying the clipping bound in AY.3. Use the coprimality convention of AY.4. Take $C=26P^2$ and the least allowed integer $R$ in BA.2. For each fixed shorter optimizer $Y$ the same greedy argument gives $|Y|\le(1+(k-1)w)r_k(n)\le(1+(k-1)w)F$. Consequently
$$
 \frac{P}{MF}\sum_h |Z_h|
 \le 2PR^2(1+(k-1)w)^2 C_k\exp(-c_k(\log M)^{\varepsilon_k})
 =o((\log N)^{-J})
$$
for every fixed $J>0$. Indeed $P,w,R$ are polylogarithmic and $\gamma\varepsilon_k>1$. For all but $o(M)$ heights we have $|Z_h|\le\tau F/(16P)$ by Markov's inequality. The exceptional heights may depend on $Y$ and the progression. For every remaining admissible height and every $S\subseteq Y$ with $|S|\le\tau F/(16P)$, (229) applied to $S\cup Z_h$ implies
$$
 \boxed{\displaystyle
 D_h(Y\setminus(S\cup Z_h))\ge\tau w F/8 .}                     \tag{241}
$$
Every word counted uses $k$ distinct sites and satisfies (240) for its label pattern. In particular there is a site-disjoint family of at least $\tau F/(16kP)$ such words before the additional deletion $S$. Otherwise remove the sites of a maximal disjoint family as $S$ and contradict (241). This extends the distinct-site part of AY.4 to all fixed $k$ under the stated input.

#### BA.4 · Application at the first free halving

Take the original B1 sequence, $n=\lceil N/2\rceil$, $g=r_k(n)$, $\delta=1-2^{-\sigma}$, and any maximum free $A\subseteq[n]$. Fix $\zeta>0$. Use any progression of $M$ odd positive heights in the range (234) with the size condition of BA.3. Apply (239) to $A$ with degree zero, $C=1$ and $B$ as above. Since $\delta\gg1/\log\log N$, all but $o(M)$ heights satisfy $|Z_h|\le\delta g/8$.

For such a height, even after deleting any further $\delta g/8$ source sites, there are at least
$$
                       \frac{\delta g}{4k}                       \tag{242}
$$
source-disjoint words on the surviving sites with alternating signed second differences $\pm h$ and (240). Indeed, work with the mixed progressions of the two copies in the clipped parent interval and take a maximal family with disjoint source supports. If there were fewer than $\delta g/(4k)$ words, deleting their sources would bring total source deletions below $\delta g/2$, including $Z_h$ and the extra deletion. By maximality no mixed progression survives, and the two individual rows are free. Removing each source from both copies costs fewer than $\delta g$ sites in total. Clipping costs $o(\delta g)$ by AZ.4 on the original set. The remaining free set would exceed $r_k(N)$ since $2g-r_k(N)\ge2\delta g$. Every mixed progression used here satisfies BA.2 because its first second difference is $\pm h$.

#### BA.5 · Many heights with no pair of sites used twice

One can couple the packings in (242) across heights. With the same $A$ and height progression there are
$$
                  \gg_k M/r_k(M)                                \tag{243}
$$
different heights, each with $\lceil\delta g/(16k)\rceil$ site-disjoint words as above, such that **no unordered pair of source sites occurs in two chosen words anywhere**. A common deletion of at most $\delta g/8$ sites may be prescribed before choosing the heights. Under AG.2 the number of heights grows faster than every fixed power of $\log N$. Sites individually can recur in different rounds.

**Proof of the pair bound.** Fix two distinct sites $x,z$, their ordered positions $i\ne j$ and one of the two signs of the alternating pattern. With $y_i=x,y_j=z$, the identity in BA.2 gives
$$
 y_l=x+\frac{l-i}{j-i}(z-x)
       +h\left(u_l-u_i-\frac{l-i}{j-i}(u_j-u_i)\right).
$$
Some $l$ has nonzero coefficient of $h$, since the graph of $u$ cannot be a line when its first second difference is nonzero. Over the height progression the integral values of this coordinate form an injectively indexed arithmetic progression of at most $M$ terms. At most $r_k(M)$ of them belong to $A$ by freeness. Each height fixes the entire ordered word. Allowing all positions of $x,z$ and both signs, at most
$$
                         D_2=2k(k-1)r_k(M)
$$
word occurrences can use this pair, even before enforcing (240).

**Selection.** Put $s=\lceil\delta g/(16k)\rceil$. For each good height retain $2s$ disjoint words. This is possible by (242) since $\delta g\to\infty$. There are at least $M/2$ good heights. After $r$ rounds discard the used heights and mark every remaining word sharing a pair with any selected word. At most $rs\binom{k}{2}D_2$ words are marked. If $r<M/(8\binom{k}{2}D_2)$ there are at least $M/4$ unused good heights, with fewer than $s$ marked words per height on average. Some height supplies the next $s$ unmarked words. This proves (243).

For comparison, counting available pairs only gives an upper bound $\binom{g}{2}/(s\binom{k}{2})$ on the number of rounds. There is no contradiction from these bounds alone.

**Version independent of AG.2.** The lower bound (243) itself needs no quantitative density input if repetitions within individual words are allowed. Use any progression of $M$ odd heights in (234). Take $Z_h$ empty and run the same argument from the two-copy gap at every height. The proof of the pair bound fixes two distinct sites in two positions and works with all other repetitions allowed. Even a repeated-entry word uses at least two distinct sites since its first second difference is nonzero. Supports within a height remain disjoint, and no pair of distinct sites is repeated across heights. No assertion of (240) is needed in this version.

**Remaining step.** This rules out explanations of the necessary incidence counts that rely entirely on repeated sites or additional bounded translation-invariant relations. It does not bound the remaining words from above. A failure sequence is still possible under these tests unless one can contradict a required packing, obtain the small loss in (238) for triples, or otherwise settle A1.

### BB. Pair covers and the cost of stopping the rounds

Use the same height progression and source as in BA.5. The following finite calculation separates a bound on a packing from the arithmetic input needed to establish that bound. It also gives a converse to the selection step.

#### BB.1 · A finite upper bound with a converse

Let $H$ consist of $m$ heights. At each $h$ let $\mathcal W_h$ be a family of subsets of $A$ of sizes from two to $k$. Write $\tau_h$ for the minimum number of sites meeting every support at that height. Write $R_s$ for the maximum number of different heights at which one can simultaneously choose $s$ disjoint supports per height, with no unordered pair used twice anywhere. Put $K=\binom{k}{2}$.

Give each site a nonnegative price $u_{hx}$ specific to its height and each unordered pair a single nonnegative price $\beta_q$ shared across heights. Require
$$
 \sum_{x\in W}u_{hx}+\sum_{q\in\binom W2}\beta_q\ge1
 \quad(W\in\mathcal W_h).
$$
Let $U_h=\sum_x u_{hx}$ and $B=\sum_q\beta_q$. Every feasible collection of rounds on $I$ satisfies
$$
 \sum_{h\in I}(s-U_h)_+\le B. \tag{244}
$$
Indeed sum over the chosen supports at heights with $U_h<s$. Each local site is charged at most once there and each global pair at most once in total.

For positive integer $t$ let $T_t$ be the infimum of $\#\{h:U_h>t/2\}+2B/t$ over these prices. Then
$$
 R_t\le T_t,\qquad T_{2ks}\le(1+K/k)R_s. \tag{245}
$$
The first assertion follows from (244). For the second, take a maximum collection of $r=R_s$ rounds. Give unit price to each of its at most $Ksr$ used pairs, forming a set $P$. On each unused height discard every support containing a pair in $P$. A maximal disjoint family among those left has at most $s-1$ members, since otherwise we could add a round. Its union meets every remaining support. Price this union at one per site, and on used heights price every site at one. All other prices are zero. Only used heights can exceed $ks$ in local cost. This proves (245), with the change in demand explicit.

#### BB.2 · What an upper bound would imply at individual heights

Put $D_q=\#\{h:\exists W\in\mathcal W_h,\ q\subseteq W\}$ and $D=\max_q D_q$ (zero for an empty index set). For **any inclusion-maximal** collection of $r$ rounds on $I$, the same construction gives
$$
 \sum_{h\notin I}(\tau_h-k(s-1))_+
 \le\sum_{q\in P}(D_q-1)\le Ksr\max(D-1,0). \tag{246}
$$
At an unused height add one endpoint of each active pair in $P$ to the local cover. Each pair has already appeared on a used height. This explains the subtraction of one. One may use the sum of the largest at most $Ksr$ positive values of $D_q-1$ for a bound depending only on the families.

For the actual mixed words of BA.5, let $b_h$ count the original clipped sites, $S$ the common deletion, and $Z_h$ the height deletion. Include every mixed support after these deletions. With $\Delta=2g-r_k(N)$,
$$
 \tau_h\ge(\Delta-b_h)/2-|S|-|Z_h|.
$$
Indeed removing a cover from both rows leaves a free set. If the right side exceeds $k(s-1)$ by at least $L_*>0$ uniformly, (246) yields
$$
 r\ge\frac{mL_*}{L_*+Ks\max(D-1,0)}. \tag{247}
$$
On the B1 sequence take $s=\lceil\delta g/(16k)\rceil$. The two deletion budgets are each at most $\delta g/8$, so one may use $L_*=(11/16-o(1))\delta g$. BA.5 gives $D\le2k(k-1)r_k(M)$. Even a greedy run carried through to maximality must therefore reach the order in (243).

Conversely, suppose $m\asymp M$ and such a run stops at $r=o(M/r_k(M))$. The right side of (246) is $o(Ms)$. For all but $o(M)$ heights we then have $\tau_h\le k(s-1)+o(s)$ by Markov's inequality, including the $r=o(M)$ used heights among possible exceptions. With the same clipping and deletion bounds this implies
$$
 \Delta\le(5/8+o(1))\delta g. \tag{248}
$$
Here $2(|S|+|Z_h|)\le\delta g/2$ and $2k(s-1)<\delta g/8$. This is a sufficient test against B1. Proving such early termination on genuine optimizers remains open.

### BC. What optimality alone forces for three terms

We now drop the B1 gap. There is a second comparison at the **original** length $n$ which explains a difficulty with proving early termination. It forces many rounds with one of two possible defect sizes.

#### BC.1 · Two translates and a joint cover

Let $A\subseteq[n]$ be any maximum triple-free set of size $g$. For $Y\subseteq A$ let $\mathcal D_d(Y)$ consist of supports of triples $x,y,z\in Y$ with $|x+z-2y|=d$, initially allowing repeated entries. Denote the minimum cover size of a family by $\tau$. For positive $h$ put $p_h=|A\cap(A+h)|$ and $b_h^+=|A\cap[n-h,n)|$. Then
$$
 2\tau(\mathcal D_h(A)\cup\mathcal D_{2h}(A))\ge g-p_h-b_h^+. \tag{249}
$$
In fact, remove a joint cover leaving $E$. Any increasing triple in $(E\cup(E+h))\cap[n]$ has a representation with labels $e_i\in\{0,1\}$ indicating translation. Constant labels contradict freeness. For nonconstant labels $|e_0+e_2-2e_1|$ is one or two, so its sources would violate the cover. Thus $2|E|-p_h-b_h^+\le g$ by maximal size.

Take $N=2n$ or $2n-1$, any progression of $M$ odd heights in (234), and assume $r_3(M)/M=o(1)$. Allow an arbitrary common deletion of $o(g)$ sites and arbitrary further deletions uniformly of size $o(g)$ per height. Also delete the suffix $[n-h,n)$ and both ends of every pair at distance $h$ or $2h$. Call the remainder $Y_h$. The suffix costs $o(g)$ by the copying proof of AZ.4, since the entire length $h$ fits inside $\lfloor n/q\rfloor$ there for large $n$. For $j=1,2$,
$$
 \sum_h p_{jh}\le g r_3(M)
$$
by fixing the lower endpoint and varying the upper along an arithmetic progression. Thus on $m=M-o(M)$ good heights $|Y_h|=g-o(g)$ uniformly, by Markov's inequality. The translates now fit and are disjoint. Repeated entries are impossible in either family, since adjacent equal entries force a gap $h$ or $2h$, and equal endpoints force a gap $h/2$ or $h$ with $h$ odd. Repeating the proof of (249) gives
$$
 \tau(\mathcal D_h(Y_h))+\tau(\mathcal D_{2h}(Y_h))
 \ge \tau(\mathcal D_h(Y_h)\cup\mathcal D_{2h}(Y_h))
 \ge |Y_h|-g/2. \tag{250}
$$

#### BC.2 · The multiplier must be kept fixed

On at least $m/2$ heights the **same** $j\in\{1,2\}$ gives cover size at least $g/5$ for $\mathcal D_{jh}(Y_h)$. For each fixed pair, assigning its two sites to two of the three positions and choosing a sign leaves the third coordinate affine in $h$ with nonzero slope. Its integral values lie in a progression of length at most $M$, so $D\le12r_3(M)$. Apply (246) on those heights with $s_0=\lceil g/100\rceil$ and $\tau_h-3(s_0-1)\ge17g/100$. It follows that
$$
 R_{s_0}\big((\mathcal D_{jh}(Y_h))_h\big)\gg M/r_3(M)
 \quad\text{for some fixed }j\in\{1,2\}. \tag{251}
$$
The implicit constant is absolute. If $j=1$, every support lifts to a mixed triple in the required rows $2Y_h,2Y_h+h$. For positive signed defect use endpoints $2x,2z$ and midpoint $2y+h$, and for negative defect shift both endpoints instead. The suffix deletion ensures containment even for $N=2n-1$. The endpoints are distinct and may be reordered. If $j=2$, this argument gives no such lift at the prescribed odd height.

In particular, if $\tau(\mathcal D_{2h}(Y_h))\le(1/2-\eta)g$ on a positive proportion of heights for fixed $0<\eta<1/2$, (250) and (246) force **odd** rounds of size $\lceil\eta g/12\rceil$ on $\gg_\eta M/r_3(M)$ heights. Indeed the odd cover is at least $\eta g/2$ there. Thus a shortage of even-defect supports would work against a proposed upper bound on odd rounds.

#### BC.3 · A necessary midpoint condition for early termination

Suppose the odd families on these $Y_h$ have $R_s=o(M/r_3(M))$ for $1\le s=o(g)$. By (246), outside $o(M)$ heights we can remove $o(g)$ more sites and obtain $E_h$ with no odd defect $h$. Equation (250) forces even cover size at least $(1/2-o(1))g$ there. More specifically let $\operatorname{Mid}(E)$ be the integer midpoints of distinct elements of $E$. Write $E=E_h$. Then
$$
 \sum_{\pm}|\{y\in E:y\pm h\in\operatorname{Mid}(E)\}|
 \ge 2|E|-g=(1-o(1))g. \tag{252}
$$
Indeed in $E\cup(E+h)$ a triple with endpoints in different rows would have odd defect. Every remaining triple has its center in the row opposite its endpoints. Remove the shifted centers $y+h$ with $y+h\in\operatorname{Mid}(E)$ and the unshifted centers $y$ with $y-h\in\operatorname{Mid}(E)$. The disjoint union becomes free in $[n]$, proving (252).

**Scope.** Equation (252) is a consequence of an attempted small packing bound. It is not a consequence of B1 failure. Optimality forces (251), but the proof neither chooses its multiplier in advance nor bounds the number of odd rounds from above. No contradiction to every B1 exception follows.

### BD. Odd defects and bipartite matchings

The question after BC is whether odd heights admit a small upper bound. We first solve the finite problem of choosing a pair from each word to make a matching bound as small as possible. We then quantify exactly where that approach needs new arithmetic input.

#### BD.1 · An exact choice of pairs at one height

Use the actual clipped mixed words of BA on the remaining source sites at height $h$. Let $\mathcal W_h$ consist of their supports. For any set $P$ of unordered pairs of distinct source sites, let $\mathcal F_h(P)$ consist of supports containing **no** member of $P$. Pairs in $P$ may have either parity pattern. Write $A_0,A_1$ for the even and odd sites of $A$.

Since $y_0+y_2-2y_1=\pm h$ and $h$ is odd, $y_0,y_2$ have opposite parity. Thus each support meets both sides, even with repeated entries. Choose **one** opposite-parity pair in each $W\in\mathcal F_h(P)$, with choices denoted by $\pi$. Make a bipartite graph $G_h(P,\pi)$ of the chosen pairs, merging duplicates. Let $\nu$ denote maximum matching size. Then
$$
 \boxed{\displaystyle
 c_h(P):=\min_\pi \nu(G_h(P,\pi))=\tau(\mathcal F_h(P)).
 } \tag{253}
$$
Here $\tau$ is the minimum number of sites meeting every support. For any projection, a vertex cover of the graph hits every support. Conversely, given a minimum support cover, choose a covered vertex in each support and pair it with any vertex of the opposite parity in that support. The same cover hits all chosen edges.

For completeness, in any such graph take a maximum matching and start alternating paths at unmatched even sites, using unmatched edges forward and matched edges back. Write $X,Y$ for the reached even and odd sites. No unmatched odd site is reached, since that would allow augmentation. All neighbors of $X$ are in $Y$, including the matched partners of reached matched even sites. The set $(A_0\setminus X)\cup Y$ covers the graph and contains exactly one endpoint of each matched edge and no unmatched site. This proves equality of minimum vertex cover and maximum matching, including the empty case. It also gives
$$
 c_h(P)=|A_0|-\max_{\pi,\,X\subseteq A_0}
                    (|X|-|N_{G_h(P,\pi)}(X)|). \tag{254}
$$
Indeed the complement of any $X$ on the even side together with its neighbors is a cover. The maximum is over choices at this height only. Computing a matching for a fixed choice is easy. Minimizing over choices still encodes the support cover problem.

For triples, when an endpoint and the center have the same parity one may replace that endpoint by the center in the selected pair. This can be decisive. At $n=6$, $N=12$, $A=\{1,2,4,5\}$ and $h=5$, the clipped mixed source words are
$$
 (2,1,5),\qquad(1,4,2),\qquad(4,2,5).
$$
The endpoint graph contains the disjoint edges $\{1,2\}$ and $\{4,5\}$. All three supports contain 2, so the optimized matching size is one. The set is free and maximum since each of the two consecutive blocks of length three contributes at most two sites. Every word has distinct entries. For even defect the argument can fail already at the first step, as $(0,4,10)$ has defect 2 and only even sites.

#### BD.2 · A simultaneous upper bound and its converse

Let $H$ contain $m$ heights and let $R_t$ have the meaning in BB.1. For integer $t\ge1$ and real $0\le a<t$ define
$$
 \Phi_{t,a}=\min_P\left[
 \frac{|P|}{t-a}+
 \sum_{h\in H}\min\left(1,\frac{(c_h(P)-a)_+}{t-a}\right)
 \right].
$$
One may replace the minima in (253) by any explicit choices to obtain a computable upper estimate. Put $K=\binom k2$. Then
$$
 R_t\le\Phi_{t,a},\qquad
 \Phi_{t,a}\le\left(1+\frac{Ks}{t-a}\right)R_s
 \quad\text{if }k(s-1)\le a<t. \tag{255}
$$
For the first inequality consider a feasible collection and fix $P$. At a selected height at most $c_h(P)$ words avoid $P$, because their projected edges form a matching for every choice. The other words each consume a different pair of $P$, even across heights. Thus the sum of $(t-c_h(P))_+$ on selected heights is at most $|P|$. The deficit from one of each summand in $\Phi$ is at most $(t-c_h(P))_+/(t-a)$. This proves the upper bound.

For the converse take the used pairs of any maximal collection at demand $s$. On unused heights the remaining supports have disjoint packing number below $s$, hence cover size at most $k(s-1)$ by taking the union of a maximal disjoint family. Equation (253) makes their summands zero. Each used height contributes at most one and accounts for at most $Ks$ pairs. In particular one can take $t=ks$ and $a=k(s-1)$, or $t=2ks$ and $a=ks$ for a constant factor independent of $s$. The change in demand matters.

#### BD.3 · How much a global pair set can save

For a pair $q$ write $D_q$ for the number of heights at which a support contains it. Put $D=\max(1,\max_q D_q)$ with empty maximum zero. If $c_h(\varnothing)\ge L\ge t$ for every height, then
$$
 \boxed{\displaystyle
 \Phi_{t,a}\ge m\min\left(1,\frac{L-a}{D(t-a)}\right).
 } \tag{256}
$$
To see this, let $d_h$ count the pairs of $P$ active at height $h$. Restoring the discarded words costs at most one endpoint per such pair, so $c_h(P)\ge L-d_h$. The summand at $h$ is at least $(1-d_h/(L-a))_+$. This follows directly for $d_h\le L-t$ and $d_h\ge L-a$, and by linear interpolation in between. Sum using $\sum_h d_h\le D|P|$. The objective is at least
$$
 |P|/(t-a)+\max(0,m-D|P|/(L-a)).
$$
Its minimum over nonnegative real $|P|$ occurs at zero or at the breakpoint, proving (256). In particular if $L-a\ge D(t-a)$ even the best global pair choice gives exactly $m$.

For triples on the consecutive heights $1,3,\ldots,2M-1$ there is a smaller bound on $D$ than the generic BA estimate. For $x,z$ of opposite parity, the third site must lie among
$$
 (x+z\pm h)/2,\qquad 2x-z\pm h,\qquad 2z-x\pm h.
$$
Each of these three signed families sweeps a **single** progression of length $2M$, because the signed heights are consecutive odd integers. For equal parity the first family is absent. Each value in one family determines the positive height uniquely. Freeness therefore gives
$$
 D_{\{x,z\}}\le
 \begin{cases}
 3r_3(2M)&x\not\equiv z\pmod2,\\
 2r_3(2M)&x\equiv z\pmod2 .
 \end{cases} \tag{257}
$$
A subset of these heights inherits the bound. For progressions with arbitrary offset use BA.5 instead. This estimate applies also before removing repeated sites.

#### BD.4 · The exact missing inequality at the B1 scale

Let $s=\lceil\delta g/(16k)\rceil$ as in (243). At any good height the full clipped family after $S,Z_h$ satisfies
$$
 c_h(\varnothing)\ge
 (2g-r_k(N)-b_h)/2-|S|-|Z_h|
 \ge(3/4-o(1))\delta g
$$
under B1, by deleting a support cover from both rows. Consequently (256) gives
$$
 \Phi_{s,0}\ge m\min(1,(12k-o(1))/D). \tag{258}
$$
A contradiction could be obtained by finding, from the arithmetic of the optimizer, a single $P$ and projections and cuts $X_h$ with
$$
 |P|+\sum_{h\in H}\min\{s,\ |A_0\setminus X_h|+
             |N_{G_h(P,\pi_h)}(X_h)|\}
 < ms\min(1,(12k-\epsilon)/D) \tag{259}
$$
for fixed $0<\epsilon<12k$ and sufficiently large selected lengths. One may use any proved upper bound for $D$ on both right sides. There is also a simpler route for **one** height. With no prior deletions and $P=\varnothing$, any cut of cost below $\delta g-b_h/2$ contradicts B1 directly. It need not reach the smaller demand $s$.

**Limitation.** By (253) the optimal local projection cost equals the original integral cover cost. Parity permits a matching certificate and improves the pair counts for triples, but it gives no automatic small cut. We have neither proved (259) nor found a sequence of B1 exceptions. The parity reduction works for all fixed $k\ge3$. Only (257) uses triple freeness.

### BE. Testing (259) by residue classes

We separate two questions. Can a common set of pairs reduce the cost in (259) on many heights? Can the optimizer be reduced to independent residue classes with little loss? The first admits a finite decomposition. The second faces a quantitative obstruction even when the modulus is chosen after seeing the optimizer.

#### BE.1 · Paying for a height or covering its words

Use the actual families $\mathcal W_h$ from BD, including any prescribed deletions. For $J\subseteq H$ write
$$
 B(J)=\min_P\left(|P|+\sum_{h\in J}\tau(\mathcal F_h(P))\right),
 \qquad U_s=s\Phi_{s,0}.
$$
Thus $U_s$ is the minimum left side of (259). Empty families have cost zero. Exactly
$$
 U_s=\min_{J\subseteq H}\{s(m-|J|)+B(J)\}. \tag{260}
$$
Indeed for fixed $P$ we can choose independently whether to pay $s$ or cover the residual family at each height, by (253)–(254). Interchange the two finite minima. In $B(J)$ it suffices to use pairs active at two or more heights of $J$. If a selected pair is active only once, replace it by one endpoint in that local cover at no extra cost. Inactive pairs can be dropped.

Put $\theta=\min(1,(12k-\epsilon)/D)$. A witness for (259) must therefore cover some $J$ with $|J|>(1-\theta)m$ at cost strictly below $s(|J|-(1-\theta)m)$. This condition is also sufficient. Dropping most heights when $\theta$ is small cannot work.

#### BE.2 · Separating the columns without changing the height

Fix an odd modulus $q$ and take $H$ consisting of odd heights $h=qt$. Write $A_i=\{x:i+qx\in A\}$ for $0\le i<q$. In a mixed word the source coordinates modulo $q$ form a modular arithmetic progression, by their second differences. Split the family into constant-residue words for each $i$ and the remaining words, denoted by a star. The constant-residue family is exactly the mixed family of
$$
 2A_i,\quad 2A_i+t,\qquad
 \text{clipped to }\{u\in\mathbb Z_{\ge0}:2i+qu<N\}.
$$
Indeed the target map is $u\mapsto 2i+qu$, with positive slope, and both rows pull back with the same origin. Apply the original deletions in the corresponding columns. In particular using $\lceil N/q\rceil$ indiscriminately can introduce spurious words.

Let $B_i(J)$ and $B_*(J)$ be the costs of BE.1 on these separate families, using the same height indices. Then
$$
 \sum_i B_i(J)\le B(J)\le\sum_i B_i(J)+B_*(J). \tag{261}
$$
For the lower bound restrict any solution to each column, retaining only internal pairs and the local sites there. These resources are disjoint. For the upper bound take unions of the separate solutions. If there are no crossing words the two bounds agree. One may also bound $B_*(J)$ by the number of distinct pairs chosen by taking a single pair from different columns in each crossing word, counted once over all $J$.

Consequently (259) holds whenever, for one such $J$,
$$
 \sum_i B_i(J)+B_*(J)<s(|J|-(1-\theta)m). \tag{262}
$$
This is a sufficient test with shorter instances and an explicit crossing cost. No assumption of independent choices of $t$ in different columns is allowed. If a common deletion leaves only residues in a set $T$ containing no modular $k$-term progression with nonzero step, the crossing cost vanishes. Here a progression with repeated residues and nonzero step is forbidden too.

**Finite example.** At $n=10,N=19,q=3$, the genuine maximum $A=\{0,1,3,4,9\}$ has the supports $\{1,4\},\{0,3,9\},\{0,3\}$ at height 3 and $\{0,9\}$ at height 9. All are internal. At demand two the cost is three, since height 3 requires two sites and the pair $\{0,9\}$ cannot cover either of its two disjoint two-site supports. This beats four, the capped cost with $\theta=1$. This is a finite test with chosen demand, not a B1 length. On the same parameters $A=\{0,1,3,7,8\}$ gives $B(H)=2$ versus separate costs one and two. Sharing can make the upper bound strict.

#### BE.3 · A necessary spread of every genuine optimizer

Return to the original $A$ before deletions. This argument uses full interval optimality at both lengths. Define
$$
 e_q(A)=g-\max_T\sum_{i\in T}|A_i|,
 \qquad \ell_q=\lceil n/q\rceil,\qquad p_q=\lfloor N/q\rfloor,
$$
where $T$ ranges over the modular free sets just described. For $q\le n$,
$$
 r_k(N)\ge (g-e_q(A))\,\frac{r_k(p_q)}{r_k(\ell_q)}. \tag{263}
$$
Indeed each source column is free and contributes at most $r_k(\ell_q)$. In the parent put a maximum free set of length $p_q$ in each class of a maximizing $T$, independently. Every possible progression must have step divisible by $q$, and so cannot occur within the chosen columns. This comparison is a new parent construction, not the clipped lift of BE.2.

Let $L=\log\log N$. Along an original B1 sequence $\delta\asymp 1/L$. For each fixed $0<\eta<1$ call an odd modulus bad if **some** maximum free half-set has $e_q(A)<(1-\eta)\delta g$. Consider any $W$ consecutive dyadic levels $[2^j,2^{j+1})$ contained in $[L^6,n/L^6]$. Let $f_j$ be the fraction of odd moduli on level $j$ that are bad. Then
$$
 \boxed{\displaystyle \sum_j f_j\ll_{k,\eta} \sqrt W/\delta.} \tag{264}
$$
In particular if $W/L^2\to\infty$, the average bad fraction tends to zero. The good moduli work simultaneously for **all** maximum half-sets. The conclusion concerns averages over levels, with equal weight on each level.

**Proof.** Put $r=r_k$ and $a(q)=r(\ell_q)$. In the specified range $\ell_q$ and $q$ are both at least $L^6$. Follow a random path starting uniformly at the first level and choosing $q'=2q-1$ or $2q+1$ with equal probability to pass to the next level. Every odd integer on the next level has exactly one parent, so the distributions remain uniform. For each transition
$$
 |p_{q'}-\ell_q|=O(\ell_q/L^6+1),\qquad
 p_{q'}\le2\ell_{q'}.
$$
Write $v=\min(q,\ell_q)$. More precisely the first difference is $O(\ell_q/v)$ by $N=2n+O(1)$ and $q'=2q\pm1$. Subadditivity bounds the rank difference by $r(\lfloor\ell_q/Q\rfloor)$ for $Q=\lfloor\sqrt v\rfloor$ eventually. Copy that shorter optimum into $Q^{1-o(1)}$ modular midpoint-free residues as in AH.3 or AZ.4. Its rank is therefore $O(v^{-1/3})a(q)$. Hence $a(q)\le(1+O(v^{-1/3}))r(p_{q'})$. If $q'$ is bad, (263) and the B1 gap give
$$
 \frac{r(p_{q'})}{2a(q')}\le
 \frac{1-\delta}{1-(1-\eta)\delta}\le1-\eta\delta.
$$
It follows on every transition that
$$
 \log\frac{2a(q')}{a(q)}
 \ge \eta\delta\,{\bf1}_{q'\ {\rm bad}}-O(v^{-1/3}).
$$
For a path of $w$ steps the sum telescopes to $\log(2^w a(q_{\rm end})/a(q_{\rm start}))$. It is $O(\sqrt{w+1})$ by (152). Explicitly, the starting length divided by the final length is between constant multiples of $2^w$ by the level ranges and rounding. Round the starting length down and the final length up to powers of two. When the former still exceeds the latter the quotient of the two dyadic densities is bounded by (152), with a constant factor for rounding. For bounded $w$ use monotonicity.

The sum of these errors on any path is $O(1)$, since $q\ge2^j$ and $\ell_q\ge n/2^{j+1}$ give two geometric sums. Summing the last logarithmic inequality along the path, taking expectations and adding at most one for the first level proves (264).

**A packing consequence.** At each good modulus and for each maximum $A$ one can choose at least $(1-\eta)\delta g/k$ site-disjoint supports whose residues realize nonzero-step modular progressions. Indeed choose one representative per distinct residue in each progression, reusing that representative for repeated residues within the word. A maximal disjoint collection leaves only modular free residues, so its union costs at least $e_q(A)$. These are modular witnesses only.

**Consequence for (262).** On the good moduli take $\eta=1/2$. Even the combined budgets $|S|+|Z_h|\le\delta g/4$ leave a cost of at least $\delta g/4$ to restrict the remaining set to modular free residues. Thus a proof based solely on that restriction cannot give low local cost on those moduli. This does not lower-bound the cost of the actual crossing words. A modular progression may have no ordinary lift at the prescribed height. Controlling the realized crossings and the column costs together in (262), or proving (259) by another argument, remains open.

### BF. Eliminating internal words with one common deletion

The upper bound sought in (259) allows a common source deletion before the heights are packed. We can choose the heights so that this deletion removes **every** internal word of BE.2. At the same time the saving possible from a shared pair becomes bounded independently of the number of heights. The argument is uniform in the choice of maximum free source, but the successful moduli can depend on that source.

#### BF.1 · A finite separation lemma

Let $A\subseteq[n]$ have $g$ sites. Let $Q\ge1$ be an integer and take the odd moduli $q\in[Q,2Q)$ coprime to $(k-1)!$. There are $\gg_k Q$ of them for large $Q$ by taking $q\equiv1\bmod (k-1)!$. Fix an integer $R\ge1$. For a given $q$ delete all sites participating in a pair $x\ne z$ with $q\mid b(x-z)$ for some $1\le b\le R$. Write $S_q$ for this deletion and $Y_q=A\setminus S_q$. Then
$$
  \operatorname{avg}_q |S_q|\ll_k g^2 R^2 n/Q^2 .                 \tag{265}
$$
Indeed for a fixed ordered pair and $b$, the positive quotient $b|x-z|/q$ is at most $bn/Q$ and determines $q$. Sum over the pairs and $b$, counting the first member of each ordered pair, then divide by the number of moduli.

The projection of $Y_q$ modulo $q$ is injective. At every positive odd height $h=qt$ the same deletion already kills every pair in (239) with denominator at most $R$, regardless of the numerator. Thus BA.2 applies with its stated coefficient bounds if $R$ is sufficiently large. In particular no height-dependent deletion is needed.

#### BF.2 · A fixed pair can occur at at most $k$ heights

Consider all clipped mixed $k$-term progressions on $Y_q$ for any set of positive odd multiples of $q$. Assume just injectivity and $\gcd(q,(k-1)!)=1$. The source coordinates form a modular progression. If its step is zero, injectivity forces all coordinates equal, contradicting the nonzero first second difference. Otherwise its first $k$ residues are distinct, since the differences of their indices are units modulo $q$. Thus every word is crossing and all its sites are distinct.

Fix a pair $x,z$. Orient each word using it so that $x$ comes before $z$, reversing if necessary. This preserves the absolute second differences. If their index distance is $d$, the modular step must be $(z-x)d^{-1}$ modulo $q$. The source site at any given offset from $x$ is now unique, if present, by injectivity.
For $2\le d\le k-1$ the segment from $x$ to $z$ contains three consecutive sites. They determine $h$ by their absolute second difference. For $d=1$ there is a preceding site or a following site extending the pair to three consecutive sites. Each of the two extensions determines at most one height. Therefore
$$
                  D_{\{x,z\}}\le(k-2)+2=k .                    \tag{266}
$$
The count is of heights, not of ordered occurrences. It holds for the original clipped words with either sign and survives all further deletions.

#### BF.3 · A progression of admissible heights

Here use AG.2 for general $k$, or the triple estimate in AY.4 for $k=3$. Write $L=\log\log N$. Fix $\zeta>0$ and choose fixed $\gamma>\max(1,1/\varepsilon_k)$ with the exponent of the applicable density estimate. Set
$$
 m=\lceil\exp(L^\gamma)\rceil,\qquad
 Q=\left\lfloor\frac{n}{4mL^{1+\zeta}}\right\rfloor,
 \qquad H_q=\{q,3q,\ldots,(2m-1)q\}.
$$
All heights satisfy (234). For $R$ any fixed power of $\log N$ rounded up, (265) gives
$$
 \operatorname{avg}_q |S_q|/g
 \ll_k (g/n)R^2 m^2 L^{2+2\zeta}
 =o((\log N)^{-J})                                             \tag{267}
$$
for every fixed $J>0$. Indeed $(\log n)^{\varepsilon_k}$ dominates $L^\gamma$. In particular for each genuine maximum $A$, all but a vanishing fraction of the indicated $q$ have $|S_q|\le g/L^2=o(\delta g)$ at the B1 scale. Choose such a $q$ and take $R$ large enough for (240) with the desired fixed polylogarithmic coefficient bound. This uses less than the common deletion allowance $\delta g/8$ eventually. The finite conclusions (265) and (266) have no density assumption.

#### BF.4 · How much of the combined cost remains

Let $\tau_h$ be the least number of sites hitting the mixed supports on $Y_q$ at $h$. For any $J\subseteq H_q$, $B(J)$ in BE.1 now equals $B_*(J)$ because there are no internal words. Every global pair in a cover can be replaced by one endpoint at each active height, costing at most $k$ in total by (266). Hence
$$
 \frac1k\sum_{h\in J}\tau_h\le B(J)\le\sum_{h\in J}\tau_h,
 \qquad
 \sum_{h\in H_q}\min(s,\tau_h/k)\le U_s
 \le\sum_{h\in H_q}\min(s,\tau_h).                             \tag{268}
$$
The second pair of inequalities follows by minimizing (260) height by height after inserting the two bounds. Choose $\epsilon=1$ in (259) and use $D=k$. The right side is now $ms$. Consequently
$$
 \min_h\tau_h<s\quad\Longrightarrow\quad U_s<ms
 \quad\Longrightarrow\quad \min_h\tau_h<ks .                  \tag{269}
$$
This is an upper test on the **combined** cost, with a necessary test within a fixed factor on the same family. Neither implication asserts the converse at unchanged demand.

In fact if a height on $Y_q$ has $\tau_h<ks$, add its entire cover to the common deletion. This is permitted since $k(s-1)<\delta g/16$ and $ks\le\delta g/16+k$ for the demand in (243), while $\delta g\to\infty$. With the enlarged common deletion that height is empty. Paying the cap on all others costs at most $(m-1)s$, proving (259) for that modified instance. The enlargement is made before choosing any rounds. The threshold in this argument applies to the original $Y_q$ of (267), not after an arbitrary deletion that might have used up the budget.

**Logical direction.** If B1 failure is assumed, the two-row comparison gives $\tau_h\ge\delta g-b_h/2-|S_q|=(1-o(1))\delta g$ uniformly. Then (268) gives the exact value $U_s=ms$. This consequence of the gap is what an independent arithmetic upper bound must contradict. Eliminating internal words does not make the crossing cost small. The argument does not exhibit an exceptional sequence.

### BG. Simultaneous saturation on a whole arithmetic progression

We can improve the order $M/r_k(M)$ of (243) to every height of a suitably chosen shorter progression. This is a statement about choosing the progression. It does not say that an arbitrary prescribed progression has this property.

#### BG.1 · A finite selection lemma

Index $M$ distinct heights in arithmetic progression by $1,\ldots,M$. Suppose each height already has $b$ disjoint supports of sizes at most $k$ and each unordered pair of distinct sites occurs in supports at at most $D$ heights. Let $K=\binom k2$. For any $2\le u\le M/4$ there is a subprogression of $u$ heights on which removing at most
$$
                8K b (D-1)u^3/M                               \tag{270}
$$
supports **in total** leaves no repeated pair. Take $D\ge1$. If only $e$ exceptional heights have empty lists instead of $b$ supports, a subprogression avoiding them with fewer than $b-s+1$ removals exists whenever
$$
 \frac{8K b(D-1)u^3}{M(b-s+1)}+\frac{8eu}{M}<1,
 \qquad 1\le s\le b.                                         \tag{271}
$$

**Proof.** Join two chosen supports at different heights if they share a pair. A support has at most $K(D-1)$ neighbors since the lists are disjoint within each height. There are at most $MbK(D-1)/2$ edges. Use candidate index progressions with start at most $\lfloor M/2\rfloor$ and positive step at most $\lfloor M/(2u)\rfloor$. They fit and there are at least $M^2/(16u)$ candidates. Two different indices occur together in at most $\binom u2$ candidates, since assigning their positions determines the start and step. Thus the expected number of induced edges is at most (270), even with empty lists. Remove one endpoint per induced edge. For the second statement a fixed exceptional index lies in at most $u\lfloor M/(2u)\rfloor\le M/2$ candidates. The probability of including any exceptional height is at most $8eu/M$. Apply the union bound and Markov's inequality. This proof allows all lists to depend on a common deletion.

#### BG.2 · Application to the actual cost

On the moduli of BF.3 take $M=m$, $D=k$ and $u=\lfloor M^{1/4}\rfloor$. At every height under the B1 gap there are at least $2s$ disjoint words by the cover bound in BF.4, since the union of a maximal disjoint family covers the words. Keep $b=2s$ of them. Equation (270) is $o(s)$, so there is an entire arithmetic progression of $u$ heights, **each** supporting $s$ disjoint words, with no pair reused anywhere. Taking $\gamma$ strictly above the required exponent in BF.3 ensures that $u$ still meets the size condition of BA.3 with a slightly smaller exponent. On these heights $R_s=u$ and $U_s=us$ by (255) and the trivial cap. Here $U_s$ is recomputed on the subprogression.

There is a useful alternative without BF's injectivity construction. Start with the first $M$ odd heights in (234) taking $M$ as large as possible. For the version allowing repeated entries take no exceptional heights. BA.5 gives $D\le2k(k-1)r_k(M)$. If $r_k(M)/M\to0$, (271) with $b=2s$ works for any $u\to\infty$ with $u^3r_k(M)/M\to0$. For the strengthened version take the deletions in BA.4. At most
$$
 e\le 16R^2M\,\frac{r_k(M)}{\delta M}
$$
heights violate the deletion budget, by (239). Under AG.2 and $R$ polylogarithmic we may take $u=\lfloor\exp(c'(\log M)^{\varepsilon_k})\rfloor$ for any sufficiently small fixed $c'>0$ with $3c'<c_k$ and $u\le M/4$. Both terms of (271) tend to zero. This conclusion uses the quantitative estimate at the original large length $M$. The common deletion and local lists are fixed before selecting the progression.

**Scope.** The proof establishes a stronger necessary packing condition. It uses the B1 gap to supply the local lists. It therefore cannot serve as an independent proof that (259) fails for any actual infinite sequence. A proof that every such large progression has a height with a cheap cover would contradict this condition.

### BH. The exact saving from sharing deletions

For an arbitrary modulus in BE.2 the two separate optima can be misleading. A common local deletion can be worth making even when **neither** separate optimum can contain it.

#### BH.1 · Accounting for the choice of shared resources

Fix $J$ in (260). Let $I$ be the internal supports over all columns and $X$ the crossing supports, each indexed by its height. A resource is a site at a specified height or a global pair. It hits a row if the site occurs at that height in the row or the row contains the pair. Write $\mathcal D$ for the resources hitting rows on both sides. When $q$ is coprime to $(k-1)!$, every crossing word has distinct residues, so $\mathcal D$ consists only of height-specific sites. Even for other moduli use the following identity, allowing shared pairs.

Let $b_I,b_X$ be the independent minima. Thus $b_I=\sum_i B_i(J)$ and $b_X=B_*(J)$. For $T\subseteq\mathcal D$ let $b_F(T)$ be the minimum cost of covering side $F$ while including every resource in $T$, counted at full cost. Compute it by adding $|T|$ to the optimum on rows left after $T$ acts. Put $e_F(T)=b_F(T)-b_F\ge0$. Then
$$
 \boxed{\displaystyle
 B(J)= b_I+b_X-\max_{T\subseteq\mathcal D}
        \big\{|T|-e_I(T)-e_X(T)\big\}.}                         \tag{272}
$$
Indeed the union of the two constrained solutions costs at most $b_I(T)+b_X(T)-|T|$. Conversely take a minimum combined cover, remove any redundant resources and restrict to the resources touching each side. The intersection of the two restrictions is some $T\subseteq\mathcal D$. Their union is the original cover, proving the reverse inequality. The same proof shows that imposing $e_I(T)=0$ in this maximum gives the best union obtainable with a separately optimal internal cover. For that assertion take the intersection of the chosen two covers, not the restrictions of their union. The analogous statement holds on the crossing side.

In particular (259) is equivalent to finding $J,T$ with
$$
 |T|-e_I(T)-e_X(T)>
 b_I+b_X-s\big(|J|-(1-\theta)m\big),\qquad
 \theta=\min(1,(12k-\epsilon)/D).                               \tag{273}
$$
This criterion tests the actual saving after both excess costs. It is not enough to count the sites touching both kinds of words. The saving is bounded by $\min(b_I,b_X,|\mathcal D|)$ by (261) and the analogous crossing lower bound.

#### BH.2 · A genuine optimum requiring changes on both sides

Take $k=3$, $n=19$, $N=38$, $q=3$, heights $3,9,15$, and
$$
                  A=\{0,1,4,5,11,12,15,16\}.
$$
There are five internal and 22 crossing supports with their height labels. The unrestricted separate minima are $4$ and $5$, while the combined minimum is $8$. If either side must use a minimum cover, the best union costs $9$.

For a cover of size eight pay for sites $1,12$ at height 3, site $1$ at height 9, sites $0,1$ at height 15, and global pairs $\{4,5\},\{4,11\},\{11,16\}$. These choices use actual clipped mixed words, including repetitions. There are ten shared resources, all local. The minimum of $b_I(T)+b_X(T)-|T|$ for each cardinality is as follows.

| Cardinality | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum | 9 | 9 | 9 | 9 | 8 | 8 | 9 | 9 | 10 | 10 | 11 |

The [integer verification](../erdos142-combined-259/witness.py) checks all $\binom{19}{9}$ larger candidates of size nine for an ordinary progression and checks $A$ directly. It generates the mixed words by enumerating target endpoints, then checks all 1,024 subsets of the shared resources. For a residual collection of rows, pick one row and minimize one plus the cost after any one of its resources is selected. The empty collection costs zero. This recurrence is exact by the necessity of covering the chosen row and terminates since the row disappears. A separate run on the full collection confirms eight. The [output](../erdos142-combined-259/witness.log) uses height indices $t=h/3$. Exactly 36 choices of $T$ have $e_I(T)=0$, and only the empty choice has $e_X(T)=0$. Neither restriction yields a saving. This is a finite obstruction to solving the two sides independently. It does not establish a large saving at B1 scale.

**All three heights matter.** At test demand $s=3$ and $\epsilon=1$ we have $\theta=1$ since $D\le3$. The individual costs at heights $3,9,15$ are $4,3,3$. The costs at pairs $(3,9),(3,15),(9,15)$ are $6,7,6$. Thus every proper $J$ has $B(J)\ge 3|J|$. By (260) only the full set of heights can achieve the strict inequality $U_3=8<9$. It needs both kinds of resources and flexibility on both sides. This tests the capped expression at a chosen demand. The value three is not the B1 demand for this small set. At $s=1$ the same instance has $U_1=3$.

#### BH.3 · How many shared choices are needed for the first saving?

Write $w(T)=|T|-e_I(T)-e_X(T)$. Adding one resource increases each $e_F$ by zero or one. Indeed retaining the old solution and adding that resource costs at most one more. Hence $w$ changes by at most one. For an inclusion-minimal $T$ with $w(T)\ge d$ where $d\ge1$ is integral, one has
$$
 w(T)=d,\qquad e_F(T\setminus\{v\})=e_F(T)
 \quad(F=I,X,\ v\in T).                                      \tag{274}
$$
Removing any member must reduce $w$ below $d$, so it reduces $w$ by one, forcing both excesses unchanged. This condition concerns the last step. It does not allow each preceding step to improve the saving.

For $n=35$, $N=70$, $q=3$ and heights $3,9,15$, take
$$
 A=\{0,4,6,10,11,13,21,24,25,28,30,33,34\}.
$$
This set is maximum triple-free. There are 25 internal and 25 crossing rows. The separate costs are 11 and 3, and the combined cost is 13. The least cardinality of a $T$ with $w(T)>0$ is **eight**.

**Verification of the minimum.** Give each resource up to three modes. It may cover only its internal rows, only its crossing rows, or both. The respective prices, ordered lexicographically, are $(1,0),(1,0),(1,1)$. Skip empty modes. The first coordinate minimizes union cost. An optimal solution never takes two modes of a resource, since replacing them by their union saves one in this coordinate. The second coordinate therefore minimizes how many resources must serve both sides among minimum-cost solutions. This equals the minimum $|T|$ attaining (272). Any pair of covers can be encoded by the corresponding modes, and each assignment of modes supplies two covers whose intersection is exactly the set of resources used on both sides. Since the optimum saves only one, the minimum for attaining it is also the minimum for any positive saving.

The [exact recurrence](../erdos142-combined-259/exact.py) branches on a remaining row, trying each mode hitting it and recursing on the rows left. A mode dominated by another with a superset of rows and no larger price may be discarded. A separate prefix recursion checks the maximum size at every length up to 35. At the next length the rank can grow by at most one, and a remaining interval contributes at most its already computed rank. The [output](../erdos142-combined-259/exact.log) gives $(13,8)$ here and $(8,4)$ in BH.2. The larger example concerns the first saving in (272), independent of any chosen height cap.

### BI. Which crossing words can share a pair?

Work on the injective source of BF. Take $\gcd(q,((k-1)^2)!)=1$ for the three-site statement below. This still leaves $\gg_k Q$ choices in BF.1 by restricting to $q\equiv1$ modulo that fixed factorial. The other statements need only $\gcd(q,(k-1)!)=1$.

#### BI.1 · Coprime index distances

Suppose two words at **different** heights contain $x,z$ at respective index distances $d,e$. Then
$$
                            \gcd(d,e)=1.                         \tag{275}
$$
Orient both words from $x$ towards $z$. For any common divisor $a\ge2$, take the sites subdividing those two segments into $a$ equal parts in index space. At part $j$ both words have residue $x+j(z-x)a^{-1}$ modulo $q$. Hence these sites coincide by injectivity. Take $a=\gcd(d,e)$ if this exceeds one. The index strides $d/a,e/a$ are coprime, so at least one is odd. In a mixed word the absolute second difference on three equally spaced indices is zero at even stride and is exactly the height at odd stride. This follows by restoring the target progression, where the row label is constant at even stride and alternates at odd stride. The first three common subdivision sites therefore force both strides odd and the two heights equal, a contradiction.

In particular at most one height uses an even distance. An odd distance $d$ with $3d\le k$ can be extended either to the left or to the right by the same index stride. Indeed, if its first index is $i$ and neither extension fits, then $i<d$ and $i+2d\ge k$, which is impossible. The extending site must have residue $2x-z$ or $2z-x$, so there are at most two heights from all these short odd distances together. Define $p_k$ as the largest cardinality of a set of pairwise coprime odd integers in $(k/3,k-1]$. We have
$$
              D_{\{x,z\}}\le D_k:=\min(k,3+p_k).                \tag{276}
$$
Indeed choose one witnessing distance for each active height and apply (275) to all the remaining long odd distances. In (268) and (269) one can replace the factor $k$ multiplying a cost or demand by $D_k$. For instance at $k=10$ the only long odd distances are $5,7,9$, giving $D_k=6$. The bound does not claim these distances are simultaneously attainable.

#### BI.2 · Three common sites force the same height

Suppose that three sites occur in both words. In the first word put them in index order with successive offsets $0<u<v$ from the first of the three. In the second word use the same site labels, with signed offsets $u',v'$ from the corresponding site. The two modular progressions imply
$$
                         q\mid (uv'-vu')a',
$$
where $a'$ is the modular step of the second word. Indeed both $u'a'$ and $v'a'$ give the same residue differences as $u a$ and $v a$ in the first word. The determinant has absolute value at most $(k-1)^2$. To see this even for signed offsets, write it as $u(v'-u')-(v-u)u'$ and use $|v'-u'|,|u'|\le k-1$. A nonzero determinant would be a unit modulo $q$ by the stronger coprimality assumption, contradicting the nonzero step. Thus $u/v=u'/v'$. The reduced denominator is at least two and divides both $v$ and $|v'|$, contradicting (275) if the heights differ. Consequently
$$
 h\ne h'\quad\Longrightarrow\quad |W\cap W'|\le2.              \tag{277}
$$
The proof works for composite moduli and never divides by a possibly noninvertible modular step.

#### BI.3 · Counting residual words after site deletions

Put $K=\binom{k}{2}$. Every pair occurs in at most $K$ distinct **labelled supports** $(h,W)$ over the whole family. Orient a word from the first fixed site to the second. Their two indices determine all residues, hence all coordinates, and the first absolute second difference determines the height. There are $K$ choices of indices. Unlike (276), this argument limits the number of words as well as the number of heights.

For each $h$ and set of sites $C$ let $v_h(C)$ be the number of supports left at that height after deleting $C$. Define
$$
      \psi_h=\min_C\{|C|+v_h(C)/K\}.
$$
Then the exact capped cost satisfies
$$
 \sum_h\min(s,\psi_h)\le U_s\le
 \sum_h\min(s,K\psi_h).                                       \tag{278}
$$
For the lower bound fix retained heights $J$ in (260) and any combined cover there. After its site payments the remaining labelled supports must be hit by pairs, each paying for at most $K$ of them. For the upper bound use a minimizer at each height and pay one additional site per surviving support, or pay the cap instead. Thus (259) with $\epsilon=1$ on this family forces some height at which fewer than $s$ site deletions leave fewer than $K(s-|C|)$ supports. In a minimizer of $\psi_h$ the residual maximum site degree is at most $K$, since deleting a site of larger degree would strictly improve the objective.

For triples this gives a sharper sufficient test after the common deletion is enlarged. If $\psi_h<s$, covering the residual supports one at a time costs at most $3\psi_h<3s$ including $C$. As in BF.4 this fits the common budget, producing a modified instance satisfying (259). For $k=3$, $\psi_h<s$ is therefore necessary on the original tested instance and sufficient with the permitted enlargement. No equivalence at fixed deletion is asserted.

#### BI.4 · Two checks on the hypotheses

The bound three in (266) for triples is attained on the injective source $\{0,3,11,12,14\}$ modulo five. At parent length 32 the words $(0,3,11),(3,0,12),(0,14,3)$ at respective heights $5,15,25$ all use the pair $\{0,3\}$. This is a subset of a maximum source on 16 sites. The deletion is not claimed to fit a B1 budget.

For (277) one cannot simply replace the stronger coprimality by $\gcd(q,(k-1)!)=1$. Take $k=4,q=5$ and the injective four-term-free source $\{0,1,7,8\}$. At height 5 the target progression is $0,7,14,21$ with sources $(0,1,7,8)$. At height 15 the target progression is $14,15,16,17$ with sources $(7,0,8,1)$. They share all four sites. Here $5$ divides $9!$ but not $3!$. The example concerns the finite injectivity lemma. Neither example supplies a B1 sequence.

### BJ. A direct upper bound by removing low-degree sites

The sharing calculation (272) is exact but can require many simultaneous choices. The following sufficient criterion for (259) uses only incidence counts, parity and a set of pairs. It also gives a restriction on the system of linear equations that a counterexample to the criterion must retain.

#### BJ.1 · Charge each discarded word once

Use the source $Y=Y_q$ and heights of BF.3, with $\epsilon=1$ and $D=k$ so that the strict target is $ms$. Fix any set $P$ of global pairs. Remove all supports it covers. On the remaining rows $(h,W)$ repeatedly remove a site belonging to fewer than $d$ current rows, together with those rows. Here $d$ is any positive integer. Write $V$ for the sites left when no such site remains. Each height label counts separately. Let $a_h$ count the rows at height $h$ lost in these successive removals, excluding rows already covered by $P$. Let $b_{h,i}$ count sites of parity $i$ in the surviving rows at $h$. Then
$$
 \boxed{\displaystyle
 U_s\le |P|+\sum_h\min\{s,\ a_h+\min(b_{h,0},b_{h,1})\}
 \le |P|+(|Y|-|V|)(d-1)+m\min(|V_0|,|V_1|).
 }                                                            \tag{279}
$$
Here $V_i$ denotes the sites of parity $i$ in $V$. The removal process only orders the rows for counting. It spends none of the common deletion allowance. Each discarded row can be paid for by the site at whose removal it disappeared, at its own height. Multiple payments at the same site and height can only reduce the true cost. Every surviving row contains both parities by BD.1, so paying for the less frequent parity among the active sites at that height suffices. Finally each removed site was charged fewer than $d$ rows. This proves both inequalities. The first bound can be improved by replacing $a_h$ by the number of distinct sites charged there.

In particular, for any $0<\alpha<1$ and
$$
 d=\left\lceil\frac{(1-\alpha)ms}{2g}\right\rceil,\qquad
 |P|\le\alpha ms,
$$
a strict upper bound in (259) follows if the surviving sites of either parity number at most $(1-\alpha)s/2$. Indeed $g(d-1)<(1-\alpha)ms/2$. Conversely, if $U_s=ms$, every such $P$ leaves more than $(1-\alpha)s/2$ sites of each parity.

There is also a stronger test with the budget of (243). Let $b=\lfloor\delta g/8\rfloor-|S_q|$. If the smaller parity in $V$ has at most $b$ sites, include all of them in the common deletion. The residual cost is then at most $|P|+g(d-1)<ms$. This is a test on a modified instance, as in (269). Under the B1 gap even this enlargement must fail, since the two-row cover lower bound remains at least $(7/8-o(1))\delta g$ and (268) still applies.

#### BJ.2 · A restriction on the surviving linear equations

The lower bound on the size of $V$ alone does not force many independent equations. We use the **total occurrence** bound of BI.3 to prove that almost all site variables must be determined by the others and the height parameters.

Choose one ordered mixed word for each surviving labelled support. For each consecutive triple in it take the row with coefficients $(1,-2,1)$ in the corresponding site columns. Let $M$ be the matrix of these rows over the reals. Every site has diagonal entry at least $d$ in $G=M^\top M$, since it occurs in at least $d$ words and in at least one triple per such word. With $K=\binom{k}{2}$,
$$
             \dim\ker M\le 12K|V|/d.                            \tag{280}
$$
For the proof assume $V$ is nonempty. Within one word a given pair contributes at most four in absolute value to an off-diagonal entry, since adjacent positions can occur together twice and positions at distance two only once. By BI.3 we have $|G_{xz}|\le4K$ for $x\ne z$. Also $\sum_{z\ne x}|G_{xz}|\le3G_{xx}$ by the triangle inequality applied to each row of $M$. Normalize by $D_0=\operatorname{diag}(G)$ and set $B=D_0^{-1/2}GD_0^{-1/2}$. This preserves nullity and gives unit diagonal. Every zero eigenvalue contributes one to $\operatorname{tr}((I-B)^2)$. Therefore
$$
 \dim\ker M\le\sum_{x\ne z}\frac{G_{xz}^2}{G_{xx}G_{zz}}
 \le\frac{4K}{d}\sum_x\frac{\sum_{z\ne x}|G_{xz}|}{G_{xx}}
 \le\frac{12K|V|}{d}.
$$
This proves (280) without a bound on maximum site degree.

Allow each height its own real parameter $t_h$. Consider all assignments of real values $f(x)$ on $V$ whose second differences in the chosen words equal $\pm t_h$, using the original signs. Their vector space has dimension at most
$$
                        m+12K|V|/d.                            \tag{281}
$$
Indeed the image under $M$ lies in the span of at most $m$ signed height columns. For $U_s=ms$ with the parameters of BJ.1 and fixed $\alpha$, (281) divided by $|V|$ is $o((\log N)^{-J})$ for every fixed $J>0$. We have $d\gg_k(1-\alpha)m\delta$, $|V|>(1-\alpha)s$, $g=n^{1-o(1)}$ by AH.3's digit construction and $m=\lceil\exp(L^\gamma)\rceil$ with $\gamma>1$.

**Limit of this test.** The true site coordinates with $t_h=h$ always solve these equations. A small dimension is compatible with such a solution. To prove (259) by (279) we still need a choice of $P$ or a modulus for which the surviving incidence system is sufficiently small. The rank estimate supplies a necessary restriction on a large surviving system, not a proof that it cannot exist.

### BK. Identical joint residues can give opposite combined costs

Here is a limitation on proving (259) from the projection in BF. It uses actual sets of integers and the prescribed odd heights. The two sets have identical occupancies even modulo $2q$, including the parity of the unique site above each occupied residue. On one set the combined cost is zero. On the other the cap is attained at **all** the heights, with no interaction from shared pairs. The construction uses a genuine maximum as a seed. We quantify its loss at the final length in BK.4.

#### BK.1 · Integer construction

Take any triple-free $F\subseteq[W]$. Let $m\ge2$, $d=\lceil\log_2 m\rceil$, and choose digit lengths $b_j\ge3$ for $0\le j<d$. Write
$$
 D_j=\prod_{\ell<j}2b_\ell,\quad D=D_d,\quad R=4WD,
 \qquad E(f,u)=fD+\sum_{j<d}u_jD_j,\qquad
 P(u)=\sum_{j<d}2^j u_j^2,
$$
where $f\in F$ and $0\le u_j<b_j$. Thus $0\le E<WD$. Take odd $q>18WD$ and use the three blocks $a=0,1,2$. Define
$$
 X_\lambda(a,f,u)=aR+E(f,u)+q\big(P(u)+\lambda{\bf1}_{a=2}\big),
 \qquad A_\lambda=\{X_\lambda(a,f,u)\}.                         \tag{282}
$$
Use the two values $\lambda=1$ and $2m+1$. Let $n>\max A_{2m+1}+mq$ and $N=2n$, so neither row clips at heights $h_t=q(2t+1)$ for $0\le t<m$. Both sets have size $G=3|F|\prod_j b_j$. The residues $aR+E(f,u)$ are distinct in $[0,9WD)$, and corresponding sites differ by a multiple of $2q$.

#### BK.2 · Which words lift?

If $x+z-2y$ is a multiple of $q$, the three projected residues have ordinary second difference zero, since its absolute value is less than $18WD<q$. The block labels themselves form an arithmetic progression because the contribution of the three $E$ terms has absolute value less than $2WD<R$. Reducing the equation for the $E$ terms successively modulo $2b_j$ shows that every coordinate has second difference zero. There is no carry since $2(b_j-1)<2b_j$. The final equation in $f$ forces the three $f$ values equal by freeness. Write the digit vectors as $u-v,u,u+v$. Either all block labels are equal, or the endpoints have labels 0 and 2 with center 1. We obtain
$$
 \frac{x+z-2y}{q}=2P(v)+
 \begin{cases}0&\text{equal labels},\\
               \lambda&\text{three different labels}.
 \end{cases}                                                   \tag{283}
$$
This also covers negative digit differences by the same polynomial formula for $P$. Zero forces coincident sites, so both sources are triple-free. Odd defects require three different labels. Thus $A_{2m+1}$ has no mixed word at any tested height.

For $A_1$ choose $v_j$ to be bit $j$ of $t$, so $P(v)=t$. Use labels $0,1,2$ in that order and vary $f,u$ subject to $v_j\le u_j<b_j-v_j$. This gives a mixed triple with endpoints $2x,2z$ and center $2y+h_t$. The endpoints may be reordered. At this height all the displayed supports are disjoint because the map to each individual block is injective. Furthermore, any pair in **any** mixed word fixes the third site. Its two block labels determine the two roles, and the missing residue follows from the modular midpoint equation since two is invertible. Injectivity gives the actual site, which determines the height.

Consequently with common test demand $s$ satisfying
$$
 1\le s\le |F|\prod_{j<d}(b_j-2)
$$
the exact costs are
$$
                 U_s(A_1)=ms,\qquad U_s(A_{2m+1})=0.           \tag{284}
$$
The first equality follows by selecting $s$ of the displayed words at every height. No global pair can be used twice, so $sR_s\le U_s$ is tight. The second follows from the absence of mixed words. A common deletion of $b$ sites reduces each displayed packing by at most $b$.

#### BK.3 · Matching the height and clipping scales

Fix $\gamma>1$ and $\zeta>0$. Take $W\to\infty$, $L_0=\log\log W$, $m_0=\lceil\exp(L_0^\gamma)\rceil$, $m=2m_0$, and
$$
 b_j=\lceil L_0^{1/4}(d-j)^2\rceil+3 .
$$
Then $\sum_j 1/b_j=o(1)$ and the upper demand in (284) is $(1-o(1))G/3$. Moreover
$$
 \max_u P(u)\ll L_0^{1/2}2^d\sum_{i\ge1} i^4/2^i
             \ll L_0^{1/2}m_0 .
$$
Choose a prime $32WD<q<64WD$ by Bertrand's postulate, and take $n=\lceil3qm_0L_0^{1+\zeta}\rceil$. This more than suffices for the no-clipping condition eventually. Since $\log D=O(d\log(d+L_0))$, we have
$$
 \log N=\log W+O(L_0^\gamma\log L_0),\qquad
 (\log\log N)^\gamma=L_0^\gamma+o(1).
$$
Retain just the first $m'=\lceil\exp((\log\log N)^\gamma)\rceil=(1+o(1))m_0$ heights. The equalities in (284) remain valid with $m'$ replacing $m$. The parameter $Q$ of BF.3 computed with $m'$ is $(3/4+o(1))q$, so this prime belongs to the required interval. All tested heights obey (234). No rational-difference deletion of BF.1 with a polylogarithmic denominator bound removes a site, since $q$ is prime, larger than the bound, and the projection is injective.

#### BK.4 · Why this does not decide (259) for genuine maxima

Take $|F|=r_3(W)$. The digit estimate in AH.3 implies $G=n^{1-o(1)}$. Nevertheless, put $B=\lfloor n/W\rfloor$. We can copy $F$ into modular midpoint-free residues modulo $B$ as in AH.3. Thus $r_3(n)\ge |F| B\exp(-O(\sqrt{\log B}))$, and
$$
 \frac{G}{r_3(n)}
 \le \frac{3D}{2^d B}\exp(O(\sqrt{\log B}))
 \le m_0^{-2+o(1)}.                                          \tag{285}
$$
Indeed $B\asymp Dm_0 L_0^{1+\zeta}$ and $\sqrt{\log B}=o(\log m_0)$. The final sources are **strictly suboptimal** for large $W$. In particular the test demand based on $G$ cannot be substituted for the original demand based on $r_3(n)$. This distinguishes a limitation of residue-only arguments from a counterexample to the requested theorem. Any use of (284) to settle B1 would need an additional argument involving full interval optimality.

### BL. Exchanging sites while preserving genuine optimality

The models in BK leave a question about maximum sources. Can the strict test actually change between genuine optimizers with identical residue data? It can at finite test demand, even if the individual and separate covering costs are also fixed.

#### BL.1 · One exchange changes the strict test

Take $n=19$, $N=38$, $q=3$, $H=\{3,9,15\}$ and
$$
 A(x)=\{x,2,3,5,12,13,16,17\},\qquad x\in\{0,6\}.
$$
Both are maximum triple-free sets. The sorted residues modulo six are $0,0,1,2,3,4,5,5$ and the occupied clipping losses are $0,2,4$ in both cases. Use all mixed supports including repetitions. Let $B_{a,b}=B(\{a,b\})$ and take test demand three. Since $D\le3$ we may take $\theta=1$ in (260) with $\epsilon=1$.

| $x$ | Individual costs | Internal cost | Crossing cost | $B_{9,15}$ | $B_{3,15}$ | $B_{3,9}$ | $B(H)$ | $U_3$ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4, 3, 3 | 5 | 5 | 5 | 6 | 6 | 8 | 8 |
| 6 | 4, 3, 3 | 5 | 5 | 6 | 6 | 7 | 9 | 9 |

Here the internal and crossing costs are on $H$. The [exact check](../erdos142-combined-259/swap.py) uses the recurrence in BH.2 on each family and checks all nine-site subsets for an ordinary triple. The [log](../erdos142-combined-259/swap.log) gives the table. In particular (260) implies the strict test succeeds only at $x=0$ among these two choices.

There is a short upper certificate. Pay the cap three at height 3. At each other height pay for sites 2 and 12, and pay once globally for the pair $\{5,16\}$. The cost so far is eight. At $x=0$ all rows are covered. At $x=6$ precisely the support $\{5,6,13\}$ remains at both heights 9 and 15, so a single extra pair $\{5,13\}$ suffices. Testing only the marginal costs in the first three data columns cannot distinguish the two outcomes. This does not assert that three is the B1 demand at length 19.

#### BL.2 · A sufficient bound using independent lists of legal positions

Here is one way to use freedom of choice among maximum sources without assuming that moving a site preserves freeness. Start with $g=r_k(n)$ labelled sites. Give each label a nonempty list of possible positions in $[n]$, disjoint between labels. These may be singleton lists. Restricting a list to its original class modulo $2q$ preserves all joint residue data used in BL.1. Independently sample one position per list with arbitrary prescribed probabilities. Take a fixed family $H$ and a uniform upper bound $D$ on pair multiplicity for the free outcomes, for instance $m=|H|$. Use $\theta$ from (273).

Let $E_i$ be bad events whose avoidance guarantees freeness, for example formation of a specified ordinary progression. Assign each event a set of variables determining it, and write $\Gamma(i)$ for the other events sharing a variable. Suppose there are $0\le z_i<1$ with
$$
        \Pr(E_i)\le z_i\prod_{j\in\Gamma(i)}(1-z_j).              \tag{286}
$$
Choose a retained set $J$, any fixed base payments of cost $b$ on labelled sites at heights and global labelled pairs, and a collection of additional payments $r$, each of unit cost. Specify an event $F_r$ triggering each additional payment. Require that every free assignment is covered on $J$ by the base payments and the payments it triggers. For example group all currently uncovered potential words assigned to one pair into a **single event** that at least one occurs. Let $\Gamma(F_r)$ be all bad events sharing a variable with that trigger. If
$$
 s(m-|J|)+b+
 \sum_r\min\left(1,\frac{\Pr(F_r)}
                         {\prod_{i\in\Gamma(F_r)}(1-z_i)}\right)
 <ms\theta,                                                   \tag{287}
$$
then **some genuine maximum source satisfies (259)** for those parameters. One must use the actual support and clipping rules for the assignment being tested. No common deletion is needed for this version.

**Proof.** For any subfamily $S$ of bad events, denote their joint avoidance by $G_S$. Induct on $|S|$ to get $\Pr(G_S)>0$ and $\Pr(E_i\mid G_S)\le z_i$ for $i\notin S$. The empty case follows from (286). For positivity remove one event and apply the preceding bound to that event. For the conditional estimate split $S$ into neighbors $T$ of $i$ and nonneighbors $U$. If $T$ is empty use independence from the entire nonneighbor family. Otherwise
$$
 \Pr(E_i\mid G_S)\le\frac{\Pr(E_i\mid G_U)}{\Pr(G_T\mid G_U)}
 \le \frac{\Pr(E_i)}{\prod_{j\in T}(1-z_j)}\le z_i .
$$
In the denominator expose the events in $T$ one at a time, conditioning each time on a smaller family. The same splitting with any trigger in place of $E_i$ now bounds its probability conditional on avoiding all bad events by the summand in (287). By linearity of expectation a free outcome has cost strictly below the target. Its $g$ sites are distinct by disjointness of the lists, hence it is maximum. Transport the payments to their real positions and use (253) and (260) to obtain (259).

In BL.1 use a uniform choice from the list $\{0,6\}$ and keep the other labels fixed. There are no bad outcomes. The base cover on $J=\{9,15\}$ costs five, and the one extra pair is triggered with probability $1/2$. The left side of (287) is $3+5+1/2<9$. Charging both remaining rows separately gives nine and misses the strict inequality.

**Open input.** Neither the existence of lists giving (286) and (287) at B1 demand nor a suitable estimate on the trigger probabilities follows from this finite example. The proof checks full optimality through the fixed rank and freeness, which is essential in view of (285).

### BM. A directed cut bound over genuine optimizers

The switching argument near the start of the notebook allows whole connected components to change sides. We can instead select a directed cut. This can give a strict combined upper bound even when **both** starting maximum sets pay the full cap.

#### BM.1 · Project ordinary progressions first

Let $A,B\subseteq[n]$ be maximum free sets, $C=A\cap B$, $L=A\setminus B$, $R=B\setminus A$. Each ordinary progression in $A\cup B$ meets both $L$ and $R$. Choose one such opposing pair per progression, giving a bipartite graph $G$ on $L,R$. Every independent set of $G$, together with $C$, is free. In particular for $T\subseteq R$, adding $T$ to $A$ after removing its neighbors shows $|N_G(T)|\ge|T|$. Thus $G$ has a perfect matching by the alternating path argument of BD.1 and $|L|=|R|$.

Write the matched pairs as $(l_i,r_i)$. Use one binary choice $x_i$ per pair, keeping $r_i$ if $x_i=1$ and $l_i$ otherwise. Add the implication $x_j\le x_i$ whenever $l_i r_j$ is an edge. Every feasible choice gives a free set of size $g$ containing $C$. Conversely **every** maximum $Y$ with $C\subseteq Y\subseteq A\cup B$ is obtained from some projection. For each ordinary progression choose an omitted site outside $C$ and an opposing site. This makes $Y\setminus C$ independent. It must select exactly one member of each matched pair, by size.

#### BM.2 · Charge resources only when needed

Use a directed graph with source $\sigma$, sink $\omega$ and one node per matched pair. Being on the source side means $x_i=1$. Give the implications $j\to i$ capacity $ms+1$. Choose a set $J$ of retained heights and pay $s(m-|J|)$ separately. Form all potential clipped mixed rows of $A\cup B$ on $J$. Assign each row to a resource hitting it, either a local site or a pair. For each row choose a tail from $\sigma$ or the indices of its $R$ sites, and a head from $\omega$ or the indices of its $L$ sites. If this row is present, its tail is on the source side and its head on the sink side.

For each assigned resource $p$ create nodes $p^-,p^+$ with arc $p^-\to p^+$ of capacity one. Link every assigned tail to $p^-$ and $p^+$ to every assigned head with capacity $ms+1$. Let $\kappa$ be the minimum directed cut value. For a fixed choice of graph data with $\kappa\le ms$ we have
$$
 \min_{\substack{Y\ {\rm maximum}\\ C\subseteq Y\subseteq A\cup B}} U_s(Y)
                  \le s(m-|J|)+\kappa .                         \tag{288}
$$
Indeed no expensive arc is cut. The selected source is maximum by BM.1. Each present row forces its resource arc across the cut. Multiple rows sharing a resource cost at most one. Mixing the tail of one row and the head of another can produce an extra charge, which is harmless for this upper bound. For a fixed graph, any exhibited cut avoiding expensive arcs also gives an upper certificate.

There is an exact version if one allows each row its own group, and more generally allows several groups for one resource, charged separately. Minimize the right side of (288) over the projections, $J$, assignments, groups and endpoint choices. The result equals the left side. To prove the reverse bound, start with an optimal $Y$ and project ordinary progressions as in BM.1. Use the optimum of (260). Group the present rows by a paying resource and use endpoints $\sigma,\omega$. Give each absent row its own group and choose an endpoint witnessing absence, either an omitted $R$ site as tail or an omitted $L$ site as head. Such a site exists since $C$ is always present. This group can be placed entirely on one side at zero cost. Thus there is no overcharge. The minimization over projections and groups is not asserted to be efficient.

#### BM.3 · A strict finite test requiring a change of source

At $n=18$, $N=36$, $q=3$ take $C=\{0,1,6,13,14,17\}$ and
$$
 A=C\cup\{4,16\},\qquad B=C\cup\{5,8\}.
$$
The ordinary triples in the union are $(0,4,8),(0,8,16),(4,5,6),(4,6,8)$. Their opposing pairs give the connected graph with edges $(4,8),(16,8),(4,5)$. Match 4 with 5 and 16 with 8. The nontrivial implication is that selecting 8 requires selecting 5. The converse need not hold. Thus $Y=C\cup\{5,16\}$ is a legal switch despite connectedness.

For $H=\{3,9,15\}$ and test demand two, the exact uncapped costs on nonempty subsets are as follows.

| Source | 3 | 9 | 15 | 3 and 9 | 3 and 15 | 9 and 15 | All | $U_2$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $A$ | 3 | 2 | 2 | 5 | 5 | 4 | 7 | 6 |
| $B$ | 3 | 3 | 3 | 6 | 6 | 5 | 8 | 6 |
| $Y$ | 3 | 2 | 2 | 5 | 5 | 3 | 6 | 5 |

The [exact check](../erdos142-combined-259/switches.py) verifies the maximum size by excluding nine-site free sets and computes the table by the BH.2 recurrence. The [output](../erdos142-combined-259/switches.log) records the supports. Pay two at height 3, site 5 at height 9, site 1 at height 15 and the global pair $\{6,13\}$. This gives $5<6$ on $Y$. Every single height costs at least two even on $Y$. Thus both a directed switch and sharing across heights are used to pass the test in this example.

**A check with a nonzero probability of an ordinary triple.** Apply BL.2 with independent lists $a\in\{4,5\}$ and $b\in\{8,16\}$, taking $\Pr(a=4)=\Pr(b=8)=1/4$. The only bad event is $(a,b)=(4,8)$, of probability $1/16$. Use $z=1/16$ in (286). Pay the cap at height 3, site $a$ at height 9, site 1 at height 15 and the global pair $\{6,13\}$. Add site 4 at height 15 if $a=4$, and add site 8 at heights 9 and 15 if $b=8$. The [rational check](../erdos142-combined-259/conditional.py) verifies coverage on every free assignment. Then (287) gives $5+3(1/4)/(1-1/16)=29/5<6$, with [actual conditional mean](../erdos142-combined-259/conditional.log) $28/5$.

For a B1 application one would need a cut below $ms\theta$ **including the height payments**, with $s$ at the original scale and $D$ valid for the switched source. Using an injective projection bound from only one parent would not justify that choice of $D$. The finite example establishes no such asymptotic estimate.

#### BM.4 · A checkable obstruction for a fixed directed graph

For fixed parents, projections and groups let $b_0=s(m-|J|)$, and assume $0<ms\theta-b_0\le ms$. Set $p=\lceil ms\theta-b_0\rceil$. The graph fails to give a strict upper certificate exactly when there are $p$ directed source-to-sink paths, counted with multiplicity, with no unit-capacity group arc shared. All implication and linking arcs may be shared. A path records a dependence of the chosen payments. It need not correspond to an actual mixed word.

Indeed any cut of value below $p$ avoids cutting expensive arcs and could not intercept these paths. Conversely start with zero integral flow. Increase by one along any source-to-sink residual path, using reverse arcs to cancel earlier flow if necessary. If the process stops before $p$, the set reachable from the source has all outgoing arcs saturated and all incoming flows zero. Its cut costs the flow value, less than $p$. If the process reaches $p$, remove cycles and extract paths one at a time from the integral flow. This proves the criterion. The strict integer rounding matters when $ms\theta-b_0$ is integral.

Under B1 failure, (258) requires such paths for **every** choice of graph data whenever the same bound on $D$ and the clipping and deletion estimates apply to every switched source. The path criterion is a finite test of the proposed graph. It does not establish a universal path obstruction independently of the B1 gap.

### BN. Restarting B1 at a short row

Fix $k\ge3$. Write $C(x)=C_{H(x)}(x)$, $F(x)=C(x)/x$, $d(x)=r_k(x)/x$ and $A(x)=F(x)/d(x)$. Use the original B1 price and cutoff $T(x)=(21/13)H(x)\log x$. The following selection uses B1 and the digit construction in AH.3. It does not require AG.2.

#### BN.1 · Simultaneous comparison with the score

Suppose $A(M)\ge a>1$ at arbitrarily large starting lengths. Fix **any** $0<b<1/a$. From each sufficiently large such $M$ one can obtain a B1 minimizer $N$ with starting point $x$ satisfying
$$
 M\ge x\ge N\ge M\exp(-O_{k,a,b}((\log\log M)^2)),\qquad
 A(N)\ge\sqrt a-o(1).                                           \tag{289}
$$
At this same $N$, with $K=\lceil\log\log x\rceil$, one has
$$
 d(l)\ge bF(N)\quad
 \text{for all }1\le l\le N/K\ \text{and all }l=\lceil N/j\rceil,\ j\ge2 .
                                                                    \tag{290}
$$
All lengths and subdivision indices in (290) are integers. The B1 lower bounds relative to $d(N)$ still hold. In particular, if A1 fails, one may first prescribe any $b<1$ positive and then choose $a$ sufficiently close to one. The resulting excess and sequence can depend on $b$.

**One step.** Start at $x=M$, or any later start with $A(x)\ge a$. Use B1 at $x$. In detail choose $B=a-o(1)>1$ so $d(l)\ge B d(x)$ for $l\le x/T(x)$ by (219) with $w=1$ (deleting one point per progression gives $C_1=r_k$). Minimize $d(u)u^\sigma$ on the B1 list with $\sigma=\log B/(2\log T(x))$. Then $d(N)\le\sqrt B d(x)$. For each test length above $x/T(x)$ the comparison follows by minimization, using $\lceil\lceil x/i\rceil/j\rceil=\lceil x/(ij)\rceil$. Below or at the cutoff the ratio to $d(N)$ is at least $\sqrt B$. Thus the full B1 estimate holds.

For $y\le u$ partition $[u]$ into $\lceil u/y\rceil$ pieces of size at most $y$. Dropping crossing edges only increases score. If $E$ counts edges of an optimizer at $H(u)$, deletion gives $kE\le H(u)|B_u|$ for that optimizer $B_u$, hence $E/H(u)\le C(u)/(k-1)$. Evaluating the same set at $H(y)$ gives
$$
 F(y)\ge F(u)\,
 \frac{1-(H(u)/H(y)-1)/(k-1)}{\lceil u/y\rceil y/u}.             \tag{291}
$$
For $y>x/T(x)$ and $u\le x$ with $y\le u$, the numerator is $1-o(1)$ uniformly. For $y\le u/K$ the denominator is at most $1+1/K$. For $y=\lceil u/i\rceil$ it is at most $iy/u\le1+i/u$ with $i/u<1/(y-1)$ for $y>1$. Applying this at $(u,y)=(x,N)$ proves the score part of (289).

If (290) fails, take any violating $l$. By (219) at $N$, $l>N/T(N)$ for large $N$. Applying (291) at $(N,l)$ gives
$$
 A(l)>(1-o(1))/b>a,\qquad x/T(x)^2<l\le\lceil x/2\rceil .        \tag{292}
$$
Restart at $x'=l$. The price estimate here is local to one step. Multiplying its errors along an unbounded chain would need separate justification.

#### BN.2 · Why the restarts stop

Put $L=\log T(M)$. Work provisionally while the starts are at least $\sqrt M$. From a block start $u$ take the first subsequent start $v\le u/T(u)$, unless the process has already succeeded. Such a crossing must occur if restarts continue by (292). The last step overshoots by at most a factor $T(M)^2$, so $\log(u/v)\le3L$. The key is to apply (219) **directly from $u$ to $v$**. If $N'$ was the minimizer immediately preceding $v$, then
$$
 d(v)\ge(1-o(1))F(u),\qquad d(v)< bF(N'),\qquad
 F(v)\ge(1-o(1))F(N').
$$
Consequently $F(v)\ge cF(u)$ with fixed $1<c<1/b$, uniformly for large $M$. Only one local transfer loss enters this block estimate.

For $h$ completed blocks ending at $v_h$, we have $M/v_h\le\exp(3hL)$. For any $y\le M$ the digit argument of AH.3 gives
$$
 d(y)/d(M)\le 2\exp(C_k\sqrt{\log(M/y)}).
$$
Indeed take the largest power of two $Q\le M/y$ and copy a maximum free set of length $y$ into the modular midpoint-free residues modulo $Q$, padding to $M$. The case $Q=1$ uses a single copy. Also $F(v_h)\le(1+o(1))d(\lfloor v_h/T(v_h)\rfloor)$ by (219). Thus
$$
 c^h\le F(v_h)/F(M)
 \le(2+o(1))\exp(C_k\sqrt{(3h+1)L+\log 2}).                     \tag{293}
$$
Taking $h=\lceil D L\rceil$ with $D$ a sufficiently large fixed constant contradicts (293). Through that many blocks even the worst total log shrinkage $3hL+L$ is $o(\log M)$, so the provisional lower bound holds throughout, including a final minimization. This proves (289)–(290).

#### BN.3 · Prime ranks and the cover target

For every integer $2\le q\le N$ let $R(q)$ sum the ranks in the $q$ residue classes. Uniformly,
$$
 R(q)\ge(b-o(1))C(N).                                            \tag{294}
$$
For $q\ge2K$ both lengths lie below or at $N/K$ eventually. For $2\le q<2K$ use the ceiling test and $r_k(l-1)\ge r_k(l)-1$ to get $R(q)\ge bC(N)-q$. Here $K=o(C(N))$ by AH.3. This argument includes composite moduli. At primes any nonempty weighted mean with nonnegative weights of positive total mass inherits (294).

In particular for any **predetermined** $\rho<1$, choose $b>\max(0,\rho)$ and then $a$ as in BN.1 under failure. The low mean $\overline R\le(\rho+o(1))C(N)$ in the [archived joint17 hypothesis](../erdos142-review-2026-12-29/joint17.tex) is impossible on this selection, regardless of the weight. This uses only the statement of that hypothesis. It does not preclude other selections or thresholds tending to one. In (166), $F(v_p)\le C(N)$ and the row scores dominate $R(p)$, so qualification requires $\eta\Delta<(1-b+o(1))C(N)$. The permitted gap can be smaller than this bound.

For the first halving in BD.4 put $n=\lceil N/2\rceil$, $g=r_k(n)$ and $\delta=1-2^{-\sigma}$. The relative loss satisfies
$$
 1-\frac{r_k(N)}{2g}\ \ge\
 \max\left\{\delta,\ 1-\frac1{b A(N)}\right\}=:\delta_* .        \tag{295}
$$
Indeed $2g\ge b C(N)$ by (290), and $2g/r_k(N)\ge (2n/N)(N/n)^\sigma\ge2^\sigma$ by B1 for large lengths. Hence every height in BD.4 costs at least $\delta_*g-b_h/2-|S|-|Z_h|$ before shared pair payments. For example if $A(N)\ge(1+\xi)/b$ with fixed $\xi>0$, this is at least $(\xi/(1+\xi)-o(1))g$ at the original deletion budgets. Conversely if the full halving loss tends to zero then $\limsup A(N)\le1/b$ on that subsequence. Since $\sqrt a<1/b$, (289) permits this latter case. Neither conclusion gives the **upper** bound (259). The new restriction is on which sequences need to be contradicted to prove A1.

#### BN.4 · A two-case reduction for (259)

Let $U_s$ be (260), and let $D$ bound the number of heights using any one pair, with $D\ge1$. On a family satisfying the uniform clipping and deletion bounds of BD.4, put
$$
 L_*= \delta_* g-\max_h(b_h/2+|S|+|Z_h|).
$$
Here $b_h$ is the clipping count, distinct from the constant $b$. Since $L_*\ge(3/4-o(1))\delta g\ge s$, (256) yields
$$
 U_s\ge m\min(s,L_*/D),\qquad
 L_*\ge g\left(1-\frac1{bA(N)}-(1/4+o(1))\delta\right).          \tag{296}
$$
This is a lower bound for the combined cost even after optimizing the shared pairs.

In particular fix any $\epsilon>0$ and under failure choose $1/(1+\epsilon)<b<1$ before picking $a$. Either infinitely many selected lengths have $\sqrt a-o(1)\le A(N)\le1+\epsilon$, or eventually $L_*\ge c_\epsilon g$ with $c_\epsilon=(1-1/(b(1+\epsilon)))/2>0$. In the second case even the larger demand $s'=\lfloor c_\epsilon g/D\rfloor$ has $U_{s'}=ms'$ when $s'\ge1$, by (256) and the empty retained family in (260). For $D=o(\log\log N)$ this demand is asymptotically larger than $s$ because $\delta\asymp1/\log\log N$. This conclusion concerns the cover functional. Equality of that functional alone does not produce packings at the enlarged demand. A proof via this dichotomy must still handle both the small score excess and the large halving loss.

### BO. A joint selection and a test for sparse rows

The cost of an unusually sparse row can be larger than its contribution in (62). We retain the full price function before taking a tangent. This gives a logarithmic penalty in the ratio of the row's shares of sites and progressions. We also select the length so that this test and a B1 size of halving loss hold together. The price may exceed $H(N)$, so this is a separate selection from BN.

#### BO.1 · Choosing one interval and one price

Assume A1 fails, with $C_{H(M_0)}(M_0)\ge a r_k(M_0)$ for fixed $a>1$ along unbounded $M_0$. Freeze $H_0=H(M_0)$, $L=\log H_0$, $J=\lfloor\sqrt L/\log L\rfloor$, $D=J+1$ and $0<\lambda<1$ small enough that $a/(1+2\lambda)>1$. Fix $1<b<b'<a/(1+2\lambda)$. Use
$$
 W(t)=1+\lambda\left(\frac{\log(1+t^{1/J})}{\log(1+H_0^{1/J})}
                 +(t/H_0)^{1/J}\right),\qquad
 P(y)=\sup_{t>0}\frac{C_t(y)}{r_k(y)W(t)} .
$$
Use $\rho(y)=r_k(y)/y$. There exist $M\le M_0$, $M/T<N\le M$ and $v>1$ such that
$$
 \log(M_0/N)=O_{k,a,\lambda}(L^{5/2}),\quad
 T=\tfrac{21}{13}H_0\exp(BJ^2)\log M_0,\quad
 \sigma=\frac{\log b}{2\log T},\quad
 C=C_v(N)>\sqrt b\,r_k(N),\quad v\le H_0\exp(BJ^2).             \tag{297}
$$
Here $B$ is a sufficiently large fixed constant depending on $k,\lambda$. For $K=\lceil\log\log M_0\rceil$ call a length eligible if it is at most $M/K$ or is $\lceil M/i\rceil$ for a positive integer $i$. For all eligible $M/T<l\le M$ and **every** $t>0$,
$$
 C_t(l)\le C\,w(l)\frac{W(t)}{W(v)},\qquad
 w(l)=\left(\frac lN\right)^{1+\sigma}
                  \left(\frac{\rho(l)}{\rho(N)}\right)^2 .       \tag{298}
$$
For all $l\le M/T$ one has $\rho(l)>\sqrt b\,\rho(N)$.

**Proof.** For $P(y)>1$ the supremum is attained above one, by the limits at zero and infinity. Comparing the winning price to $H_0$ and using (54) gives $\lambda\exp(u/J)\le (1+2\lambda)\exp(O_k(\sqrt{1+u}))$ for $u=\log^+(t/H_0)$ at a winner. This proves the cap in (297). By (54) from price one, $\log P(y)=O_{k,\lambda}(\sqrt L)$ uniformly. Start at $M_0$ where $P(M_0)>b'$. Whenever $M/T<l\le M$ has $P(l)>e^{1/L}P(M)$, replace $M$ by $l$. There are $O_{k,\lambda}(L^{3/2})$ such steps, each shrinking the log length by at most $\log T=O_k(L)$.

At termination maximize $P(l)(M/l)^\sigma/\rho(l)$ on the eligible list in $(M/T,M]$ and take its maximizer $N$. By the comparison with $M$ and the stopping rule,
$$
 \rho(N)/\rho(M)\le\sqrt b\,e^{1/L},\qquad
 P(N)\ge P(M)\rho(N)/(\sqrt b\,\rho(M))>\sqrt b .
$$
The last strict inequality holds eventually since partition into lengths at most $N$ gives $\rho(N)/\rho(M)\ge1-o(1)$ by eligibility as in (291). Choose a winning $v$ there. Expanding maximality gives (298). At $M$ use its own winning price in (219) with shorter price one. The choice of $T$ gives $\rho(l)\ge(1-o(1))P(M)\rho(M)$ for $l\le M/T$, proving the outside bound. This argument freezes the price function throughout the descent.

For any optimizer at $v$ write $m$ for its size, $e$ for its edge count, $d=e/v$, $\beta=d/C$. Since (298) holds on both sides at $l=N$, the differentiable branch of that optimizer touches the upper bound, giving $\beta=vW'(v)/W(v)$. The argument of N.2 gives (57) at this same length. In particular $v\ge D$, and $\beta\le1/J$. Also $H_0/H(N)=1+o(1)$ by (297). Thus the allowed upper price is $H(N)^{1+o(1)}$, without an assertion of excess at $H(N)$.

#### BO.2 · The cost of a row with few internal progressions

Partition this optimizer by partitioning the interval into arithmetic progressions. For part $i$ one may pad its length to any eligible $l_i$ in the range of (298). Put $a_i=m_i/m$ and $p_i=e_i/e$ for its shares of sites and internal progressions. Write $\pi=\sum_i p_i$ and set
$$
 Z_i=\left(\log\frac{a_i}{\max(p_i,a_i/v)}-1\right)_+
 \quad(a_i>0),\qquad Z_i=0\quad(a_i=0).
$$
There is a constant $c_\lambda>0$ independent of the partition such that
$$
 \boxed{\displaystyle
 w(l_i)\ge a_i+\beta(a_i-p_i)+\frac{c_\lambda}{L}a_i Z_i,\qquad
 \sum_i w(l_i)\ge1+\beta(1-\pi)+
                   \frac{c_\lambda}{L}\sum_i a_i Z_i .}         \tag{299}
$$
The term for $p_i=0$ uses the cutoff $\log v$, even when $v$ is above $H_0$.

**Proof.** At $t=v$ the optimizer restricted to a part scores $C[a_i+\beta(a_i-p_i)]$, proving the baseline. If $0<p_i<a_i$ choose $t=v p_i/a_i$. Its score is then $a_i C$, so (298) gives $w(l_i)\ge a_i W(v)/W(t)$. For $p_i=0<a_i$ use the limit $t\downarrow0$. To estimate this quotient set $G(z)=W(v)/W(ve^{-z})$ for $z\ge0$. Concavity of $W$ in $t^{1/J}$ implies
$$
 G'(z)\ge\beta e^{-z/J}.
$$
Indeed $tW'(t)\ge vW'(v)(t/v)^{1/J}$ for $t\le v$, and $W(v)/W(t)^2\ge1/W(v)$. Furthermore $tW'(t)/W(t)\ge c_0/L$ for all $t\ge1$ with fixed $c_0>0$ depending only on $\lambda$. For $1\le t\le H_0$ use the log term as in (55). For $t\ge H_0$ the log ratio is at most $(t/H_0)^{1/J}$ by concavity, so the power term gives a bound $\gg_\lambda 1/J$. Thus $G'(z)\ge c_0/L$ up to $\log v$. For $z\ge1$ and $J\ge2$ we have $\beta e^{-z}\le e^{-1/2}G'(z)$. Integrating the baseline $\beta e^{-z}$ everywhere and the remaining $(1-e^{-1/2})c_0/L$ from 1 up to $\min(z,\log v)$ proves
$$
 G(z)\ge1+\beta(1-e^{-z})+
  (1-e^{-1/2})c_0(\min(z,\log v)-1)_+/L .
$$
Use $z=\log(a_i/p_i)$ or its infinite limit, multiply by $a_i$ and sum. No comparison of edge counts from different optimizers is needed.

#### BO.3 · Consequence for the first halving and (259)

Fix $q\ge2$, put $n=\lceil N/q\rceil$ and $u=q r_k(n)/r_k(N)$. If $n>M/T$, pad each part of any partition into $q$ arithmetic progressions of lengths at most $n$ to $n$. The iterated ceiling identity ensures eligibility. Equation (299) gives
$$
 (N/n)^{-\sigma}\frac{N}{qn}u^2
 \ \ge\ 1+\beta(1-\pi)+\frac{c_\lambda}{L}\sum_i a_i Z_i.       \tag{300}
$$
If $n\le M/T$, we already have $u>\sqrt b$. In either case $u\ge q^{\sigma/2}$ eventually, since $qn/N\ge1$ and $\sigma<1$. Hence the two-copy loss at $q=2$ is at least $\delta_0=1-2^{-\sigma/2}\asymp1/L$. Equations (242), (258) and the target (259) may use this $\delta_0$ and $s=\lceil\delta_0 g/(16k)\rceil$ with their stated clipping and deletion hypotheses. Their halving arguments use only the rank gap. No assertion about the original price is needed for those arguments.

Suppose now $u\le1+C_1/L$ for fixed $C_1>0$. Then **every part** of every such partition has
$$
 m_i/m=1/q+o(1),\qquad e_i/e\ge c(q,C_1,\lambda)>0.             \tag{301}
$$
Indeed $n>M/T$ and $w(n)\le(1+O(1/L))/q$. The baseline of (299) bounds $a_i\le w(n)+\beta$, and summing the other $q-1$ bounds gives the matching lower limit. In (300) the sum of $a_i Z_i$ is bounded by a constant. Since $a_i\ge1/(2q)$ eventually and $v\ge D\to\infty$, the cutoff cannot hide an unbounded logarithm. This proves (301) uniformly, including the parity and consecutive partitions when $q=2$.

In particular, on a subsequence where one half carries $o(e)$ internal progressions, $L(1-r_k(N)/(2g))\to\infty$. In (296) one can then use the actual loss $1-r_k(N)/(2g)$ in place of $\delta_*$ by the same deletion proof, retaining the $\delta_0$ budgets. For bounded $D$ in the **pair multiplicity** sense of (256), the saturated cover demand then exceeds the original demand by a factor tending to infinity. Here that multiplicity is unrelated to the supporting exponent $J+1$. This is a necessary condition. To finish via (259) still requires an independent upper bound, including when all four halves in the two partitions contain many edges. The optimizer in (301) is a priced parent, whereas the cover uses a free maximum at the shorter length.

#### BO.4 · Stability at the smallest permitted slope

There is also a quadratic estimate without the threshold in $Z_i$. Since $J\ge2$, for $z\ge0$ one has
$$
 G'(z)-\beta e^{-z}\ge\beta e^{-z}(e^{z/2}-1)
                  \ge(\beta/2)e^{-z}(1-e^{-z}).
$$
Integration yields the additional term $\beta a_i(1-p_i/a_i)^2/4$ above the baseline for $0\le p_i<a_i$. Use zero for the other rows. With $E=\sum_i w(l_i)-1$, Cauchy–Schwarz therefore gives
$$
 E/\beta\ge 1-\pi+\tfrac14\left(\sum_i(a_i-p_i)_+\right)^2 .
                                                                    \tag{302}
$$
This is an alternative to the logarithmic remainder in (299). The two remainders cannot simply be added at full strength.

Thus for fixed $q$, if $u=q^{\sigma/2}(1+o(1/L))$, (300) has left side $1+o(1/L)$ and $\beta\ge c_0/L$. It follows that $\pi\to1$ and $\sum_i|a_i-p_i|\to0$, since $\sum_i(a_i-p_i)=1-\pi\ge0$. Each part has edge share $1/q+o(1)$. For $q=2$ this forces almost every optimizer edge to have even step **and** to lie in one consecutive half, by intersecting the two events for a uniformly chosen edge. Both properties can hold for an ordinary progression. Ruling them out jointly at optimality is a separate problem.

### BP. Testing all smaller strides at one rank

Equation (300) permits different partitions at the same $q$. Two suffice to detect any one stride $j\le q$, even when $j$ does not divide $q$. This gives a strict improvement over the smallest BO slope starting just above $\log N$. It also yields a finite price comparison independent of the BO selection.

#### BP.1 · Two partitions with the same number of rows

Let $2\le j\le q\le N$, $n=\lceil N/q\rceil$, $h=j\lfloor q/j\rfloor$ and $f=h/q$. Pad $[N]$ on the right with unoccupied sites to length $qn$. In the first partition take the first $hn$ sites in consecutive blocks of length $jn$, partitioning each block into $j$ residue rows modulo $j$. Split the rest into consecutive intervals of length $n$. In the second partition do the same starting at the right end. In each partition there are $h$ stride rows and $q-h$ ordinary rows. All have length $n$ before undoing the padding.

Since $h>q/2$, the ordinary regions of the two partitions are disjoint. If an edge lies in a single row of each partition it lies in a stride row of at least one, so its step is divisible by $j$. In fact its first site alone determines a partition in whose stride region it starts.

Fix any price $v>0$ and optimizer of size $m$ with $e>0$ edges. Write $C=C_v(N)$, $\beta=e/(vC)$ and $\pi_j$ for the fraction of its steps divisible by $j$, counting edges with multiplicity by step. With $A(t)=qC_t(n)/C$ we obtain, for every $t>0$,
$$
 A(t)\ \ge\ 1+\beta-\frac{v\beta}{t}\frac{1+\pi_j}{2},
 \qquad
 (1-f)A(v)+f A(t)\ \ge\
     1+\beta/2-\frac{v\beta}{t}\pi_j .                          \tag{303}
$$
Indeed, summed over the two partitions, the number of internal edges is at most $(1+\pi_j)e$ by the intersection bound. Price all rows at $t$ and average. For the second estimate price only the stride rows at $t$. The ordinary regions together contain at most $e$ internal edges and the stride rows together contain at most $2\pi_j e$. Restricting the optimizer accounts for every occupied site once per partition. If $j\mid q$ there are no ordinary rows and the first inequality improves by replacing $(1+\pi_j)/2$ by $\pi_j$.

For an immediate arithmetic consequence let
$$
 \Psi(q)=\sum_{p^a\le q,\ a\ge1}\log p,\qquad
 X_*=\log\left\lfloor\frac{N-1}{k-1}\right\rfloor
$$
where $p$ runs over primes. Each positive step $d$ satisfies $\sum_{p^a\le q,\ p^a\mid d}\log p\le\log d\le X_*$. Hence there is a prime power $j\le q$ with
$$
                    \pi_j\le r_*:=\min(1,X_*/\Psi(q)).           \tag{304}
$$
All fractions here refer to a single optimizer. In particular choosing $t=v(1+r_*)/2$ in (303) gives $qC_t(n)\ge C_v(N)$ with **no** asymptotic error. When $e=0$ the same score comparison follows by partitioning a free maximum. This transfer reduces price by a factor at most two. It does not replace (219) for large reductions.

#### BP.2 · The extra rank gain

Use BO with any integer $2\le q\le T$ and $n=\lceil N/q\rceil$. Put $u=q r_k(n)/r_k(N)$ and
$$
 1+E=q w(n)=q^{-\sigma}(qn/N)^{\sigma-1}u^2,\qquad
 z_*=\log\frac{2}{1+r_*}.
$$
If $n>M/T$ then it is eligible by iterated ceiling division. Applying (298) at the price from (304), then integrating the derivative bound of BO.2, gives
$$
 1+E\ge G(z_*)\ge1+\beta J(1-e^{-z_*/J}),\qquad
 u\ge q^{\sigma/2}\sqrt{1+\beta J(1-e^{-z_*/J})}.               \tag{305}
$$
Here $G(z)=W(v)/W(ve^{-z})$. If $n\le M/T$, then $u>\sqrt b$ and $q^\sigma\le\sqrt b$. Thus (305) holds there too for sufficiently large starting lengths, since $G(z_*)\le e^{z_*/J}$ by the upper log derivative bound $1/J$ on $W$, and $(qn/N)^{\sigma-1}=1-o(1)$ uniformly for $q\le T$. The derivative bound follows from $x/(1+x)\le\log(1+x)$.

For every fixed $\epsilon>0$, uniformly over $(1+\epsilon)\log N\le q\le T$,
$$
 \frac{u}{q^{\sigma/2}}\ \ge\
 1+\left(\tfrac12\log\frac{2(1+\epsilon)}{2+\epsilon}-o(1)\right)\beta .
                                                                    \tag{306}
$$
Indeed $\Psi(q)\sim q$ by the prime number theorem used in AW, $J\to\infty$ and $\beta\le1/J$. In particular the near equality $u=q^{\sigma/2}(1+o(1/L))$ is impossible throughout this range by $\beta\ge c_0/L$. Only the finite estimate (305) is needed if one uses the actual sum $\Psi(q)$.

There is a converse restriction below that scale. In the eligible case apply (303) at $t=v(1+\pi_j)/2$ separately for each $j$. Since $G(z)\ge1+\beta(1-e^{-z})$,
$$
       1-\pi_j\le2E/\beta\quad(2\le j\le q).                     \tag{307}
$$
If $qE/\beta=o(1)$, then all but $o(e)$ edges have step divisible by $\operatorname{lcm}(1,\ldots,q)$ by the union bound, and all but $o(e)$ are inside a single length-$n$ slot of the consecutive partition by (300). Consequently $\operatorname{lcm}(1,\ldots,q)\le(n-1)/(k-1)$ eventually. Without the factor $q$ in the hypothesis, (307) still gives individual bounds. For example near equality at $q=3$ forces almost every step to be divisible by six, using only the rank at the third, without a rank assumption at the half.

#### BP.3 · A growing improvement for larger ratios

Suppose $n>M/T$ and $R=\Psi(q)/X_*\ge2$ with $X_*>0$. Use the second estimate in (303) at $t=2v/R$ for the stride of (304). Its right side is at least one. Applying (298), $f>1/2$ and the lower log derivative bound of BO.2 yields
$$
 1+E\ge\frac{1}{1-f+f/G(\log(R/2))}
 \ge\frac{2}{1+\exp(-c_0\min(\log(R/2),\log v)/L)}.             \tag{308}
$$
For the last step integrate the log derivative down to price $\max(1,2v/R)$ and use monotonicity if the actual price is lower. Thus whenever $q/\log N\to\infty$ and $q\le T$, one has $L(u/q^{\sigma/2}-1)\to\infty$. Here $v\ge J+1\to\infty$, and the outside case has a fixed margin. This assertion concerns the gain above the tilted base, not just above one.

#### BP.4 · Consequence for the cover problem

For $q=2^j\le T$ let $n_i=\lceil N/2^i\rceil$ and $\ell_i=1-r_k(n_{i-1})/(2r_k(n_i))$. For any certified lower bound $1+E\ge B_q\ge1$ from (305) or (308), telescoping gives
$$
 \max_{1\le i\le j}\ell_i\ge1-2^{-\sigma/2} B_q^{-1/(2j)} .     \tag{309}
$$
Indeed $\prod_i(1-\ell_i)=1/u$. At a maximizing index, with $g_i=r_k(n_i)$, every clipped odd-height family of BD.4 has local cover cost at least $\ell_i g_i-b_h/2-|S|-|Z_h|$ by deletion from both copies. Thus (256) applies with this stronger lower bound whenever its demand condition holds. In particular, for $2^j$ the first power of two above $2\log N$, (306) improves the guaranteed loss at some index by $\gg\beta/j$ over $1-2^{-\sigma/2}$. The index need not be one. This rules out a chain with all losses within $o(\beta/j)$ above that baseline, but leaves open how to obtain a cheap cover at the selected index. The estimate does not establish (259).

### BQ. One length for the original cap and the whole price interval

The price in BO can exceed the original cap. We give a different selection which keeps an excess at the original cap and constrains **all** prices below it. The argument weighs the logarithmic score at the cap and its average in log price. It gives a direct condition on the first halving, without assuming that (309) selects the first index.

#### BQ.1 · A selectable slope and its remaining budget

Assume $C_{H(M_0)}(M_0)\ge a r_k(M_0)$ on unbounded lengths for fixed $a>1$. Write $\rho(y)=r_k(y)/y$. Choose any $0<c<\log a$. Fix $\gamma,\alpha>0$ sufficiently small that
$$
 B=(1-\gamma)\log a-(1+\alpha)c>0.
$$
Freeze $h=H(M_0)$, $L=\log h$, $T=(21/13)h\log M_0$, $K=\lceil\log\log M_0\rceil$, $\omega=c/\log T$. Then there are $M/T<N\le M\le M_0$ with $\log(M_0/N)=O_{k,\alpha,\gamma}(L^3)$ and
$$
 \log\frac{C_{H(N)}(N)}{r_k(N)}\ge B-o(1),\qquad
 \log\frac{\rho(l)}{\rho(N)}\ge B-o(1)\quad(l\le M/T).            \tag{310}
$$
For $q\ge2$ integral, $n=\lceil N/q\rceil>M/T$, set
$$
 u=\frac{q r_k(n)}{r_k(N)},\qquad
 D_q(x)=\log\frac{q C_{\exp x}(n)}{C_{\exp x}(N)},\qquad
 R_q=\log u-\omega\log q .
$$
Here $D_q$ is a function of log price, distinct from the maximum shortfall in AL.1. Partitioning into $q$ intervals gives $D_q(x)\ge0$. We have
$$
 \boxed{\displaystyle
 (1+\alpha)R_q\ge
 \alpha(1-\gamma)D_q(L)+\frac{\alpha\gamma}{L}\int_0^L D_q(x)\,dx
 +(1-(1+\alpha)\omega)\log(qn/N) .}                             \tag{311}
$$
Take $\gamma<1$. All three right-hand terms are nonnegative for large lengths.

**Proof.** At each length $y$ define
$$
 P(y)=\left(\frac{C_h(y)}{r_k(y)}\right)^{1-\gamma}
 \exp\left(\frac{\gamma}{L}\int_0^L
           \log\frac{C_{\exp x}(y)}{r_k(y)}\,dx\right).
$$
Then $P(M_0)\ge a^{1-\gamma}$ and $1\le P(y)\le C_h(y)/r_k(y)\le h$. The last bound follows by independent thinning at probability $h^{-1/(k-1)}$ to price one. As in BO, descend from $M_0$ whenever some $M/T<l\le M$ has $P(l)>e^{1/L}P(M)$. At most $L^2$ steps are possible. At termination maximize
$$
           P(l)^\alpha (M/l)^{(1+\alpha)\omega}/\rho(l)
$$
over the B1 list in $(M/T,M]$, including $M$. The winner $N$ satisfies
$$
 \rho(N)/\rho(M)\le\exp(\alpha/L+(1+\alpha)c).
$$
Use (291) to transfer the score from $M$ to $N$, with initial price $h$ and final price $H(N)$, whose ratio is $1+o(1)$ by the log displacement. Eligibility gives a partition loss $1+o(1)$. For $l\le M/T$ use (219) from $M$ at price $h$ to $l$ at price one. Both comparisons yield (310) since $C_h(M)/r_k(M)\ge P(M)\ge a^{1-\gamma}$. The comparison with the shorter $n$ uses the iterated ceiling identity. Since $\log(P(n)/P(N))=(1-\gamma)D_q(L)+(\gamma/L)\int_0^L D_q-\log u$, expanding maximality gives exactly (311).

#### BQ.2 · What first-halving equality would cost across prices

Take $A=\log(C_h(N)/r_k(N))\ge B-o(1)$. At $t=e^x$, choose any optimizer on $[N]$, with $e(x)$ edges, and put $\beta(x)=e(x)/(t C_t(N))$. Apart from finitely many switch prices, $\beta$ is the derivative of $\log C_{\exp x}(N)$. Every optimizer has the same edge count there because two affine branches in inverse price coinciding on an interval have equal slopes. Thus $0\le\beta\le1/(k-1)$ by deletion, and $d\mu(x)=\beta(x)\,dx/A$ is a probability law on $[0,L]$. This law measures where the score grows. At a given price one may choose the optimizer with the **largest** fraction of bad edges.

Call an edge bad if its step is odd or it crosses between the two consecutive slots of length $\lceil N/2\rceil$, with right padding. Let $b(x)$ be the largest such fraction, zero at zero edge count. Among the parity and consecutive partitions at least one loses half the bad edges. Consequently, when $n=\lceil N/2\rceil>M/T$,
$$
 D_2(x)\ge\log(1+\beta(x)b(x)/2)
 \ge\frac{k-1}{2k}\beta(x)b(x),\qquad
 R_2\ge\frac{\alpha\gamma(k-1) A}{2k(1+\alpha)L}\int b\,d\mu .
                                                                    \tag{312}
$$
Indeed the sum of restricted scores equals the original score plus the lost edge penalty. Use $\log(1+s)\ge s/(1+s)$ and (311). In particular the actual first halving satisfies
$$
 \ell=1-\frac{r_k(N)}{2r_k(\lceil N/2\rceil)}
 \ \ge\ 1-2^{-\omega}
  \exp\left(-\frac{\alpha\gamma(k-1) A}{2k(1+\alpha)L}\int b\,d\mu\right).
                                                                    \tag{313}
$$
Outside the eligible range use $\ell\ge1-e^{-B+o(1)}$ by (310) instead.

Suppose $R_2=o(1/L)$. The outside case is impossible. Then $\int b\,d\mu=o(1)$, and (311) also gives $D_2(L)=o(1/L)$ and $\int_0^L D_2(x)\,dx=o(1)$. In fact $\max_{[0,L]} D_2=o(1)$, since $D_2$ is nonnegative and $1/(k-1)$-Lipschitz by the derivative bounds at both lengths. A fixed positive peak would force a fixed area on at least one side. Moreover
$$
 \int_{\beta>0} \frac{D_2(x)}{\beta(x)}\,d\mu(x)
          \le \frac1A\int_0^L D_2(x)\,dx=o(1).                 \tag{314}
$$
Thus on a set of prices of $\mu$-measure $1-o(1)$, **every** optimizer has $o(e(x))$ bad edges and, simultaneously in both partitions, the sum of the two row score deficits from $C_t(n)$ is $o(e(x)/t)$. For the latter subtract the restricted scores from $2C_t(n)$, giving at most $C_t(N)(\exp D_2(x)-1)$. Apply Markov's inequality to (314) and to $b$. The uniform bound on $D_2$ applies also at switching prices, though the probability statement need not constrain an isolated tie.

#### BQ.3 · Simultaneous stride test and the original cover scale

For any eligible subdivision as in (311), apply (303) at identical parent and child prices. For each $2\le j\le q$ we may take the minimum retained fraction $\pi_j(x)$ over optimizers, setting it to one when there are no edges. The first bound of (312) holds with $D_q$ and $1-\pi_j$ in place of $D_2$ and $b$. It even holds for $\max_{2\le j\le q}(1-\pi_j(x))$ because the left side does not depend on the stride. With $r_*$ from (304) this proves
$$
 R_q\ge\frac{\alpha\gamma(k-1) A}{2k(1+\alpha)L}
        \int\max_{2\le j\le q}(1-\pi_j(x))\,d\mu(x)
 \ge\frac{\alpha\gamma(k-1) A}{2k(1+\alpha)L}(1-r_*).          \tag{315}
$$
Here (304) is applied separately at each price. Neither the worst stride nor the optimizing set has to be fixed across prices.

For the free cover at the **selected parent itself**, take $g=r_k(\lceil N/2\rceil)$ and $\delta_c=1-2^{-\omega}$. For large lengths $\ell\ge\delta_c$ in either case. Removing a cover from both copies as in BD.4 gives, with the same clipping and deletion conventions,
$$
 \tau_h\ge \ell g-b_h/2-|S|-|Z_h|.
$$
In this last display $h$ is a height, independent of the price cap. Thus one may use $\delta_c$ in the demand $\lceil\delta_c g/(16k)\rceil$ of (259), subject to the stated deletion and multiplicity hypotheses. For example the no-prior-deletion test would suffice at a single height with $\tau_h+b_h/2<\delta_c g$. Equation (313) provides a larger threshold if a positive fraction of the price growth involves bad edges.

The coefficient satisfies $(\log T)\delta_c\to c\log 2$ for **any fixed** $c<\log a$, compared to $(\log a)\log 2/2$ in the original B1 selection at the same initial excess. The retained excess $B$ is smaller when $c$ is chosen close to $\log a$. This does not improve the constant at fixed retained excess or assert that the original B1 minimizer has the new property. The uniform upper bound on the cover is still missing, and small bad-edge mass in a priced parent does not by itself construct a free half-set.

#### BQ.4 · A single price retaining excess and both row comparisons

Under the near-equality assumption $R_2=o(1/L)$ one can select an actual $1<t\le H(N)$ for (314) at which
$$
 C_t(N)\ge e^{A/2}r_k(N),\qquad
 \frac{e(x)}{tC_t(N)}\ge\frac{A}{4L},\qquad x=\log t.           \tag{316}
$$
Indeed the set $\log(C_{\exp x}(N)/r_k(N))\ge A/2$ has $\mu$-measure $1/2$ by integrating its derivative from the first contact with that value. The set with $\beta<A/(4L)$ has measure at most $1/4$. The interval above $\log H(N)$ has measure $o(1)$ since $h/H(N)=1+o(1)$ and $A$ stays positive. This leaves positive measure after the exceptions in (314) are discarded.

Consequently both parity restrictions and both consecutive restrictions are near optimal at the same price, and the shorter optimum itself has
$$
 \frac{C_t(\lceil N/2\rceil)}{r_k(\lceil N/2\rceil)}
 \ge \frac{e^{A/2}}{u}\ge e^{B/2-o(1)} .
$$
Here $u$ is for $q=2$ and $u\to1$. The price meets the parent cap. There is no claim that it meets the shorter cap, or that this particular optimizer satisfies the supporting power (57). This reduction isolates a genuine optimizer with a definite normalized degree sum even if its odd-step and boundary-crossing edges are scarce.

### BR. Using ordinary progressions to pay for mixed words

Here is an upper bound for (259) using a **shorter** optimizer. Instead of requiring independent changes to a free maximum, we start with a set that may contain ordinary progressions. The choice of which site to omit can cover a group of mixed words across several heights at no additional cost. The matching below assigns whole groups to omissions. It differs from the within-height matching of (253).

#### BR.1 · A finite upper bound and an exact version

Fix $N=2n$ or $2n-1$, $g=r_k(n)$, and a source $Y\subseteq[n]$. Partition its ordinary $k$-term progressions into $p$ nonempty classes with nonempty site intersections $I_1,\ldots,I_p$. Allow $p=0$ when there are no progressions. Choose one $x_i\in I_i$ per class and put $A=Y\setminus\{x_i:1\le i\le p\}$. Every such $A$ is free and has at least $g-d$ sites, where
$$
                    d=g-|Y|+p\ge0 .                             \tag{317}
$$
If $d=0$, all these choices give genuine maxima and the $I_i$ are pairwise disjoint, since repeating an omission would exceed $g$. More generally the smallest possible $p$ is $|Y|-r_k(Y)$ where $r_k(Y)$ denotes the largest free size inside $Y$. Indeed a minimum ordinary cover gives the classes by assigning each progression to a covering site. The reverse follows by choosing the omissions.

Use the actual clipped mixed supports of $Y$ at the $m$ odd heights of $H$, with any fixed preliminary site deletions for the mixed problem only. Keep height labels and allow repeated entries within words. On removing sites from $Y$, the mixed rows remaining are exactly those whose supports avoid the removals. Ordinary progressions within either copy disappear after the omissions.

Pick retained heights $J\subseteq H$ and partition their mixed rows into nonempty groups $G$, each with a nonempty common site set $T_G$. Give group $G$ cost $c_G=1$ if $|T_G|\ge2$, and otherwise cost equal to the number of distinct heights in $G$. These are valid fallback payments. Use one common global pair in the first case and one local payment of the common site at each represented height in the second. Join $G$ to index $i$ when $T_G\cap I_i\ne\varnothing$. Write $\nu_c$ for the maximum sum of $c_G$ over matched groups in a matching to distinct indices. Then
$$
 \boxed{\displaystyle
 \min_{x_i\in I_i} U_s(A)
 \ \le\ s(m-|J|)+\sum_G c_G-\nu_c .}                           \tag{318}
$$
Here $U_s$ is the same capped functional (260), also defined for a smaller free source. For each matched group choose the omission at the intersection witnessing its edge. Complete the choices arbitrarily. Every matched group disappears. Pay for the other groups as specified, ignoring any unused resources. If $d=0$, a right side strictly below $ms\theta$ proves (259) for a genuine maximum, with the multiplicity bound underlying $\theta$ valid for that outcome.

For fixed ordinary classes, minimizing the right side over $J$ and the mixed grouping gives **equality**. Take optimal omissions and an optimal cover on its retained heights. Assign each absent row to one omission that kills it and group by omission. These groups match to distinct indices. Group surviving rows by a paying resource. Each resulting group has cost one, since a local payment fixes a height and a global pair fixes two sites. This gives the reverse bound. A useful sufficient certificate needs only a single grouping, with no claim that finding the best grouping is easy.

#### BR.2 · A necessary obstruction on a near-maximum source

For unit costs write $\Gamma(\mathcal F)$ for all indices adjacent to a set of groups $\mathcal F$. The unpaid count after maximum matching is
$$
 \sum_G c_G-\nu_c=\max_{\mathcal F}(|\mathcal F|-|\Gamma(\mathcal F)|)
 \qquad(c_G=1\text{ for every }G).                              \tag{319}
$$
Every matching misses at least this many groups. Starting from unmatched groups of a maximum matching and following alternating paths reaches only matched indices, since otherwise one could augment. All neighbors of the reached groups are reached, and every reached index is paired to a reached group. This realizes the deficit including the case of a perfect matching on the group side.

Let $\ell=1-r_k(N)/(2g)$. Suppose clipping loses at most $b_h$ target sites at height $h$ and the preliminary source deletions there cost at most $a_h$ sites. These bounds may be taken on $Y$ itself. Let $D\ge1$ bound the number of heights using any pair after the omissions, uniformly for the outcomes considered. Then
$$
 \ell g\ \ge\ d+\max_h(a_h+b_h/2)+Ds
 \quad\Longrightarrow\quad
 \sum_G c_G-\nu_c\ge s|J|\quad\text{for every grouping}.         \tag{320}
$$
Indeed every local cover must cost at least $\ell g-d-a_h-b_h/2$ since deleting it from both copies leaves a free set in $[N]$. Apply (256) at demand $s$ and offset zero to get $U_s(A)=ms$ for every outcome, then apply (318). Thus even with $d>0$ a grouping beating this bound refutes the assumed halving loss under the displayed budgets. It need not supply a maximum of size $g$.

**A price with an explicit deficit allowance.** Choose any optimizer $Y$ of $C_t(n)$ for $1\le t<2$. Every degree is at most $t$ by one-site deletion, so ordinary edges are disjoint. Use one class per edge, $p=e_k(Y)$. Removing one site per edge leaves exactly $|Y|-p$ free sites, and $|Y|\ge kp$. Consequently
$$
 0\le d=(1-1/t)p-(C_t(n)-g)\le (1-1/t)g/(k-1).                 \tag{321}
$$
At $t=1$ this gives the exact maximum family of V. At $t=(1-(k-1)\delta_c/4)^{-1}$, eventually below two, we have $d\le\delta_c g/4$ on BQ lengths. Take $s=\lceil\delta_c g/(16k)\rceil$. If $D\le k$ and $\max_h(a_h+b_h/2)\le(1/4+o(1))\delta_c g$, (320) holds since $\ell\ge\delta_c$ and $\delta_c g\to\infty$. In particular the test (319) now requires a deficient subfamily of size excess at least $s|J|$ for **every** unit-cost grouping. The hypothesis on $D$ must be checked. For instance the injective projection of BF.2 suffices after its preliminary deletion. No abundance of ordinary edges at the chosen price follows from BQ.

Under the density assumption of BF.3 the required bounds are attainable for this $Y$. Indeed $|Y|\le kg/(k-1)$, so (265) applied before any omissions gives (267) up to a fixed factor. Choose a modulus with $|S_q|=o(\delta_c g)$ and apply BF.2 to $Y\setminus S_q$. Its proof of the pair bound uses only injectivity and the index units. For clipping, $Y$ is the union of two free sets, the remainder after one omission per edge and the omitted sites themselves, since the only edges of $Y$ are the disjoint listed ones. The suffix bound in AZ.4 applies to each set separately by the interval rank bound there. Thus $b_h=o(\delta_c g)$ uniformly and the same modulus works for all choices of omissions.

#### BR.3 · A finite example requiring joint payments for a specified outcome

Let $k=3$, $n=8$, $N=16$, $Y=\{0,1,3,4,6,7\}$. Its only ordinary triples are $(0,3,6)$ and $(1,4,7)$. Here $g=4$. To see the upper bound, a free five-set would have at least two sites in each parity since $[4]$ has rank three. By reflection assume three even sites. Their indices after division by two must be $\{0,1,3\}$ or $\{0,2,3\}$. In the first case even endpoints forbid odd sites 1 and 3. The remaining odd pair 5,7 has midpoint 6. In the second case even endpoints forbid 3 and 5 and the remaining odd pair 1,7 has midpoint 4. This rules out five. The ordinary omissions attain four, hence $Y$ is optimal at price one.

Take $H=J=\{1,3\}$ and demand two, with clipping and no preliminary deletions. Group all rows containing 0 together, then all remaining rows containing 7 together. Match these two groups to the first and second ordinary triples respectively. Omit 0 and 7, giving $A=\{1,3,4,6\}$. The surviving supports, with repeated coordinates collapsed, are
$$
 \begin{array}{c|l}
 1 & 134,\ 136,\ 146,\ 34,\ 346\\
 3 & 14,\ 36 .
 \end{array}
$$
Here $134$ denotes $\{1,3,4\}$ and similarly for the others. Assign these rows to the first contained pair in the list $14,36,34$. These three groups cost one each. Formula (318) gives a strict bound $3<4$. Both individual covers cost two, since the first list has empty intersection and is hit by 3 and 4, and the second consists of disjoint pairs. Two payments covering the latter would have to be the global pairs 14 and 36 to cover any first-height rows with both payments, and they miss 34. If only one payment serves the first height it already fails. Thus $U_2(A)=3$. The pair multiplicity is at most two, so the strict target with $\epsilon=1$ is four.

This example concerns the specified omissions. Other choices can give cheaper outcomes. The demand is a finite test value, not the asymptotic demand in (243). The [enumeration](../erdos142-omission/checks.log) includes all nine choices and verifies both the matching upper bound and exact cost on smaller instances. The remaining problem is to construct a grouping with sufficiently small deficit for the genuine interval sources on the BQ sequence, or to find another contradiction.

### BS. A transition near price one at the first halving

The shorter optimizer used by BR might have too few ordinary progressions to give many choices of omissions. There is a regime in which this sparsity is forced. A small change of price then produces almost the maximum possible number of choices, but also consumes nearly the entire deficit allowance. The following argument uses only the degree bound below price two, comparison with free sets and restriction to two rows.

#### BS.1 · The finite identity

For $0\le z<1/2$ put $F_y(z)=C_{1/(1-z)}(y)$. At any optimizer write $p_y$ for its ordinary edge count and $d_y=r_k(y)-(|Y|-p_y)$. Since the edges are disjoint by (321),
$$
 F_y(z)=r_k(y)+zp_y-d_y,\quad
 0\le d_y,\quad (k-1)p_y\le r_k(y)-d_y .
$$
In particular $F_y$ is nondecreasing with slopes between zero and $r_k(y)/(k-1)$ throughout this range. Write $n=\lceil N/2\rceil$, $r=r_k(N)$, $g=r_k(n)$, $P=r/(k-1)$ and $G=2g-r$. For $0<z<1/2$ let $S(z)=2F_n(z)-F_N(z)\ge0$. Exactly
$$
 \boxed{\displaystyle
 S(z)=(G-zP)+z(P-p_N)+d_N+2(F_n(z)-g).}                        \tag{322}
$$
All terms are nonnegative if $z\le G/P$. At the critical value $z=G/P$ the first term vanishes. This identity holds for every tied parent optimizer. Furthermore each of the parity and consecutive partitions has at most $S(z)/(1-z)$ crossing edges, since restriction adds $1-z$ to the total score per crossing edge. Its two row deficits from $F_n(z)$ sum to $S(z)$ minus this gain.

There is a quantitative bound at the shorter length even when its optimizer changes discontinuously. For $0\le w<z$ and $z<w<1/2$, respectively, one has
$$
 \begin{aligned}
 (z-w)p_n(w)&\le F_n(z)-g,\\
 (w-z)p_n(w)&\ge \tfrac12(wp_N-d_N-G)-[F_n(z)-g].
 \end{aligned}                                                   \tag{323}
$$
In the first inequality test a winner at $w$ at price parameter $z$ and use $F_n(w)\ge g$. In the second, the same test gives $(w-z)p_n(w)\ge F_n(w)-F_n(z)$. Restrict the parent winner at $z$ into two rows at parameter $w$, giving $2F_n(w)\ge r+wp_N-d_N$. This last comparison does not require it to remain optimal at $w$.

#### BS.2 · Forcing the test by modifying BQ

Keep the constants of BQ.1 with $B>0$ and choose
$$
 z=(k-1)(2^\omega-1),\qquad x_*=-\log(1-z).
$$
Eventually $0<z<1/2$ and $x_*<L$. In the selection replace the uniform average in $\log P(y)$ of BQ by half that average and half the value at $x_*$. The price is frozen **before** selecting $N$. The bound $P(M_0)\ge a^{1-\gamma}$ and the upper bound $P(y)\le C_h(y)/r_k(y)$ are unchanged. Thus the same descent and maximization prove (310) and (311) with the integral term replaced by
$$
 \frac{\alpha\gamma}{2L}\int_0^L D_q(x)\,dx
       +\frac{\alpha\gamma}{2} D_q(x_*).                         \tag{324}
$$
In this section $P$ without an argument denotes $r/(k-1)$. This is a new BQ selection. The price law estimates using the integral alone keep half their coefficient.

For $q=2$ the outside case of (310) has a fixed rank gain. Otherwise $R_2=\log(2g/r)-\omega\log2\ge0$. Hence $G\ge zP$ and (322) is a sum of nonnegative terms. Write $K_0=2(1+\alpha)/(\alpha\gamma)$. By (324),
$$
 0\le S(z)\le F_N(z)(e^{K_0 R_2}-1)
       \le r(1+z/(k-1))(e^{K_0 R_2}-1).                         \tag{325}
$$
For example, if every induced matching at the parent has size at most $(1-\eta)P$, then $p_N\le(1-\eta)P$ since the union of the disjoint progressions in a winner has no other progressions. It follows that $R_2\ge K_0^{-1}\log(1+\eta z/(k-1+z))$. This yields an explicit extra loss at the first halving for this selection.

#### BS.3 · The alternatives for all shorter optimizers

Suppose $R_2=o(1/L)$ along the modified selection. Then $z\asymp1/L$, $G\sim zP$ and $S(z)=o(G)$. By (322), at the parent $p_N=(1-o(1))P$, $d_N=o(G)$ and $F_n(z)-g=o(G)$. Only $o(G)$ edges cross either of the two partitions. For every fixed $a_0\ge0$, at $w=a_0 z$ one has
$$
 \begin{aligned}
 F_n(w)-g&=(a_0-1)_+G/2+o(G),\\
 p_n(w)&=o(g) &&(a_0<1),\\
 p_n(w)&=(1-o(1))g/(k-1),\qquad d_n(w)=(1+o(1))G/2 &&(a_0>1).
 \end{aligned}                                                   \tag{326}
$$
Indeed below $z$ use monotonicity and (323). Above $z$ the parent restriction gives the lower bound $(a_0-1)G/2-o(G)$ on the score excess. The upper bound follows from the slope cap $g/(k-1)$ and $F_n(z)-g=o(G)$, since $zg/(k-1)\sim G/2$. The lower bound in (323) now forces saturation of the edge count, and $d_n(w)=wp_n(w)-(F_n(w)-g)$ gives the last estimate. These estimates hold for all ties and uniformly for bounded $a_0$ separated from one. At one only the score statement is asserted.

In particular the price used in BR.2 has $w=(k-1)\delta_c/4$ with $w/z=2^{-\omega}/4$. There are $o(g)$ omission indices at that price and at price one. This need not be $o(\delta_c g)$. Above the transition the deficit alone is asymptotic to $\ell g=G/2$. Thus one cannot infer the positive margin required in (320) at the original demand from the large edge count in (326).

The same small-gap behavior cannot hold at the next halving with the same $z$. Indeed set $n'=\lceil n/2\rceil$, $g'=r_k(n')$. If $2g'-g\ge zg/(k-1)$ then
$$
         2F_{n'}(z)-F_n(z)\ge zg/(k-1)-o(G) .                   \tag{327}
$$
This follows from $F_{n'}(z)\ge g'$ and (326). It does not say that the next length is also selected.

#### BS.4 · A connection to the fixed multiplier problem in F

The parent matching gives $(k-1)M_k(N)\ge(1-o(1))r$. If in addition for every fixed $i$ we have $2^i r_k(\lceil N/2^i\rceil)/r\to1$, then for **each fixed** $Q\ge2$ and $m=\lceil N/Q\rceil$,
$$
             \frac{(k-1)M_k(Qm)}{Q r_k(m)}\longrightarrow1 .     \tag{328}
$$
Indeed $M_k(Qm)\ge M_k(N)$. For fixed $i$ cover $[m]$ by at most $\lceil 2^i/Q\rceil$ pieces of length at most $\lceil N/2^i\rceil$, since the product of these two ceilings is an integer at least $N/Q$. Hence $\limsup Qr_k(m)/r\le1+Q/2^i$. Let $i$ tend to infinity after taking the limsup, and use the elementary upper bound of F. In fact (328) for $Q=2$ needs only the first halving and follows already from $R_2=o(1/L)$.

Consequently a uniform matching gap at some fixed multiplier as sought in F would, in the near-equality branch, force a fixed positive loss at a bounded dyadic depth along a subsequence. This conclusion is conditional. Neither the fixed multiplier gap nor the exclusion of large halving losses is proved here. Equations (322)–(328) do not give the upper bound (259).

There is a separate check using the original cap. In this branch the parent optimizer at $z$ itself scores $r-d_N+(1-1/H(N))p_N$ at the original price. Thus
$$
             \liminf C_{H(N)}(N)/r\ge k/(k-1).                  \tag{329}
$$
If the global limsup lies strictly between one and $k/(k-1)$, the modified selection therefore has $\liminf L R_2>0$. Otherwise one could pass to the near-equality subsequence just analyzed. This excludes only near equality at the prescribed slope, not the underlying excess.

### BT. Transferring a matching to many first-halving tests

In the near-equality case of BS the shorter optimizer at the BR price has few edges relative to its rank. Here we change length **and** price. A matching at the original length forces a definite cumulative rank gain within about $\log_2\log N$ halvings. Before that gain is used up, the same matching forces lower bounds on the number of ordinary edges in every optimizer at the shorter lengths. The argument also works starting with positive excess at any one fixed price strictly between one and two.

#### BT.1 · A finite estimate retaining the actual steps

Write $r=r_k(N)$ and suppose $Y\subseteq[N]$ has $p$ ordinary progressions, pairwise disjoint, and $d=r-|Y|+p$. Put $b=p/r$, $a=d/r$. Thus $0\le a$ and $(k-1)b+a\le1$. Write
$$
 n_i=\lceil N/2^i\rceil,\qquad U_i=2^i r_k(n_i)/r,\qquad
 y_i=\log(U_i/U_{i-1})\quad(i\ge1).
$$
Then $U_0=1$, $0\le y_i\le\log2$ by partition and inclusion. For $w\in[0,1)$ let $F_y(w)=C_{1/(1-w)}(y)$, extending the notation of BS. For every $i$,
$$
 \frac{F_{n_i}(w)}{r_k(n_i)}
 \ge\frac{1-a+wb+(1-w)c_i/r}{U_i}
 \ge\frac{1-a+wb}{U_i},                                       \tag{330}
$$
where $c_i$ counts edges of $Y$ crossing between the $2^i$ consecutive slots of length $n_i$ after padding on the right. Indeed their restricted scores sum to $|Y|-(1-w)(p-c_i)$. The same estimate holds for any partition into that number of arithmetic rows of length at most $n_i$, with its own crossing count.

For $2\le P\le N$ integral, let $\Psi(P)$ and $X_*$ be as in (304), taking $N\ge k$. Some prime power $j\le P$ divides the steps of at most $p X_*/\Psi(P)$ edges. This is the divisor sum proof of (304), valid for this $Y$ independently of optimality. Partition into residue rows modulo $j$, then cut each row into intervals of at most $n_i$ sites in row coordinates. There are at most $N/n_i+j\le2^i+P$ pieces. One deletion per surviving edge proves
$$
 \boxed{\displaystyle
 U_i\ge\frac{1-a+b(1-X_*/\Psi(P))}{1+P/2^i}.}                   \tag{331}
$$
In fact one may replace $X_*/\Psi(P)$ by the smallest actual fraction of divisible steps and $P$ in the denominator by the corresponding $j$ when $p>0$.

#### BT.2 · Rank gain before the excess disappears

Suppose along an unbounded sequence $a\to a_*$ and $b\to b_*$ with $b_*>a_*$. Put $X=\log N$, $P=\lceil X\log X\rceil$, and let $j$ be the least integer with $2^j\ge X(\log X)^2$. Then $j\sim\log X/\log2$ and (331) gives $U_j\ge1-a_*+b_*-o(1)$. Only $\Psi(P)\gg P$ is needed. For $m=\lfloor P/2\rfloor$ the exponent of any prime in $\binom{2m}{m}$ is a sum of differences $\lfloor2m/p^s\rfloor-2\lfloor m/p^s\rfloor$, each at most one. Hence $\Psi(P)\ge\log\binom{2m}{m}\ge2m\log2-\log(2m+1)$.

Choose **any** $0<c<C<\log(1-a_*+b_*)$ and let $I$ be the first index with $\log U_I\ge C$. Among the first $I\le j$ steps call $i$ good when $y_i\ge c/j$. Then
$$
 \sum_{i\ {\rm good}} y_i\ge C-c,\qquad
 \frac{C_{H(n_{i-1})}(n_{i-1})}{r_k(n_{i-1})}
 \ge (1-a_*+b_*)e^{-C}-o(1)\quad(1\le i\le I).                \tag{332}
$$
The other steps sum to at most $c$, and the second bound is (330) at the parent using $\log U_{i-1}<C$. The price diverges uniformly since $n_j\to\infty$. Every good step is a first halving at this parent with
$$
 \ell_i=1-\frac{r_k(n_{i-1})}{2r_k(n_i)}
      =1-e^{-y_i}\ge1-e^{-c/j},\quad
 (\log\log n_{i-1})\ell_i\ge c\log2-o(1).                        \tag{333}
$$
Consequently the one-height test of BD.4 can use $1-e^{-c/j}$ in place of $\delta$ at any such parent, as can the demand in (259) under the same clipping, deletion and pair bounds. This does not assert simultaneous B1 tests at arbitrary subdivisions of the new parent.

#### BT.3 · When many omission choices are forced

Take a fixed $w_0\in(0,1/2)$ and now require $C<\log(1-a_*+w_0 b_*)$. Define $\eta=(1-a_*+w_0 b_*)e^{-C}-1>0$. There are two alternatives after passage to a subsequence.

* At some step $i\le I$ the halving loss is bounded below by a fixed positive constant. The parent still has the excess in (332).
* Otherwise $\max_{i\le I} y_i=o(1)$. There are at least $(C-c)/\max_{i\le I}y_i\to\infty$ good steps. At **every** $i\le I$, including the last, and every $w_0\le w<1/2$, write $g_i=r_k(n_i)$ and let $p_i,d_i$ be the edge count and deficit of any optimizer of $F_{n_i}(w)$. Then
$$
 \frac{p_i}{g_i}\ge\frac{\eta-o(1)}{w},\qquad
 0\le\frac{d_i}{g_i}\le
       \frac{w-(k-1)(\eta-o(1))}{k-1+w}.                        \tag{334}
$$

Indeed $\log U_i\le C+o(1)$ even at the overshoot. Equation (330) gives $wp_i-d_i\ge(\eta-o(1))g_i$. Combine this with $(k-1)p_i+d_i\le g_i$. The coefficient of $d_i$ in the upper bound is obtained by retaining it in this last inequality. In particular each such optimizer yields $k^{p_i}$ different free subsets of size $g_i-d_i$ by independent omissions. This exponential count alone supplies no upper estimate for the mixed cost. The bound on $d_i/g_i$ may be constant even when $\ell_i$ is small. Using (320) still requires charging $d_i$ in full.

#### BT.4 · Application to BS and a separate fixed-price criterion

In the near-equality branch of BS take its actual parent optimizer at $z$. By (322)–(326), $a_*=0$ and $b_*=1/(k-1)$. Therefore (333) is available for every fixed $c<\log(k/(k-1))$ with positive retained excess. To obtain (334) as well in the second alternative one can use any $c<\log(1+1/(2(k-1)))$, choosing $w_0$ sufficiently close to $1/2$ first and $C$ between the bounds. These constants are independent of the initial excess that led to BS. The lengths here have been reselected. Equation (326) concerns the original shorter length at prices approaching one, so its sparsity conclusion does not conflict with (334).

More generally suppose $0<z_0<1/2$ and $F_N(z_0)\ge(1+\epsilon)r$ infinitely often for fixed $\epsilon>0$. Use any winning $Y$ there and pass to limits of $a,b$ by compactness. Since $z_0 b_*-a_*\ge\epsilon$ and $a_*\ge0$,
$$
      b_*-a_*\ge\epsilon/z_0,\qquad
      w_0 b_*-a_*\ge w_0\epsilon/z_0\quad(z_0\le w_0<1/2).        \tag{335}
$$
Thus (332)–(333) apply for $c<\log(1+\epsilon/z_0)$, and the two alternatives including (334) apply for $c<\log(1+w_0\epsilon/z_0)$. In the complementary case of no fixed-price excess below two, (329) alone would not suffice to exclude the BS branch, but (330) at $i=0$ does. It forces excess at **every** such fixed price from a BS matching. The complementary case can still have excess at growing prices. Neither this case nor the fixed-loss alternative has been ruled out.

There is a uniform sparsity statement in that complementary case. For any fixed $0<w_0<w_1<1/2$ and **all** optimizers at $0\le w\le w_0$, testing the same set at $w_1$ gives
$$
 (w_1-w_0)p_N(w)\le F_N(w_1)-r=o(r).                            \tag{336}
$$
Conversely such uniform sparsity for each $w_0<1/2$ implies absence of fixed-price excess there by $F_N(w)-r\le wp_N(w)$. This criterion concerns all lengths, without a BQ selection. It does not justify replacing $o(g)$ by $o(g/\log\log N)$ in the BR budget.

### BU. Replacing one row and keeping the other flexible

BS identifies a difficulty with taking two copies of a shorter priced optimizer. Its deficit after omissions can approach half the full rank gap, so using it twice spends almost the whole gap. We can instead use a genuine free maximum in one row. This preserves about half the gap for repairs in the near-equality case. The result is a one-height test against the rank gap, distinct from an estimate of $U_s$ on two identical copies.

#### BU.1 · Exact splitting and the available margin

Set $n=\lceil N/2\rceil$, $g=r_k(n)$, $r=r_k(N)$ and $G=2g-r$. Let $Y\subseteq[N]$ have $p$ pairwise disjoint ordinary progressions and no others. Write $d=r-|Y|+p$. Split it into its parity rows $Y_0,Y_1$ in source coordinates, padding the shorter interval with an empty site if necessary. Let $p_i$ count the progressions inside row $i$, $d_i=g-|Y_i|+p_i$, and $c$ count odd-step progressions of $Y$. Then
$$
 d_0+d_1=G+d-c,\qquad
 G-\min(d_0,d_1)\ge(G-d+c)/2.                                  \tag{337}
$$
Indeed $p_0+p_1=p-c$, and one omission per internal edge leaves a free row. The same accounting applies to the consecutive halves with their own crossing count.

Choose either row $V=Y_i$ to keep, with deficit $d_i$. Use an arbitrary free maximum $A\subseteq[n]$ in the other row. The two copies can be placed as $2V,2A+h$ or $2A,2V+h$ at positive odd $h$, with clipping to $[N]$. The row identities need agree with the old parity positions only when we explicitly use the old crossings below. Let $b_h$ count all clipped target sites before omissions. Choose one site to omit per ordinary edge of $V$. If $u$ further deletions in the two rows suffice to hit all surviving mixed progressions, then
$$
                        G\le d_i+b_h+u.                         \tag{338}
$$
This follows by counting the free remainder, even if some deletions overlap clipping. In particular the better row in (337) gives a sufficient contradiction test $b_h+u<(G-d+c)/2$.

In the near-equality case of BS take the parent optimizer at the parameter $z$ of (324). Then **both** rows satisfy
$$
 p_i=(1-o(1))g/(k-1),\qquad d_i=G/2+o(G).                      \tag{339}
$$
Indeed $p_i\le g/(k-1)$ and their sum is $p-c=(2-o(1))g/(k-1)$ by (322), $c=o(G)$ and $r\sim2g$. The restriction score $g-d_i+zp_i$ differs from $F_n(z)=g+o(G)$ by at most $S(z)=o(G)$. Now $zp_i\sim G/2$. Thus either row has many independent omissions and, after replacing the other row, a remaining margin $G/2+o(G)$. At height one with $A$ in the even positions and $Y_1$ in the odd positions there is no clipping. This avoids the requirement in (320) that two copies of a deficient source fit simultaneously.

#### BU.2 · A matching formula with one free row fixed

Keep $A$ intact after clipping. Write $\mathcal L$ for the $p_i$ disjoint ordinary edges of $V$ before clipping. For each actual clipped mixed progression record just its sites in $V$, in source coordinates. Let $\mathcal R$ be this family of nonempty sets. Define $u_h$ to be the smallest number of further deletions in $V$ after one omission per label in $\mathcal L$ has been chosen optimally. Then
$$
 u_h=\min_{T\text{ hits }\mathcal R}
       \left(|T|-\#\{E\in\mathcal L:E\cap T\ne\varnothing\}\right).
                                                                    \tag{340}
$$
For a cover $T$, use one of its sites as the free omission at each touched label, completing the untouched labels arbitrarily. Conversely take all the omissions together with all paid sites as $T$. Disjointness makes the accounting exact.

For each choice $O$ of one omitted site per label, discard rows meeting $O$. Let $P_O$ be the set of sites appearing in surviving singleton rows. Discard rows hit by $P_O$ as well. From each remaining row choose one opposite-parity pair of **source** sites. Let $B_{O,\pi}$ be the resulting bipartite graph for the choices $\pi$, with duplicate edges merged. Then
$$
                 u_h=\min_{O,\pi}\bigl(|P_O|+\nu(B_{O,\pi})\bigr). \tag{341}
$$
Indeed in a mixed target progression the step is odd. Consecutive appearances of the flexible row are two target steps apart, hence one odd step apart in source coordinates. Every row with at least two sites therefore has both parities, and each individual site can be paired with an opposite-parity site of that row. Singleton rows occur only for triples. After the mandatory payments the projection argument of (253) applies, by choosing pairs that include a member of a minimum cover and using equality of bipartite matching and cover sizes. For triples the remaining pairs are forced.

For example take $N=6$, $k=3$, $V=\{0,1,2\}$ in even positions and $A=\{0,1\}$ in odd positions at $h=1$. The rows are $\{0,1\},\{1\},\{1,2\}$. Omitting the middle site costs zero further payments. Omitting either endpoint costs one. This illustrates optimization of the omission, without claiming a strict contradiction.

#### BU.3 · Testing only the new sites

Here use $V=Y_1$ and place $A$ in the even row at height one. Put $X=A\setminus Y_0$ and $s=|X|-d_0$. Since $A\cap Y_0$ is free, $|A\cap Y_0|\le |Y_0|-p_0$ and $s\ge0$. Pay one odd-row site of each of the $c$ original crossing edges, leaving $V'$. Every crossing edge contains an odd site, and disjointness ensures that this removes exactly $c$ sites and no site on an internal label. The rows $V'$ and $A\cap Y_0$ have no mixed edge between them. All subsequent mixed edges must use a new even-row site.

Choose one omission in each odd-row label. For each $x\in X$ call it available if no surviving mixed edge uses exactly the new site $x$ among $X$. Form a graph on the available sites. For each surviving mixed edge using two or more new sites, all available, select any pair of its new sites as an edge. Every independent set $I$ in this graph can be retained together with $A\cap Y_0$ and the remaining odd sites. Therefore
$$
             |I|\le s+d .                                      \tag{342}
$$
Indeed the free size is $2g-|X|+|I|-d_1-c=r+|I|-s-d$ by (337). The crossing payment cancels from this expression. Charging all old crossings may overpay if some already disappeared in replacing the even row.

This gives a test with explicitly shared omission probabilities. Choose any distribution on omission choices and any rule for the pairs, including deterministic ones. Let $a_x$ be the probability of availability and $b_{xy}$ the probability that $xy$ is a graph edge, including availability of both ends. Then
$$
 \boxed{\displaystyle
 \sum_{x:a_x>0}\frac{a_x^2}{a_x+\sum_{y\ne x} b_{xy}}
 \ \le\ s+d .}                                                 \tag{343}
$$
Given the graph, order its vertices uniformly and retain those preceding all their neighbors. These form an independent set with expected size $\sum_x1/(1+\deg x)$ over available vertices. Conditional Jensen at each available $x$, or Cauchy–Schwarz, gives (343) since the conditional mean degree is $\sum_y b_{xy}/a_x$. The terms require no independence between deletion events.

In particular in BS near equality, if some genuine maximum $A$ has $s=o(G)$, then $|X|\sim G/2$ and $d=o(G)$. For any fixed $\eta>0$ and finite $D$, only $o(G)$ new sites can have $a_x\ge\eta$ and $\sum_y b_{xy}\le D a_x$ simultaneously, since each such site contributes at least $\eta/(1+D)$. Finding a maximum close in this sense with a positive proportion of such sites would exclude that branch. Alternatively, the direct upper test (341) only requires a cost below $G-d_1$, with no assumption on $s$. Neither the requisite maximum and probabilities nor the small matching bound has been proved uniformly. This does not yet settle (259) or A1.

### BV. Restoring old sites along directed paths

The probability test (343) pays for all $s$ old sites absent from the proposed maximum. We can instead restore old sites whenever the new ones that displaced them are dropped. This gives an exact finite optimization with the odd row fixed. In the BS near-equality case it forces short paths to conflicting sites even if the maximum has poor overlap with the old row.

#### BV.1 · Two free rows and one matching

Use BU.3 at height one. Pay the $c$ old crossing sites in the odd row and choose one omission per internal odd edge. Call the resulting odd source $B$. Fix any even-row maximum $A$ of size $g$, and put $K=A\cap Y_0$, $X=A\setminus K$. Choose a free completion $C$ of $K$ inside $Y_0$ by omitting one site outside $K$ per internal even edge. This is possible since $K$ is free and the edges are disjoint. Write $W=C\setminus K$. Thus
$$
 |C|=g-d_0,\quad |W|=s,\quad |X|=s+d_0,\qquad
 |C|+|B|=r-d .
$$
Here $2C\cup(2B+1)$ is free and $2A$ is free. The letter $W$ denotes sites, not a price function. The following optimization keeps $K$ and $B$ fixed and allows the even row to vary inside $A\cup C$.

Project each ordinary progression in $A\cup C$ to one pair $xw$ with $x\in X$, $w\in W$ lying on that progression. Both ends exist by freeness. The graph of these pairs has a matching saturating $W$. Indeed for $U\subseteq W$, inserting $U$ into $A$ and removing its neighbors leaves a free set, so $|N(U)|\ge |U|$ by maximal size. The alternating-path argument of BD.1 gives the matching. Fix one, denoting the mate of $w$ by $m(w)\in X$.

Next take every mixed progression in $2(A\cup C)\cup(2B+1)$. Its even sources include an $x\in X$ by freeness of the old union. Choose either a single such $x$ to forbid, a pair $xw$ with $w\in W$, or a pair $xx'$ with another $x'\in X$, using only even sources present on that progression. A singleton is allowed as a sufficient payment even when there are other choices. Call the forbidden vertices pins and the $xx'$ pairs conflicts. Let $H$ be the union of **all** chosen $X$–$W$ pairs, including the ordinary ones. This includes the matching. We do not require any two projected pairs to come from disjoint progressions.

#### BV.2 · An exact deletion formula

On vertex set $X$ put the arcs $x\to m(w)$ for $xw\in H$. Let $R=X\setminus m(W)$ be the $d_0$ roots. For $Z\subseteq X$ delete the vertices in $Z$ and all arcs touching them, and take the vertices reachable from $R\setminus Z$, counting paths of length zero. Let $\kappa$ be the least $|Z|$ for which the reachable set contains neither a pin nor both endpoints of any conflict. Then for fixed projections the largest union obeying their constraints and retaining $K,B$ has size
$$
                 r-d+d_0-\kappa .                               \tag{344}
$$
In particular $\kappa\ge d_0-d$. Minimizing $\kappa$ over projections gives the exact largest free size in the specified family via (344).

**Proof.** For any kept set $T\subseteq X$ avoiding pins and conflicts, retain exactly $W\setminus N_H(T)$ of the old optional sites. This maximizes size for that $T$. The gain over $r-d$ is $|T|-|N_H(T)|$. The matched image of the neighborhood is the union of $T\setminus R$ and the outgoing neighbors outside $T$, denoted by $\partial T$. This follows from the matching arcs, including self-loops. Hence
$$
 |T|-|N_H(T)|=d_0-|R\setminus T|-|\partial T| .                 \tag{345}
$$
Deleting $(R\setminus T)\cup\partial T$ suffices because all surviving paths from roots stay in $T$. The two charges are disjoint since no arc points into $R$. Conversely from any successful $Z$ take $T$ to be the reachable set. Then $R\setminus T$ and $\partial T$ are disjoint subsets of $Z$. This proves (344), and the free rank bounds it by $r$.

For exactness over projections, take a largest free outcome in the specified family. Each ordinary progression has an omitted site in $X$ or $W$. Pair it with a site on the other side of that progression. For a mixed progression, some even source outside $K$ is omitted because $B$ is fixed. If the omitted source is in $X$, use a pin there. If it is in $W$, pair it with any $X$ source on that progression. All constraints respect the outcome. This proves the reverse bound. The matching itself can be arbitrary once the ordinary projection has been chosen.

In particular, any projection and a successful deletion with $|Z|<d_0-d$ would contradict the claimed parent rank. This test charges the boundary of retained choices instead of the entire overlap loss $s$. It is a one-height alternative to (259), not a bound on its identical-source cost.

#### BV.3 · Short conflicts for every overlap

For an integer $L\ge0$ consider two types of witnesses in the directed graph.

* A path of length at most $L$ from a root to a pin.
* Two paths of lengths at most $L$ from roots to the endpoints of one conflict. The roots may be different and the paths may intersect.

Count only the $X$ vertices of the paths as their support. Let $\tau_L$ be the minimum number of vertices hitting every such support. Then
$$
 \tau_L\le\kappa\le\tau_L+\left\lfloor\frac{s}{L+1}\right\rfloor .
                                                                    \tag{346}
$$
The lower bound holds because an untouched witness survives. For the upper bound first remove a minimum hitting set. No short witness remains, since deleting vertices cannot create paths. Recompute shortest directed distances from all remaining roots. The layers of distances $1,\ldots,L+1$ together contain at most $s$ vertices, as none are roots. Delete a smallest layer. All remaining reachable vertices had distance at most $L$ before this last deletion, since distance can increase by at most one per arc from a reachable vertex. They cannot include a pin or both ends of a conflict. This proves (346), including empty layers.

If $b_L$ is the size of any maximal collection of witnesses with pairwise disjoint supports, the union hits every short support. Therefore
$$
 (2L+2)b_L\ge d_0-d-\left\lfloor\frac{s}{L+1}\right\rfloor .      \tag{347}
$$
This disjointness concerns projected vertices in $X$. The underlying progressions can share other sites. The next argument charges the actual progression sites separately.

In BS near equality, (339) gives $d_0-d=G/2+o(G)$ with $G\gg g/\log\log N$. Take $L=\lceil4s/G\rceil$. For **every** choice of $A$, both sets of omissions, projections and matching, one obtains
$$
 L=O(\log\log N),\qquad
 b_L\gg \frac{G^2}{G+s}\gg \frac{g}{(\log\log N)^2}.              \tag{348}
$$
Indeed the layer charge is at most $G/4$, including $s=0$, and $s\le g$. Thus even with no closeness assumption on $A$, a projection with a hitting set of size $o(G)$ for just these short witnesses would exclude this branch. In the special case $s=0$ all roots are isolated in the directed graph, so the problem reduces exactly to hitting the pins and conflicts.

The missing input is an arithmetic construction of a cheap hitting set or a projection with too few short witnesses. The bound counts obstructions that a counterexample would require. It does not show that genuine optimizers cannot supply them.

#### BV.4 · Disjointness on actual progression sites

Keep a separate arc, pin or conflict for **each** progression giving that constraint. Ignore self-loops for paths. For a witness in BV.3 specify the actual progression for every arc and for its terminal pin or conflict. Use the union of these progression sites in $[N]$ as the new support. Ordinary progressions are placed at their even target sites. An arc $x\to m(w)$ charges its own progression through $x,w$, without adding the progression used to define the matching at $w$. This distinction is necessary because the matching will remain fixed.

For every set $D$ meeting all these short supports,
$$
 |D|+\left\lfloor\frac{s}{L+1}\right\rfloor\ge d_0-d.             \tag{349}
$$
**Proof.** Erase the constraints supplied by progressions meeting $D$, keeping all abstract variables for now. Keep the original matching pairs as extra constraints even if their supplying progressions have been erased. They add only self-loops to the directed graph. Thus no short witness survives, since a path can discard loops and each surviving nonloop arc and terminal has an untouched supplying progression. The layer proof gives a successful deletion of at most $\lfloor s/(L+1)\rfloor$ abstract vertices. The counting argument (345) now constructs a union of size at least $r-d+d_0-\lfloor s/(L+1)\rfloor$ obeying all remaining constraints. It need not yet be free. Remove the physical sites in $D$ from that union. Any progression still present would have supplied an unerased constraint and violated it. This leaves a free set and proves (349).

Each short witness charges at most $k(2L+1)$ physical sites. A maximal family disjoint on those sites therefore has at least
$$
 \frac{d_0-d-\lfloor s/(L+1)\rfloor}{k(2L+1)}                   \tag{350}
$$
members. With the choice of $L$ in (348) this again gives $\gg_k g/(\log\log N)^2$ witnesses, now disjoint on the actual supplying progressions across witnesses. This does not require those progressions to be mutually disjoint inside one witness. The matching labels used solely to route paths are not counted. Equation (349) permits a proposed repair to target old sites shared by many conflicts, including odd sites of $B$.

### BW. Leaving one site of each mixed progression unmatched

The directed paths in BV start at the sites left unmatched by one fixed matching. Allowing the matching to change gives a linear bound for disjoint terminal progressions. We can leave any one eligible site per selected progression unmatched simultaneously. For triples and four terms this also gives the original packing demand on **all** heights of BF.3 with the same avoidance property. Here the BF choice of modulus still uses its density hypothesis.

#### BW.1 · A discounted deletion cost

Use physical target coordinates. Let $A$ be a maximum free subset of the even sites of $[N]$, and $B$ a free subset of the odd sites. Choose any even set $C$ with $C\cup B$ free, and put
$$
 K=A\cap C,\quad X=A\setminus C,\quad W=C\setminus A,\qquad
 \Delta=|A|+|B|-r_k(N).
$$
Project each progression of $A\cup B\cup C$ meeting $W$ to a pair in $X\times W$ on that progression. Such an $X$ site exists by freeness of $C\cup B$. Call the resulting graph $H$. The ordinary even progressions already give a matching saturating $W$ by BV.1. The remaining progressions are exactly the mixed progressions of $A\cup B$, called terminals here. Each has at least one site in $X$.

For $Z\subseteq X$ let $\nu(X\setminus Z,W)$ denote the matching number on the indicated sides of $H$, and define
$$
 \rho(Z)=|Z|+\nu(X\setminus Z,W)-|W|
        =\min_{U\subseteq W}\{|Z\cup N_H(U)|-|U|\}.             \tag{351}
$$
The second formula follows by the bipartite cover theorem in BD.1. If $U$ is the set of uncovered $W$ vertices, the cover must take their remaining neighbors and can do so with no other vertices on the opposite side.

For any $P\subseteq K\cup B$, if $Z\cup P$ hits every terminal, then
$$
                         \Delta\le |P|+\rho(Z).                 \tag{352}
$$
Indeed remove $P$, $Z$ and a minimum vertex cover on the remaining graph. All progressions are broken, and the remaining size is $|A|+|B|-|P|-\rho(Z)$. In particular this test allows a set of removed $X$ sites to cost strictly less than its cardinality. The discount comes from inserting old $W$ sites.

The function $\rho$ is nondecreasing, vanishes at the empty set and increases by at most one per added site. It is submodular. To see this take minimizers $U,V$ for $Z,Z'$ in (351). The union of $Z\cup N_H(U)$ and $Z'\cup N_H(V)$ equals $(Z\cup Z')\cup N_H(U\cup V)$, and their intersection contains $(Z\cap Z')\cup N_H(U\cap V)$. Subtract $|U|+|V|$ and use (351). Hence for
$$
 \operatorname{cl}(Z)=\{x\in X:\rho(Z\cup\{x\})=\rho(Z)\}
$$
we have $\rho(\operatorname{cl}(Z))=\rho(Z)$, by adding its elements successively and using decreasing marginal gains. By (351), $\rho(T)=|T|$ exactly when a matching saturating $W$ can avoid $T$.

#### BW.2 · A greedy packing with arbitrary representatives

Start with no terminals selected and let $Z$ be the union of their $X$ sites. Add any terminal disjoint from the previously selected physical sites whose $X$ sites all lie outside $\operatorname{cl}(Z)$. Update $Z$ and continue to maximality. If $b$ terminals are chosen then
$$
                          kb\ge\Delta .                         \tag{353}
$$
Indeed at termination the selected sites outside $X$ together with $\operatorname{cl}(Z)$ cover all terminals. Equation (352) bounds their cost by at most $kb$. Moreover **every** choice of one $X$ site per selected terminal can be avoided by a matching saturating $W$. In selection order each chosen representative increases $\rho$ on the preceding representatives by one, since it increases $\rho$ even on the entire preceding union. Use (351). The matching may depend on the representatives.

For BV, in target coordinates, $\Delta=d_0-d$. Thus BS near equality forces at least $(1-o(1))G/(2k)$ disjoint terminal progressions with this property. For any specified representatives, choose the new matching and pin the corresponding representative of each selected terminal. These give length-zero witnesses for that matching. This statement does not upgrade (350) for a previously fixed matching. The projection graph here includes mixed pairs meeting $W$, and those can be used in the rematching.

For a version with shared source coordinates, group physical sites into classes of size at most two. Forbid specified classes $S$, and require a newly chosen terminal to use no class used by earlier choices. At termination pay for the forbidden and used classes, using closure on their $X$ sites. The same proof gives
$$
                   2|S|+2kb\ge\Delta .                         \tag{354}
$$
The representative conclusion is unchanged. This includes classes consisting of the two images of one source site. No count of multiplicities within one terminal is needed in (354).

#### BW.3 · Simultaneous demand on a prescribed family

Here is a finite selection lemma. Suppose each of $m$ heights has a list of $b$ site-disjoint supports of size at most $k$. Each pair of sites appears at at most $D$ heights. Put
$$
             d=\binom{k}{2}(D-1),\qquad D\ge1.
$$
Use integer $D$. One can replace $d$ throughout by any nonnegative integer upper bound on the degree in the graph below. For $0<\epsilon<1$, if
$$
          m(d+1)^2\exp\left(-\frac{2\epsilon^2 b}{(d+1)^4}\right)<1,
                                                                    \tag{355}
$$
one can retain at least $(1-\epsilon)b/(d+1)$ members of **every list** without repeating any pair anywhere.

Join members sharing a pair. The maximum degree is at most $d$ by disjointness within a list. Give each member an independent uniform priority in $(0,1)$ and keep local minima in closed neighborhoods. These are independent in the graph and each survives with probability at least $1/(d+1)$. For a fixed list color its members so that intersecting closed neighborhoods have different colors. At most $r=(d+1)^2$ colors suffice by greedy coloring, since all conflicting members are at distance at most two. Within each color the indicators are independent. For a nonempty color of size $l$, the probability its count falls below its expectation by at least $t$ is at most $\exp(-2t^2/l)$. Indeed the centered log moment generating function of a Bernoulli variable has value and derivative zero at zero and second derivative at most $1/4$, so exponential Markov with parameter $4t/l$ proves this bound for the lower tail.

Take $t=\epsilon\sqrt{bl}/((d+1)\sqrt r)$ for each nonempty color. Cauchy–Schwarz bounds the sum of these allowances by $\epsilon b/(d+1)$. The union bound over all lists and colors gives failure probability at most $mr\exp(-2\epsilon^2 b/((d+1)^2 r))$. This proves (355).

#### BW.4 · Application to the original pair demand for triples

In BF.3 let the maximum free source be $A_0$ of size $g$. Use $A=2A_0$ and $B=(2A_0+h)\cap[N]$ separately for each $h\in H_q$. One may choose **any** compatible $C$ and projection graph as above at each height. They can be different across heights. For example one may extend the empty even set greedily while preserving freeness with $B$. All choices are fixed before choosing the lists. With $\delta$ the halving loss lower bound in BF, clipping costs $o(\delta g)$, so $\Delta\ge(2-o(1))\delta g$ uniformly. Group the two images of each source into one class. Exclude the common deletion $S_q$ of (267), which is $o(\delta g)$. By (354) each height has at least $(1-o(1))\delta g/k$ source-disjoint terminals with the representative property. Their source entries are distinct by BF.2. Use equal list lengths by discarding extras.

The multiplicity bound is $D=k$ by (266), and $\log m=o(\delta g)$ by the digit estimate and BF.3. Therefore (355) holds for some $\epsilon=o(1)$ and gives at every height
$$
       (1-o(1))\frac{\delta g}{k(1+\binom{k}{2}(k-1))}           \tag{356}
$$
words per height, site-disjoint within each height and with no pair repeated anywhere. Every retained sublist inherits the representative property. For $k=3$ the denominator is $21$, strictly less than $48$. Thus all $m$ heights support the original demand $s=\lceil\delta g/48\rceil$ simultaneously. Even enlarging the common deletion to $\delta g/8$ before selection leaves $(7/8-o(1))\delta g/21$ words per height, still enough. The first selection is on the remaining terminals, while (352) uses the full graph and charges the excluded sites. This avoids assuming the filtered source is itself maximum.

This proves a necessary packing condition on the full BF family, under its density and gap hypotheses. In particular for triples it suffices to prove that for some choice of compatible sets and projections this strengthened simultaneous packing is impossible. For larger $k$ the constant in (356) need not reach the original demand. Neither a uniform obstruction to these packings nor the combined upper bound (259) is established.

#### BW.5 · Four terms and the parity of an extension

For $k=4$ the graph in BW.3 on the BF lists has maximum degree at most **11**, improving the generic 18. Consequently even with a common deletion of size $\delta g/8$ all the heights in BF.3 admit the original demand $\lceil\delta g/64\rceil$ simultaneously, with the representative property.

**Proof.** Fix one word with sites $a_0,a_1,a_2,a_3$ in order. For every integer index $i$ write $a_i$ for the unique remaining site in the corresponding residue of the extended modular progression, when present. This is well defined by BF injectivity. The height is odd, so positions two apart in any mixed word have opposite source parity. In particular the four sites split two and two by parity.

For each of the six pairs orient any other witnessing word from the first site of the pair to the second. At distance two there is at most one possible height by (275), and it requires opposite parity. This gives at most four incidences over the six pairs, including the original word at its two distance-two pairs. At distance three there is likewise at most one height per pair, giving six incidences including one original. At distance one there are two slots per pair, a preceding or a following extension to a triple. The modular step is determined by the oriented pair, so each slot determines at most one height by the absolute second difference. The original word occupies four slots across its three adjacent pairs, including both slots at its central pair. At another height each occupied slot accounts for at most one neighbor using that pair by disjointness within the height. So far the degree bound is $(4-2)+(6-1)+(12-4)=15$.

We can save four more slots in this count. Consider the following two possible right extensions.

* The pair $a_2,a_3$ occurs at distance one at another height and extends to the right. It cannot extend left as well, because the preceding site would be $a_1$, giving the original height. It therefore starts a word $a_2,a_3,a_4,a_5$. In particular $a_4$ has parity opposite to $a_2$, hence equal to $a_0$.
* The pair $a_0,a_2$ occurs at distance one and extends to the right. Its following site must be $a_4$, since the modular step is twice the original one. This requires $a_4$ opposite in parity to $a_0$.

Count at least two savings on the right. If the outside extension of $a_2,a_3$ occurs, it forbids both right extensions of $a_0,a_2$ and $a_1,a_3$, since also $a_5$ has the parity of $a_1$. If it is absent, that is one saving. For the second, consider the right slot of $a_0,a_2$. If absent it saves one. If used by a word also occupying its left slot, count that neighbor only on the left and save the right slot. Otherwise the word is $a_0,a_2,a_4,a_6$. Then $a_6$ has the parity of $a_0$, forbidding the right extension of $a_0,a_3$.

Reversal gives at least two left savings, counting a double-slot neighbor for $a_1,a_3$ only on the right in that argument. These conventions are compatible since the two distance-two pairs are different. The charged left and right slots are disjoint, so the degree is at most $15-4=11$. The proof only uses uniqueness over the extended residues, even if some farther residues coincide.

By (354) we have $b\ge(7/8-o(1))\delta g/4$ after the stated common deletion. With $d=11$, (355) retains $(1-o(1))b/12$ per height. Since $(7/8)/(4\cdot12)=7/384>1/64$, there is strict slack for rounding. This still requires the BF density and rank gap hypotheses.

#### BW.6 · Consequence for the combined cost

For $k=3,4$ retain exactly $s$ words per height. On any subset $J$ of the heights a global pair can pay for at most one retained word, and a local site can pay for at most one retained word at its height. Hence $B(J)\ge s|J|$. Paying the cap elsewhere gives $U_s=ms$ by (260), using the empty $J$ for the reverse bound. This recovers the conditional equality of BF.4 by exhibiting a packing on the full family. What is new is the simultaneous choice of the words and the freedom to specify representatives after the selection. A proof of (259) still needs an upper bound independent of the assumed gap.

### BX. Insertion obstructions for a genuine price optimizer

#### BX.1 · Two budgets for the same omissions

Use an optimizer $Y$ of $F_N(z)$ in BS.1 with $0<z<1/2$. Label its $p$ disjoint progressions by their site sets $E$. Write $d=r_k(N)-(|Y|-p)$. Fix any external sites $T\subseteq[N]\setminus Y$. Call every progression of $Y\cup T$ meeting $T$ a blocker. An omission chooses at most one site from each label, and none of the unlabelled sites. Say a blocker is hit if it contains an omitted site.

If $t$ omissions hit all blockers, then
$$
                        |T|\le\min(zt,d).                       \tag{357}
$$
Indeed deleting these sites and inserting $T$ leaves exactly $p-t$ progressions. At price $1-z$ per progression the score gain is $|T|-zt$, hence nonpositive. Completing the omissions to one per label leaves a free set of size $|Y|-p+|T|$, giving the second bound. More generally, if all remaining blockers can be hit by $a$ additional sites anywhere, including in $T$, the same proof gives $|T|\le a+\min(zt,d)$. Extra deletions cost at most one each in score and can only help freeness. For a single new site with fewer than $1/z$ blockers the omissions cannot succeed, since a minimal successful choice uses at most one omission per blocker.

#### BX.2 · A necessary incidence pattern

A **core** here means an inclusion-minimal family of blockers impossible to hit by omissions. The choice of one site per label is shared across the whole family. For each core $\mathcal F$ let $\mathcal L$ consist of the labels it touches. Every active label meets the blockers of the core in at least two distinct sites. More precisely no site of the label belongs to every blocker incident with that label. Otherwise satisfy the proper subfamily avoiding the label, then use that site on the label.

For every nonempty $\mathcal D\subseteq\mathcal L$ we have
$$
   |\{F\in\mathcal F:\exists E\in\mathcal D,\ F\cap E\ne\varnothing\}|
                 \ge |\mathcal D|+1.                            \tag{358}
$$
Suppose otherwise and take a minimal violating nonempty $\mathcal D$. Write $M$ for its neighboring blockers, so $|M|\le|\mathcal D|$. They can be matched into $\mathcal D$. Indeed if a nonempty $J\subseteq M$ has fewer than $|J|$ neighbors there, removing those neighbors leaves a nonempty proper subset of $\mathcal D$ touching at most $|M|-|J|$ blockers, contradicting minimality. Satisfy the proper subfamily outside $M$ first. It uses no label in $\mathcal D$. For each blocker of $M$ omit a site in its matched intersection. This contradicts impossibility. In particular $|\mathcal F|>|\mathcal L|$, also true for the singleton core touching no label. The incidence condition alone need not imply impossibility.

#### BX.3 · Counting the distinct external supports

For a fixed candidate pool $X\subseteq[N]\setminus Y$ form all cores using $T=X$. For each take its external support $X\cap\bigcup_{F\in\mathcal F}F$. Retain only distinct inclusion-minimal supports, forming a family $\mathcal H$. A subset of $X$ avoids containing any member of $\mathcal H$ exactly when omissions can hit all its blockers. Indeed its blocker list consists precisely of blockers whose external parts it contains, and any infeasible finite list has a minimal infeasible sublist. Thus the independence number is at most $d$. Even a hitting set for all cores on the full physical sites, allowing old sites, costs at least $|X|-d$ sites. After discarding blockers hit by such a set the remaining list is feasible, so use the extra-deletion form of (357).

Write $X'$ for the sites of $X$ outside all singleton supports and let $u=|X'|$. For $0\le\theta\le1$,
$$
 \sum_{H\in\mathcal H,\ |H|\ge2}\theta^{|H|}
                       \ge \theta u-d .                         \tag{359}
$$
Choose each site of $X'$ independently with probability $\theta$. Delete one site per contained support, allowing repeated payments. The remainder is independent. Taking expectations gives (359), since all nonsingleton minimal supports lie in $X'$. If $u>0$ and $d=0$, the independence bound already gives a contradiction. For $u\ge2d>0$ take $\theta=2d/u$. There must then be at least $u^2/(4d)$ distinct nonsingleton supports. If all have size at least $j\ge2$, the bound improves to $d(u/(2d))^j$.

#### BX.4 · Which obstructions must use a mixed progression?

In BU.3 take $X$ in physical coordinates to be the new even sites of the proposed maximum. It is free. The old labels here include the crossing edges before any payments. Under BS near equality, $|X|=s+d_0\ge(1/2-o(1))G$ and $d=o(G)$. Thus either $u=o(G)$ or along a subsequence with $u\gg G$ the number of distinct nonsingleton supports divided by $u$ tends to infinity. Recounting many cores on one external pair cannot supply that growth.

If $s=0$, every core uses a mixed blocker. In fact $K=A\cap Y_0$ in source coordinates has size $|Y_0|-p_0$ and is free, so its complement in $Y_0$ consists of exactly one omission per internal even label. These omissions hit all ordinary even blockers simultaneously since the new row is $A$. No ordinary odd blocker meets $X$.

For general $s$ complete $K$ to $C$ as in BV.1. The $s$ sites of $W=C\setminus K$ hit every core consisting only of ordinary blockers, in the sense of meeting its union. Otherwise the omissions defining $C$ would hit all its blockers because $K\cup X$ in common coordinates is free. Consequently **any physical hitting set for the unions of cores containing a mixed blocker has size at least**
$$
                          |X|-d-s=d_0-d.                        \tag{360}
$$
This follows by adjoining $W$ and applying BX.3. It requires no small-overlap assumption. The cores here use the original label incidences and do not require choosing a matching or projection. Hitting all mixed blockers is sufficient but may overpay. A cheap hitting set for these mixed cores would rule out this branch. No such uniform upper bound is proved, and the larger-loss branch of BS and (259) remain unresolved.

### BY. Splitting the new sites by parity

The obstruction in BX can involve arbitrarily many blockers in the abstract omission problem. Here we fix the odd choices separately for two tests. This gives witnesses of at most **two** progressions even when the overlap loss $s$ is large. For triples and four terms every two-progression witness needs an ordinary progression. For longer words one can instead identify an old site of specified parity or a progression inside a single residue class modulo four.

#### BY.1 · Two simultaneous tests

Use physical coordinates in $[N]$, with $r=r_k(N)$. Take free even sets $A,C$ and odd sets $B_0,B_1$ such that $C\cup B_i$ is free. Write
$$
 K=A\cap C,\quad X=A\setminus C,\quad W=C\setminus A,\qquad
 d_i'=r-|C|-|B_i|,\quad J=|A|-|C|-d_0'-d_1'.
$$
Color an even site $2a$ by $a\bmod 2$, and use subscripts for the two color classes of $X,W,K$. Test $i$ starts with $U_i=C\cup B_i\cup X_i$. Tag each of its sites by $i$, so a common physical site can be deleted in just one test. Every progression in $U_i$ meets $X_i$. Call one missing $W$ a terminal. It must be mixed since the even part outside $W$ lies in $A$.

On each nonterminal progression mark **one** of its $W$ sites arbitrarily. Form a family of tagged sets as follows.

* Include each terminal.
* Include the union of any two progressions from different tests marking the same physical site. Keep both tags even at their common site.

Let $D_i\subseteq W$ be the sites marked in test $i$, $I=W\setminus(D_0\cup D_1)$, and let $\tau$ denote minimum hitting size. Then for the resulting family $\mathcal F$,
$$
             \tau(\mathcal F)\ \ge\ J+|I|.                     \tag{361}
$$
Indeed, delete a tagged cover. All surviving progressions have marks, and no mark is now used in both tests. Delete the remaining marks where used, costing at most $|W|-|I|$ across both tests. The two remaining sets are free. The original total size was $2r-d_0'-d_1'+|X|=2r+J+|W|$. Comparison with $2r$ proves (361). The marking can be chosen after seeing both odd sets.

Consequently a maximal disjoint tagged family contains at least $(J+|I|)/(2k)$ witnesses, since its union hits the rest. If disjointness is required on physical sites, collapsing tags gives hitting size at least $(J+|I|)/2$ by lifting both copies of each paid site. Each collapsed witness has at most $2k-1$ sites. Hence there are at least
$$
                 \frac{J+|I|}{2(2k-1)}                          \tag{362}
$$
physically disjoint witnesses. Neither this bound nor (361) divides by a path length.

Let $a_i$ be the minimum cost to hit the terminals in test $i$. Paying for their covers and one tagged copy of each doubly used mark gives
$$
           a_0+a_1+|D_0\cap D_1|\ge J+|I|.                     \tag{363}
$$
In particular counting a mark once in each test overstates its net cost if other sites of $W$ have no mark. One can also use (361) directly to pay for many pairs with a single site away from their marks.

#### BY.2 · The arithmetic of the shared mark

In a mixed progression the step is odd. Consecutive even entries have opposite colors because their physical difference is twice that step. For $k=3,4$ a mixed progression containing a marked $w$ and a new site has exactly two even entries. Thus $w$ has color $1-i$ in test $i$. Two mixed progressions in different tests cannot mark the same $w$. More precisely at a shared mark of color $i$, the progression in test $i$ must be ordinary and contains both a new site and an old optional site of color $i$.

There is a useful one-progression test for every $k$. Delete $W_{1-i}$ in test $i$ at the outset. Together these deletions cost exactly $|W|$. Write $\mathcal R_i$ for the progressions remaining in
$$
                      K\cup W_i\cup X_i\cup B_i.
$$
Then
$$
                \tau(\mathcal R_0)+\tau(\mathcal R_1)\ge J.      \tag{364}
$$
This follows from the same size comparison, with the two covers chosen independently. For each color let $P_i$ be the set of sites of $K_{1-i}$ used by members of $\mathcal R_i$, let $\mathcal E_i$ consist of its ordinary progressions contained in the residue $2i\bmod 4$, and let $T_i$ consist of new sites that are centers of triples with both endpoints in $B_i$ when $k=3$, empty otherwise. We have
$$
          J\le\sum_{i=0}^1\bigl(|P_i|+\tau(\mathcal E_i)+|T_i|\bigr).
                                                                    \tag{365}
$$
In fact an ordinary progression in $\mathcal R_i$ avoiding $P_i$ has all entries of color $i$, and it must meet both $X_i$ and $W_i$ by freeness of $C$ and $A$. A mixed one avoiding $P_i$ can have only one even entry, which must be new. This is precisely the triple case counted by $T_i$. In (365) one may replace $|P_i|$ by the cost of any cover of the progressions meeting $P_i$. In particular opposite-color sites need only be paid where they actually participate.

#### BY.3 · The optimizer scale

Use the even completion $C$ of BV.1 with $A$ a genuine maximum on the even row. In each odd test pay one odd site per original crossing and choose one omission per internal odd label. The choices can differ between tests. The old unions are free and have size $r-d$ in the notation of BU, since the original edges are disjoint. Thus $d_i'=d$, $|A|-|C|=d_0$, and
$$
                   J=d_0-2d=(1/2+o(1))G                         \tag{366}
$$
in BS near equality. For $N$ odd use the longer parity row for $A$, renaming the coordinates by translation of the origin if needed. Equivalently take coordinates $0,\ldots,N-1$ throughout, so even sites have length $\lceil N/2\rceil$.

For example, if the two terminal costs sum to $o(G)$, (363) forces at least $(1/2-o(1))G+|I|$ shared marks for **every** marking. For $k=3,4$ each must have an ordinary witness in its own color test. More strongly, removing the terminal covers from the tagged problem leaves hitting cost at least $J+|I|-a_0-a_1$ for the pairs avoiding those covers, so the disjointness argument of (362) still applies with that numerator. Two ordinary progressions may form a pair. Thus this test cannot by itself certify that many mixed progressions occur among the pairs.

A small cover in (361) or (364) for one choice of rows would contradict near equality. The bounds are conditional necessities. They do not supply that cover, exclude larger halving losses, or establish (259) for identical copies.

#### BY.4 · Free choice of colors and odd cycles

Now take $B_0=B_1=B$. Keep $K\cup B$ in both tests and allow each optional site of $V=X\cup W$ to appear in either test or be discarded. The total size before discards is $2r+J$. For every progression in $A\cup C\cup B$ project as follows, keeping the whole progression as a label.

* An ordinary progression gives an $X,W$ pair.
* A mixed progression with only one optional site gives a compulsory deletion of that site, called a pin.
* Any other mixed progression gives any two of its optional sites.

Every progression has an $X$ site. Ordinary ones also have a $W$ site. There are no ordinary odd progressions. For a projection let $P$ denote its pinned sites and $\Gamma$ its graph of pairs. Write $\operatorname{oct}$ for the fewest vertices to delete to leave a bipartite graph. Then
$$
 J\le \min_\pi \bigl(|P|+\operatorname{oct}(\Gamma-P)\bigr)
    =\text{minimum optional discards permitting two free tests}. \tag{367}
$$
Indeed after these graph deletions color the remaining graph properly and put each site in the test of its color. Every progression loses a site or has two colors, proving feasibility and the lower bound by the rank comparison. Conversely a feasible assignment allows projecting to a discarded optional site whenever there is one, and otherwise to a pair of different colors. For an ordinary progression with both colors some cross pair between $X$ and $W$ has different colors, since the full bipartite graph on its two nonempty parts is connected. Thus the stipulated restriction on ordinary pairs preserves exactness.

For $k=3,4$ every mixed pair consists of even sites of opposite source parity. In a labelled odd cycle there are an odd number of edges within $X$, since there are no $W,W$ edges and the number of transitions between parts is even. Each such edge is a mixed terminal. There are also an odd number of edges joining equal source parities since the number of parity changes is even. Each such edge is ordinary. Thus **every odd cycle uses both a mixed terminal and an ordinary progression containing an equal-parity $X,W$ pair**. At a triple pin the new site can be a center between two odd endpoints. Otherwise for these two lengths a pin requires an even site of $K$ of opposite source parity. For general $k$ the same cycle restrictions hold for a sufficient projection rule that uses a mixed pair from $X$ to an opposite-color optional site whenever possible, and otherwise pins a new site. These extra pins only give an upper test for the discard cost. If there are at least two even entries and no such pair then an even neighbor of the chosen new site in the even subsequence belongs to $K$.

#### BY.5 · Short cycles with physical disjointness

For any of the sufficient rules above give optional sites weight one and common sites of $K\cup B$ weight two. Let $L$ hit the full labels of the pins and the unions of full labels of all simple odd cycles of length at most $2R+1$, $R\ge1$. With $m=|V|\ge1$,
$$
     J\le |L\cap V|+2|L\cap(K\cup B)|+m(m^{1/R}-1).              \tag{368}
$$
Delete the paid sites wherever used and discard every constraint whose label is hit. This leaves no pins or short odd cycles. Apply the ball argument of M.1 to the remaining optional graph. Each radius-$R$ ball is bipartite by the breadth-first tree test. A layer among the first $R$ has size at most $m^{1/R}-1$ times the preceding ball by multiplying the growth ratios. Keep that ball, discard the layer, and repeat in the remaining graph. This separates the retained balls at the cost of the last term. A proper coloring now supplies the two free tests as before. If all odd cycles are hit, the last term can be omitted.

In particular for $J>0$ take $R=\max(1,\lceil\log m/\log(1+J/(4m))\rceil)$. If some set of weight at most $J/4$ hits all pin labels, then there are at least
$$
                     J/(4k(2R+1))                               \tag{369}
$$
short odd cycles disjoint on **all** physical sites and avoiding that set. Indeed add the full unions from a maximal such family to the pin cover in (368). Each costs at most $2k(2R+1)$, and the layer term is at most $J/4$. In BS near equality $m\le2g$, so $R=O((1+g/G)\log(2g))$. The pin alternative matters even if the pair graph has no edges. A proof that both the pins and the cycles admit sufficiently cheap covers for a suitable choice of rows is still missing.

### BZ. Paying for conflicts between two rows in (259)

Here the rows are mixed words on the source interval, as in BM. The two tests of BY suggest asking which omissions are incompatible. For the directed switches of BM, **pairs suffice** once we specify a site whose omission would dispose of each row. We can leave the choice between local sites, shared pairs and entire heights until after forming the conflicts. This section uses the original combined cost on genuine maxima.

#### BZ.1 · A weighted cover on the actual resources

Take two maximum free sets $A,B$ of $[n]$. Use $C,L,R$, an ordinary projection and matched pairs $(l_i,r_i)$ from BM.1. The implication digraph has $j\to i$ for each projected edge $l_i r_j$. Write $j\leadsto i$ for reachability, including a path of length zero. Keeping $r_j$ forces keeping $r_i$ along this relation. The feasible selections keep $C$ and either $l_i$ or $r_i$ at each index.

Use fixed heights, clipping and preliminary deletions so the rows of any selection are exactly those potential rows of $A\cup B$ all of whose sites it keeps. Preliminary deletions filter words and do not change the underlying maximum. For a row $e=(h,T)$ with source support $T$, put
$$
 \mathcal P_e=\{\mathrm{cap}(h)\}\cup\{\mathrm{site}(h,x):x\in T\}
       \cup\{\mathrm{pair}(x,y):\{x,y\}\subseteq T,\ x\ne y\}.
$$
Pairs are unordered. The cap costs $s$ and the other resources cost one. Paying a resource once covers every row it serves. This is exactly (260) on the selected rows.

For each potential row choose one witness $w_e\in T\setminus C$ if possible, otherwise write $w_e=*$, independently of any payment choice. Require a payment from each of the following sets, allowing one payment to meet several conditions.
$$
 \begin{array}{ll}
   \mathcal P_e & (w_e=*),\\
   \mathcal P_e\cup\mathcal P_f &
       (w_e=l_j,\ w_f=r_i,\ j\leadsto i).
 \end{array}                                                     \tag{370}
$$
Let $Q$ be the minimum total weight hitting these sets. Then
$$
 \min_{Y\ {\rm maximum},\ C\subseteq Y\subseteq A\cup B} U_s(Y)
                =\min_{\pi,M,w} Q(\pi,M,w),                      \tag{371}
$$
where the right side varies the ordinary projection, perfect matching and witnesses. For fixed data $Q$ is an upper bound on the left side.

**Proof.** A row is unpaid if none of its resources was chosen. To kill an unpaid row witnessed by $l_j$ we must select $r_j$ to omit that witness. A witness $r_i$ instead asks us to keep $l_i$. Take the forward closure of all indices requested on the right by unpaid left witnesses. Choose the right member exactly on this closure. No unpaid right witness has its index in the closure by (370), and no starred row is unpaid. This selection respects every implication and is therefore maximum by BM.1. All unpaid rows disappear. Conversely, any switch omitting the specified witnesses on all unpaid rows must respect (370) by reachability. This proves exactness for the specified witness requirements.

For unrestricted equality take a minimizing $Y$ on the left. Project each ordinary progression to an opposing pair including an omitted site as in BM.1. A perfect matching exists and $Y$ picks exactly one endpoint per matched edge. Take optimal payments on $Y$. In every unpaid potential row choose an omitted witness, possible because that row is absent. Arbitrary choices suffice in the paid rows. The resulting payments meet (370), proving (371). An incompatible pair is a constraint on the chosen witnesses. It need not force one of the actual words to survive under every switch.

As a result one can test (259) by exhibiting payments meeting (370) of total weight below $ms\theta$ with $\theta$ as in BE.1, using a valid multiplicity estimate for the resulting source. There is no requirement to assign each row a paying group first. Conversely a fractional packing of conditions, with each resource loaded by at most its weight, lower bounds $Q$ by summing the cover constraints. A lower bound for one witness choice alone does not lower bound (371).

#### BZ.2 · Disjoint conflicts at one height for every choice

At height $h$ retain just the conditions involving rows of that height alone. Represent each by the union of its one or two source supports, of size at most $2k$. Suppose every feasible switch needs at least $b_h$ local sites to hit all its actual surviving rows there. Then **every** choice of witnesses gives a family of at least
$$
                             b_h/(2k)                            \tag{372}
$$
site-disjoint conditions at $h$. Indeed a site cover of these unions pays (370) for the single height without using caps or pairs. The forward closure proof supplies a genuine switch with local cost at most the cover size. Now take the union of a maximal disjoint family. This reasoning does not require that the separately constructed switches agree across heights.

If $a_h$ of the selected conditions are stars and $c_h$ are pairs, the same argument gives $k a_h+2k c_h\ge b_h$. In particular, if the rows entirely in $C$ admit a cover of size $z_h$, first pay that cover and discard the rows it hits. The remaining incompatible pairs alone have a disjoint subfamily of size at least $(b_h-z_h)/(2k)$. A conflict can use a long chain of ordinary implications. Disjointness in (372) applies to the mixed supports, not to those chains.

Assume each source pair occurs in actual potential words at at most $D$ heights. In the lists of (372) a global pair resource can occur in at most one condition per height. It occurs only when both its sites belong to **the same constituent word**. A pair straddling the two words is not a payment option merely because it lies in their union. With $t_h$ selected conditions at height $h$, put weight $\min(1/D,s/t_h)$ on each, skipping empty lists. All local, pair and cap capacities hold. Thus for every fixed choice,
$$
                  Q\ge\sum_h\min(s,t_h/D)
                     \ge\sum_h\min(s,b_h/(2kD)).                 \tag{373}
$$
This is an explicit fractional certificate using only same-height conflicts. Its numerical lower bound can be weaker than (268). Its purpose is to locate necessary incompatibilities among proposed optimizer switches.

#### BZ.3 · Original demand on a common modulus

In BF.3 fix any two genuine maxima **before** choosing $q$. Apply the separation count (265) to their union, of size at most $2g$. The count sums over pairs, so at most a constant factor is lost in (267). With its density hypothesis choose $q$ and a common deletion of $o(\delta g)$ making the whole remaining union injective modulo $q$. All words of all switches inherit (266) and (276), giving $D=D_k$. With the B1 gap, clipping and deletion cost $o(\delta g)$ uniformly by the same two-copy comparison as in BF.4, since every switch is maximum. Thus $b_h=(1-o(1))\delta g$ is available at every height.

For $D_k<8$, (373) gives
$$
                Q=ms,\qquad s=\lceil\delta g/(16k)\rceil          \tag{374}
$$
for every projection, matching and witness assignment, witnessed by the fractional packing above. Indeed $t_h/D_k\ge(1-o(1))\delta g/(2kD_k)>s$ eventually, and buying all caps gives the reverse bound. This includes $3\le k\le13$ and $15\le k\le17$ by (276). The strict slack matters at the ceiling. The statement concerns this particular packing construction. The conditional integral equality for all fixed $k$ already follows from BF.4 on the common modulus. No claim is made about one modulus working simultaneously for every choice of the two initial parents.

#### BZ.4 · Checking a strict switch

For BM.3 match $4$ with $5$ and $16$ with $8$. Omitting $4$ forces $5$ only, whereas omitting $16$ forces both $8$ and $5$. Pay the cap of two at height 3. On heights 9 and 15 choose a witness outside $Y=C\cup\{5,16\}$ whenever possible, otherwise any available witness. The 65 conditions counted with repetitions are met by site 5 at height 9, site 1 at height 15 and global pair $\{6,13\}$. In fact any row missing all three payments is absent on $Y$, so the omitted witnesses are consistent. The exact check gives cost three on those two heights, hence five overall against six on both parents. This is the finite demand of BM.3.

To apply the upper test asymptotically one needs a low-cost cover of the unions in (370) for **some** data, independently of the B1 lower bounds. The reduction and the example do not prove such a cover or exclude all exceptional lengths.

#### BZ.5 · A test with no fixed projection

There is a matching-independent interpretation of (370) for a fixed ordinary graph. A left witness $l$ and a right witness $r$ conflict precisely when deleting the two vertices leaves a perfect matching on the remaining graph. Indeed if the remaining graph has such a matching it has no independent set of the required size $|L|$. Otherwise its maximum matching has size at most $|L|-2$. By the bipartite cover theorem its $2|L|-2$ vertices contain an independent set of size at least $|L|$. Adjoining $C$ gives a genuine maximum omitting both witnesses and respecting the projection. By the closure proof this is equivalent to absence of the reachability conflict. The empty graph has a perfect matching of size zero.

Now dispense with the projection entirely. Let $\mathcal Y$ be the maxima in (371) and let $\mathcal T$ consist of the inclusion-minimal subsets of $L\cup R$ meeting every $Y\in\mathcal Y$. Fix witnesses as before. Retain the starred conditions, but replace the pair conditions by
$$
              \bigcup_{x\in T}\mathcal P_{e_x}
          \qquad(T\in\mathcal T,\quad w_{e_x}=x\text{ for each }x\in T).
                                                                    \tag{375}
$$
Use every such choice of rows. If any $x$ has no such row, this $T$ contributes no condition. The minimum cost over witnesses and payments is again the left side of (371). Indeed the witnesses of unpaid rows must be simultaneously omissible. Their set fails this precisely when it contains a member of $\mathcal T$, which is exactly what an unpaid condition in (375) detects. For the reverse direction choose omitted witnesses on all unpaid rows of an optimal outcome as before. If $\mathcal Y$ has just one member there are only starred conditions. More generally each $T$ has size at most $|L|+1$, since every maximum in this family omits exactly $|L|$ sites of the union.

**Why genuine pairwise tests alone fail.** For triples in zero-based coordinates at $n=7$, take
$$
 A=\{0,1,3,4\},\qquad B=\{0,1,5,6\}.
$$
The rank is four. Indeed five sites would require three even and two odd sites, since the odd row is a triple. The only free even triples are $\{0,2,6\}$ and $\{0,4,6\}$. Their odd midpoints exclude respectively $\{1,3\}$ and $\{3,5\}$, leaving at most one odd choice. Among the six choices of two extra sites with $C=\{0,1\}$, the feasible pairs are exactly
$$
                   \{3,4\},\ \{4,5\},\ \{4,6\},\ \{5,6\}.
$$
The other pairs contain 3 with 5 or 6, completing $(1,3,5)$ or $(0,3,6)$. Thus $\{3,5,6\}$ is a minimal obstruction. Each two of these sites can be omitted, yet all three cannot. These demands occur even on the sublist of mixed rows with $(h,T)$ equal to $(1,\{0,1,3\})$, $(3,\{0,1,5\})$, $(7,\{0,1,6\})$. Target triples in $[0,13]$ are respectively $(0,3,6)$, $(0,5,10)$ and $(2,7,12)$. Each row has only one possible witness outside $C$. The sublist requires one payment where a test using only genuine pairwise obstructions would charge zero. This example concerns the sublist, not the full cost of these heights. Equation (370) avoids the problem by requiring one common ordinary projection before testing pairs.

### CA. Switching a single maximum by translation

BZ starts with two genuine maxima. Here one maximum suffices. Sites near the boundary can stay fixed even if their translates leave the interval. We first retain all ordinary constraints to get an upper test for (259). We then remove the fixed sites altogether to obtain a stronger necessary path condition under the rank gap. The two versions use different budgets.

#### CA.1 · A finite test retaining the exact rank

Let $A$ be maximum of size $g$ in $[n]$. Fix $t>0$ and $V\subseteq A$ with $V+t\subseteq[n]\setminus A$. Write $F=A\setminus V$. A choice $S\subseteq V$ gives
$$
                  Y(S)=(A\setminus S)\cup(S+t).                \tag{376}
$$
This always has size $g$. In the potential source $A\cup(V+t)$ every ordinary progression uses both a shifted and an old site, since each part is free. Project it to a shifted site $x+t$ and an old site $y$. Require $x\to y$ if $y\in V$, and forbid $x$ if $y\in F$. An arrow means membership of $x$ in $S$ implies membership of $y$. A closed choice avoiding the forbidden indices makes (376) a genuine maximum. Conversely for every free choice one can project using a missing site on each progression, pairing it with any site of the opposite type. This includes $S=\varnothing$, which satisfies every projection.

Filter out $F$ from the mixed rows only. Use the clipped potential rows on $V\cup(V+t)$ at all heights of interest, with the resources of BZ.1. Choose one site per row as witness. An old witness $x$ demands $x\in S$ to dispose of the row, and a shifted witness $y+t$ demands $y\notin S$. Use reflexive reachability. Require payment

* on each row whose old witness reaches a forbidden index,
* on at least one of each two rows whose old witness reaches the index of the other's shifted witness.

With $Q_t$ the least cost of those payments for the chosen data,
$$
 \min_{\substack{S\subseteq V\\Y(S)\ {\rm free}}}
       U_s(Y(S)\setminus F)=\min_{\pi,w} Q_t .                 \tag{377}
$$
Indeed take the closure of all unpaid old demands. The two requirements keep it away from the forbidden indices and the unpaid shifted demands. Conversely project for an optimal switch as above, choosing a missing site on each unpaid row. This proves both inequalities, including when the directed graph has loops. As in (370) a global pair must occur within a single row.

For a common modulus $q$ from BF.3 take $V$ from $A\setminus S_q$, cutting off the last $t$ sites of the interval, and let $t$ be a positive multiple of $q$. **Also freeze any $x$ with $x+t\in A$**. This last precaution costs nothing because both ends of such a pair were in $S_q$ by BF.1. The switched sites have exactly the original distinct residues. For $t\le 4n/(\log\log N)^{1+\zeta}$, the boundary costs $o(\delta g)$ by AZ.4, absorbing the factor four by reducing $\zeta$. Thus $|F|=o(\delta g)$ under the BF hypotheses and the multiplicity bound applies to every filtered outcome, even though it need not apply to the entire union. A strict certificate in (377) below $ms\theta$ gives (259) with this common deletion. For the unfiltered cost one may add at most $m|F|$ by paying those sites locally. In (377) use the **same** $t$ at all heights.

#### CA.2 · A path condition surviving removal of the boundary

For one height $h$ discard $F$ entirely, including from the ordinary constraints. Use the same projections on $V\cup(V+t)$, with no forbidden indices. Make a directed network on $V$ with two extra vertices $\sigma,\omega$. Keep the ordinary arrows. For each potential mixed row add $\sigma\to x$ for an old witness $x$, or $y\to\omega$ for a shifted witness $y+t$. Keep the supplying progressions on all arcs. Let $\lambda$ be the minimum number of indices separating $\sigma$ from $\omega$. If $b$ bounds the number of clipped target sites for any switched subset, then
$$
               \lambda\ge |V|-(r_k(N)+b)/2 .                    \tag{378}
$$
Indeed delete a separating set of indices, removing both options at each. On surviving indices choose the shifted option exactly where reachable from $\sigma$. Any progression involving a deleted index is absent, and every other ordinary arrow or mixed demand is respected. The chosen source is free and its two target copies have no mixed progression. Their size after clipping is at least $2(|V|-\lambda)-b$, proving (378). The source need no longer be maximum. This lower bound does not assume closure persists after restoring $F$.

There are $\lambda$ paths disjoint in their indices. To see this, split each index into an input and an output with unit capacity between them, and give other arcs capacity $|V|+1$. The minimum cut uses only split arcs since deleting every index suffices. Augment along residual paths by integral units until none remain. The reachable cut then has the flow value, and removing cycles and extracting unit paths gives the assertion. The disjointness concerns chosen indices along paths, not every site in the supplying progressions.

#### CA.3 · Three possible absolute second differences

At each $h\in H_q$ now use $t=4h$ in its own network. Use one common $V$ by cutting off the maximum translation and the further suffix needed for the odd copy, so $b=0$. More precisely use zero-based coordinates and keep only $x$ with $2(x+4h_{\max})+h_{\max}<N$, where $h_{\max}=\max H_q$. This still costs $o(\delta g)$ by the preceding boundary estimate. The rank gap gives $\lambda\ge(1-o(1))\delta g$ uniformly, or $(7/8-o(1))\delta g$ after a further common deletion of at most $\delta g/8$.

Consider the trial choice that shifts exactly the odd indices. Call an option active if the trial chooses it. On an ordinary progression project through an inactive site whenever available, and on a mixed row choose an inactive witness whenever possible. A path must leave the set consisting of $\sigma$ and the odd indices. On a leaving ordinary arc the shifted tail and old head are both active. On a leaving initial or final arc the witness is active. Thus the entire supplying progression uses active options. Mark one such arc and an incident path index $x$ in that progression.

Write $u_j$ for the original indices of the active word in progression order, $e_j=u_j\bmod2$ and $v_j=u_j+4he_j$. Each word has distinct original indices. For ordinary words this follows from activity and distinct entries. For mixed words $v_j$ form a modular progression modulo $q$ by the target equation. A zero step would make all $u_j$ equal by injectivity, impossible for a mixed progression of length at least three using only two target copies of one site. Nonzero step gives distinct residues since all positive index distances below $k$ are units.

Write $\Delta^2 u_j=u_j-2u_{j+1}+u_{j+2}$. For every consecutive triple of the marked word,
$$
 |\Delta^2 u_j|=
 \begin{cases}
  8h&\text{ordinary},\\
  3h\text{ or }5h&\text{mixed}.
 \end{cases}                                                    \tag{379}
$$
An ordinary progression of $v_j$ cannot have even step since then all $e_j$ would coincide and the $u_j$ would form a progression in $A$. Hence $\Delta^2 e_j=\pm2$. For mixed progressions $\Delta^2 v_j=\pm h$ by alternating the two target copies. Since $h$ is odd, $e_j$ and $e_{j+2}$ differ, giving $\Delta^2 e_j=\pm1$. Subtraction of $4h\Delta^2 e_j$ proves (379). In particular constant translates of original mixed words cannot supply a marked crossing.

#### CA.4 · Marking distinct pairs at every prescribed height

Take a consecutive triple containing the marked path index on each path. Offer either pair joining that index to one of the other two sites. At each height a given pair is offered by at most two paths since marked indices are distinct. Every path offers two different pairs. Counting incidences gives Hall's condition for distinct representatives, so choose a different pair for each path at that height.

A given pair can be used at **at most nine heights**. Orient its triple so the first member of the ordered pair precedes the second. If adjacent, there are just two possible third residues extending the pair. If at distance two, the midpoint residue is unique since $q$ is odd. Each residue fixes the actual third site in $V$. In each of these three positions the absolute second difference is fixed, giving at most three heights by (379).

Truncate to equal list sizes $b_*$, the smallest path count. Join paths at different heights with the same chosen pair. The maximum degree is eight. Applying (355) to these lists of marked pairs gives at least
$$
                   (1-o(1))b_*/9                               \tag{380}
$$
paths per height with no marked pair repeated anywhere. Here only distinctness of the pairs within each list is needed in the degree calculation. The priority and concentration proof of (355) uses just that degree bound and $\log m=o(b_*)$. Equivalently select one uniformly random path independently within each class of equal pairs. At a fixed height the indicators are independent with means at least $1/9$, so the Bernoulli estimate of BW.3 and a union bound give (380).

Even with the further deletion, $(7/8)/9>1/(16k)$, leaving room for rounding at the original demand for every fixed $k\ge3$. These are paths with distinct **marked** pairs. They need not have disjoint full labels, and their marked triples may be ordinary. This does not give the original mixed-word packing at every height or the strict upper estimate in (259). An upper bound on the separators below (378) for even one translated instance would contradict the gap. A direct test on genuine maxima instead uses (377), retaining the boundary constraints.

#### CA.5 · A switch without preliminary deletions

To keep $F$ in the mixed rows too, use witnesses only outside $F$ and require payment on every row contained in $F$. The proof of (377) now gives the exact minimum of $U_s(Y(S))$ itself. In particular frozen sites need not be charged indiscriminately.

For triples in zero-based coordinates use $n=12$, $N=24$, $H=\{1,3,5\}$ and $s=2$. Take
$$
 A=\{0,1,3,7,8,10\},\quad t=4,\quad S=\{7\},\quad
 Y=\{0,1,3,8,10,11\}.
$$
Both are free and maximum. The finite check excludes all seven-site subsets by testing consecutive gaps on every triple. At each height both sources have local hitting number two. Nevertheless $U_2(A)=6$ and $U_2(Y)=5$. For the latter pay the cap at 1, local site 3 at 3 and 5, and the global pair $\{8,11\}$. At height 3 the only word missing site 3 is $(8,8,11)$, and at 5 it is $(10,8,11)$. To verify the exact costs, attach the resource list of BZ.1 to every actual mixed word. On a nonempty family choose any list and minimize, over its resources, the resource cost plus the recursively computed cost after dropping every list containing that resource. The empty cost is zero and each cover must pay some resource on the chosen list, proving the recurrence. The example uses finite demand two and no injectivity assumption. It illustrates the exact switch test, not the asymptotic path estimate.

### CB. Many translations at each height

CA used one network per height. We can instead choose a different translation for every test in a rectangular array, with **no shared absolute second difference between tests**. This forces many distinct incidences in one common source. The construction also gives a deterministic replacement for the concentration step in CA.

#### CB.1 · Choosing the offsets

Let $q$ be an odd modulus as in BF, $m,p$ positive integers and $M=mp$. List the odd numbers $1,3,\ldots,2m-1$ each $p$ times, in any order. For an entry $a$ take $h=qa$ and choose $t=qu$ with $u$ even, $2m<u\le 2m+10M$. The sets
$$
                      \{2u,u-a,u+a\}                           \tag{381}
$$
can be made disjoint across all entries. Indeed with $j$ previous entries, equality of even values excludes at most $j$ candidates and equality of odd values at most $4j$. There are $5M$ candidates, so greedy choice works. All three values are positive and distinct.

In CA.2 use the common trimmed set $V$ with distinct residues modulo $q$, cutting off enough that $2(x+\max t)+\max h<N$ for every retained zero-based index $x$. Since $q\mid t$, $V+t$ is disjoint from $V$. In each test use the parity trial of CA.3, including its rule for selecting inactive options. Its calculation only needed $t$ even and $h$ odd. Thus every consecutive triple on a leaving arc has absolute second difference $2t$ for an ordinary progression or $t-h,t+h$ for a mixed one. The latter notation means one of the two values. These are exactly the alternatives in (381) multiplied by $q$.

#### CB.2 · A deterministic packing and a counting test

Write $b=|V|-\lfloor r_k(N)/2\rfloor$ and assume $b>0$. By (378) each test gives $b$ paths disjoint in their network indices. Mark one incident index on a leaving arc per path and choose a consecutive triple containing it, as in CA.3. Its original indices are distinct by the same modular argument. Within each test assign different unordered pairs to paths by the two-offer Hall argument of CA.4.

Across the whole array any given pair can occur in these lists in **at most three tests**. Indeed its two possible adjacent extensions and one midpoint give at most three actual triples up to reversal, by residue injectivity. Each triple determines at most one test by (381). Consequently one can retain
$$
                         \lfloor b/3\rfloor                     \tag{382}
$$
paths in every test with all assigned pairs globally distinct. Make that many copies of each test and match them to its listed pairs. Any collection involving $l$ different tests sees at least $lb/3$ pairs by incidence counting, sufficient for Hall's condition. Within a test the paths remain index-disjoint. There is no assertion of disjointness between different translations at the same height.

Here is a separate upper test that avoids computing any paths. For a positive integer $d$ let $T_d$ consist of the distinct triples of original sites from consecutive positions of active progressions of the relevant test, up to reversal, with absolute second difference $qd$. Only the indices $d$ in (381) are used. Let $P_d$ be the union of their sites. Given any common set $Z\subseteq V$, write $P_d(Z)$ for the union using only triples disjoint from $Z$. Then
$$
           M(b-|Z|)\le \sum_{d\text{ used}} |P_d(Z)|.           \tag{383}
$$
To prove this, repeat the networks on $V\setminus Z$. At least $b-|Z|$ distinct marked indices occur in each test. The active progressions after deletion were also active before deletion, and (381) makes the sum additive across tests. This argument recomputes the paths, since deleting an unmarked site can invalidate a supplying progression. One may enlarge $P_d(Z)$ to the union of all triples of the specified defect in $V\setminus Z$. In particular at $Z=\varnothing$ the actual array requires at least $Mb/3$ distinct triples, since each accounts for at most three sites and occurs at just one test.

#### CB.3 · How large can the array be?

Write $\rho=g/n$, $L=\log\log N$ and keep the B1 gap and BF density hypotheses. Take $m$ as in BF.3. For any fixed $0<\eta<1/2$ use
$$
 p=\left\lfloor\rho^{-1/2+\eta}/m\right\rfloor,\qquad
 Q=\left\lfloor n/(60M L^{1+\zeta})\right\rfloor.               \tag{384}
$$
The applicable density estimate implies $m=\rho^{-o(1)}$, so $p\to\infty$ and $M\sim\rho^{-1/2+\eta}$. Also $\rho\ge1/n$ gives $Q\to\infty$. Use (265) even just at $R=1$. The mean deleted fraction is
$$
           O_k(\rho M^2 L^{2+2\zeta})
             =O_k(\rho^{2\eta}L^{2+2\zeta})=o(\delta).
$$
Choose a good $q\in[Q,2Q)$ as there. The maximum translation plus half the maximum height is at most $13Mq$, so the common suffix costs $o(\delta g)$ by AZ.4. This choice changes the modulus scale compared with BF.3. It gives $b\ge(1-o(1))\delta g$ and thus (382) exceeds the original demand at every test. In particular (383) requires total site incidence at least $(1-o(1))\delta g\rho^{-1/2+\eta}$ before further deletions.

The arrays use separate switches. They cannot be substituted for a single genuine maximum in (259). Even the bound $|P_d|\le g$ summed over the $3M$ defects is too large to contradict (383). An arithmetic upper estimate saving this factor remains missing.

## Evidence and recovery

### Checks for CA

The [translation checks](../erdos142-shift-flow/README.md) compare exact switches, paths and the strict finite example.

### Checks for BZ

The [conflict tests](../erdos142-conflict-cover/README.md) compare (370), (371) and (375) with direct enumeration of genuine maxima and reproduce the strict BM.3 example.

### Checks for BY

The [parity tests](../erdos142-parity-switch/README.md) enumerate marked witnesses and compare (367) with direct assignments.

### Checks for BX

The [insertion tests](../erdos142-insertion/README.md) enumerate small price optimizers and compare the mixed obstruction bound with exact physical hitting numbers.

### Checks for BW

The [packing tests](../erdos142-routed/README.md) check deletion costs, rematching and the four-term parity count.

### Checks for BV

The [restoration tests](../erdos142-restoration/README.md) compare the path formula with direct free-set search and check abstract and physical deletion bounds.

### Checks for BU

The [asymmetric tests](../erdos142-asymmetric/README.md) compare both omission formulas with direct optimization, check the deficit identity and verify the probability bound on new sites.

### Checks for BT

The [shorter-rank tests](../erdos142-short-transfer/README.md) check slot and divisor bounds on disjoint sources and the deficit inequalities at finite prices.

### Checks for BS

The [price transition tests](../erdos142-price-transition/README.md) verify (322), (323) and both crossing estimates for finite optimizers.

### Checks for BR

The [omission tests](../erdos142-omission/README.md) compare the matching formula against direct optimization over free outcomes and their covers.

### Checks for BQ

The [price-interval checks](../erdos142-price-integral/README.md) include all tied optimizers at the tested breakpoints and the interiors of the price segments.

### Checks for BP

The [two-partition tests](../erdos142-two-partitions/README.md) verify the edge accounting and both finite price bounds in (303) on small intervals.

### Checks for BO

The [joint row checks](../erdos142-joint-rows/README.md) separate exact arithmetic on finite optimizers from a floating-point check of the price function.

### Checks for BN

The [workspace review and exact tests](../erdos142-review-2026-12-29/README.md) check the transfer inequality, ceiling division and the rounding losses in (294)–(295).

### Checks for BF through BH

The [integer witness verification](../erdos142-combined-259/witness.py) and its [log](../erdos142-combined-259/witness.log) certify BH.2 by subset recursion and separate enumeration of candidates of size nine. [Projection checks](../erdos142-combined-259/thin.py) test (266) on filtered optimizers and free sets having one representative in each class modulo seven. A [separate implementation](../erdos142-combined-259/verify.py) constructs mixed progressions from target endpoints and cross-checks the [branch and bound search](../erdos142-combined-259/joint.cpp). Numerical integer programming is used for discovery and secondary checks only. The arguments for (265)–(274) do not use numerical solver output.

The [index checks](../erdos142-combined-259/geometry.py) and [output](../erdos142-combined-259/geometry.log) cover filtered maximum sets and deliberately constructed mixed words through $k=12$. The [role search](../erdos142-combined-259/role.py) found the examples in BI.4 by retaining injective subsets. Its [output](../erdos142-combined-259/role.log) records the source before restriction as well as the selected words.

### Checks for BJ through BM

The [low-degree check](../erdos142-combined-259/core.py) tests (279) by comparing with direct enumeration on small distinct-entry subfamilies. It also tests the Gram calculation on an auxiliary 401-site set with 40,200 labelled words, using a rank lower bound by reduction modulo 1009. See the [log](../erdos142-combined-259/core.log). The [lift check](../erdos142-combined-259/lifts.py) verifies actual mixed words, residue equality and pair uniqueness for three finite parameter choices, up to 1,440 sites in the [output](../erdos142-combined-259/lifts.log). The [one-site exchange](../erdos142-combined-259/swap.py) and [directed switch](../erdos142-combined-259/switches.py) use the endpoint implementation in verify.py and the integer subset recurrence. None of these checks proves the missing asymptotic inequality.

### Combined cost search and demand audit

The fixed sample consists of **all** maximum free sets at $16\le n\le47$ for triples with $q=3$ and $26\le n\le38$ for four terms with $q=5$. Use $N=2n$, $H=\{q,3q,5q\}$ and all clipped mixed supports, allowing repeated entries. The [triple data](../erdos142-combined-259/sample/triple.log) and [four-term data](../erdos142-combined-259/sample/four.log) stop at completed lengths. The [search](../erdos142-combined-259/joint.cpp) first determines each rank by testing whether the preceding rank can be increased by one. It then visits every optimizer, bounding completions by the already computed suffix rank. New progressions on appending a site must end there. For covers it branches on the resources of a remaining row, discards dominated choices, and prunes by a lower bound from rows with disjoint resource lists. The sum of separate optima supplies a feasible upper bound.

For $\theta=1$, (260) makes the first integer demand with a strict saving equal to $1+\lfloor\min_{\varnothing\ne J\subseteq H} B(J)/|J|\rfloor$. A numerical [secondary search](../erdos142-combined-259/critical.py) computes the two-height costs as well, with [sample totals](../erdos142-combined-259/sample.log). It finds a smaller first strict demand than one-height testing alone in 1,290 of 2,469 triple cases and five of 394 four-term cases. These aggregate comparisons use numerical integer programming.

A separate [integer packing check](../erdos142-combined-259/saturation.py) finds a word at every height with no pair repeated in **all 2,863 cases** at demand one, hence $U_1=3$ exactly. At demand two it finds full packings for 2,457 and 385 cases respectively, as recorded in the [packing log](../erdos142-combined-259/saturation.log). Failure to find a packing does not imply a strict cover saving. The positive examples at demands two and three do not prove a saving at the much smaller B1 fraction.

The [directed cut check](../erdos142-combined-259/cuts.py) constructs the graphs with separately charged groups in BM.2 for small compatible triples of optimizers and the three sources in BM.3. In [4,045 checks](../erdos142-combined-259/cuts.log) it compares the cut with the paid resource count, reconstructs a switched maximum and checks coverage of every present retained row. The groups in this test are built from known witnesses. It verifies the encoding and does not give an efficient way to select groups.

The [independent implementation](../erdos142-combined-259/exhaustive_check.py) verified all 17,178 separate, single-height and combined values in the fixed sample by a numerical mixed-integer solver. It also compared 9,742 of those values by exact subset recursion on families with at most 20 rows. See the [full log](../erdos142-combined-259/fullcheck.log) and [reproduction notes](../erdos142-combined-259/README.md). A passing sample is evidence for the finite implementation. It provides no estimate on the limiting rank gap.

The [averaging audit](../erdos142-combined-259/selection.py) checks the index and pair frequencies in BG.1 for all [1,891 parameter choices](../erdos142-combined-259/selection.log) with $8\le M\le128$ and $2\le u\le M/4$. Both sample searches also [matched through length 26](../erdos142-combined-259/sanitize.log) in a separate build with undefined-behavior checks. The [replay](../erdos142-combined-259/replay.log) matched the saved outputs. The time-limited searches did not finish length 48 for triples or length 39 for four terms. No partial length enters the reported sample.

### Checks for BE

The [audit](../erdos142-columns-259/check.py) enumerates 270 maximum triple-free sets on lengths 3 through 18. The [log](../erdos142-columns-259/checks.log) records 15,510 clipped column identities, 91,770 source and 6,464 parent constructions checked against exact ranks. On the smaller cases it verifies 124 cost sandwiches and evaluates 248 capped costs at demands one and two, comparing with direct pair enumeration for two heights. It checks the odd-modulus transitions through 14 levels. The finite audit does not prove the asymptotic estimate.

### Checks for BD on 27 December 2026

The [integer enumeration](../erdos142-odd-2026-12-27/check.py) extends the preceding maximum-set audit. The [log](../erdos142-odd-2026-12-27/checks.log) covers 492 maximum triple-free sets for $3\le n\le20$ and 3,872 odd-height instances with $N=2n$. In 3,109 instances with at most nine supports it enumerates every projection and checks (253) against direct branching for the minimum support cover. Across the full sample the endpoint matching exceeds the optimal cover in 2,020 instances.

For consecutive odd heights below $n$ up to nine it checks 10,400 pair counts against (257). For demands one and two it solves 984 packing problems by search and tests the upper bound with no global pair and every single global pair. In 76 cases a single pair improves the unrounded expression. It also checks the converse construction at $t=6s,a=3s$ and 22,152 instances of the lower estimate at $a=0$. These tests are finite and do not establish (259).

### Checks for BB and BC on 27 December 2026

The [script](../erdos142-paircover-2026-12-27/check.py) enumerated all 492 maximum triple-free sets for $3\le n\le20$ by extending a free prefix in increasing order. Adding $z$ is legal precisely when no earlier selected $y$ has $2y-z$ selected. The search prunes only if even adding every remaining point cannot tie the current best. Independent enumeration of all subsets checks the maximizers through $n=12$.

The [log](../erdos142-paircover-2026-12-27/checks.log) records 3,872 odd-height cases for the translate covers, 10,381 midpoint tests on remaining subsets and 984 exact packing tests at demands one and two for odd heights below $n$ up to nine. In 187 tests the pair restriction strictly reduced the attainable number of heights. The script checks the integer cover construction and the [six distinct-entry supports](FINAL_SOLUTIONS_AND_PROOFS.md#can-genuine-optimizers-support-the-rounds-in-243) at $n=15$. These finite checks do not establish an asymptotic estimate.

### Checks for BA on 27 December 2026

The [finite audit](../erdos142-heights-2026-12-27/check.py) uses integer and rational arithmetic. The [log](../erdos142-heights-2026-12-27/checks.log) records 46,080 tests of (239) on all subsets of ten sites for $3\le k\le7$, 20,810 tests of (240) with small coefficients on alternating patterns, and 22,814 two-copy checks including clipping and removal of a maximal family of source supports. For the pair bound it enumerates words including repetitions at seven odd heights on free subsets of eleven sites, grouped by sign, two positions and their distinct values. It checks the rank bound within each group. These tests do not formalize the asymptotic arguments or prove the external estimate.

### Checks for AO through AZ on 26 December 2026

The sibling folder [erdos142-occupancy-2026-12-26](../erdos142-occupancy-2026-12-26/) contains the sections, proof programs and version copies. The asymptotic arguments are written proofs. The programs do not prove the missing B1 contradiction.

* Lean 4.34.1 with Std checked the [site-level proof of (181)](../erdos142-occupancy-2026-12-26/Occupancy.lean) using a chain of $j$ shorter progressions to cover a long one, the loss count under shifts and the total over step multiples. The Lean parameter $k$ is the number of gaps. [Trace.lean](../erdos142-occupancy-2026-12-26/Trace.lean) checks rational segment arithmetic and telescoping for AQ.4 given the segment and price hypotheses. [Thresholds.lean](../erdos142-occupancy-2026-12-26/Thresholds.lean) checks seven finite arithmetic implications. These latter files do not formalize optimizer selection, the asymptotics or the random constructions.
* [AV.2 enumeration](../erdos142-occupancy-2026-12-26/v23.log) ran under undefined-behavior checks. The 23-site example attains the full optimum among 8,388,608 masks, with 41 winners at price four and minimum exterior degree four for this example.
* [Local.lean](../erdos142-occupancy-2026-12-26/Local.lean) verifies ten local implications including the switch cost, reflection arithmetic, extra path inequalities and passage to the improved comparison with the asymptotic errors suppressed. [Heights.lean](../erdos142-occupancy-2026-12-26/Heights.lean) checks nine implications for signed carries, the square and cube differences, parity, costs and packing arithmetic. The five Lean logs contain 51 printed axiom reports, with no admitted proof. They cover the indicated parts only.
* [Local arithmetic](../erdos142-occupancy-2026-12-26/local.log) compares 4,609,592 positive row costs in AS.2 through $q=128$, and 2,142 boundary insertion counts in AU.1. [Weighted partitions](../erdos142-occupancy-2026-12-26/partitions.log) checks doubled integer capacities, conservation and endpoint equality for all dyadic $D$ from 2 through 32,768. Twenty examples count the actual prime incidences of all possible progressions in the rows and compare to (217). The file also checks (215) with the extra paths at selected dyadic sizes and $r=1,\ldots,5$ where applicable.
* [Label recovery](../erdos142-occupancy-2026-12-26/lifts.log) checks 770,680 ordered residue sequences over primes from 5 to 131 and $3\le k\le7$. The direct lift comparisons use both small exhaustive masks and sets constructed with nonzero defects. [Parity checks](../erdos142-occupancy-2026-12-26/parity.log) cover 218,420 row pairs with 5,242,080 comparisons of price and height for lengths through 14, $3\le k\le7$, prices 1 through 4 and odd heights 1 through 11. [Reflection checks](../erdos142-occupancy-2026-12-26/reflected.log) compare the two orientations of the sum identity on 17,872 nonempty free masks of lengths through 17, with 566,680 boundary comparisons. The asymptotic packing conclusion rests on the proof, not this enumeration.
* The [price audit](../erdos142-occupancy-2026-12-26/price.log) uses the minima tables for $k=3,4,5,6,7$ through lengths $55,51,58,58,62$ respectively. The old inputs were copied from the 22 December price work. The continuation finished [triples at 55](../erdos142-occupancy-2026-12-26/run3.log) and [four-term lengths 49–51](../erdos142-occupancy-2026-12-26/run4.log). The deadline interrupted lengths 56 and 52 respectively. No incomplete table is used. The audit recounts edges for all 8,525 witness masks, and independently minimizes over 655,112 subsets in the short cases $k\le n\le16$. Longer global minimality depends on the search and its prior tables.
* The price checks use caps $3,10,n,H(n)$ and tolerances $1/5,1/2,4/5$. They compare 29,220 thresholds with the bounds in AQ and test the gap equivalence and (193) at 121,228 choices of reduction factor including threshold ties. There were 6,561 strict witnesses. In 329 threshold tests the endpoint-free version of (AQ4) fails. All left sides tested in (183) were zero, so those cases do not test the positive part of that inequality in a strict regime. The aggregate log weights in this rational audit are replaced by integers $\lceil128\log_2 p\rceil$.
* The [all-price comparison](../erdos142-occupancy-2026-12-26/scaling.log) checks (201) at $t=q$ for all $2\le q\le n$ on those tables. All 83,075 positive-cost hull comparisons passed. The same calculation on the recorded full optimizer without reoptimizing the rows violated $q e_q\le e$ 969 times. This discrepancy is why the large raw internal count does not itself prove qualification.
* [Reproduction instructions](../erdos142-occupancy-2026-12-26/README.md) describe the independent checks, search inputs, evidence copies and limits of the verification. The [replay](../erdos142-occupancy-2026-12-26/run.sh) uses the completed minima tables as inputs. The [optional extension search](../erdos142-occupancy-2026-12-26/rebuild.sh) is separate.
* [Symmetric lifts](../erdos142-occupancy-2026-12-26/symmetric.log) checks 941,307 free masks across lengths 1 through 27. The 855 maximizing masks have their deletion costs checked again by testing all their submasks directly in the doubled interval. A separate enumeration of all free masks through length 32 verifies ordinary ranks there and checks the symmetric ranks directly at every even length through 32.
* The [finite joint residue check](../erdos142-occupancy-2026-12-26/residues.log) tests all 679 nonempty triple-free sets on lengths $2\le n\le16$ with $2|A|>r_3(2n)$. It checks every class $c$ and permitted support $T$ in AZ.9 for odd $q\le9$, with a fixed tie rule for the retained parity. All 534,373 comparisons passed and 136 were equalities.
* The [joint type check](../erdos142-occupancy-2026-12-26/joint.log) tries 83,232 subsets of the occupied types on maximum free masks at lengths 2 through 16, using lists $(3,5),(3,7),(3,5,7)$ and heights $1,3,5$. For each permissible subset the code checks the full lift directly. Both parent lengths together give 92,754 loss comparisons, including 117 equalities. The test then combines the best retained lifts across the halving chains for $6\le N\le32$, at the actual cap $H(N)$ and $t=H(N)$. Among 804 choices of parent, power of two and tolerances, 146 met the premise of (238). All 162 resulting prime occurrences passed a direct strict comparison using the actual row lengths. These small instances do not reach the contradiction threshold (228).

### Checks for AN on 26 December 2026

The sibling folder `../erdos142-weight-2026-12-26/` preserves both versions, the section and summary, the update script and the [exact checks](../erdos142-weight-2026-12-26/verify.py). Run `python3 verify.py` there. These checks supplement the written proofs.

* For $2\le n\le N\le150$ and five rational tolerances, 81,633 prime inclusions passed disjointness and multiplier checks, 55,479 beyond the initial segment.
* Direct subset scores for $3\le k\le5$, $k\le N\le16$ gave 29,754 partition comparisons on positive-excess cases at $H=5,64,524288$. There were 136 strict qualifications certified by the extra intervals with $\eta=1/10$, counting parameter choices.
* Independent rational densities in (176) gave 77,124 step comparisons including 4,911 with positive child counts. The ramp asymptotics, B1 selection and prime number theorem application are written arguments.

### Checks for AM on 26 December 2026

The private sibling folder `../erdos142-threshold-2026-12-26/` contains the notebook versions, summary, section, programs, checksums and logs. Run `LEAN=/path/to/lean ./run.sh` with Lean 4.34.1 and Python 3. The archived toolchain path is recorded under AF.

* Lean checked seven arithmetic lemmas after clearing denominators, including comparisons of individual lines, the rank obstruction, interpolation, the sampling implication given its expectation bound, and summation. The inverse construction, probabilistic argument, integration and asymptotic interpretation remain written proofs.
* For $3\le k\le5$, $k\le N\le15$, Python compared direct subset minima with independently combined row minima on 305 profiles. Exact rational calculations used $H=2,5,12,64$ and the original price, retaining positive excess cases. They tested 3,717 thresholds at tolerances $1/10,1/2,3/4$ and 19,083 comparisons with direct score maximization. There were 1,030 strict successes and 357 positive thresholds checked at equality, all rejected by the strict test there. Lower sums for the integral bound were checked in 1,239 cases. The rank-only inequality (171) passed 540 checks with unit, modulus and prime-indicator weights, 282 having positive left side. The five-site example at the original price was checked separately.

### Checks for AL on 26 December 2026

The private sibling folder `../erdos142-prices-2026-12-26/` contains the source, section, summary, before and after documents, outputs and checksums. Use `LEAN=/path/to/lean ./run.sh` with Lean 4.34.1 and Python 3. The toolchain came from the archived path recorded under AF.

* Lean checked six integer lemmas covering the strict trigger, the increase bound after clearing denominators, accumulation, sum interchange, scaling and the joint budget given the row and step bounds. The optimizer selection on segments, identification of internal progressions, model calculations and limits are written proofs.
* Exact rational enumeration computed minimum edge counts at each size for $3\le k\le5$ and $k\le N\le14$. It used $H=64$ and factors $1,3/2,3,8,64$. The program included the breakpoints of the full and reduced-price row envelopes. It tested 18,948 endpoint comparisons in 165 families, with 283 positive-edge segments having tied optimizing sets and 104 positive modulus gaps. It checked the individual integral bounds even with the least internal count among ties for each modulus, and the joint bound for unit weights on primes. No asymptotic inference is made from these ranges.

### Checks for AK on 26 December 2026

The private sibling folder `../erdos142-energy-2026-12-26/` contains the document versions, proof, summary, Lean source, diagnostics, logs and checksums. Use `LEAN=/path/to/lean ./run.sh` with Lean 4.34.1 and Python 3. The Lean toolchain came from the archive location recorded under AF.

* Seven Lean lemmas checked integer sum manipulations, the positive and negative bounds given the covering identities, squared-sum arithmetic and a variance inequality. The covering constructions, Fourier argument, interpretation for optimizers and asymptotic deductions are written proofs.
* Python used exact scaled integers on 15,902 sequences and 163,020 rows. All binary sequences of lengths 9 through 13 tested the intermediate estimates at unit window length. Thirty larger weighted and periodic cases met the full size hypothesis and tested (160), including windows longer than the minimum gap. The finite tests use the largest actual long-progression deviation. They do not compute the unknown large ranks. A separate integer check verified the parameter conditions and contradiction with squared tolerance 9 at five dyadic plateaus with indices 68, 100, 132, 260 and 516.

### Checks for AJ on 26 December 2026

The private sibling folder `../erdos142-windows-2026-12-26/` contains the before and after documents, section, summary, sources, outputs and hashes. Use `LEAN=/path/to/lean ./run.sh` with Lean 4.34.1 and Python 3. The toolchain used here came from the archived path recorded under AF.

* Lean checked nine lemmas on the window update, unit deficit, existence and uniqueness of the phase, one partition's cleared deficit bound, affine indexing, combining counts and two numerical consequences. The progression-family counting, partition construction, rounding approximation and asymptotic arguments remain written proofs.
* Python checked all subsets at lengths 5 through 13, progression lengths 3 through 5 and all positive parameters with four times their product smaller than the interval length. It added 4,000 seeded cases for lengths of progressions 3 through 6. The 197,440 cases included 98,034 free sets, 468,111 phase partitions and 322,882 individual charges. For sets with progressions the code used an explicit cover by first sites and checked the bound with the original short-edge counts. Minimum-cover existence and its use in (158) follow from the written proof.

### Checks for AI on 26 December 2026

The private sibling folder `../erdos142-blocks-2026-12-26/` contains the before and after documents, AI, the summary, source, logs and hashes. Use `LEAN=/path/to/lean ./run.sh` with Lean 4.34.1 and Python 3. The toolchain used here was extracted from the archive path recorded under AF.

* Lean checked six integer lemmas including the sliding sum identity, its bound for a monotone integer potential and the small-modulus step charge. Real logarithms, prime estimates, rank comparisons, asymptotics, and the construction and selection arguments remain written mathematics.
* Python tested 100,000 increments, 125,250 product and split pairs and 15,532,032 modulus cases including 185 positive shortfalls. It used powers of two from 16 through 21 in the exponent, both reduced cutoffs and the stated cutoff when admissible. The 3,572,362 selection probes at 490 powers of two sample logarithmic offsets on a mesh of 1/64. They use floating point and omit exponentially small rounding terms. A separate 20 integer tests exercise the step charge at large sizes using test masses. The probes are diagnostics only. No model score is claimed to be the score of an arithmetic set.

### Checks for AH on 26 December 2026

The private sibling folder `../erdos142-join-2026-12-26/` contains the before and after documents, AH, Lean source, finite checks, outputs and hashes. Use `LEAN=/path/to/lean ./run.sh` with Lean 4.34.1 and Python 3. The Lean toolchain used for the check was extracted from the archive path described under AF.

* Lean checked the split cardinality, survival after hitting the crossings, the exact minimum for Boolean subsets under the maximum and cap hypotheses, the numerical impossibility in AH.2 and the cleared partition inequality for (151). The latter takes the two partition counts as hypotheses. The specialization to arithmetic progressions, construction of the copies in (152), logarithms, summation and asymptotic arguments are written proofs.
* Python used a maximum-free-subset recursion on the entire interval and enumerated 662,862 free pairs, 149,307 with crossings, for $3\le k\le6$ and $k\le N\le17$. A separate crossing-cover recursion agreed on 25,720 pairs through length 12. In three of the 54 length and progression-size combinations the restriction to two maximum pieces strictly increased cost. The first example is AH.2. No extrapolation from the finite test is used.

### Checks for AG on 26 December 2026

The sibling folder `../erdos142-review-2026-12-26/` contains the notebook before and after this review, the two companion files, AG, checksums and `check.py`. Run `python3 check.py` there. After cancelling the price term and clearing denominators, (146) passed 660,036 cases over every subset and nonempty prime list for lengths 2 through 12 and $k=3,4,5$. Dropping the multiplicity term fails for the full six-site interval at $k=3$ with prime 2. The proof and asymptotic deduction are written mathematics. The external quantitative estimate is an assumption of (147). Earlier Lean logs were checked against their saved hashes, without rerunning Lean for this review.

### Checks for AF on 26 December 2026

The private sibling folder `../erdos142-fibers-2026-12-26/` contains the notebook versions, the section, Lean source, tests, logs and checksums. Run `LEAN=/path/to/lean ./run.sh` with Lean 4.34.1 and Python 3. The Lean binary used here came from the 21 December archive under `.verification-runs/dec13-prize/external/lean-4.34.1-darwin_aarch64/bin/lean`. No Mathlib dependency is needed.

* Lean checked 12 arithmetic lemmas. The printed dependencies contain only standard axioms and no holes. The lemmas cover the congruence, uniqueness, collisions, displacement bounds, sign cases, carry identity given the quotient and remainder conditions, finite summation and aggregate integer inequalities under their stated hypotheses. The real price comparison, construction of the finite sets, combinatorial charging, screen, limits and simultaneous divisor argument remain written proofs. The tests rejected changes in each of 12 separate copies of the lemmas. An earlier attempted negative test allowing equality in just one endpoint bound still passed because the opposite endpoint retained strict inequality. The final test weakens the bound further.
* Independent enumeration used heights 1 through 24, all divisors and rows, and source sites from 0 through five times the height. It checked 6,064 source fibers including 1,382 with noncoprime factors, 2,690,081 base progressions of lengths 3 through 7, and 3,338,705 expanded triple assignments including 503,676 extreme cases. Overlapping target assignments were both tested. These finite checks exercise the lift and signs only.

### Checks for AE on 26 December 2026

The private sibling folder `../erdos142-local-2026-12-26/` contains both notebook versions, the section, `verify.py`, its output and checksums. Run `python3 verify.py` there. The label check through modulus 9 covered 310 extreme patterns and 395 extra roles. A first unrestricted width check failed. AE.1 gives the counterexample and corrected range. For all subsets of intervals of lengths 3 through 9, heights below the length, divisors, admissible multipliers modulo the divisor, phases and corrected widths, the image check added every eligible extra copy without clipping. It examined 356,528 configurations and 1,365,817 image triples including 205,434 with repeated sources and 21,218 distinct-source extreme triples. This checks the map, multiplicity, signs and partner distances. The screen accounting, price comparison and limits are written proofs. No formal verification of AE is claimed.

### Checks for AA–AD on 23 December 2026

The private sibling folder `../erdos142-repair-2026-12-23/` contains the inputs, programs, proof generators, logs, and both versions of this document. Use `REPRODUCE.md` and `SHA256SUMS` there. All indices in the finite examples are zero-based.

* **Maps and counterexamples.** `contract.py` checked 45,045 two-copy unions on nonempty subsets of 12 sites at all positive shifts below 12. It assigned one source per image site, separated pure and mixed triples and checked both pair-screen corrections. In 3,702 contractions of 36 input sites it reconstructed 1,649,718 target progressions for $3\le k\le7$, checked positive areas by clipping the unit square and recovered both failed hypotheses in AB.1. It also tested 26,027 single-class cuts. The general length selection and the limits are written proofs.
* **Fixed-price examples.** AnTT checked the common-deletion lower bounds at 49 and 50 and the five-term lower bound at 58 by explicit case splits and linear inequalities. A bit $z_x$ indicates deletion. A survival variable obeys $1\le l_E+\sum_{x\in E}z_x$ for the lower bound and $l_E\le1-z_x$ for each member for upper certificates. `lower.sh` checked 204 declarations with zero holes, replayed the standalone proof, and rejected nine strengthened claims. `recount.py` independently reconstructed 8,843 support entries across 98 heights with endpoints, integer divisibility and rational polygon areas. It recovered the price checks, the greedy failure, and all 16 full counts in AA.3.
* **Price intervals.** For an actual count $e$ at size $m$ write $g_j$ for the minimum at size $j$. At $D=2$, (57) is equivalent to $2e+v(j-m)\le2\sqrt{e g_j}$ for every $j$. This gives a closed interval of prices by using smaller sizes for the lower endpoint and larger sizes for the upper. `cases.py` rounded each square root both ways at mesh $10^{-8}$ using integers. For each saved mask it sent the inner and outer bounds to `repairs.cpp`. That search assigns weight up to each remaining site's unused price to obtain a lower bound on a branch and retests the winning deletion. The test covers interior, nonfree sizes in the earlier tables, excluding $m=N$. For triples it uses the earlier 633 tied masks through 52. For $k=4,5,6,7$ it takes one saved minimizer per qualifying size through lengths 48, 58, 58, 62 respectively, giving 142, 87, 90, 32 masks.
* **Strict crossings.** `critical.py` tests the whole price intervals using (127). The logarithm bounds sum 75 terms of $2\sum_{j\ge0}z^{2j+1}/(2j+1)$ with $z=(k-2)/k$, bounding the remaining terms by a geometric series. Intersections of two different deletion slopes are checked against the rational enclosure with denominators up to $m$ after scaling the weights to integers. The counts below are mask-height pairs. “Already” means no deletion is needed. “All” and “part” count previously expensive cases crossing the benchmark throughout or on a proper part of the allowed interval. “Never” means no crossing anywhere in it.

| $k$ | Already below $e\log(k-1)$ | All | Part | Never |
|---|---:|---:|---:|---:|
| 3 | 23,467 | 30 | 3 | 124 |
| 4 | 4,757 | 0 | 1 | 25 |
| 5 | 3,583 | 4 | 4 | 33 |
| 6 | 3,806 | 0 | 1 | 54 |
| 7 | 1,416 | 0 | 5 | 135 |

Of 37,448 cases, 48 require a deletion and permit a strict crossing at some price. Trying every prefix of maximum-weight-first with ties resolved in each of the two index directions attains the same crossing region in 47 of these. AA.2 is the exception. Repeating the comparison with $\Lambda_2 e$ gives three greedy discrepancies at $k=5,N=53,t=7,11,13$, all on the set omitting $4\bmod5$. Suppressing the otherwise unique first greedy choice and rerunning recovers a best crossing prefix in those three cases. A single such ban did not recover the particular three-site optimizer at 58.

* **Affine deletion.** `phase.py` matched 23,330 exact counts including nonconsecutive position subsets through $k=9$ and 3,100 sampled arithmetic words. At the lower inward price for the triples, `stripe.py` certified six crossings by (128), two strictly beyond every independent rate on the same active sites. Retaining all signed triples instead gave 2,626 and 2,128 respectively. These are counts of successful certificates. The independent-rate comparison used rational subdivision of the cubic in Bernstein form. `twins.py` verified the complete finite example in AC.1, including the old-pair test and the profitable outside insertion.


* **Independent interval search.** `interval.cpp` verified the minima by size through lengths 52, 48, 58, 58 and 62 for $k=3,4,5,6,7$, respectively. It checked each witness by shifted bit intersections. For the lower bounds it worked inwards from the two ends. For the remaining interval it combined the earlier minimum at each cardinality with already forced edges, one-site costs and the inequality $xy\ge x+y-1$ for two undetermined bits. It took the stronger of the one-site bound alone and the bound including pairs. Across 258 nontrivial lengths this visited 19,371,969,379 nodes. `negative.py` ran with the undefined-behavior sanitizer through 24 and rejected both a wrong count and a correctly counted but nonoptimal witness.
* **Independent size audit.** `split.py` tested all 2,314 positive-count nonfull size choices for each exponent without computing a convex hull or taking a root. For each rejected size it found a single rational price at which both a smaller and a larger size violate (57). By monotonicity this rejects all prices. It verified the admitted sizes by clearing denominators. The counts were 681, 18 and zero for $D=2,3,4$, respectively.
* **Cubic search.** `cube.py` used integer cube roots bracketed at mesh $10^{-10}$ on the scaled supporting line, and fourth roots to test $D=4$. It suffices to inspect the $D=2$ interior hull vertices. A supporting power with $D\ge2$ implies the quadratic one by N.2, and at a positive count the tangent is strictly below the supporting power at every different size. `allcube.cpp` then enumerated **all** tied masks of the cubic sizes in 57,848 search nodes, choosing the complement and bounding the next $r$ deletions by the sum of the $r$ largest remaining degrees. `dual.py` reconstructed the 462 expensive instances by rational polygon clipping. `pay.py` checked their weight assignments against the other word generator. `strong.py` verified the stronger logarithmic comparisons, including the minimum normalized certificates in AD.4. In the unscreened comparison, old and signed contributions on identical supports are added even when the enumeration produces both. The resulting 24 examples are listed in `entire.report`.
* **Whole-interval arithmetic.** `lifts.py` reconstructed 151,481 old, 129,482 signed and 150,971 repeated-source progressions on 108 lifts and checked the coprimality counterexample. It checked both label tables for AC and independently reconstructed the six seven-term examples of AD.1. `holes.py` checked (138) in 102,400 mask-height-length combinations on eleven sites, including 18,750 with positive charge. `offset.py` recalculated all 51,757 successful witness costs among the 86,134 distinct (mask, height, endpoint price) tests for fully charged triples. Values censored at the logarithmic cutoff are not claimed to be exact minima. At the lower inward price the 23,624 heights split into 724 initially below, 15,246 crossings and 7,654 failures. For example a common deletion $\{8,9,11,12\}$ works at every odd height below 21 on $[0,20]\setminus\{10\}$ at the price $844582473/50000000$. This is again a finite logarithmic comparison.
* **Formal scope.** With Rattle revision `3237c1496bb7566637d2bacf51c67d8c984d4e56`, the four uncached AnTT checks `lower.sh`, `proof.sh`, `pay.sh` and `lift.sh` admitted respectively 204, 278, 463 and 70 declarations with no holes. Standalone replays checked 613, 1,884, 1,389 and 1,257 items, respectively, of which 408, 611, 926 and 199 used native naturals. The scripts rejected 9, 16, 3 and 7 modified statements. The general checks include the two-copy accounting, carry inequalities, induction on the sums in (128), interchange of sums for (133) and the row aggregation for (137). Specific checks include the supporting inequalities by size given the tabulated minima, all 16 unscreened upper bounds in AA.3, all 462 cubic lower certificates and the six single-site repairs. The two kernel runs share the same new kernel. The independent evidence comes from the other counting and optimization methods. AnTT does not prove the search tables, program-to-theorem correspondence, real logarithms, selections, probabilistic existence or asymptotic results.

### Checks for Q–Z on 23 December 2026

The private sibling directory `../erdos142-connect-2026-12-23/` contains the before and after documents, programs, input tables, complete search results, standalone proof and logs. Verify `SHA256SUMS` there. With `ANTT` set to the local `rattle/antt` directory, `./run.sh` checks the proof, regenerates the price-one catalog from the saved free sets, checks the tables and runs smaller search instances under undefined-behavior checks. Run `./verify-all.sh` for the seven checks including `./run.sh` and the additional programs below. The separate, slower `./rebuild.sh` recomputes the four price-one searches, going beyond the examples rerun in the combined script.

* **Proof scope.** With Rattle revision `3237c1496bb7566637d2bacf51c67d8c984d4e56`, AnTT checked 97 declarations with no rejected declarations and no holes. A fresh export replayed 1,357 items, 257 with native natural-number support. The export and the checker use the same kernel. All 61 deliberately changed statements were rejected at the relevant proof. The checks include the radix-9 induction, cleared carry identities, finite counting and packing implications, (99)'s accounting, the arithmetic implication from (100)–(101) to a slope estimate, and the modal increment bounds. They include the linear inequalities on every subset of $[8]$ and $[17]$ for triples, including the power bound at 17, as well as the four-term power calculation and repair implication at 17. The interval constraints are generated by enumerating equally spaced tuples. The interpretation of those constraints, the constructions, the probability laws, the Fourier and entropy arguments and the asymptotic deductions remain written proofs. There is no formal proof of N.12.
* **Rows and lifts.** Separate calculations checked 14,460 row replications and 6,432 conditional residue tests, the latter in floating point. All 3,888 and 22,674,816 combinations of units, starting residues, middle residues and label triples at $R=9,81$ satisfied the carry and separation tests. For 320 integer images on both sides of the interval, a separate target enumeration checked 39,543 progressions of lengths three through six against the source conditions.
* **Counterexamples and shifts.** Starting from the earlier 633 masks through 52 with verified rational $D=2$ witnesses, the tests covered all 249,402 centered quadratic maps at $a=1$, $p=5,7$, and 267,312 repair checks including saturated sites. Omitting the clipping term fails already at $N=7$, $B=\{0,1,3,4,6\}$, $v=2$, $p=5$, $f(i)$ the centered square. Only 0 and 6 remain, and the original triple $(0,3,6)$ was cross-row. For the 4,277 nonfree price-one optimizers, 427,700 maps at $p=5$ gave six distinct-image ties without clipping and with at least one old cross triple. These finite families do not sample asymptotic N.12 failures.
* **One magnitude and compatibility.** The full-image identity (100) passed 6,144 tests on all subsets of $[9]$ for $k=3,4,5,6$ and $p=2,3,5$, plus 1,200 seeded tests. The sign check failed on $\{0,1,3\}$ when it included only the positive sign. Both signs passed, including 1,899 optimizer tests with clipping. The enlarged-row inequality passed 680 trials, 555 increasing the row size. The support check examined all missing, single and doubled patterns for $p=3,5,7,11$. The cyclic checks covered 22,140 vectors over three shift values at moduli 3, 5, 7 and 9. Direct enumeration of all 131,072 subsets at length 17 independently verified the displayed triple minima. The common-shift minima test on the 633 masks found strict gaps for three masks at $p=5$ and 22 at $p=7$.
* **Exhaustive search.** The free ranks are inputs from the earlier N checks. Their witnesses were retested. The primary search lists 15,191 maximum sets of exact span at lengths through 128. A second implementation with explicit pair conflicts agrees through 100. An enumeration splitting by the first and last gaps agrees from 99 through 128. These checks use the same supplied free ranks. A separate direct scan through 35 uses no rank inputs or extension rule and agrees on all 699 exact-span price-one masks. At every length the reconstruction includes translations of shorter spans at equal rank and verifies exactly $3^s$ preimages for every resulting mask. Only completed lengths are used.
* **Price and projection arithmetic.** AnTT also checked the cleared comparisons in (106)–(109), the finite price-loss implication for the 23-site example, induction multiplying an arbitrary number of descent inequalities, the rank-ratio and terminal score calculations for X, and the nonzero-determinant projection in Y. The analytic input, selection and limiting estimates in W–Y are written arguments. In particular the proof of the carry probabilities and the application to all but a vanishing fraction of heights have not been formalized.
* **Height tests.** The unit-multiplier calculation for triples was tested in 2,560 subset and height combinations and 1,266 optimizer trials. A separate program integrated the continuous pattern weights exactly, compared 1,386 finite carry laws and recovered 780,178 target progressions from 146,107 image maps in 5,420 tests across $3\le k\le8$. For (113) there were 750 further trials, 1,158,486 target progressions and 2,979,960 checks of the projected third coordinate. These tests include negative sites and negative gaps. They do not estimate the sizes of asymptotic exceptional sets.
* **Repair minima.** On the 633 triple masks the search minimized the finite objective for each $1\le t<N$. Of 23,624 trials, 3,540 strictly improved on no deletions, and 124 had minimum at least $7e/10$. Enumerating all $2^{23}$ subsets certified the seven masks in W.5. For those masks all 630,784 deletion and height choices were checked also by a separate count. At length 24 a direct scan over $2^{24}$ subsets checked the counterexample to omitting selection in X.2. The finite selection tests included 1,518 copying inequalities, 5,574 prefixes using a finite menu of prices, and 202,721 tests of the residue bound with no deletion or one deletion.
* **Longer progressions.** At the earlier minimum-count tables for $k=4,5,6,7$, one saved minimizer per qualifying interior size with a rational $D=2$ witness gave respectively 142, 87, 90 and 32 masks. An exact integer branch-and-bound solver checked all 13,824 mask and height combinations. It pays a site price for deletion or a weight for each surviving support, subtracting the original progression count at the end. A separate Python checker on the same weighted instances verified a minimizing deletion and a lower bound by branching with residual edge weights limited by each available site's price. No cheaper deletion can exist in a branch if this allocated weight already meets its target. A slower search without the edge allocation bound finished $k=4,5,6$ and was stopped during $k=7$ once the independent lower bounds were available. The four-term example also passed direct enumeration of the original interval, all ordered quadruples of the mask and all its deletions at all 16 heights. The uniqueness check at length 17 uses exhaustive enumeration.


* **Two further AnTT runs.** Run `./wide.sh` to generate the 23- and 24-site proofs. It checks 20 declarations including the implications $9g\ge4(j-9)_+^2$ and $9g\ge5(j-10)_+^2$ respectively from the full triple constraints on the $j$ selected sites, with $g$ the sum of edge variables. There are 121 and 132 such variables. Giving each triple the indicator that all its sites are present supplies the intended interpretation. The standalone replay passed 62 items, 40 using native naturals. Both attempts to add one to the required lower bounds were rejected. Run `./grid.sh` for six declarations covering the cleared window comparison, start count, affine grid identity, separation and two-term inclusion-exclusion arithmetic. Its standalone replay passed 1,065 items, 70 using native naturals. All six deliberate changes were rejected. These are separate generated libraries using the same kernel, with overlapping dependencies. Neither run formalizes the counting interpretation, existence of the prime sets or the asymptotic argument.
* **Finite checks of Y.5–6.** Run `python3 grids.py`. This checked 33,792 window cases, 11,088 rational price comparisons and the failure without boundary terms. In 51 of the 66 window systems some edge attained the multiplicity bound. A separate check covered 791 grids with 1,989,120 indices, including 657 grids where at least one listed prime divided the spacing. For the third coordinate there were 408 trials with 401 completed words and 208 negative slopes. The scripts use deterministic inputs or fixed seeds.

* **Optimality, uniqueness and repair minima at four terms.** In `./unique.sh`, 36 declarations passed. The standalone replay checked 109 items, 72 with native naturals. For the 17-site interval the proof bounds 18 times the doubled score plus the number of sites differing from $B$ by $18\cdot23$. A separate check attains the score. For each height the proof bounds every deletion from below using the support inequalities and attains the same value with a displayed deletion, in units of one eighth. The 35 strengthened statements tested were all rejected. The construction of the constraints from the ordinary edges and signed quadruples is in Python. The two enumerations of supports are described in the longer-progressions check.
* **Composite moduli.** In `./refine.sh` AnTT checked eight declarations on the descent budget, the two sides of the variation distance, selected mass, union size and score loss. Replay checked 1,069 items, 73 with native naturals. All seven changed statements tested were rejected. The entropy argument, analytic estimates and limiting conclusion remain written proofs. The independent finite check `python3 refinement.py` ran 1,266 selections over the 633 masks and verified 56,970 selected mass bounds, 18,990 trimming tests, 56,970 extra modulus pairs including 18,990 with a nontrivial proper common divisor, and 1,000 moment estimates. The mass comparisons are exact. Entropies and moments use floating point. Twenty multiples of three exhibited the repeated bias of Z.3.
* **Reading the certificates back.** Run `python3 readback.py` to inspect the actual constraint lists in the main proof and the two regenerated sources for the larger triples and four-term example. The check compared 2,885 occurrences of ordinary edge constraints with direct step loops. It also compared 178 weighted support entries, including the ordinary edges, with the separate integration of the carry law. It checked the displayed witnesses site by site. Both a changed right side and a replaced progression were detected. This guards the translation to the proof inputs with an additional program outside AnTT.

### Checks for O and P on 22 December 2026

**Archive.** The private sibling `../erdos142-exchange-2026-12-22/` has the before and after files, proof source, standalone proof, search inputs, completed rows, programs and logs. Run `ANTT=/absolute/path/to/rattle/antt ./run.sh` there with the same revision and prerequisites as for N. Use `./rebuild.sh` for the expensive enumerations. The 43 previously listed checksums for N passed and the previous verification script regenerated the same standalone proof. These are checks of the saved inputs and reductions. They cannot certify an all-length conclusion.

- **Formal scope.** AnTT admitted 65 declarations with no holes. The standalone replay checked 1,264 items, 206 using native natural numbers. All 38 changed statements failed in the intended declarations. The checks cover the local cut arithmetic, power comparison including clipping, threshold identities, repair bookkeeping, finite inequalities for the 10- and 12-site examples, charge sums and stage bounds, deletion probability arithmetic, the power chord and mixed counts in P.4, the incidence and parity arithmetic in P.6, the higher threshold and geometric step in P.7, and the sparse slope accounting in (86) given the inputs. The real analysis, enumeration algorithms, selection and charging rules on actual sets, probability arguments, asymptotic counting and matching construction are written proofs or separate computations. The replay uses the same kernel.
- **Coverage of the optimizer search.** For triples, take every nonfree, nonfull size that strictly beats the other sizes on some open price interval. Retain every minimizing set at that size. At sizes with positive minimum, a minimizer using only a consecutive run of its own size $m<N$ cannot win. Removing a middle site from $[m+1]$ destroys more than $\lfloor m/2\rfloor$, the increase in count over $[m]$. Every other minimum still wins strictly at its own span. The search fixes the endpoints and recovers all translations for longer lengths with unchanged minimum. It prunes using the N minimum table for the remaining interval and the cheapest costs from two already selected sites. Those two types of edges are disjoint. Direct subset enumeration with both endpoints present agreed on all 1,645 span records through 39. Both searches use the same saved table to identify target sizes. Neither includes all ties at isolated linear prices.
- **Real comparisons.** Through length 52 there are 605 such length and size choices, 4,212 sets and 247,949 distinct unordered pairs within choices. Exact elimination gave a negative real direction for 80,130 pairs. Among 483 pairs with a quadratic support there was no negative direction for the uncorrected $Q$. Of these, 16 have no supporting price satisfying $v|V|\le4e$. Within the remaining price intervals the strengthened real comparison fails everywhere for 34 pairs, fails on part of the interval for 4, and holds throughout for 429. For this test solve $Mz=s$ for the matrix of $Q$. When $M$ is positive semidefinite and a solution exists, Cauchy–Schwarz gives the exact threshold $v^2\le e/(s^Tz)$, attained by testing $z$. A null direction nonorthogonal to $s$ would preclude any positive price. The calculation uses rational elimination, a second matrix check at the threshold, and enclosing rational intervals for the roots in (57). No paired choice tested here admits $D=3$. This also excludes higher powers on those pairs since $(1+x/D)_+^D$ is nondecreasing in $D$ for fixed real $x$ by differentiating on the positive branch. It gives no exclusion for single optimizers or lengths beyond the table.
- **Exchange tests.** Through 48, direct recounts of both outputs agreed with the incremental signed cut for 13,883,668,258 binary choices on 39,767 pairs, counting complements once. The quadratic comparison was checked at a certified price in the applicable range on 34,727 cuts. There were 16,000 separate threshold tests. The two prices in the 23-site example were independently checked on 8,388,608 subsets.
- **Charge and model tests.** On all nonempty subfamilies of the ordinary edges and every target set at $(N,k)=(9,3),(11,4),(12,5),(14,6)$, 251,635,200 paths passed the charge checks with small varying thresholds and uncharged fallback decisions. This tests the local counting rule independently of existence of a power contact. Exact deletion probabilities at $N=12,v=3$ were checked for 362 targets with slack at most one, over 5,262 nonterminal states. For P.4 the matching construction was checked over all subsets of the two mixed parts at $M=4,6,8$. The size bounds were minimized over core sizes and checked at every cardinality for $(M,D,v)=(12,2,2),(1024,8,8)$. These last examples are abstract systems only.

- **Linear mask check.** In P.6 all linear functionals on the chosen label spaces were checked at $N=19,79,319,1279$, including the zero functional. At the largest size all 817,281 pair frequencies and 43,691 edges were checked across 2,048 masks. The block inequality also passed over all subsets at $M=2,4,8$.
- **Moment check.** Uniform even-parity bit vectors gave 399 matching centered moments and seven failures at the first unsupported full-degree moment. The exact dyadic inequalities passed 4,125 terms. These finite checks are separate from the written moment estimate.
- **Sparse example.** The cyclic assignment and (86) were tested on 11,505 matching groups and 1,603,952 size choices. The large-subset estimate for the ordinary interval uses the cited theorem and is not formalized. The span search reached its time limit during length 53. Only rows through 52 were retained.

### Checks for N on 22 December 2026

**Local evidence.** The sibling folder `../erdos142-price-2026-12-22/` contains the sources, complete rows used, witnesses, rational certificates, formal proof and logs. Run `ANTT=/absolute/path/to/rattle/antt ./run.sh` there with Rattle revision `3237c1496bb7566637d2bacf51c67d8c984d4e56`, Python 3.11 or newer and Apple Clang. This checks the saved tables and regenerates the formal proof. The optional `./rebuild.sh` recomputes the expensive exhaustive searches. The table checks by themselves certify the exhibited sets and the comparisons, while the minimum and rank upper bounds rely on the search algorithms.

- **Formal scope.** AnTT accepted 56 declarations without holes. The standalone proof replayed 1,240 items with the same new kernel and native naturals. The uncached report with advice disabled recorded zero assumptions and 582 items with native answers. The separate proved kernel requires Linux and did not run in this macOS build. All 51 targeted changes failed inside the intended proofs. A rerun from the saved folder reproduced the standalone proof byte for byte. The statements cover arithmetic with cleared denominators, supporting powers in both directions at rational test points, the endpoint and insertion estimates, the triple survival inequality, threshold and packing comparisons, the central pair calculation, the stride and path sums, sampling arithmetic, digit separation and the four small score bounds in N.7. The real maximization, asymptotic arguments, geometric and combinatorial counting steps and search programs remain outside the formal proof.
- **Progression minima.** For $k=3,4,5,6,7$ respectively the completed ranges end at $N=54,48,58,58,62$. These are 8,316 size cells. Any strict improvement over the previous length needs both endpoints. The recursion charges completed edges, the minimum internal count on the undecided suffix and the cheapest forced costs for its chosen sites. Those edge classes are disjoint. Independent bit shifts over all masks through length 35 agreed on all 3,325 common cells. Every one of 2,384 interior nonfree cells strictly reversed (66) at $D=k$. This limited pattern at $k=3$ fails by length 81.
- **Ranks and propagation.** Two searches using different representations of past sites and future conflicts agreed through length 142. Two further implementations agreed through 128. All reported witnesses passed a direct progression check. For an increase both endpoints are necessary, and a remaining interval cannot contribute more sites than its shorter rank. The searches use small-mask tables for additional pruning. One implementation finished 143, where the other timed out. Only their common range is used. A sample rebuild with undefined-behavior checks (`sample.sh`) reproduced all five minimum-count tables through 35, all four ranks through 118 and the direct scan through 28. For (68) every set through length 18 was tested against the parity bounds. The propagated lower bounds strictly reverse (66) at $D=4$ through 130 and $D=5$ through 142. At $D=4,N=131,m=73$ the lower bound 123 is inconclusive. The much larger $D=24$ range in N.9 uses (69)–(70) and exact rational endpoint checks.
- **Anchors and examples.** Testing (63) at $a=r,r+1/3,r+2/3$ and $D=2,3,4,5,8,13,24$ gave 5,478 minimizing size cases including ties, of which 550 were interior. Each beat all other sizes strictly at its own derived price. The verifier also checked 4,662,516 central pair inequalities and 73,710 instances of the product identity (74).
- **Fractional and integral checks.** For each nonfree interior size winning on an open price interval, take one minimizing set and test the two endpoints and midpoint. Among 5,568 such cases the two-price bound in N.7 exceeded the best uniform packing in 277. SciPy proposed scaled primal and dual solutions. Integer checks verified both sides, the required lower bound and width at most $10^{-5}$ in all cases. A second checker (`audit.py`) recomputed the price intervals against every size, reconstructed the edges by endpoint pairs and verified every integer certificate independently of the hull and LP routines. The objectives agreed exactly in 2,412. The separate exhaustive check of (72) covered 47,963 maximal collections for $3\le N\le10$, $3\le k\le\min(7,N)$, nonempty induced edge sets and caps from one through the induced maximum degree. The stronger coefficient failed 1,233 times.
- **Limits.** Only completed lengths enter these claims. The computations do not verify A1. The long-range result is conditional on the stated finite rank checks. The lower-price obstruction in N.12 still needs a new argument.

### Checks for M on 22 December 2026

Private sibling `../erdos142-joint-2026-12-22/` contains the before and after versions, AnTT source, standalone core proof, Python checks, negative tests, verification log and checksums. Set `ANTT` to Rattle's `antt` directory at revision `3237c1496bb7566637d2bacf51c67d8c984d4e56` with the executables built, then run `./run.sh`. Python uses the standard library.

- **Formal scope.** AnTT accepted 73 declarations with zero holes. The standalone replay checked 1,266 items with the same new kernel and native naturals. A fresh run from the saved folder reproduced the standalone proof byte for byte and all the finite totals. All 65 deliberately altered tests failed in the targeted proofs. The checks include the finite indicator inequalities in M.5, the uniqueness and rank bounds on 21 sites, incidence sums, cut and path arithmetic, scaled volume and packing implications, the lower bound in (50) given its two counts, and the arithmetic underlying (51)–(53). The network construction, integration over radii, matching argument, combinatorial packing, digit construction and asymptotic conclusions remain written proofs. The replay shares the kernel and is separate from the Python enumeration.
- **Exact examples.** Python checked the score inequalities on 132,608 subsets across 9, 10 and 17 sites. The 17-site AnTT upper bound needs just 44 of the 64 progressions. On 21 sites Python enumerated all 2,097,152 subsets and compared the AnTT conditions with 100 full triples, 80 residual constraints and all 300 oriented blocking implications. It verified both lower witnesses.
- **Graph and interval checks.** Exact rational path programs with primal and dual checks were tested on 2,124 graphs including forced singletons. Among these, 109 had an odd cycle on the half sites with zero path cost and eight had a strict gap between the path relaxation and the minimum double charge. An independent walk test on 59,808 systems of at most five sites found 23,809 with contradictory implications, checked them against all assignments and extracted 217,496 simple odd cycles. The ball implementation uses rational radii and prices, with floating point only for the logarithmic comparison.
- **Optimizer scope.** For $5\le N\le11$, $k=3,4,5$ and test prices $2,3,4,6$, the search covered 257 maximizing sets including ties, 1,279 choices including the exterior, and 6,479 maximizing anchors. It exhausted pair selections on 6,439 of those anchors, testing 11,092 graphs with repetitions. Forty anchors exceeded the seven-site or 160-choice limits. A separate check of the cut and repair inequalities used 2,752 selections and 7,401 repairs. Both costs in (46) were positive on 244 selections. The mixed calculation included an extra $[12]$ example with negative $\sigma$, checked 13,206 instances of the endpoint estimate, 2,186 deletion expectations and 11,410 covers on a thirds grid at $N=5$.
- **Arithmetic models.** Direct interval arithmetic recovered all triples in the eight tests of (50). For $t=6,H=64$ the three cases $s=2,4,6$ had identical endpoint graphs and 131,072 triples each, with extra deletion prices $512,128,32$. The program built 64 families with $16,4,1$ disjoint cliques per family respectively. These are construction tests, with parameters chosen for finite verification. They do not establish optimizer status.
- **Corrections during verification.** An exploratory subset loop dropped submasks. The corrected loop agreed with a Cartesian-product enumeration on all 2,047 masks through ten sites. Forced singletons must cost one. A half-cost treatment was corrected before the final graph tests. AnTT rejected a rounding inequality missing binary bounds. The corrected version and both weight choices on $K_4$ are covered in the saved checks.

### Checks for L on 22 December 2026

The private sibling folder `../erdos142-incidence-2026-12-22/` contains the two document versions, `src/Incidence.antt`, the standalone core proof, the finite Python and C++ checks, mutation tests, `verification.txt` and SHA-256 checksums. Use the `ANTT` path and Rattle revision specified under I and run `./run.sh` with Python 3 and a C++17 compiler.

- **AnTT.** The module checked 45 declarations with zero holes, including the indicator inequalities $3|Y|\le21+e_4(Y)$ in $[9]$ and $2|Y|\le11+e_3(Y)$ in $[10]$. Python independently compared the encoded edge lists to all increasing tuples. The standalone core replay checked 1,182 items using the same new kernel and native naturals. A fresh run from the saved folder reproduced the standalone proof byte for byte, the finite totals and the first-price table. All 40 final negative tests failed in their intended proofs. A preliminary signed-digit formula counted the top case twice. AnTT rejected it at digit 4. The corrected expression was independently checked on all five digits.
- **Scope.** Formal checks include finite sums and incidence charging, product and conditional probability arithmetic under its inputs, the cover budget identity, opposite threshold arithmetic, the rank bound given the per-site deletion counts and freeness bounds, the residual inequalities, four-site counts and base-5 lifting identities. The sample existence proof, graph construction and odd-cycle argument, geometric realization, mask packing and asymptotics are written mathematics. The kernel replay is not an independent second kernel. No formal proof of A1 is claimed.
- **Finite rank checks.** Python verified the two examples on 1,536 subsets. A C++ search through $N=23$ and $3\le k\le\min(7,N)$ found eight cases where all optimizers immediately above the first price giving excess have internal free rank below the interval rank. The table is `contact.txt`. At $5\le N\le12$, $k=3,4,5$ and test prices $1,2,3,4,5,8$, Python examined 598 optimizer cases, 4,186 covers including 2,541 with outside points, and 334,880 discrete thresholds. It also checked 3,588 runs of (41), including 721 positive residual matchings. Simple graph tests up to six vertices covered 33,864 graphs on three through six vertices.
- **Sampling and construction checks.** Tests covered 4,889 finite-field tuples with 6,744 oriented separation checks on the independent ones. In five small optimizer systems 20,560 lists recovered all 70 required oriented incidences after repeated rounds. There were 118 ambiguous reports, excluded from the recovery. These tests use small field and list sizes, not the asymptotic parameters. Five digit examples gave exactly 7,648 ordinary edges on 1,872 sites in total. A smaller example at test price 3 gave rank 18 against fractional prediction 20 by enumerating all 65,536 choices on its endpoint side. Signed-sum checks covered 335,922 combinations. Of 6,000 triples of translated patterns, 2,196 passed the free and disjoint hypotheses. The checks verified expansion on those cases and found the mixed-spacing failure in L.5.

### Checks for K on 22 December 2026

The private sibling folder `../erdos142-stars-2026-12-22/` contains the two document versions, `src/Stars.antt`, the standalone replay, independent finite tests, negative tests, `verification.txt` and SHA-256 checksums. Set `ANTT` as for I and run `./run.sh` there.

- **AnTT scope.** The module checked 47 declarations with zero holes. The standalone proof replayed 1,198 items using the same new kernel with native naturals. A second run from the saved folder produced a byte-identical standalone proof and matching finite test totals. All 38 final proof mutations failed at their intended declarations. In a preliminary test the signed digit range also accepted the fourth value, as it should since $2(1)-0=2$. The final statement includes that value and the next enlargement failed.
- **What was verified.** The formal work covers integer arithmetic with denominators cleared, finite sums, insertion and deletion inequalities, the tally of sampling losses given the bounds, capped incidence accounting, transfer of the score and signed errors, digit and congruence identities, and the pair estimate given its input errors. The identification of the edges, probabilistic estimates, existence of samples and large constructions, and asymptotic implications remain written proofs. The replay is not a second implementation of AnTT.
- **Independent enumeration.** Python checked 591 original maximizers including ties at $5\le N\le13$, $k=3,4,5$ and test prices $1,2,3,5,9$. In 170 cases the score exceeded the free rank. In 26 the price cutoff was attained both inside and outside. Further checks covered 56,250 conditional price tables, 180,792 two-color cases, 400 capped allocations with 214 positive removals, and 13,282 outcomes of 782 weighted systems. Increasing the guaranteed trimming gain from one to two times the removed mass failed. One example in units of $1/64$ has $k=3,H=1,M=816,Z=448,W=1352,E(z)=256$, giving gain $728<736$ in those units.
- **Pair and construction checks.** Exact integer probability sums for (37) covered 148,554 color assignments on 60 chosen optimizers, $5\le N\le9$, $k=3,4,5$, test prices $1,2,4,7$ and color probability $1/500$. The raw incidence expectation strictly exceeded the surviving hit expectation in 32 cases. At $N=5,k=3$, price 4, the two numerators were $3{,}000{,}000$ and $2{,}992{,}001$ over $500^5$. The digit checks covered 349,524 pairs and 110,739 representations over 29,523 signed words. There were 642,660 residue tests. In 300 small two-column trials the direct ordinary-edge count agreed with the pair construction on 954 votes, missing all 75 protected sites. Only 511 of the 700 other sites received a vote across those trials. These trials test the maps and exclusions, not the large-scale coverage claim or the asymptotic price.

### Checks for J on 22 December 2026

The separate evidence folder is `../erdos142-excess-2026-12-22/`. It contains the two document versions, `src/Excess.antt`, a standalone replay, independent test programs, negative tests, `verification.txt` and SHA-256 checksums. To rerun, use the same Rattle revision and `ANTT` setting as for I, then run `./run.sh` inside this folder.

- **AnTT.** The new module checked 40 declarations with zero holes. The standalone replay checked 1,173 items with the same new kernel and native naturals. All 35 final targeted mutations failed in their intended declarations. In a preliminary check the exchange argument still passed after restricting an assumption to strict inequality. Equality is covered by the exterior score bound, so the final statement uses the weaker hypothesis and tests a further one-unit change.
- **Scope.** The formal statements cover finite sums and charge budgets, the ordinary-count and shortfall algebra, the quotient bound, averaging constants after arithmetic inputs, exceptional-period estimates, block and pattern charges, and the edited score comparison with cleared denominators. The identification and counting of progressions, Möbius inversion, probabilistic choices, simultaneous concentration, and asymptotic conclusions are written arguments. Neither A1 nor the entire construction is formalized.
- **Independent checks.** Python enumerated 1,844,388 collision-free cuts across 936 optimizer and price cases, including 469 strict score excesses. It checked the stronger multiplier inequality on 1,228,452 triple cuts. The ranges were $5\le N\le16$, $k=3,4,5$ with eligible periods and prices $1,2,3,4,7,11,100$, plus $N=20,k=3$ at $1,2,3,4,5,7,9$. These are test prices. With all eligible periods in each case, (29) never improved on $m-r$ at a strict excess. Direct comparison of the unit sum and its product expression covered the 2,047 odd orders from 3 to 4,095. There were 13,362 step tests and 420 direct enumerations over all lifts. The three small optimizer examples in J.2–J.3 were checked against exact ranks.
- **Construction checks.** The programs also tested the two-color pattern on 24,552 mixed wraps and 65,022 candidate completions, checked 5,032 affine maps, 460,800 block inequalities and 118,543 finite exchange cases, and tested patterns from small maximum sets at $k=3,4,5$. The finite examples test the geometry and arithmetic only. No second kernel or independent outside review is claimed.

### Checks for I on 22 December 2026

The private sibling folder `../erdos142-evidence-2026-12-22/` contains the before and after documents, `src/Orbit.antt`, the standalone proof, independent finite tests, mutation tests, `run.sh`, `verification.txt` and SHA-256 checksums. It is separate from the 21 December archive. To reproduce the checks, set `ANTT` to the absolute path of a built `rattle/antt` checkout at revision `3237c1496bb7566637d2bacf51c67d8c984d4e56` and run `./run.sh` in the evidence folder.

- **Formal scope.** AnTT checked 24 declarations with zero holes. The standalone replay accepted 1,127 items using the same new kernel and native naturals. All 14 targeted edits failed at the intended proof. The macOS run did not use the separate Linux kernel. The statements cover arithmetic consequences of the count and score hypotheses, period uniqueness in the two possible ranges, the parity replacement, digit arithmetic, squared-error summation and the deletion and packing inequalities. Rational prices are encoded after clearing denominators. The affine counting bijections, choice of maximal families, contact at a real price, probabilistic construction, distinctness of charged triples and limit arguments are written proofs.
- **Separate enumeration.** For $5\le N\le13$, $k=3,4,5$ and primes $N\le p<N+8$ with $p>k$, Python compared preimages under all affine maps with modular counts in 144,832 cases. It tested 694,128 optimizer cuts across six prices and 212 packing orders, 72 with saturated sites. For shorter periods through $N=16$ it checked 63,328 residue sets, 1,888 direct translation comparisons and 39 packing cases, four at composite periods. The independent parity check covered 209,627 endpoint and partner assignments at odd moduli through 35. A seeded test of the four blocks used a maximum free seed in $[13]$, 3,360 maps with clipping and deletions, and checked 19,639 distinct-within-map replacements. These tests cover finite instances of the mechanism. They cannot certify the asymptotic example or A1.

### What was checked

| Record | Coverage | Limits |
|---|---|---|
| Lean | Finite cut and crossing lemmas, score-to-quadratic comparison, fixed-excess reduction and selected arithmetic statements. | The missing liminf in A1, the complete estimator algorithm and analytic iteration are outside those results. |
| AnTT up to the original-dilation work | The whole-library log reports 722 declarations with no holes, 36 standalone replays and 283 rejected mutations. | The replays use the same kernel and native naturals. The real interpretation of interval names and several matching, selection and limit arguments are written separately. |
| AnTT for D4–D5 | The later 16-module project reports 263 declarations, including 76 reused ones, with zero holes. Both kernels accepted the 1,619-item proof with native naturals. All 29 targeted mutations were rejected. | The finite failed-list theorem and cancellation are covered. The asymptotic deductions and the value of $W$ remain separate. The project totals overlap. |
| Exhaustive examples | Small ranks, signs, rounding, endpoint failures, host examples and subset tests check precise finite claims. | A finite search cannot supply the missing quantifier over all sufficiently large lengths. |

The table above reports earlier runs. The original consolidation checked the source references and the archived tree. It did not rerun the mathematical proof suites. The detailed logs are `antt19/verification-722.txt`, `carry21/direct/verification.txt`, `inverse21/verification.txt` and `inverse21/VERIFY.md`. Use `docs/audits/REVIEW_21.md` for the 21 papers and `research/continuation/PROOF_DEPENDENCIES.md` for their later extensions.

### How to continue

For each new result, update the appropriate section of this file with its exact hypotheses, conclusion, proof or evidence, limits and the next step it permits. Keep a counterexample beside the inference it blocks. Mark superseded statements with the correction. Preserve any original proof and verification artifacts in a dated snapshot.

Before combining results, check the same $k$, interval, prime or stride, dilation, optimizer, permitted deletions, and error scale. Distinguish one chosen near-maximum set from every such set. Check whether two assertions hold simultaneously or only after different selections. Stop a repeated approach unless it changes an assumption, improves the necessary rate, or resolves a missing implication.

| If the next result establishes… | Then use it here |
|---|---|
| A cheap cover in (39) on an exceptional sequence | Use (43) or (51). For M.8 check the mixed surplus in (52), keep full progression supports and distinguish marked from unmarked labels. |
| An exchange on the copies of O.4 | Compare the **same** exchange with (79). Track the degree cap, the removed boundary and common sites, and the actual imbalance. |
| A proposal for (118) | For triples first apply (125) to pairs $t,2t$ and (142) to each orientation even when the double is outside the grid. Check (132) at the AB.2 selection and (137) at the actual divisors of each height. Compare with (134) before inferring a cheap repair from the old edges or small-modulus histograms alone. |
| A repair at many heights | Check (118) and (123) for the eligible heights and removable residue classes. Check (108) including its old-pair exclusion. Use the same price, length and optimizer in (112). Count the score lost after the repair, including the credit for removed ordinary edges. |
| A new height test for triples | For (102) count both signs. Check the same deleted set against (102b) and verify the scale in T.2. |
| A proposed set of row shifts | Recover the single vector in (103). Include the formerly empty classes required by (104) and the actual clipping cost. |
| A proposed bound on signed defects | Use (92)–(94) with the actual spacing and signed quotient on the same set. Keep the multiplier and unit quantifiers. |
| A proposed sampling argument at N.12 | For near optimizers use (80). For random restrictions check the independence order and host error in (84)–(85). P.6 rules out pairwise independence alone. |
| A competing set with too few progressions at a different size | Use (57) with the same selected optimizer, price and length. A first-contact optimizer from E need not satisfy (57). |
| A cover and exterior set for (39) | Check all mixed edges. Verify that the price excess, threshold cost and graph repair together are at most $o(m)$ for the same choices. |
| A structural restriction on residual matchings in (41) | Retain the original length and price. A maximal disjoint family need not be induced. |
| An improvement of (29) or (32) at a genuine optimizer | Verify the coefficient $2^k\eta$ in A1. Check (31) and identify exactly which ordinary edges excluded by J.5 the proof has to use. |
| A sufficiently small density gain on a subsequence with persistent excess | Apply B1–B2, then A1–A3. |
| Joint row samples with the C3 errors on typical primes | Deduce small $P$. Still bound $y-s$ and find the contradiction beyond C1. |
| A universal lower bound for the original $W_p(A,q)$ | Check whether it excludes C2. An independent argument is required for all joint samples. |
| An enlargement of a near-maximum row | Verify that the enlarged free set stays in the allowed interval and the gain exceeds the deficit plus boundary and cleanup losses. |
| A matching gap or small template library | Supply the missing link from the actual exceptional sequence with the required rank, edit and cut hypotheses. |

### Local snapshot

The source inventory covered 102,192 regular files, 8,144 directories below the root and 22 symbolic links, including Git metadata, local work, dependencies, earlier runs, render outputs, histories and duplicate snapshots. This document consolidates findings relevant to #142. The archive preserves the complete earlier material, including the superseded claims, separate group paper, raw evidence and the original handoff.

The project uses a local one-file sparse checkout. The starting revision was `a7b1ae9a85961b61388ea6e60ca9bef9df2559fd`. Original local edits and untracked research are also in the Git stash labeled `Erdos 142 before the one-file view, 21 December 2026`. The archive retains ignored files and original permissions. Keep it private.

**Read a proof without restoring the tree.** In this repository the command below reads D4 from the local stash snapshot. For the other sources, use the same prefix ending in `^3` for originally untracked notes, the hash without that suffix for the three edited root documents, or the starting revision for unchanged tracked files.

    git show 'a28175b20cdf4db27e2c4a8a1bbed08b29ba16a9^3:research/continuation/inverse21/README.md'

The one-file view is local. The compressed snapshot preserves all sources independently of the stash.

**Exact recovery.** From the project root, the following commands verify the archive and extract it into a new, private sibling directory. They leave this working document in place. The archive has its own original Git history and working state.

```sh
(
  set -euo pipefail
  umask 077
  cd ../erdos142-archive-2026-12-21
  shasum -a 256 -c SHA256SUMS
  destination=$(mktemp -d ../erdos142-restored-XXXXXX)
  zstd -dc original.tar.zst | tar -xpf - -C "$destination"
  printf '%s\n' "$destination"
)
```

The original root handoff is `NEXT_AUTONOMOUS_ACTION.md`. The predecessor map is `research/continuation/PROOF_MAP.md`. The snapshot was test-extracted and compared by path, type, permission bits, file size, SHA-256 digest and symbolic-link target. For mathematical use, start with this document and consult the original derivations only where needed.
