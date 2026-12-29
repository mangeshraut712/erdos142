# Erdős #142 research plan

**29 December 2026 · Open** · [Proof summary](FINAL_SOLUTIONS_AND_PROOFS.md) · [Full working record](ERDOS_142.md)

**Translation arrays, (381)–(384).** [CB](ERDOS_142.md#cb-many-translations-at-each-height) separates the defects of different tests. Under the BF density and B1 gap hypotheses, for fixed $0<\eta<1/2$ and $\rho=g/n$ this gives $M\sim\rho^{-1/2+\eta}$ tests with at least $(1-o(1))\delta g/3$ paths each and globally distinct marked pairs. The tests use separate switches. To contradict the gap, seek an upper bound below $M(b-|Z|)$ in (383) by counting only triples extending to active progressions. This bound and (259) remain open. [Checks](../erdos142-shift-grid/checks.log).

**Translation checkpoint.** [CA](ERDOS_142.md#ca-switching-a-single-maximum-by-translation) separates two tests. For (377) keep one translation for all heights and count the forbidden choices caused by the frozen boundary. For (378) discard the boundary, use $t=4h$ separately and seek a separator smaller than the rank gap. In the parity trial separate ordinary crossings of defect $8h$ from mixed crossings of defects $3h,5h$. Target the number of distinct path indices needed to intercept both kinds. The marked pairs in (380) alone need not be mixed payments.

**Conflict checkpoint.** [BZ](ERDOS_142.md#bz-paying-for-conflicts-between-two-rows-in-259) returns to the original cost (259). Seek two maxima with few rows confined to the intersection. After covering those rows, try to concentrate incompatible omission pairs on a small set of actual payment resources in (370). Use the residual perfect matching test in BZ.5 to change the ordinary projection. A global pair can pay only when both sites occur in one constituent row. Without a common projection use (375), including larger obstructions. The conditional packing (374) is a lower bound that the independent upper estimate must contradict.

**Parity checkpoint.** [BY](ERDOS_142.md#by-splitting-the-new-sites-by-parity) gives two tests at budget $J=d_0-2d$. First choose the odd omissions to reduce the cost of hitting pin labels. For $k=3,4$, look for a small cover of ordinary labels projecting to equal-parity pairs on paths joining the ends of mixed terminals. Every surviving odd cycle needs such a pair. In (368) weight common sites twice. For larger $k$ account for the extra pins in BY.4 or use (367) directly. The target is a total below $J$ in BS near equality. The larger-loss branch and the identical-copy cost (259) remain separate.

**Insertion checkpoint.** [BX](ERDOS_142.md#bx-insertion-obstructions-for-a-genuine-price-optimizer) gives a test before choosing any omissions. Start with the new even sites $X$. Separate singleton obstructions, including blockers avoiding every label. For the remaining $u$ sites compare the distinct minimal external supports with $u^2/(4d)$ when $u\ge2d>0$. For (360) seek a set of $o(G)$ physical sites after whose removal every remaining minimal obstruction uses only ordinary progressions. Keep the original labels fixed while removing blockers. This targets BS near equality only.

**Simultaneous packing checkpoint.** [BW](ERDOS_142.md#bw-leaving-one-site-of-each-mixed-progression-unmatched) reaches the original demand on all BF heights for triples and four terms under the BF hypotheses. Seek a compatible even set $C$ and a projection for which every candidate packing has some representatives $T$ and some $U\subseteq W$ with $|N_H(U)\setminus T|<|U|$. This would contradict the rematching conclusion. Alternatively find a cheap terminal cover in (352). For $k\ge5$ the full-family constant in (356) still loses too much. The subprogression result BG remains available.

**Restoration checkpoint.** [BV](ERDOS_142.md#bv-restoring-old-sites-along-directed-paths) applies without assuming large overlap. For each ordinary projection fix its matching before testing mixed conflicts. Seek a set of $o(G)$ physical sites meeting all witnesses of depth $\lceil4s/G\rceil$ in (349). Count the progressions that supply each arc and terminal. A site used only in defining the matching does not remove the routed arc. The larger-loss case remains separate.

**One-row checkpoint.** [BU](ERDOS_142.md#bu-replacing-one-row-and-keeping-the-other-flexible) recovers an allowance $G/2+o(G)$ in the BS near-equality case. At height one put a genuine free maximum in the even row. Test the remaining odd-row cost (341) against $G-d_1$. For (343), first measure $s$ for a maximum with largest overlap with the old even row. If $s=o(G)$, seek a positive fraction of available sites with bounded conditional degree. If overlap is poor, (341) still applies. This is a separate route from the identical-source bound (259).

**Shorter-rank checkpoint.** [BT](ERDOS_142.md#bt-transferring-a-matching-to-many-first-halving-tests) yields a test at reselected lengths. In the many-step alternative compare the actual crossing counts in (330) with the deficit $d_i$ in (334). Seek a step where the deficit fits the BR budget, or a cover using both copies with different omissions. In the complementary case (336) excludes BS near equality but leaves growing-price excess unresolved. The fixed positive loss alternative also requires a separate argument.

**Transition checkpoint.** [BS](ERDOS_142.md#bs-a-transition-near-price-one-at-the-first-halving) uses the additional price in (324). At near equality test the induced matching against F, using (328) for larger multipliers only with the extra dyadic hypothesis. Check whether the disjoint parent edges, with $o(G)$ crossing either partition, admit a local enlargement. At the shorter length the BR price has only $o(g)$ omission indices, which can still exceed the demand. For prices above the transition subtract the full deficit in (326). Separately seek a cover in the larger-loss branch where this matching conclusion is unavailable.

**Omission checkpoint.** [BR](ERDOS_142.md#br-using-ordinary-progressions-to-pay-for-mixed-words) supplies a matching test on shorter optimizers. At price one seek a grouping in (318) below the threshold in (259). At the price in (321) charge the size deficit first and test (320) with the actual clipping and pair counts. Inspect which groups share eligible omission indices. A large matching requires many independent choices, and BQ does not guarantee these choices at the shorter length. Separate that sparse case from the case of many ordinary edges.

**First-halving checkpoint.** [BQ](ERDOS_142.md#bq-one-length-for-the-original-cap-and-the-whole-price-interval) retains the original cap and allows any fixed $c<\log a$ at starting excess $a$. Use the actual loss in (313) when testing the one-height cover. At near equality test (316) by comparing parity and consecutive restrictions of the same optimizer. Both have deficits negligible on the scale $e/t$. A contradiction limited to this case leaves larger losses unresolved. Do not impose (57) on this price without an additional argument.

**Two-partition checkpoint.** [BP](ERDOS_142.md#bp-testing-all-smaller-strides-at-one-rank) excludes near equality at every $q$ above $(1+\epsilon)\log N$ through $T$ on BO lengths. Use (309) to select a halving with a certified gap. Test covers at that actual pair of lengths with its own clipping costs. A cheap first height only at the original length need not occur at the selected index. For smaller $q$, test the simultaneous divisor conditions (307) against occupancy of the same optimizer. The fixed-$q$ cases and the upper bound in (259) remain open.

**Joint selection checkpoint.** [BO](ERDOS_142.md#bo-a-joint-selection-and-a-test-for-sparse-rows) gives the row penalty (299) and stability estimate (302) at the same length as a halving gap. In the small-loss case test whether a priced maximizer satisfying (57) can have positive edge shares in both parity rows and both consecutive halves. At the minimum slope, focus on steps divisible by two inside the two halves. Outside the small-loss case, seek an upper bound at the enlarged demand using the actual loss. Keep the priced parent distinct from a free half-set. BN and BO need not choose the same length.

**29 December checkpoint.** [BN](ERDOS_142.md#bn-restarting-b1-at-a-short-row) allows any fixed row floor $b<1$ close to one under A1 failure. Choose $b$ before the excess $a$ and the sequence. Do not assume the archived low prime mean at a fixed threshold below $b$ on that selection. Test (166) at the actual gap $\Delta$, which may shrink relative to the chosen floor as $b$ changes.

For (259), separate the two cases in (296). When $A(N)>1+\epsilon$ and $b>1/(1+\epsilon)$, seek a single height with cover $o(g)$ or a cost below the enlarged cap for $D$ bounded. When $A(N)\le1+\epsilon$, retain the original demand and test directed switches on genuine maxima with the exact clipping loss. A contradiction in only one case leaves A1 unresolved. [Review and checks](../erdos142-review-2026-12-29/README.md).

**Switching checkpoint.** [BM](ERDOS_142.md#bm-a-directed-cut-bound-over-genuine-optimizers) lets a directed cut choose among genuine maximum sources. Test both parents and the allowed switches. Use the true height multiplicity after switching. The first target is a cut in (288) with the height payments included and total below (259). Alternatively seek the bound (287) using grouped payment events. The examples in BK and BL rule out recovering the exact cost from marginal residue counts alone.

**Combined cost checkpoint.** [BF](ERDOS_142.md#bf-eliminating-internal-words-with-one-common-deletion) restricts the search to a source with distinct residues where a pair is active on at most $k$ heights. Seek a direct arithmetic construction covering the realized crossing words at one height for less than $ks$ sites before using up the common deletion budget. On other moduli use [BH](ERDOS_142.md#bh-the-exact-saving-from-sharing-deletions) to measure savings net of both excess costs. Optimizing one side first can lose the only saving. [BG](ERDOS_142.md#bg-simultaneous-saturation-on-a-whole-arithmetic-progression) shows what any proof via lack of simultaneous packings must overcome.

**Testing (259).** [BE](ERDOS_142.md#be-testing-259-by-residue-classes) separates costs at heights divisible by one odd modulus. Use the same retained heights across columns. Bound the realized crossing words directly and allow them to share sites with internal words. By (264), restricting the occupied residues to a modular free set would already cost too much on most moduli under the stated sampling scheme. A modular witness alone gives no prescribed ordinary lift.

**Odd heights checkpoint, 27 December.** [BD](ERDOS_142.md#bd-odd-defects-and-bipartite-matchings) optimizes projections onto opposite-parity pairs. The exact identity (253) means that replacing a cover by a matching still requires an arithmetic estimate. Seek a specific projection and cut costing less than $\delta g-b_h/2$ on one full clipped height, or a common pair set and cuts meeting (259). Use (257) for consecutive odd heights in the triple case.

**Packing checkpoint, 27 December.** Use [BB](ERDOS_142.md#bb-pair-covers-and-the-cost-of-stopping-the-rounds) to seek prices with $T_s=o(M/r_k(M))$ at the original demand $s=\lceil\delta g/(16k)\rceil$. The converse uses $2ks$ and cannot be applied at unchanged demand. For triples check any proposed argument against [BC](ERDOS_142.md#bc-what-optimality-alone-forces-for-three-terms). A successful small odd packing bound must accommodate (252) and distinguish the two multipliers in (251).

**27 December checkpoint.** [BA](ERDOS_142.md#ba-removing-repeated-sites-and-extra-linear-relations-at-every-fixed-length) bounds how many heights can use a fixed pair of sites. The next test is to bound the number of rounds of (243) on an actual maximum free half-set. A useful upper bound must beat the proved lower bound, even after one common deletion. Retain the forced relations of (240) when testing configurations. The quantitative assumption in AG.2 enters only the strengthened version.

**Next proof target, 26 December.** [AY](ERDOS_142.md#ay-a-prime-weight-test-on-one-actual-shorter-optimizer) gives a one-length test (227). [AZ](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) gives a single-height test per doubling in (231). The first free halving alone would suffice for a contradiction if two optimal sets could be interleaved at one odd height with total repair and clipping cost $o(r_k(\lceil N/2\rceil)/\log\log N)$. For triples, AZ.8 forces disjoint representations of a common exact sum for every prescribed class over a range of odd moduli. Use (238) to count each site only once across different moduli. The missing estimate is an upper bound on the weighted losses from discarding types and clipping. Keep the dependence of the exceptional heights on the set explicit.

**Exact occupancy checkpoint, 26 December.** [AR](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) obtains a rank-only test at a common price and bounds a weighted sum of inverse powers of the rank ratios in (199). Check any proposed proof against [AT](ERDOS_142.md#at-all-affine-restrictions-and-zero-qualifying-weight). Affine restrictions of real sets alone permit zero qualifying primes. Use the freedom to insert or exchange sites outside the generating sets, as in AU, and retain the reoptimization saving from (193). The missing step is to force a violation of (197) or (199), or rule out a failure by a different argument. The initial scores excluded by AV cannot supply the prime family. [AW](ERDOS_142.md#aw-a-sharp-partition-bound-for-mixed-prime-strides) permits the cutoff $(4/3)H\log N$. [AX](ERDOS_142.md#ax-an-improvement-using-the-end-occupancies-of-a-genuine-optimizer) uses partial partitions to beat the full-partition obstruction at positive penalty fractions. Track the fraction $e/(v C_v)$ explicitly when applying these results.

**Prime weight checkpoint, 26 December.** [AN](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) counts the primes certified by one shorter interval. Seek witnesses at common $t,\eta$ and count their union without multiplicity. The model (176) survives comparisons of integer step counts even under repeated subdivision. A possible next test is to retain the exact occupancy and edge counts of the restricted parent set in each row, including how the same occupied pairs determine triples across different moduli.

**Threshold checkpoint, 26 December.** [AM](ERDOS_142.md#am-an-exact-threshold-for-166) separates the individual strict test from the required prime weight. An endpoint test is only sufficient. Use the exact inverse ratios in (168) and compare the same tolerances with (170). The next missing input is an upper bound on enough shorter rank or row-score curves under B1. A single successful prime or another upper bound on the qualifying weight does not prove that input.

**Nonflat checkpoint, 26 December.** [AL](ERDOS_142.md#al-one-set-of-residue-tests-for-the-entire-price-interval) proves a common comparison across all prices. The earlier two-line score model fails it. Use AL.4 for a new numerical test. The immediate target is a lower bound on the missing row score in (166), or a contradiction from the simultaneous row optimizers when that shortfall stays small. Keep the rank gain and the reduced-price score gain separate.

**Squared-window checkpoint, 26 December.** [AK](ERDOS_142.md#ak-squared-window-deviations-overcome-bounded-additive-errors) excludes the bounded perturbation of AJ.3. Stop using that profile as a surviving test. Use AK.4 to test any argument based only on the largest rank deviation. The open problem is to control nonflat profiles on the same selected lengths, possibly by retaining the individual stride contributions before taking the maximum over lengths.

**Shared-site checkpoint, 26 December.** [AJ](ERDOS_142.md#aj-shared-sites-in-sliding-residue-windows) rules out the exact AI profile using sliding windows. Use the perturbed profile in AJ.3 for the next test. A single unit of slack in the middle rank can absorb the entire free-set charge. Seek a bound that controls multiple window deficits jointly without paying that unit per window. The selected-length argument must work without assuming a plateau.

**Block checkpoint, 26 December.** [AI](ERDOS_142.md#ai-counting-blocks-with-genuine-score-excess) proves the sharper score count and exhibits a numerical model saturating its order. For any proposed contradiction, check first whether it also applies to the model in (157). A useful next test must use additional information. For instance derive restrictions on how the same occupied sites can support the joint counts for intersecting residue classes, before summing away their identities.

**Joining checkpoint, 26 December.** [AH](ERDOS_142.md#ah-the-exact-cost-of-joining-two-free-pieces) proves the finite minimum and the desired rate on most dyadic blocks. Both halves must be allowed to lose sites. Focus next on why fixed score excess could or could not concentrate in AH.4's exceptional blocks. A result about typical lengths alone cannot finish step 1.

**First question.** If an interval really has a fixed excess at price $H$, can the same interval retain it after every useful subdivision? Start with B1 and B2. Keep a separate search for examples that defeat the proposed estimator. The immediate deliverable is a proof or obstruction at the scale below.

## What the public evidence supports

These are distinct published examples. The plan below is our adaptation. The reports do not establish a single internal OpenAI procedure.

| Public example | What happened | Action for #142 |
|---|---|---|
| [OpenAI and collaborators, early science experiments, §§II.2 and IV.1](https://cdn.openai.com/pdf/4a25f921-e4e0-479a-9b38-5367b47e8fd0/early-science-acceleration-experiments-with-gpt-5.pdf#page=54) | Literature searches used mathematical statements. For #848 an AI suggestion about one exceptional element combined with prior public comments and human arguments. The authors also describe missed obstructions. | Search by inequality and regime. Ask what one exceptional interval forces on all its subdivisions. Preserve failed steps with witnesses. |
| [OpenAI, unit-distance problem](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) | A general reasoning model found an infinite construction using algebraic number theory. External mathematicians checked the proof and wrote companion remarks. | Give disproof of A1 its own track. Require an unbounded family and an independent check of its denominator. |
| [OpenAI, AI as a Scientific Collaborator, p. 9](https://cdn.openai.com/pdf/f4b4a5da-b2de-418d-9fcd-6b293e9dc157/oai_ai-as-a-scientific-collaborator_jan-2026.pdf#page=9) | The report describes informal proof generation followed by formalization and correction in Lean. | Write down the exact theorem before formalization. Compare the checked statement with the intended quantifiers and assumptions. |
| [OpenAI, Quasipolynomial Bounds for Arithmetic Progressions](https://github.com/openai/math/tree/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026) and [Lean scope](https://github.com/openai/math/blob/main/lean/docs/159.md) | The manuscript states a quantitative bound on $r_k$. The selected formal statement concerns divergent reciprocal sums. | Use the quantitative estimate as a named external hypothesis in AG. Test separately whether any argument controls ratios at nearby lengths. |

## What must be proved

Fix $k\ge3$ before taking limits. Specify $f_k$ independently of the unknown optimum. Require $r_k(N)/f_k(N)\to1$ over all integers. The [formal-conjectures entry](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/142.lean) labels the problem open. Its displayed answer placeholder has only an $N$ argument. Our formal target must explicitly allow dependence on $k$. The original problem page was inaccessible during this review.

Use the notation of [A](ERDOS_142.md#a-the-estimator). The local candidate is $D_G$. A1 would imply its asymptotic correctness by the finite squeeze in A2. A3 supplies the separate approximation algorithm. Keep these obligations separate.

Two nearby results delimit the search. [Morris, Ortega and Rué, Theorems 1.3–1.4](https://arxiv.org/html/2607.17746v1) distinguish a sharp counting exponent on a subsequence for $k\ge5$ from a constant-factor exponent for every length. [Yang, Theorem 5.2](https://arxiv.org/pdf/2611.39808#page=21) addresses typical lengths. Check the exceptional lengths themselves before using any counting theorem. A statement on logarithmic density one can miss every member of an unbounded exceptional sequence.

## Work in priority order

### 1. Try to close B2 on the lengths chosen by B1

Assume $C_H(M_0)\ge a r_k(M_0)$ along unbounded $M_0$ for one fixed $a>1$. Reproduce B1's selection, including its change of price and rounding. At the selected $N$ put
$$
 T_j(N)=\frac{\log\log N}{\log j}
 \log\frac{\rho_k(\lceil N/j\rceil)}{\rho_k(N)} .
$$
B1 gives $\liminf T_j\ge\log a/(2(4k-3))$ for every fixed integer $j\ge2$. Start at $j=2$. Seek a subsequence with limsup strictly below this constant. A bound tending to zero suffices.

* First write the exact subdivision deficit $2r_k(\lceil N/2\rceil)-r_k(N)$ as the loss from joining two free pieces, allowing edits in both pieces. For odd $N$ remove the single overhanging site and account for it.
* Try to construct two pieces of size $r_k(\lceil N/2\rceil)-o(r_k(N)/\log\log N)$ each, with a hitting set of size $o(r_k(N)/\log\log N)$ for all crossing progressions. Their union after deletion would meet the rate. Count all positions of a crossing progression. A failure for one chosen pair cannot exclude other pairs.
* Test each proposed scalar argument against the profiles in B2. Stop if the proof only gives $o(1)$ in the unscaled logarithm or changes to lengths where the excess disappears.

**Deliverable.** A joining lemma with explicit errors, or a counterexample to a precisely stated joining rule. Record the retained excess and subdivision on the same line.

### 2. Try to disprove the estimator in parallel with the proof idea

Seek $N_i\to\infty$, fixed $\delta>0$ and actual sets $B_i\subseteq[N_i]$ with
$$
 |B_i|-e_k(B_i)/H(N_i)\ge(1+\delta)U_i,\qquad U_i\ge r_k(N_i).
$$
The comparison needs a certified interval upper bound. A lower-bound construction for $r_k$ cannot serve as $U_i$. Start with the digit examples in L and the paired constructions in AC. Enumerate carry cases, boundary edges and outside insertions. Discard a family if its gap vanishes or only compares with the free rank inside $B_i$. A valid family would refute A1. Reassess $D_G$ separately in that event.

### 3. Use the optimizer route only with a quantitative target

For all $k$, N.12 asks for $L_0\sum_{x\in B}\deg_B(x)/(vm)=o(1)$ under (57) and the fixed excess. Since the sum equals $ke$, this conflicts with (55). AG bounds absolute size and leaves this normalized ratio uncontrolled.

For triples, a sufficient objective under Y.6 is one grid satisfying (118) with $M_t\le(\log 2-\eta)e$ at every height for fixed $0<\eta<\log 2$. Prefer a grid contained in $[a,2a)$ to avoid (125). Use the same optimizer, price, original screen and height cap throughout. Deletions may depend on height.

**Direction check.** AF proves cheapness implies many incidences at $2t$. Proving few incidences there rules out the cheap height. It cannot supply the cheap grid required by Y.6. Use AF to eliminate failed constructions early. Pursue this branch further only with a mechanism producing cheap repairs, or with a separate argument forcing cheapness from excess.

### 4. Verify the shortest complete chain

1. Save a statement, its negation, every hypothesis, the error scale and the exact downstream step. Separate external inputs from local deductions.
2. Start the next Lean work with AG's residue partition and double count. Then formalize the joining implication from step 1. For AF the missing formal step is the construction and count of the image sets in (143)–(144).
3. Enumerate small instances independently, retain ties and test one deliberately false strengthening. Report ranges, failures and hashes. A finite pass supplies no limit theorem.
4. Review each implication from the conclusion backwards. Check $k$, length, price, optimizer, screen, rounding, order of quantifiers and uniformity. Obtain independent mathematical review before announcing a resolution. Record any external feedback only after it exists.

**Completion criterion.** Update the [proof summary](FINAL_SOLUTIONS_AND_PROOFS.md) only with proved implications and clearly labeled assumptions. Mark #142 solved only after an independently specified candidate has a complete all-length relative-error proof in the claimed range of $k$.
