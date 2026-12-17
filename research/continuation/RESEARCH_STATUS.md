# Private continuation of Erdős 142

Opened 14 December 2026 at 07:21 UTC. Work in progress. The full asymptotic problem is open in this research.

* The working branch codex/sparse-counts-142 at 61362eb1fac09d59f0da5765848fceede614be73 was clean. The release checkpoint matched all 1,586 recorded file hashes. The 14 December two-page review was read. The distinct local main branch includes a subsequent integer widening but omits this branch's small-set paper. No branch was changed.
* The superseding December corrections apply. No reliance on the withdrawn universal chirp bound, control of physical shifts for quadratic cells, or the asserted independent October closure. The local four-term logarithmic result is a consequence of an external theorem. None of these settles the asymptotic question.
* Work tracks cover upper estimates, lower constructions, exceptional drops, sparse counting, counterexamples, all fixed lengths, and formal verification. Audit subfolders hold independent model-assisted work, not external peer review.
* Snapshots preserve source and evidence, which can include drafts and failed tests. Only results explicitly listed in VERIFIED_RESULTS.md should be used as conclusions. No public submission or distribution is authorized.

## 14 December, 08:01 UTC

The pinned public proof was replayed in a fresh Lean kernel for six selected roots and the December 13 numerical and symbolic suite completed with status 0. This did not rebuild every public source from scratch. The public reciprocal-sum theorem and the written quantitative theorem have different density exponents.

A second pair of small-subset certificates is now available in [SPARSE_COUNTING.tex](SPARSE_COUNTING.tex). The rational critical-cut implication is proved in Lean. It is unknown whether this pair agrees asymptotically at every length. Work on sparse arithmetic examples tests how important the near-extremal size condition is. The proof and computational status of each geometric candidate are being checked separately.

## 14 December, 08:58 UTC

* The refined rank statistic now gives a computable two-sided bracket for every length. Its mean logarithmic error vanishes on all sufficiently wide multiplicative intervals at fixed sampling parameter. For growing parameters the width has to grow fast enough. This leaves pointwise exceptions.
* For integer sites the short independent-tuple count has matching logarithmic estimates whenever the tuple length tends to infinity and is negligible compared to the effective support. In particular this applies at the first crossing and its predecessor in the sense needed to prove $F_g\sim U_g$, where $U_g$ is a continuous optimization with an entropy budget. The comparator $U_g\sim r$ remains open. The short-count arguments use the external Kwan–Pham upper estimate and an adaptation of the public greedy method. Their written proofs and independent internal checks are recorded separately.
* A second fresh kernel pass covered the balanced proof schedule for the earlier reciprocal-sum work. The proof obligations of that replay overlap the first. New one-sided geometric constants and their proofs remain under review.

## 14 December, 09:25 UTC

A finite unweighted supersaturation profile now suffices for the original stopping rule. A second rule needs only a linear lower profile and admits deterministic computation using short lists of sites. The [proofs](UNWEIGHTED_PROFILE.tex) and [algorithm](SAMPLE_OPTIMIZER.tex) passed the internal [independent review](audit/sparse/PROFILE_AUDIT.md). A central finite comparison with the true independence number is checked in Lean. The required lower profiles on all intervals remain open. The worst-case entropy relaxation at very large penalty is controlled separately. Further work is focused on removing the outstanding hypotheses and improving the two actual density bounds.

## 14 December, 10:22 UTC

* The upper research now gives a simultaneous local density-gain alternative. The additive second-moment step was checked in Lean. Turning this into an improvement in the limiting exponent still needs a gain that pays the ranks through all later restrictions.
* The leading coefficient of the sufficient supersaturation condition has [sharp induced examples](audit/PROFILE_PARENT.md), including longer arithmetic progressions at exactly the bit-length scale in the question. These examples leave open every full-interval assertion. The proof was checked separately and finite pattern and lift tests have been reproduced by different methods.


## 14 December, 10:52 UTC

The three-term construction now gives a coefficient smaller than $2.1514605496$ on the square-root side of the logarithmic loss. Its [proof](LOWER_BOUND_RESEARCH.tex) uses the preceding stages and a new simultaneous cut on the high input. The 918 new linear implications were checked with exact rational combinations, a separate Z3 feasibility check and Lean kernel reduction. Both signed integer volume calculations give the same margins. The argument leaves the power gap open. The current focus is on reducing the loss per upper-bound restriction and on all-interval consequences of the counting and defect tests.

