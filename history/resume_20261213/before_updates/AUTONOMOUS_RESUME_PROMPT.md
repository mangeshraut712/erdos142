# Offline research prompt for official Erdős problem 142

Act as a researcher in extremal and additive combinatorics. Use the local archive and first-principles mathematics. When available, run independent Astra 6.3 Ultra proof and counterexample searches and cross-check the final deductions. Work offline throughout the run.

**Problem.** For integers $k\ge3$ and $N\ge1$, put $[N]=\{1,\ldots,N\}$ and define
$$
 r_k(N)=\max\{|A|: A\subseteq[N],\ \{x,x+d,\ldots,x+(k-1)d\}\not\subseteq A
 \text{ for all }d\ge1,\ 1\le x\le N-(k-1)d\}.
$$
For each fixed $k$, find a substantive, independently described asymptotic formula $f_k(N)$ and prove $r_k(N)/f_k(N)\to1$ as $N\to\infty$. The three-term case is already a research target. Record the range of $k$ of each result. A formula which evaluates the original extremum by enumeration leaves the asymptotic question open.

**Prize target.** The local archive records a historical US$10,000 offer and a later US$1,000 offer. Use the historical US$10,000 offer as the research target. The amount currently payable is unverified. Use the published mathematical question as the success criterion. An award would depend on acceptance, priority and the awarding body’s decision. [Archived offers and conditions](docs/literature/OFFICIAL_142.md)

**Related question.** The separate $5,000 cross-reference concerns the progression question discussed in [the offline audit](docs/audits/RECIPROCAL_REWARD_20261212.md). The [simultaneous reciprocal tails](output/tex/reciprocal_tails.tex) compare logarithmic losses up to $O_k(\log\log M)$ under the stated bound. Any transfer to a relative equivalent must identify the correction up to $o(1)$. Keep priority, external inputs and the full asymptotic goal distinct.

**Deliverable.** Provide a reviewable mathematical proof with definitions, intermediate lemmas, all limiting quantifiers and the precise scope of every computation. For a proposed equivalent, show both bounds with additive $o(1)$ error in $\log(N/r_k(N))$. Repeatedly search for counterexamples to the key implication. If the bounds remain separated, preserve proved results and the specific unresolved statement in separate sections. Save the LaTeX and run the local verification suite. [Verification manifest](verification/results/OFFICIAL142_FORECAST_VERIFICATION_20261212.json)

**Previous evidence.** Check the latest dated checkpoint, its source hashes and verification manifest. The older four-term density-increment program concerns a weaker logarithmic upper bound. Its surviving reductions can be used with their exact hypotheses. The scale-profile note gives first-principles bounds for the official extremal function. The archived prize note records historical offers and the conditions for recognition. [Official wording and offers](docs/literature/OFFICIAL_142.md) · [Scale profiles](docs/audits/EXTREMAL_PROFILE_20261211.md) · [Research status](CURRENT_STATUS.md)

**Next proof attempt.** Start with (K1)–(K17) and (T71)–(T76). For $L=\log N$ the loss lies between $c(L/\log L)^{1/4}$ and $2.2022129624\sqrt L+O(L^{1/6}(\log L)^{2/3})$. Equation (K13) replaces the full cost per observation in (J13). To improve the power, isolate the steps in (K17) where a marked frequency has to retain high precision through many later steps. A simultaneous estimate for many coordinates must control their joint law, including the effects of modular roots and invertible dilations. Another route is to strengthen (K11) using the actual progression-free indicator when the conditional entropy is large. Account for the cost of the first observations as well as the tail of the recurrence. To improve the limiting mass on the construction side, go outside the four profiles in (T42). [Current proof](output/tex/forecast.tex) · [Optimal profiles](docs/manuscript/official142_contact_transport.tex)

**Further lengths.** Test whether a drop upon doubling can be ruled out using (D179)–(D180). For $k=3$ and odd $q=o(N)$ a doubling ratio below $3/2$ by a fixed amount suffices for the two separate sign conditions. For $k\ge4$ and odd $q$ the simultaneous conclusion applies to every fixed fractional drop. [Signed defects](docs/manuscript/official142_signed_defects.tex)

