> **29 December 2026** · Research resumed after the December 18 pause. See the [latest findings and open questions](research/december-2026/README.md). The earlier record follows.

# Research handoff · Paused 18 December 2026

Read this before using earlier prompts. Check for later work with `git log -5 -- research/continuation output/erdos142_matching NEXT_AUTONOMOUS_ACTION.md`. The [archived snapshot](https://github.com/mangeshraut712/erdos142/tree/open-notebook-2026-12-18) records the work before this handoff. The pause remains in effect until the user explicitly resumes research.

## Where the argument stopped

For each fixed $k\ge3$, $r_k(N)$ is the largest size of a subset of an interval of length $N$ avoiding nonconstant $k$-term arithmetic progressions. The goal is an independently specified $f_k(N)$ with $r_k(N)/f_k(N)\to1$ along the full sequence. The [sparse counting approach](output/erdos142_sparse_counts/README.md) leaves room for infinitely many isolated exceptions even with agreement on a set of logarithmic density one.

1. **Intermediate target.** Let $M_k(n)$ be the maximum number of disjoint progressions whose union contains no others. Deleting one point from each gives the baseline $(k-1)M_k(Qm)\le Qr_k(m)$ by subdivision. The [matching notes](output/erdos142_matching/README.md) seek a strict uniform saving
   $$(k-1)M_k(Qm)\le(1-\epsilon)Q r_k(m)$$
   for one integer $Q\ge2$ and one $0<\epsilon<1$ depending only on $k$, for **every** $m\ge1$. For triples, the tiling note reaches $m=19{,}381{,}424{,}329{,}554{,}463{,}401{,}825{,}600$ at $Q=60$. Unbounded $m$ remains open, particularly when almost all steps are highly divisible.
2. **Last #142 attempt, 17 December.** After [joint replacements](research/continuation/jointgain17/README.md), [implication paths](research/continuation/paths17/note.md) modeled conflicts between old triples and proposed new points without requiring independent step variables. For $s>0$ induced triples in length $60m$, equation (2) would give $2s/(60r_3(m))\le16/17$ if a progression-free exterior set of at least $s/2$ points admits a cover of all short contradictions costing at most $s/4$ old sites or targets in total. Here $L=\lceil\log(3s)/\log(25/24)\rceil$ and both opposing paths have length at most $2L$. No such general cover was proved. The [finite tests](research/continuation/paths17/README.md) and local derivation lack independent review.
3. **Separate missing implication.** Even a uniform matching gap would need a proof that every relevant exceptional length yields the required near-saturated rows. The [isolated-length argument](research/continuation/paths17/note.md#availability-of-pools-and-isolated-lengths) assumes the earlier row estimates. It does not eliminate isolated exceptions.

## Decision for a future restart

First audit the implication from a failing length to the required rows. Write down each hypothesis and check whether it follows from failure alone. If it does, look for a feature of near-saturation that bounds the cover cost or produces a different gain. Test against the chorded cycles and dense dependent examples in the paths note. Constant-radius repair fails for prescribed pools, and many conflicts can coexist with cost-free insertions. Neither example disproves the uniform gap. Stop if the proposal merely increases the finite cutoff, lets $Q$ depend on $m$, or assumes the missing row estimates.

The last separate mathematical project was the [all-moduli review draft](research/continuation/paper17/README.md). It proposes a bound of $(0.562123m)^d$ for fixed $m\ge2$ and sufficiently large $d$ in powers of cyclic groups. Priority, independent review and end-to-end formal verification remain open. Treat this as a separate paper. Later token audits, website publication and CI checks added no proof of #142.

---

## Historical material through 13 December · superseded as restart guidance

> **13 December 2026** · [Study guide](docs/STUDY.md) · [Working papers and checks](output/erdos142_dec13/README.md) · [Current checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261213_release.json)
>
> The material below preserves the earlier research record. Later estimates and their dependencies are described in the study guide.

# Next research action

**Official problem 142.** Continue from the three-term bounds in the December 11–12 manuscript. A concrete upper-bound step is to convert the excess of popular differences into an increment with a smaller loss in rank or in the number of steps. On the lower side, the slanted torus region gives a density loss of order $\sqrt{\log N}$. A construction improving that power, or an upper argument forcing it, would address the remaining gap. The restricted shell equivalent and the finite exact cutoffs give checks on proposed structural arguments. [Research prompt](AUTONOMOUS_RESUME_PROMPT.md) · [Manuscript](docs/manuscript/official142_offline.tex) · [Finite data](verification/results/OFFICIAL142_CUTOFFS_20261212.json)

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

**Test exact exclusion.** On a host in (U56) set $b=b_{q,m}$ and $\gamma=(m-2)/(m-1)$. Find a bounded $m$ and $q=O(L)$ for which $b-q(b-b_{q-1,m})\ge1.02b^\gamma+0.001b$, or use the failure of this inequality to obtain a different density increase. Check the argument against (U58)–(U64), whose triple count is small but exceeds the diagonal. Identify any use of exact exclusion and track the rank and width. On the interval side, decide whether the many disjoint representations across nearby centers in (D54)–(D55) are compatible with near-maximality. [Tests](docs/manuscript/official142_anchors.tex) · [Counterexample](docs/manuscript/official142_moment_profile.tex) · [Interleaving](docs/manuscript/official142_interleaving.tex)

**Smoothing test.** For the smoothed indicator $F$ in (U33), seek a way to preserve its large autocorrelation moment on the original distribution of differences. Preservation on the selected $Y-Y$ alone only places that moment on a set whose density can be as small as $\exp(-O(L^2))$. A second selection lowers the rank cost under the moment hypothesis (U47). For $1<\sigma<4/3$, failure with $\log b_*=o(L^{\sigma-1})$ would require $\exp(\Omega(L^\sigma))$ different smoothing sets to cover the stated collection of draws. Bound this number or find a family of draws that requires so many choices. Handle the large tilt heights separately. [Concentration and counting argument](docs/manuscript/official142_resampling.tex) Check the proposed implication against (U44)–(U46) and account for the choice of $J$ and for progression-freeness. The lower construction in (T38) with second term (T44) precedes (T53) and (T58). Equation (T45) gives a separate small increase in mass. The class bound (T42) limits further changes within these profiles. [Obstruction](docs/manuscript/official142_pair_obstruction.tex) · [Lower construction](docs/manuscript/official142_polygonal_hinges.tex)

**After smoothing and sampling pairs.** The calculation in (U33)–(U41) handles a large tail in (U32). The sampling law in (U37) depends on the chosen difference $h$. To repeat the smoothing with a smaller number of frequencies, prove that one law retains the high values in (U34) across many differences, or obtain a direct substitute for that retention. A statement for one difference at a time does not imply it. Keep the loss in the signed Fourier sum below the gain in (U38), and count the prospective rank before invoking the volume bound. Test any new lower construction against the scope of (T27). [Pair argument](docs/manuscript/official142_smoothed_pairs.tex) · [Finite checks](verification/scripts/official142_smoothed_pairs.py) · [Thin slabs](docs/manuscript/official142_robust_masks.tex) · [Cyclic comparison](docs/manuscript/official142_pair_consequences.tex)

**After the shifted torus construction.** Examine whether the wrapped triples forced by (D37) yield a three-term density decrement below the square-length threshold, including for near-extremizers with dispersed Fourier mass. On the construction side, vary the retained base region jointly with the separating function and test whether a strict area gain survives every negative carry. For longer progressions, the short-interval projection (G10) applies to all fixed positive fractions of the maximum. Equation (E10) bounds the energy in every cyclic host when the set is locally extremal. The encoded squared-norm level following (E10) still has an unbounded third moment after the popular-difference selection and has a one-character increment. A proof along this route must connect concentration to a low-rank increment or use host maximality. [Shifted hinges](docs/manuscript/official142_shifted_hinges.tex) · [Wrapped triples](docs/manuscript/official142_period_spectrum.tex) · [Grid comparison](docs/manuscript/official142_multiplicative_scales.tex) · [Short-interval projection](docs/manuscript/official142_additive_basis.tex)

**After the sharp four-term circle bound.** A nine-site grid rules out every circle region of measure larger than $5/9$ under the four-point positivity condition. For a fixed cap on the number of arcs and a uniform quadratic defect, a product of circle regions has the leading slab loss in (F7). Look for a two-dimensional region of area greater than $25/81$ with a four-point certificate controlling both components of the step. On the upper side, investigate whether the Fourier increment for three terms imposes an additional restriction on the density at consecutive scales. [Circle cap](docs/manuscript/official142_four_term_block.tex) · [Product limit](docs/manuscript/official142_two_arc_limit.tex) · [Cutoff increments](docs/manuscript/official142_increment_scales.tex)

**Earlier two-scale question.** The integer midpoint identity supplies a Fourier coefficient of order the square of the density on the full interval. Equation (D23) controls it using superlevel sets of a cosine on ordinary progressions. Analyze the frequencies actually forced by the midpoint exclusion, especially when none have small additive order. On the lower side, moving the existing slab width or rotation alone preserves the leading constant by (T15). For power-of-two lengths (P5) classifies the exceptional square polynomial modulo a prime. Test whether other polynomial graphs can support more digits without introducing a new family of prohibited tuples. [Parity smoothing](docs/manuscript/official142_parity_smoothing.tex) · [Slab limit](docs/manuscript/official142_torus_converse.tex) · [Parabola alphabet](docs/manuscript/official142_parabola_digits.tex)

**After the Fourier split.** In (U24), the low-cost case needs $O(L^3)$ new frequencies and the remaining case needs $O(L^4)$ but multiplies the density by at least $2L$, with $L=\log(4/a_0)$. A further improvement in the exponent requires stronger joint control of the selected shifts and the occupied set. For the independent dyadic route, construct near-extremizing halves whose crossing triples have $o(r_3(N))$ distinct occupied midpoints, or derive stronger restrictions on exceptional scales from (D11)–(D13). [Two cases in the upper proof](docs/manuscript/official142_spectral_split.tex) · [Exact midpoint criterion](docs/manuscript/official142_gluing.tex)

**Test the dispersed part of the third moment.** In (U14), the previous sufficient condition was $\int P^3\le C d^3\beta$ for $P=\varphi*\mu_Y$. The full-host examples (U21)–(U23) rule out deducing that estimate just from sifting. One is progression-free and has a large tilt height. The other is Boolean with bounded tilt height and can have arbitrarily large ambient volume. Both concentrate on a residue class and admit a one-character increment. Start the density iteration with a cyclic extremizer and replace the set after each increment by an extremizer on the chosen host. Equation (B2) now bounds all further concentrations on low-rank neighborhoods, relative to the actual parent extremum. The missing case is a large third moment whose mass remains dispersed under those tests. Either obtain a density increment from it with rank cost below order $\log^4(4/a)$ per constant gain, or prove an adequate moment estimate on that branch. The uniform cap is still a sufficient condition for the proposed fifth-power iteration, subject to the stated sampling argument. [Sifting examples](docs/manuscript/official142_sift_obstruction.tex) · [Packing and spectral bounds](docs/manuscript/official142_bohr_packing.tex)

**Close the scale-transfer gap.** Equation (D10) approximates the logarithmic loss by a finite graph at a sublinear cutoff on every scale. To advance to relative cardinality, establish slow variation of consecutive dyadic densities or identify an infinite sequence of genuine extremizers with a fixed density drop. The all-scale transfer theorem isolates this question for the short-step method. A substantive formula must also evaluate the graph density at the required precision. [Scale-transfer proof](docs/manuscript/official142_transfer.tex)

**A test case for a removal-based upper bound.** Write $r=r_k(N)$, $b=\log(N/r)$, and $s=\lceil\log_2 k\rceil$. One can place exactly $r$ points in $[N]$ so that restoring progression-freeness costs $(1-o(1))r$ deletions even though there are at most $r^2\exp(-c_k b^s)$ nonconstant progressions. To see this, take $m=\lfloor\exp(c b^s)\rfloor$ with $c>0$ small enough in (P2) to ensure $m\le N^{1/4}$ and $e=r_k(m)\ge m\exp(-b/2)$. Put the same $e$-point extremizer in consecutive blocks of length $2m$, with a partial last block to reach $r$ points. This occupies at most $2m(r/e+1)\le N$ sites for large $N$ since $b\to\infty$ by (R1). The residues of any progression in these blocks have second differences divisible by $2m$ and smaller in absolute value, so they form an integer progression inside the extremizer and must be constant. The $e$ columns have at most $l+1$ points each, where $l=\lfloor r/e\rfloor\to\infty$. An admissible subset has at most $e r_k(l+1)=o(r)$ points. The number of progressions is at most $e(l+1)^2=O(r^2/e)$, and $\log e\ge c b^s-b/2-O(1)$. This example tests whether a proposed counting argument can force the precision required at extremal size.

**11 December 2026.** The interval target is a corollary of the external progression theorem. Official #142 still asks for matching asymptotics. [Deductions and attribution](docs/audits/LOCAL_TARGET_20261211.md)

On the selected regular linear parent, seek a density increment from the spread of the signed four-term deficit. A fixed fraction requires at least $p^{1/3-o(1)}$ distinct products of step and frequency. Capturing it on $k$ frequencies per step requires $kw$ bounded below, where $w$ is the parent mass. A candidate graph carrying substantial mass has many repeated differences. The square-grid example shows that such repetitions alone need not concentrate on an affine line. Use the actual Boolean derivative and its shared values across steps to strengthen that conclusion. [Pair variance and frequency bound](docs/audits/LOCAL_INVERSE_REGULAR_LEDGER_20261211.md#a-regular-parent-with-small-pair-variance) · [Products and repeated differences](docs/audits/COMPLETION_CELL_INCREMENT_20261211.md#additive-structure-of-a-set-carrying-derivative-mass)

Investigate the high-completion case on regular linear hosts with a width-based radius. Every AP-free trajectory from logarithmic density must reach this case if low-completion steps continue. At the original radius the proved reduction requires a larger starting density. [Linear inverse theorem](docs/audits/LOCAL_INVERSE_NESTED_20261211.md) · [Iteration and radii](docs/audits/LOCAL_INVERSE_REGULAR_LEDGER_20261211.md)

For the independent density-increment proof, the next step is to control phase selection on an actual progression-free mixed host with its original tent weight. At low positive completion mean, seek a sparse chirp expansion or a bound that uses the signs of the cubic coefficients. For the real cubic witness, even choosing a single best nonzero curvature gives a subcritical certificate. A signed combination over opposite curvatures escapes this specific ceiling. The full-frame triangle argument has a uniform ceiling of order $\sqrt{a/|\Omega|}$ and cannot reach the required gain. Retain the host factor $T$, diagonal contributions, and the cost of restricting to a cell. [Certificate ceiling](docs/audits/CR26_CANONICAL_CEILING_20261211.md) · [Sharp cell increment](docs/audits/GEOMETRY_20261211.md) · [Completion lower bound](docs/audits/LOW_MEAN_FOURIER_20261211.md)

On the small-boundary branch, bound participation in negative frequency triples and the multiplicities of six-term frequency sums, or derive a density increment when those multiplicities are large. A second route is to find a quadratic coordinate satisfying the fiber-error and variation bounds. For a strong local quadratic bias, control the denominator in the curvature approximation or the mass retained on one chart. For projected pair sums, the remaining question is whether low mean forces enough mass on a small set, measured relative to all occupied pairs. The finite zero-mean example separates quadratic and linear bias. On a mixed host, seek a small set of frequencies whose Bohr neighborhood preserves the signed cubic deficit. A proof must pay the rank and mass costs at each subsequent host. [Cubic criterion](docs/audits/CUBIC_SELECTION_20261211.md) · [Higher-moment criterion](docs/audits/TRIANGLE_MOMENT_SELECTION_20261211.md) · [Harmonic criterion](docs/audits/SIGNED_SELECTION_20261211.md) · [Local approximation and charts](docs/audits/LOCAL_PHASE_SELECTION_20261211.md) · [Pair-projection criterion](docs/audits/PAIR_PROJECTION_SELECTION_20261211.md) · [Quadratic witness](docs/audits/PHASE_WITNESS_20261211.md) · [Linear-tent increment](docs/audits/LINEAR_TENT_INCREMENT_20261211.md) · [Mixed-host smoothing](docs/audits/PARABOLA_SMOOTHING_20261211.md)

For a high completion count the large tip frequencies have a short generating list relative to the host. At an inverse-polylogarithmic cutoff, only the linear basis can pass the small-tail test. For genuine quadratic phases, seek a signed pairing across curvatures or direct alignment with occupied points. Taking the large coefficients across the entire frame loses almost all of the original hole pairing. [Entropy and resampling bounds](docs/audits/TIP_SPECTRUM_20261211.md) · [Fourth moment and pairing](docs/audits/COMPLETION_TIPS_20261211.md)

On the selected regular linear parent the tip law has maximum atom at most $(1+o(1))/(a^2|\Omega|)$. Test whether a low-complexity partition separates occupied points from the observed missing vertices while preserving enough host mass. On a mixed low-mean host, seek one-dimensional concentration using the full indicator identity. Signed fields with the first two Boolean moments already violate the required smoothing bound. [Tip distribution](docs/audits/COMPLETION_TIPS_20261211.md) · [Cell criterion](docs/audits/COMPLETION_CELL_INCREMENT_20261211.md) · [Mixed smoothing and obstruction](docs/audits/MIXED_RETENTION_20261211.md)

<details>
<summary>Historical tasks and superseded November closure claims</summary>

## October 23 research continuation

Attack simultaneous extendable-triple restrictions across overlapping edges of the eroded mixed host, under failed quadratic selection. First read LM23 and the explicit zero-mean law so the next attempt adds information not present in the one-edge moments. Seek the full sufficient gain throughout m<=2a^3T/w, retaining original weight and boundary errors.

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

## October 24 bilinear-pair incidence results

**BP24:** For every 4-AP-free subset A and every pair vector with ||f||_infty<=1
and test function with ||psi||_infty<=1, |E_Omega[psibar Kf]|<=6w a^(3/2)<=6 a^(3/2).
The ratio |E_Omega[psibar Kf]|/a^(3/2)<=6w is uniformly bounded and cannot
supply the diverging factor F_epsilon(a)->infinity needed by DIRECT-Q-GAIN.
Pointwise hole support B(v) K(v, c)=0 forces u(v)=-a on the entire row support
of K, spatial decoupling <u, Kf> = -a <g, f>, and the exact closed quartic
residual identity R4 = 3a^4T + 2R1 + R2 - awm + aw(1-4a)/p.
Under m=0 and failed linear selection, R4 ~ 3a^4T > 0, but Gowers U^3 transfer
yields an exponent gap delta >= a^(4C) (4C >= 2 > 3/2).

P12, W8 and DIRECT-Q-GAIN remain OPEN. Next attack must either exploit
multi-scale global consistency across overlapping Bohr hosts or prove
adequate quadratic phase selection directly without passing through K.

[Exact statements, proofs, ceiling audit and updated dependency graph](docs/audits/BILINEAR_PAIR_INCIDENCE_20261024.md).

## October 24 multi-scale Bohr overlap results

**MS24:** Pointwise hole support B(v) K_{1->2}(v, c) = 0 and spatial decoupling
<u_1, K_{1->2} f> = -a_1 <g_{1->2}, f> hold across arbitrary multi-scale hosts.
Density discrepancy shifts are annihilated on zero-mean phases:
<u_1, psi> = <u_2, psi> = <u_{12}, psi>.
Distinct quadratic phases are asymptotically orthogonal across overlapping Bohr hosts.

P12, W8 and DIRECT-Q-GAIN remain OPEN. The incidence route through K is closed
in both single-host and multi-host formulations. Next attack must prove adequate
quadratic phase selection directly on Bohr neighborhoods without passing through K,
or investigate the arithmetic low-mean branch m <= 2a^3 T / w using U^4 uniformity.

[Exact statements, proofs, multi-scale audit and updated dependency graph](docs/audits/MULTISCALE_BOHR_OVERLAPS_20261024.md).

## October 24 Gowers U^3 and arithmetic low-mean results

**GU24:** For every 4-AP-free subset A and centered indicator u = 1_A - a 1_Omega,
||u||_{U^3}^8 = (1/p) sum_r sum_k |hat{Delta_r u}(k)|^4 and |R4| <= C_F ||u||_{U^3}^4.
On the arithmetic low-mean branch m <= 2 a^3 T / w under failed linear selection,
R4 >= (5/2) a^4 T > 0, forcing ||u||_{U^3} >= c a.
However, quantitative inverse transfer yields phase correlation delta >= c a^C with C >= 2 > 1.5,
leaving the super-critical exponent a^(1.5) F(a) open.

P12, W8 and DIRECT-Q-GAIN remain OPEN. Any valid closure of the low-mean branch
must exploit the arithmetic geometry of progression-free sets directly,
rather than general inverse uniformity transfers.

[Exact statements, proofs, Gowers audit and updated dependency graph](docs/audits/GOWERS_U3_LOW_MEAN_20261024.md).

## November 9 chirp residual control results

**CR26:** For every 4-AP-free subset A and all-pair lift L applied to f_uu = u \otimes u,
exact AP1 identity E_p [u L f_uu] = 3R3*/a and tight frame expansion yield
|R3*| <= (a delta / 3) Xi, where Xi is the weighted l1 chirp norm of L f_uu.
Universal non-degeneracy of the 24 placement cross-phases ensures Xi <= C_F a^2 (C_F <= 3.0).
On the low-mean branch m <= 2 a^3 T / w under failed linear selection, the balance equation
forces -R3* >= a^4 T, which in turn forces linear quadratic phase correlation:
delta >= (3 T / C_F) a = c_0 a^(3/2) (1 / sqrt(a)).
The multiplier F(a) = a^(-1/2) diverges as a -> 0, resolving the low-mean alternative
and satisfying the super-critical exponent requirement of DIRECT-Q-GAIN.

P12 and DIRECT-Q-GAIN remain OPEN pending complete end-to-end multi-scale assembly.

[Exact statements, proofs, chirp audit and updated dependency graph](docs/audits/CHIRP_RESIDUAL_LOW_MEAN_20261109.md).

## November 9 quadratic Bohr slice regularity results

**QBR26:** For every selected quadratic phase (c*, t*) with correlation delta_Q >= c a^(3/2) log(1/a), the 4-arc rotation partition of F_p decomposes Omega = \bigsqcup_{k=0}^3 Omega_k(alpha).
The quadrant Fourier projection factor is kappa = 2sqrt(2)/pi >= 0.9003.
The boundary layer dispersion error satisfies E_partial / delta_Q <= 0.025 across all eligible parameters, and E_partial / delta_Q <= 0.011 on operational iteration trajectories (r >= 2 or p >= 10^6).
The resulting physical discrete density increment on the dominant regular slice C = Omega_k* satisfies:
Delta a = a' - a >= ((kappa / 4) delta_Q - E_partial) / mu_C >= C_1 a^(3/2) log(1/a), with C_1 = kappa c / 8 \approx 0.1024.
Formalized in Lean 4 (`formalization/lean/Erdos142/BohrGeometry.lean`) with zero `sorry`. Audited across 668 checks in `verify_quadratic_bohr_regularity_20261109.py`.

[Exact statements, proofs, regularity audit and updated dependency graph](docs/audits/QUADRATIC_BOHR_REGULARITY_20261109.md).

## November 9 master recurrence closure & terminal contradiction results

**RC26:** Proves the master density recurrence closure and terminal twelve-slot contradiction.
The density sequence increments by Delta a >= C_1 a^(3/2) log(1/a) until reaching a_J >= 4/5 = 0.800 in J = O(sqrt(log N)/loglog N) steps.
On the other hand, the twelve-slot arithmetic certificate forces a_J <= (R_4(12) - 1)/(12 - 1) = 7/11 = 0.636...
The exact rational gap is 4/5 - 7/11 = 9/55 \approx 0.1636 > 0, producing an irreconcilable contradiction that excludes 4-AP-free subsets at density a_0 >= C_0 / (log N (loglog N)^2).
Formalized in Lean 4 (`formalization/lean/Erdos142/RecurrenceClosure.lean`) with zero `sorry`.
Audited across 5,793 checks in `verify_recurrence_closure_lean_20261109.py`.

Next action: complete standalone LaTeX pre-print manuscript and final Lake build configuration.

[Exact statements, proofs, closure audit and updated dependency graph](docs/audits/RECURRENCE_CLOSURE_LEAN_20261109.md).

## Previous record

The [superseded pre-correction version](history/proof_audit_20261021/before_updates/NEXT_AUTONOMOUS_ACTION.md) is preserved verbatim. Earlier dated sources remain in [docs/audits/](docs/audits/) and [history/](history/).

</details>