## 14 December, 11:40 UTC

An exact marginal constraint in the shift sampler now gives a [new Gaussian posterior estimate](PREDICTIVE_LAWS.tex), also on sufficiently fine lattices. It avoids any explicit dimension loss at this stage. The unknown transfer to repeated arithmetic restrictions is essential. The earlier geometric bound survived a third independent calculation. Further candidates and a result for increasing progression lengths are undergoing internal review.

## 14 December, 12:37 UTC

The Gaussian approach now includes a full [lattice transfer](GAUSSIAN_TRANSFER.tex), [proof of the change of widths](HEAT_TRANSFER.tex) and [interval iteration](GAUSSIAN_ITERATION.tex). Most inherited directions lose substantially less in the analytic step. The arithmetic step can still require logarithmic loss per dimension, as witnessed in an [integer construction](ARITHMETIC_SHELL.tex). An iterative improvement of the global exponent has not been obtained. The new evidence clarifies which extra information about successive centers a successful approach would have to use. The earlier small-set question remains unresolved at exceptional lengths.

## 14 December, 13:39 UTC

Repeated sums offer a new restriction on large sparse sets through every interval length. The [first estimate](POWER_FLATTENING.tex), the [different powers improvement](MIXING_POWERS.tex) and the [sparse consequences](SPARSE_MIXING.tex) have [independent internal review](audit/sparse/POWER_AUDIT.md). At the proposed sparse scale for three terms, a sum of fewer than $(\log N)^{0.31}$ independent elements already has a nearly uniform law modulo each prime between $2N$ and $8N$. This would hold for any hypothetical counterexample. Fixed-length progression counts do not follow. [Affine restrictions](AFFINE_CUTS.tex) on a possible obstruction to the adaptive statistic give another necessary condition, currently under review.


## 14 December, 13:47 UTC

The compact signed-coordinate construction passes a second reading and separate arithmetic checks. It gives a coefficient below $2.1470742394$ in the square-root upper bound on $E_3(N)$, a one-sided improvement. The [audit](audit/GEOMETRY_PARENT.md) records the scope of the computational checks. The same torus blocks can be used at any fixed smaller volume rate in the induced-set obstruction. No exceptional lengths have been eliminated by that obstruction.


## 14 December, 15:05 UTC

The weighted extraction is now fully formalized on finite abelian groups. The written [paired spectral proof](PAIRED_SPECTRUM.tex) bounds pointwise errors for sums on the cycle of size $2N+1$ once the number of summands from an interval maximum exceeds a constant times $(\log(2+L))^{2.410}$. The common-law and alternative conditional proofs use different normalizations and were checked separately. The required estimates in the original question concern much shorter signed sums. No implication for their lower bound has been established. [Two additional edge exclusions](audit/geometry/geometry_rim.tex) have also improved the one-sided three-term construction with an independent replay. The true logarithmic exponent gap and the exceptional lengths remain open.

## 14 December, 15:51 UTC

The leading coefficient in the long-progression construction now has [a written upper bound](audit/geometry/jet_random_time.tex) of order $(\log k)^{5/2}$, improving the previous workspace estimate of order $(\log k)^3$. The core [grid estimate](DISCRETE_JETS.tex) has an independent formal proof of the energy step. [Audit details](audit/JETS_PARENT.md) identify the earlier inputs and the unformalized steps. The resulting lower bound on $r_k$ keeps the previous exponent of $\log N$. A separate [binary-column argument](CARRY_COLUMNS.tex) has improved the one-sided estimate for sums of different independent variables. The original short signed count and general upper bounds are still unresolved.

## 14 December, 16:24 UTC

A [pointwise count](INTEGER_LOCAL.tex) gives $N^{s-1-o(1)}$ ordered representations by distinct sites of one maximizing set for every integer within a fixed multiple of $sN$ of the signed mean, for sufficiently large fixed $s$. The small number of summands in the progression equation remains outside its range. There is a separate pressure estimate uniform in all finite integer sets as $k$ increases. [Coefficient extraction](HIGH_K_COEFFICIENTS.tex) from that estimate is being reviewed. No growing-length estimate here takes the place of a fixed-length theorem.