**Earlier limitation for (J13).** The predictive argument in (K10)–(K14) avoids the fixed cost assumed below. In the small-penalty case, write $u_0=L>u_1>\cdots>u_m=\log L$ and allow stage errors $\delta_j>0$ with $\sum_{j<m}\delta_j\le B$ for a fixed $B$. In the proof of (J12), paying the full $7qu_j$ term at the first stratum $a_0=\delta_j q$ calls for sample size on the scale $u_j/\delta_j$. Charging the full $O(L^2)$ per sample in (J13) and dividing by the next height gives the cost parameter $A=\max_{j<m} u_j/(\delta_j u_{j+1})$. Then
$$
 BA\ \ge\ \sum_{j<m}u_j/u_{j+1}\ \ge\ \mathrm e\sum_{j<m}\log(u_j/u_{j+1})\ =\ \mathrm e\log(L/\log L).
$$
The second inequality follows by minimizing $x-\mathrm e\log x$ for $x>0$. A geometric schedule and equal error allocations attain this order. This only limits those particular estimates. A sharper site count, a smaller effective entropy charge or a different way of keeping energy could change the conclusion.

**Across lengths.** Use (D172)–(D178) to look for a near-extremizer with few missing sites that complete progressions at steps coprime to the chosen prime. If the prime grows, the shortfall allowed in (D178) is measured at the smaller length. [Replacement argument](docs/manuscript/official142_punctures.tex)

**Historical concentration test, superseded by (J2).** Test (H33) and (H34) at the same difference $h$ and the same neighborhood $D$. In (H34) use the exact link between $p_h=\varphi(\cdot)\varphi(\cdot+h)/\chi_h$ and $F=\varphi*\mu_D^{*2}$, and the absence of nonconstant three-term progressions. Can the mean of $F$ above $e^j d L^{1-\eta}/\log L$ against $p_h*\mu_B$ be smaller than $0.001 e^j d$ for the bins required in (H40)–(H41)? A uniform exclusion would imply (H1). A shortcut using only the entropy of the high level fails for the uniform prior in (H43). Include the cost of both marked and total frequencies and every width change. That numerical exponent now follows from (K1). [Proof and test](output/tex/independent_rows.tex) · [Shared observations](docs/manuscript/official142_shared_rows.tex) · [Independent shifts](docs/manuscript/official142_row_erasure.tex)

**Construction and obstruction.** Use [(T71)–(T76)](docs/manuscript/official142_contact_transport.tex) with the moving cuts in [(T64)–(T70)](docs/manuscript/official142_moving_hinges.tex). Its moving cuts reduce the remainder even on the support in (T58). The rate calculation (T60) concerns only the specified slabs. For the digit classes of (S12), (S61) uses positivity for differences of nested flips to go strictly beyond the abstract threshold in (S60). Derive an explicit lower bound for $\delta$ by making the limiting-law contradiction in (S62)–(S68) quantitative. Test whether longer tables can bound classes at arbitrarily low occupancies. Keep the fixed-radix and span restrictions explicit. [Rate optimization](docs/manuscript/official142_rate_limit.tex) · [Repeated majorities](output/tex/digit_majorities.tex)

**Sampling interval lengths.** Write $\rho(n)=r_k(n)/n$. For each fixed integer $p\ge3$, the limit $\rho(2N)/\rho(N)\to1$ is equivalent to finding one $n\in[s,ps]$ with $\rho(pn)/\rho(n)=1-o(1)$ for every sufficiently large $s$. For an odd prime $p$ and $k\ge2p+1$, (D170) shows that a persistent loss forces many representations of each short offset by any three near-extremizers on a whole interval of lengths. Equation (D171) gives a finite counting test. Existence of the required samples remains open. [Mixed representations](docs/manuscript/official142_three_sets.tex) · [Tripling](docs/manuscript/official142_triple_windows.tex) · [Short windows](docs/manuscript/official142_short_windows.tex) · [Numerical counterexample](docs/manuscript/official142_endpoint_counterexample.tex)

For $k\ge7$ try $p=3$ in (D171). The required near-extremizers would have $o(m\rho^{-2})$ progressions of length $\lceil k/3\rceil$ with step coprime to three, where $m=r_k(n)$ and $\rho=m/n$. For shorter lengths use the separate alternatives of (D159)–(D164). A persistent drop must affect an entire window, so it suffices to contradict these conditions at one length in each large window.

**Growth across lengths.** Use (D121)–(D128) to distinguish defects forced in every near-extremizer from those that require a drop in density. A linear number of disjoint witnesses with defect in $\{q,2q\}$ already follows for every $q\le(1-\lambda)N$ at each fixed $0<\lambda<1$. Seek stronger information from a hypothetical drop on doubling, tracking whether it forces a prescribed sign or a prescribed defect separately. Even $r_k(2N)/r_k(N)\to2$ would leave the density to be evaluated independently. [Defects](docs/manuscript/official142_radix_defects.tex) · [Overlapping translates](docs/manuscript/official142_overlap_windows.tex)

**Earlier row test.** Use the cubic energy estimate (E17) at each host where the set has been replaced by a maximizer. A restriction alone may lose this hypothesis. Test whether the exact lack of progressions and host maximality can prevent the concentration described after (U84) under the tilted row law. Alternatively extract a density increment from that concentration at the cost in (U77). The counterexample following (E10) satisfies the numerical bound in (E18), so an argument using only that bound needs another input. The row hypothesis is open. The later proof (U110) implies the numerical conclusion of (U84) independently. [Energy and doubling](output/tex/energy_and_doubling.tex) · [Information test](docs/manuscript/official142_row_information.tex)

**Independent scale comparison.** For $k=3$, try to construct near-maximal $A,B$ at the same scale with $|2\cdot B-A|+|A+B|=o(N)$, keeping the orientation fixed. Check whether the exterior assignments in (D71) can instead force growth when these sets are large. Separate a comparison of consecutive scales from an independent evaluation of the density. In the construction, any attempt to remove the $(\log N)^{1/4}$ loss must address the hypotheses of (T47). [Mixed sets](docs/manuscript/official142_oriented.tex) · [Exterior coverage](docs/manuscript/official142_plateau.tex) · [Guard cost](docs/manuscript/official142_guard_converse.tex)

**Additional proof questions.** Use exact exclusion of nonconstant three-term progressions to bound the probability in (U70) under the law of the observed rows. If the bound fails, use (U73) to isolate large conditional changes over many orders. Check whether they force a density increment at the required rank and width. Keep the counterexamples (U58)–(U64) in the test set. Independently, try to obtain the mixed sumset hypothesis in (D58) from a construction of two near-extremizers. For $k\ge4$ this would give density comparisons through $(k-1)N$ by (D62). An explicit evaluation of the density remains necessary. [Fractional powers](docs/manuscript/official142_fractional.tex) · [Mixed sumsets](docs/manuscript/official142_transplant.tex)

**Known construction.** The minimum normalized rank in (N5) is exact for the deletion argument. A matching upper bound for unrestricted progression-free subsets requires new input. Check any proposed converse against (N6), which uses the two circle densities in (L8). [Ten-page proof](output/pdf/polynomial_word_ranks.pdf) · [Self-contained LaTeX](output/tex/polynomial_word_ranks.tex)

**Next proof experiment.** Use the exact midpoint exclusion. A successful test (U56) with a bounded number of points and $q=O(\log(4/a))$ rows at each required stage would give exponent $1/4$ by (U65). Try to prove the existence of such an order, or produce a progression-free counterexample with the required host size. The examples in (U58)–(U64) rule out using only the small averaged triple count, (U12)–(U13), and the displayed small-rank density bounds. Identify precisely which step fails for those examples. Independently investigate whether excluding all the alternating progressions in (D54) forces a contradiction to (D55) at an exceptional scale. Use the example following (D56) to check any argument that keeps only scalar cardinalities. In the construction, separate the finite mass limit (T42) from the unrestricted extremal question. [Moment tests](docs/manuscript/official142_anchors.tex) · [Obstruction](docs/manuscript/official142_moment_profile.tex) · [Doubling](docs/manuscript/official142_interleaving.tex) · [Coupled cuts](docs/manuscript/official142_polygonal_hinges.tex)

**Current research checkpoint.** The December 11–12 manuscript derives explicit three-term bounds by a three-sheet torus construction and by a high-moment density increment. Writing $L=\log N$, the current three-term loss is bounded below by $c(L/\log L)^{1/4}$ and above by $2.2022129624\sqrt L+O(L^{1/6}(\log L)^{2/3})$ by (K1) and (T71). It also proves an explicit density threshold (R9) for every length and solves restricted model problems. For a sublinear step cutoff, (D8) calculates the worst deletion cost up to relative error. Any attempt to recover the unrestricted extremizer from short tests must address that obstruction. The follow-up proves an all-scale relative equivalent for the logarithmic loss and identifies the exact dyadic slow-variation condition for relative cardinality by short steps. Its counterexamples disprove a uniform third-moment deduction from sifting, and its Bohr-set packing lemma limits concentration by extremizers. The proof of (U24) counts the expensive frequency increments separately. At a scale with a fixed density drop, (D11) forces every pair of near-extremizers to have both a sumset and a difference set of size comparable to $N$. For three terms, test whether near-extremizing halves can be joined with only $o(r_3(N))$ occupied midpoints in crossing triples. Success at all dyadic scales would prove the slow-variation condition. For $k=2^j\ge4$, (G1) fixes the worst doubling over all $N$, and equality occurs at $N=k/2$. For $k=3$, (D15) forces a reciprocal-density gap only when the two scales are sufficiently separated. A separate estimate must evaluate the resulting density. [Proofs and remaining gap](docs/manuscript/official142_offline.tex) · [Finite difference cutoffs](verification/results/OFFICIAL142_CUTOFFS_20261212.json)