## 14 December, 17:15 UTC

The [all-cardinality estimate](HIGH_K_COEFFICIENTS.tex) passed [independent review](audit/sparse/HIGH_K_AUDIT.md). A separate [large-k construction](EXACT_TORSION.tex) now gives
\[
 \limsup_{N\to\infty}\frac{E_k(N)}{(\log N)^{1/\lceil\log_2 k\rceil}}\ll(\log k)^2.
\]
The new steps are [aggregation of valuation losses](JET_VALUATIONS.tex), [counting real polynomials by graph resistance](audit/geometry/resistance_real.tex), [a transfer to exact rational equalities](audit/geometry/resistance_transfer.tex) and [sampling labels in finite abelian groups](EXACT_TORSION.tex). Each step has a separate internal reading. See the [audit of the real and modular reductions](audit/JETS_PARENT.md), [valuation review](audit/geometry/VALUATION_REVIEW.md) and [torsion review](audit/geometry/TORSION_REVIEW.md). The coefficient is an upper bound on the loss of a construction as k grows after passage to the fixed-k limit. It does not determine the optimal exponent or an asymptotic equivalent.


## 14 December, 17:58 UTC

The current priority is the missing comparison on every sufficiently large interval, including any exceptional lengths. The separate investigations will continue with this priority. The alternative [digit proof](audit/phase1/SMOOTH_STEPS.tex) and its [recursion](audit/phase1/SMOOTH_RECURSION.tex) aim for the same rate as the December 13 restricted-grid paper. Earlier draft language comparing with a weaker December 13 note is superseded. The strengthened [grid counts](audit/phase1/SIEVE_COUNTS.tex) concern high-dimensional boxes. They supply no assertion at fixed relative excess in a single interval. The conditional tests and exceptional-length gap remain visible in the [ledger](OPEN_GAPS.md). The modular enumeration supporting the one-sided large-k construction passed, with the scope in [the review](audit/JETS_PARENT.md).


## 14 December, 18:20 UTC

The priority is now specifically $J(\eta)\ge 2^k\eta$ on actual intervals at every fixed excess in $(0,1]$. The [bridge ledger](BRIDGE_LEDGER.md) records the normalization, conditional route, alternatives and counterexample criteria. The direct finite implication $D_G\le C_{2^kG}$ is now checked in Lean, under the explicit flat-score hypothesis. Two different exact computations reproduce all fixed-cardinality minima through length 26 for $k=3,4,5$. The small finite failures concern an overly strong pointwise reading. The limiting profile is unresolved.


## Paused after the credit concern, 14 December 2026 UTC

Research and parallel reviews paused. No publication or submission. The credit total was reported by the user and has not been independently checked. The combined manuscript and final review remain unfinished.

[The main comparison](BRIDGE_LEDGER.md) and [its Lean proof](lean/FlatProfile.lean) specify a sufficient hypothesis. The hypothesis is unresolved. [The contact argument](CRITICAL_SCORE.tex) and [length selection](SCALE_CONTACT.tex) restrict any failure to sets with simultaneous constraints at many shorter lengths. [Independent review](audit/sparse/SCALE_CONTACT_AUDIT.md) checked the deductions. [The three-term product test](COLUMN_THRESHOLD.tex) gives a necessary inequality for actual interval density ratios under the proposed profile. [Independent review](audit/geometry/COLUMN_REVIEW.md) checked the product, both parities and the transitions. No violating unbounded sequence was found. The next mathematical question is whether actual interval maximizers can realize the simultaneous contact constraints for a fixed positive surplus. A bounded contact parameter is still possible, as is one tending to infinity. No full-sequence equivalent is claimed.

## 15 December 2026 · limited Behrend audit

The [private review](behrend_review/AUDIT.md) supersedes the earlier record comparison. The statement with the literal base-two coefficient 2.578437 uses the adjusted internal rate .562123040. The original natural-log statement stands on the review so far. The [independent comparison](behrend_review/PUBLIC_COMPARISON.md) found a stronger public construction dated 13 December, with a verified finite certificate sufficient for the comparison. No world-record claim is warranted. The independent review is internal and the complete proofs are not formalized. No other research was resumed. No public action was taken.