**Earlier concentration tests.** Equation (J2) now implies the desired child in (H1) for all fixed $0<\eta<1/4$. Equations (H7)–(H61) record consequences of hypothetical failure. The separate sufficient condition (I3) remains unproved.

**Earlier upper bound.** The [standalone proof](output/pdf/frequency_relations.pdf) gives $r_3(N)\le N\exp[-c(\log N)^{1/5}]$. A posterior law from one set of observations becomes the prior for the next set. At a higher threshold the selected frequencies satisfy short integer relations. Coarse intervals distinguish the possible modular roots. Only a smaller set of frequencies requires fine resolution in the final volume bound. [Self-contained LaTeX](output/tex/frequency_relations.tex) · [General argument and consequences (U123)–(U129)](docs/manuscript/official142_frequency_relations.tex) · [Previous estimate](output/tex/posterior_sampling.tex)

**Earlier deductions.** The polynomial alphabet in (P3) improves the lower-bound coefficient for $k=8,16,32,\ldots$. For three terms, (T15) proves the sharp leading constant for the mass of the curved three-sheet slabs. Equation (T16) restricts higher-dimensional templates under its strict torsion hypothesis. A construction that improves the exponent needs to escape at least one hypothesis of the stated slab bounds. The full-interval comparison (D20) retains a Fourier coefficient and pays a boundary error of order $\delta_3(D)D/\sqrt E$. Determine whether an extremizing indicator forces a smaller boundary error or a coefficient of suitably small additive order. [Slab proof](docs/manuscript/official142_torus_converse.tex) · [Polynomial alphabet](docs/manuscript/official142_parabola_digits.tex) · [Two-scale proof](docs/manuscript/official142_parity_smoothing.tex)

**Previous four-term checkpoint.** For four terms the two-arc construction gives the coefficient $2.168477$ and the sharp circle measure $5/9$. At length eight the combined digit construction gives $3.53039242$. Changing only the one-dimensional arc lengths, their separating functions or the single slab cannot improve the leading four-term coefficient under the hypotheses of (F7). Test jointly constrained pairs of circle coordinates or a construction with several retained layers. For three terms, the reciprocal gap is now at least $j-o(1)$ between the cutoff density at $D$ and the unrestricted density at $E\ge D^{j+1+\gamma}$ for fixed $j$ and $\gamma>0$. Equation (D32) gives the uniform statement for growing $j$. The planar seven-grid cap $19/49$ limits any new midpoint template satisfying its torsion hypothesis. Investigate how the local increment and its rank cost change when several large Fourier coefficients occur together. Relate any such estimate to the unrestricted density on every scale. [Four-term proof](docs/manuscript/official142_four_term_block.tex) · [Product limits](docs/manuscript/official142_two_arc_limit.tex) · [Three-term increments](docs/manuscript/official142_increment_scales.tex)

**Unresolved comparisons.** Use (U44)–(U46) to test every proposed implication from large conditional second moments. Any proof based on progression-freeness must state where it excludes the quadratic example. Investigate (U47) and (U50). Decide whether the original high moment survives smoothing on at least one valid choice, and count the frequencies used. A failure forces more than 85% of the selected pair differences into a set of original probability at most $(1.03/1.04)^{\lceil L^\sigma\rceil}$. Control the number of different neighborhoods needed across the draws, including the dependence on the tilt height. The moment hypotheses remain open. The estimate (U110) bypasses them. [Moment test](docs/manuscript/official142_resampling.tex) For the construction, check the retained mass and the curvature contribution separately. For all lengths the finite threshold (R9) gives a cutoff for (D10), and (D50) gives uniform growth below the critical factor for two intervals. Neither implies that the dyadic density ratios tend to one. If using a cutoff, prove that limit and independently evaluate the graph density to relative error $o(1)$. [Quadratic obstruction](docs/manuscript/official142_pair_obstruction.tex) · [Improved construction](docs/manuscript/official142_slab_refinement.tex) · [Quantitative removal](docs/manuscript/official142_quantitative_removal.tex) · [Interval growth](docs/manuscript/official142_dyadic_refinement.tex)

**Earlier proof tasks.** For comparison use the local estimate (U33)–(U41). Recheck its three alternatives and the entropy inequality with a fresh resampling at each step. Can the same neighborhood retain the squared mass for many differences in (U35)? An answer must address how the conditional shift distribution depends on the difference. Alternatively improve the rank cost of the first smoothing in (U30) or use the extra structure of nearly extremal sets. On the lower side, respect the restriction in (T27) on random rotations of thin slabs. For the Fourier route, (B16) rules out changing only the phases in the separated example. For the interval comparison address wraparound in (B19). [Pair argument](docs/manuscript/official142_smoothed_pairs.tex) · [Consequences](docs/manuscript/official142_pair_consequences.tex) · [Spectral positivity](docs/manuscript/official142_positive_spectra.tex) · [Slab restriction](docs/manuscript/official142_robust_masks.tex)

**Previous construction and transfer tasks.** The shifted hinge regions give the three-term coefficient $2.202573$. The earlier gap had exponents $1/6$ and $1/2$ in $\log(N/r_3(N))$. Investigate the many disjoint wrapped triples required by a failure of reciprocal gain on close scales, and whether the energy estimate (E7) can strengthen the rank or radius bounds for the actual sets encountered during an increment. Check any claimed improvement against the absolute bound (U24), as well as the conditional scale costs in (U26). For length eight the improved lower-bound coefficient is $3.19876$. An overall solution still needs matching estimates with relative error tending to zero for every fixed length. [Three-term construction](docs/manuscript/official142_shifted_hinges.tex) · [Scale comparison](docs/manuscript/official142_multiplicative_scales.tex) · [Projection](docs/manuscript/official142_additive_basis.tex) · [Checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261212_windows_projection_spectra_pairs_rates_profile_ranks_energy_finer_posterior_relations_concentration_rows_shifts_fiber_moving_forecast.json)

**Run the investigation.** Construct lower examples, find upper certificates and test whether they have the same leading size. Examine how digit carries, extremal set entropy and constraints shared across scales affect the estimates. Give definitions, lemma statements and proofs that a mathematical reader can check. Test finite identities independently, retain counterexamples, and revisit any inference that fails. Distinguish a typical-scale result from an all-scale result, and keep dependencies explicit.

**Test for a proposed shortcut.** At a scale with a large sumset, the projection estimate can already follow from interval splitting. If $m=r_k(N)$ and $s$ divides $N$, splitting gives $r_k(s)\ge sm/N$. This implies (G10) whenever $\min(2|S|,3|T|)+(m-1)/2\ge N/4$, since $s(1-s/N)\le N/4$. For the Fourier route, the squared-norm construction after (E10) has normalized energy below $d^{1/4}$ at cyclic density $d$, yet every permitted selection has an unbounded normalized third moment. It does have a one-character density increment. Use the extra extremality or increment information when pursuing either route. [Energy counterexample](docs/manuscript/official142_extremizer_energy.tex)

**Deliverable.** Write a self-contained LaTeX manuscript with precise quantifiers, boundary conventions, proof dependencies and a verification record. If matching estimates follow, present the complete proof for academic review. If a gap survives, state the strongest verified theorem and the exact missing inequality. The [initial timed run](checkpoints/AUTONOMOUS_CHECKPOINT_20261212.json) records 6,083 seconds. Continue from the latest verified results and keep the original timing record intact. Verify the compiled PDF and preserve a local checkpoint.

## Previous local-bound research prompt

> **11 December 2026 correction.** The local asymptotic bound follows from the September preprint. For an independent argument, seek a signed estimate or a sparse selection of phases on the original weighted hosts. The full chirp-frame triangle inequality has an explicit ceiling. [Current target and evidence](docs/audits/LOCAL_TARGET_20261211.md) · [Chirp-frame ceiling](docs/audits/CR26_CANONICAL_CEILING_20261211.md)
>
> Resume the independent argument on the regular linear parent passing all four triple tests, six pair tests and the pair variance bound. The remaining question is how a dispersed signed four-term deficit, or the distribution of missing fourth vertices, forces a density increase. The existing few-frequency criterion cannot attain its required regime on these parents. [Current research step](NEXT_AUTONOMOUS_ACTION.md) · [Pair variance](docs/audits/LOCAL_INVERSE_REGULAR_LEDGER_20261211.md#a-regular-parent-with-small-pair-variance) · [Checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261211.json)
>
> The material below records the earlier state of the argument.

# Resume prompt

**Status: OPEN; outcome D, partial results only.** Updated 9 November 2026.
The local target `r_4(N)=o(N/log N)`, DIRECT-Q-GAIN, P12 and W8 remain
unproved. The October 21 closure and effective-rate claims are withdrawn
because of missing proof steps, not merely pending external peer review.

Read the [authoritative proof correction](docs/audits/OCT21_CLOSURE_CORRECTION_20261021.md) and
[current checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261109.json).

For genuinely eligible AP-free hosts under failed adequate phase selection,
prove `E_F(u)<=2U^2+2R3+a^4wmu`, where `U=wa(1-a)`, or prove adequate
phase selection directly. Use the pointwise completion identities `Bq_j=0`
together with T5, logarithmic density, original weight, and exact diagonals.
Retain the cubic term. Do not replace one-sided pair bounds by equalities.

A direct completion route needs a uniform cross-spectrum concentration
bound and control of the orthogonal residual, plus the small/zero completion
mean branch. The exact frame alone does not provide any of these.

Resume from the October 24 checkpoint. The previous claimed closure is
withdrawn; do not restore it from historical notes or green CI. Current
verification selects 23 current and 13 legacy scripts. Lean files contain
an admitted lemma and four additional axioms; neither Lean compilation nor
a complete formal proof has been established. No background work is implied.

## October 23 research continuation

Resume from the October 23 checkpoint and LM23 note. The low-mean moment interval is sharp and permits zero mean at small density; VB23 is a valid upper variance bound but insufficient for compression. Next attack overlapping allowed triples under failed phase selection. Preserve the October 21 withdrawal. The current suite now selects 23 current and 13 legacy scripts; finite tests do not prove selection. No background research continues after this execution.

[Exact statements, proofs, obstruction and dependency graph](docs/audits/LOW_MEAN_MOMENT_CONE_20261023.md).

## October 23 overlapping-progression results

**OD23:** For actual cyclic four-AP-free A and the original bounded weight,
q(v)<=2aw and Var_Omega(q)<=2aw m-m^2, improving the previous constants.
The proof uses mutually exclusive completion triples at directions h and 2h.
**CL23:** Consistent local Boolean laws on every set of at most floor(1/a)+1
vertices have marginal a, pair moments a^2, zero triples, and residual
R3+R4=-a^4 on each four-coordinate edge. These are local probability laws,
not eligible arithmetic counterexamples. OC23 provides the exact modular
overlap parameterization and finite joint occupancy polytopes.

P12, W8 and DIRECT-Q-GAIN remain OPEN. The degree improvement gives no
positive mean or sufficient phase gain. Next attack a density-dependent
family of overlaps using global consistency or failed phase selection;
a fixed finite overlap alone cannot exclude CL23.

[Proofs, exact slack identity, audit and updated dependency graph](docs/audits/OVERLAP_CONSTRAINTS_20261023.md).

## October 24 growing-system results

PC24 proves that an occupied pair has at most nine possible third vertices
in a four-AP completion triple. GI24 constructs actual zero-completion
subsets of every n-vertex pattern of size at least (2sqrt(2)/9)n/sqrt(n-1).
IE24 proves the weighted completion incidence bound ||K||^2<=72aw/p,
with counting Euclidean norms. These do not supply sufficient phase gain.

The factorial threshold beyond n~1/a forces arbitrary triples, while
completion triples form a sparse arithmetic subfamily. The missing
transfer between those quantities remains OPEN. Next apply the incidence
operator to centered occupied-pair data under failed phase selection,
retaining the contribution of triples without arithmetic extensions.
The October 21 closure remains withdrawn; no eligible counterexample exists
in these new checks and no proof of the local target is claimed.

[Precise statements, proofs, failed attacks and dependency graph](docs/audits/GROWING_OVERLAP_SYSTEMS_20261024.md).

## Previous record

The [superseded pre-correction version](history/proof_audit_20261021/before_updates/AUTONOMOUS_RESUME_PROMPT.md) is preserved verbatim. Earlier dated sources remain in [docs/audits/](docs/audits/) and [history/](history/).
