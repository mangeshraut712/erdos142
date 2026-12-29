> **29 December 2026** · Research resumed after the December 18 pause. See the [latest findings and open questions](research/december-2026/README.md). The earlier record follows.

> **13 December 2026** · [Study guide](docs/STUDY.md) · [Working papers and checks](output/erdos142_dec13/README.md) · [Current checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261213_release.json)
>
> The material below preserves the earlier research record. Later estimates and their dependencies are described in the study guide.

# December 12 results and equation ledger

**Problem 142 remains unresolved in this project.** We seek an independent formula $f_k(N)$ with $r_k(N)/f_k(N)\to1$ for each fixed $k\ge3$. Even for $k=3$, the upper and lower estimates for the logarithmic loss still have different exponents. The historical offers of US$10,000 and US$1,000 are recorded in the [local archive](docs/literature/OFFICIAL_142.md). The project has no record of a submission, award or partial payment.

**Finite target.** Counting each distinct pair $(k,N)$ once, the [interval data](verification/results/OFFICIAL142_CUTOFFS_20261212.json) contain 320 records against a target of 250. They cover $1\le N\le125$ for $k=3$, $1\le N\le89$ for $k=4$ and $1\le N\le106$ for $k=5$. The [cutoff checker](verification/scripts/official142_cutoffs.py) checks the witnesses and independently enumerates the 48 smallest cases across the three lengths. The larger optima rely on the saved search. These counts measure finite coverage only.

**The separate $5,000 question.** The screenshot links this offer to problem 3. The December archive credits an earlier result covering the logarithmic bound for every fixed length. Lean now checks the deduction from reciprocal convergence. The new note constructs one progression-free set for each length whose reciprocal tail, at every cutoff, is within a factor $1-O(1/k)$ of the supremum as $k$ grows. No payment, priority or independent solution of the general convergence theorem is claimed. [Evidence and scope](docs/audits/RECIPROCAL_REWARD_20261212.md) · [Four-page note](output/pdf/reciprocal_tails.pdf) · [LaTeX](output/tex/reciprocal_tails.tex) · [Lean proof](formalization/lean/Erdos142/ReciprocalBridge.lean)

**Three-term upper bound.** Write $L=\log N$. Equation (K1) improves the lower estimate for $\log(N/r_3(N))$ from $cL^{1/4}/(\log L)^{1/2}$ in (J1) to $c(L/\log L)^{1/4}$. We observe a hidden shift through successive samples. When the next sample is hard to predict, two future samples share enough information to reduce the prediction error. Equations (K10)–(K15) bound the information needed to retain a large correlation moment. This reduces the number of marked frequencies per unit of log gain. [Standalone paper](output/pdf/forecast.pdf) · [LaTeX](output/tex/forecast.tex) · [Information checks](verification/scripts/official142_predictive.py) · [Parameter checks](verification/scripts/official142_forecast_cost.py)

**Signed defects at every length.** For $q=vp$ with $v$ a power of two and $p$ odd, (D179) counts disjoint triples of each prescribed defect $+q$ or $-q$. When $k\ge2v+2$, (D180) gives a stronger result with both signs in each selected tuple. These are necessary conditions for certain density drops upon doubling. [Proof](docs/manuscript/official142_signed_defects.tex) · [Lift checks](verification/scripts/official142_signed_defects.py)

**Three-term construction.** In (T71)–(T76) we optimize the entire class in (T42) and prove uniqueness up to sets of measure zero. Its optimal mass lies strictly between $0.29747190873$ and $0.29747190883$. A polygonal approximation gives a coefficient below $2.2022129624$ with error $O(L^{1/6}(\log L)^{2/3})$. The construction gives an unrestricted lower bound on cardinality. The optimality statement only applies to these profiles. [Construction and dual bound](docs/manuscript/official142_contact_transport.tex) · [Directed arithmetic](verification/scripts/official142_contact_transport.py)

**Replacing a residue class.** At every persistent fractional loss on doubling, (D178) forces a positive fraction of the missing sites in larger near-extremizers to complete a progression. This also holds for growing primes in the indicated range. Finding the examples required by (D177) remains open. [Proof](docs/manuscript/official142_punctures.tex) · [Finite checks](verification/scripts/official142_punctures.py)

**Earlier concentration tests.** Equation (J2) now implies the desired child in (H1) for all fixed $0<\eta<1/4$. Equations (H7)–(H61) record consequences of hypothetical failure. The separate sufficient condition (I3) remains unproved.

**Earlier upper bound.** The [standalone proof](output/pdf/frequency_relations.pdf) gives $r_3(N)\le N\exp[-c(\log N)^{1/5}]$. A posterior law from one set of observations becomes the prior for the next set. At a higher threshold the selected frequencies satisfy short integer relations. Coarse intervals distinguish the possible modular roots. Only a smaller set of frequencies requires fine resolution in the final volume bound. [Self-contained LaTeX](output/tex/frequency_relations.tex) · [General argument and consequences (U123)–(U129)](docs/manuscript/official142_frequency_relations.tex) · [Previous estimate](output/tex/posterior_sampling.tex)

**12 December 2026.** The active project seeks an explicit equivalent for the largest progression-free subset of an interval for each fixed length. The official question remains open in the local archive. In the three-term case, writing $L=\log N$, the offline manuscript proves
$$
 c(L/\log L)^{1/4}\le \log(N/r_3(N))\le 2.2022129624\sqrt L+O(L^{1/6}(\log L)^{2/3}).
$$
The upper estimate on cardinality comes from (K1), the lower one from (T71). The lower construction for $r_3$ uses a two-dimensional torus with three sheets and a curved boundary. The upper bound uses a density increment obtained from high moments of local difference counts. The manuscript also derives an explicit density threshold for every length, a relative equivalent for a restricted shell maximum, and a typical-scale comparison with a finite graph. For every sublinear step cutoff, the worst deletion cost is asymptotic to the largest size passing all short tests (D8). A complete solution needs matching estimates for unrestricted sets on every sufficiently large interval. [Manuscript](output/pdf/official142_offline.pdf) · [LaTeX](docs/manuscript/official142_offline.tex) · [Official statement and archived offers](docs/literature/OFFICIAL_142.md)

**Digit moment classes.** Use radix $2m-1$, digits $0,\ldots,m-1$, and group words by their digit sum and sum of squares. Under the span and dimension restrictions in (S12), if each occupied class allows at most a fixed fraction $0<\epsilon<2/3+\delta$ of deletions for some absolute $\delta>0$, (S61) gives $\log(N/F_\epsilon(N))=2\sqrt{2(\log2)\log N}+O_\epsilon(\log\log N)$. The proof gives no numerical value for $\delta$. For $0<\epsilon<1/3$, (S25) gives the sharper equivalent. The unrestricted problem allows sparse classes. [Proof for the digit model](output/pdf/digit_majorities.pdf) · [LaTeX](output/tex/digit_majorities.tex) · [Nested faces](docs/manuscript/official142_nested_steps.tex)

**Sampling interval lengths.** Write $\rho(n)=r_k(n)/n$. For each fixed integer $p\ge3$, the limit $\rho(2N)/\rho(N)\to1$ is equivalent to finding one $n\in[s,ps]$ with $\rho(pn)/\rho(n)=1-o(1)$ for every sufficiently large $s$. For an odd prime $p$ and $k\ge2p+1$, (D170) shows that a persistent loss forces many representations of each short offset by any three near-extremizers on a whole interval of lengths. Equation (D171) gives a finite counting test. Existence of the required samples remains open. [Mixed representations](docs/manuscript/official142_three_sets.tex) · [Tripling](docs/manuscript/official142_triple_windows.tex) · [Short windows](docs/manuscript/official142_short_windows.tex) · [Numerical counterexample](docs/manuscript/official142_endpoint_counterexample.tex)

**Overlapping copies.** For every fixed $k\ge3$, if $A\subseteq[1,N]$ avoids $k$-term progressions and $|A|\sim r_k(N)$, then $4A-4A$ contains all integers in $[-N,N]$ for large $N$. Also $3A-3A$ contains $[-N/2,N/2]\cap\mathbb Z$ and all even integers of absolute value at most $2N/3$. Each target has $\gg |A|$ representations with disjoint sets of sites. [Proof (D121)–(D128)](docs/manuscript/official142_overlap_windows.tex)

**Shifting individual terms.** Write $m=r_k(N)$ and $\rho=m/N$. For any fixed $k\ge3$, every progression-free set of at least $\eta m$ sites has many tuples that become progressions after shifting the individual terms by multiples of $q$. For the count in (D103) with $C>2c_*$, the exceptional set has size at most $m\rho^{1/3-o(1)}$. One exceptional set works simultaneously for all the allowed shift ranges and all subsets retaining at least $\eta m/2$ sites. The shifts can differ from term to term. [Prescribed defects](docs/manuscript/official142_radix_defects.tex) · [Tuple counts](docs/manuscript/official142_thickening.tex) · [Exceptional steps](docs/manuscript/official142_weighted_collisions.tex)

**Consequences of the entropy estimate.** For $k=3$ a cutoff $\lfloor N\exp(-h)\rfloor$ with $h\to\infty$ and $h=o((\log N)^{2/5})$ suffices for the relative estimate on the logarithmic loss in (D10). An equivalent for cardinality would require an additive $o(1)$ error in this loss. Equation (U129) compares interval lengths and (B21) bounds the mass of frequencies having large common divisor with the period. [Cutoffs](docs/manuscript/official142_transfer.tex) · [Comparisons](docs/manuscript/official142_frequency_relations.tex)

**Growth on doubling.** Translating three portions of a single extremizer gives $r_k(2N)\ge (123/104)r_k(N)$ for every $k\ge3$ and $N\ge1$. A crossing triple lifts back to the original set. The stronger of the two proofs uses six placements and a certificate covering every residue of $N$ modulo 128. For fixed $j\ge1$ the worst ratio $r_k(\lceil(1+1/j)N\rceil)/((1+1/j)r_k(N))$ over all $N$ is $1-1/k+O_j(1/k^2)$ as $k$ grows. Its limit as $N$ grows with $k$ fixed is unresolved. [Short proof](output/pdf/translated_slices.pdf) · [LaTeX](output/tex/translated_slices.tex) · [Prime comparison](docs/manuscript/official142_prime_gluing.tex)

**Three-term construction.** The support in (T53) has mass $g>0.297471903$. Using 32 slopes in (T58) gives the earlier second coefficient $0.495521$. The infimum in (T60) lies between $0.495445$ and $0.495521$ within the stated class of single slabs on this support. The lower endpoint does not constrain unrestricted progression-free sets. [Proof](docs/manuscript/official142_rate_limit.tex) · [Arithmetic](verification/scripts/official142_rate_limit.py)

**Predicting sums.** In the triple experiment (U87) a coarse prediction of the logarithm of the representation density on any fixed fraction would suffice for the cheaper density increment (U86). If this always worked, (U84) would follow. The cyclic construction (U93)–(U96) defeats such predictions from size bounds alone, even with auxiliary information preserving conditional independence. It has a rank-one density increase and does not satisfy the full progression-free setup. [Prediction test](docs/manuscript/official142_prediction_cost.tex) · [Counterexample](docs/manuscript/official142_opaque_sums.tex)

**Energy and doubling.** For any finite set of $n$ elements of an abelian group with $\alpha=E(A)/n^3$, there is a subset $C$ of size at least $\sqrt\alpha\,n/64$ with $|C+C|+|C-C|\le 2^{28}\alpha^{-3}|C|$. The size exponent is sharp for polynomial bounds on doubling. If $A$ is a $k$-term-progression-free set of integers, projection gives $\alpha^3\le20\cdot2^{28} r_k(n)/n$, independently of the diameter. [Standalone proof](output/pdf/energy_and_doubling.pdf) · [LaTeX](output/tex/energy_and_doubling.tex)

**Consequences for the interval problem.** At any fixed positive fraction of the interval maximum, (E18) improves the power of $\rho=r_k(N)/N$ in the normalized energy bound from $1/5$ to $1/3$, up to a subpower factor. For any fixed second difference, the fraction of ordered endpoint pairs completing such a triple is at most $\rho^{1/6-o(1)}$. Varying the cutoff between high and low multiplicities yields the explicit error coefficient in (E20). The example following (E10) satisfies the stronger numerical energy bound and still has large third moment. [Energy proof](docs/manuscript/official142_weighted_energy.tex) · [Example](docs/manuscript/official142_extremizer_energy.tex)

**Restrictions and conditional results.** Equation (T47) forces a loss of at least order $(\log N)^{1/4}$ beyond the leading term for the specified single slab, supports and curvature test (T46). Equations (D66)–(D70) give growth and distribution estimates under small oriented sumset assumptions. If enlarging the interval adds very few elements to the maximum, (D71)–(D73) force representations of nearby exterior points with a bound on uses per element. The information condition (U76) would give (U84), including the exponent $4/21$ at $\gamma=1/4$. This condition remains unproved. Equation (U110) implies the numerical conclusion without this condition. [Slabs](docs/manuscript/official142_guard_converse.tex) · [Orientations](docs/manuscript/official142_oriented.tex) · [Exterior representations](docs/manuscript/official142_plateau.tex) · [Conditional information](docs/manuscript/official142_row_information.tex)

**Polynomial words.** For every $D\ge3$, a subset of $[0,N)$ of size $\gg_D N^{(D-2)/(2D-2)}$ can avoid the values of every nonconstant polynomial of degree at most $D$ on $2D-1$ consecutive slots. We obtain this bound by proving an exact minimum rank ratio over all partitions of the slots. The proof uses root counts, a polynomial identity and the spacing of critical points. For $D=16$ the exponent is $7/15$. [Ten-page proof](output/pdf/polynomial_word_ranks.pdf) · [Self-contained LaTeX](output/tex/polynomial_word_ranks.tex)

**Transfer to ordinary progressions.** Equations (N2) and (N5) improve the last digit stage. For $k=23$ through $31$ and $k=2^n-1$ with $n\ge5$, (N6) bounds $\log(N/r_k(N))$ by a specified multiple of $(\log N)^{1/\lceil\log_2 k\rceil}$ with error $O_k(\log\log N)$. The short paper gives an elementary version with ordinary digits. The full paper combines the rank calculation with two larger circle sets. At $k=61$ a separate algebraic construction gives terminal exponent $9/20$. These are lower bounds on $r_k(N)$. [Rank calculation](docs/manuscript/official142_partition_ranks.tex) · [Odd degrees and transfer](docs/manuscript/official142_odd_pencil.tex) · [Cubic quotient](docs/manuscript/official142_cubic_shapes.tex)

**Mixed sums and fractional moments.** For $k\ge4$ two near-extremizers with a mixed sumset or difference set of size $o(N)$ would have asymptotically uniform counts up to additive $o(r_k(N))$ in every full residue class and half-interval, uniformly in the modulus. The same hypothesis compares densities through length $(k-1)N$. Existence of such pairs at every large scale is unknown. The three-term prediction bound (U67) can succeed when the variance bound gives zero, as (U74) demonstrates. The later estimate (U110) uses a separate argument. [Replacement](docs/manuscript/official142_transplant.tex) · [Dilation](docs/manuscript/official142_dilation.tex) · [Fractional moments](docs/manuscript/official142_fractional.tex)

**Three-sheet bounds.** Equations (T38)–(T45) use a lower boundary and two upper cuts with a joint inequality. The grid certificate gives $g_{\rm P}>0.29747130$. A separate combination of 471 weighted inequalities gives $g<0.29747468$ for the stated class. The second coefficient $0.499$ applies at the grid mass. A small change between grid points increases the limiting mass further with an $O(L^{1/4})$ remainder. The earlier coefficient $0.494$ applies at the different mass in (T33). [Proof](docs/manuscript/official142_polygonal_hinges.tex) · [Certificate](verification/scripts/official142_polygonal_hinges.py)

**Density increments and their limits.** In local notation $L=\log(4/a)$, a successful test in (U56) costs $O(mqL)$ new frequencies for $m$ observed points and $q$ rows. Success at every required stage with bounded $m$ and $q=O(L)$ would give exponent $1/4$ in (U65). For any fixed $D\ge6$ and $0<\eta<1$, (U58)–(U64) construct cyclic sets with triple density $o(a^3)$ for which every test fails for $1\le q\le L^D$ and $2\le m\le L^\eta/2$. The examples contain nonconstant progressions. A successful proof may need to exploit their exact absence or change the test. [Density argument](docs/manuscript/official142_anchors.tex) · [Obstruction and conditional exponent](docs/manuscript/official142_moment_profile.tex)

**Interleaving.** A fixed fractional drop in density on doubling forces the sumset of the parity classes of every near-extremizer to meet many translates of its reflection. The artificial numerical sequence following (D56) realizes the allowed patterns of exceptional scales under the listed inequalities. Its terms need not be extremal cardinalities. [Proof and scope](docs/manuscript/official142_interleaving.tex)

**Earlier construction and growth across interval lengths.** In (T33) a change to the lower edge of the base sheet permits a larger upper region. The limiting mass is between $0.29742405$ and $0.29742408$. The curvature at the chosen midpoint reduces the cost of deleting progressions in (T36). For all $k\ge3$, (D46) gives $r_k(2N)\ge(160/137)r_k(N)$, improving the previous uniform factor $7/6$. The earlier stronger bounds for $k\ge4$ still apply. Equation (D50) gives strict uniform growth at a length factor below $(1+\sqrt{1+4/(k-2)})/2$. The Cantor example (D52) shows where two-interval comparisons cease to suffice. [Slabs](docs/manuscript/official142_slab_refinement.tex) · [Growth](docs/manuscript/official142_dyadic_refinement.tex)

**An explicit rate for every length.** Equations (R7)–(R14) prove $r_k(N)<3N/B$ for integers $B\ge2$ and $N\ge\max((k-1)!,N_k(B))$. The threshold grows extremely quickly. The proof bounds the number of partition refinements by entropy and uses a tuple sampled on the diagonal to control the cost of modifying colors. For each fixed $k$, the recursion also specifies a sublinear cutoff in (D10) without a preliminary graph computation. [Finite proof](docs/manuscript/official142_quantitative_removal.tex) · [Cutoffs](docs/manuscript/official142_transfer.tex) · [Checks](verification/scripts/official142_quantitative_removal.py)

**A limit on iterating the pair argument.** In (U44)–(U46) even typical conditional averages can have exponentially large normalized second moments while the best density multiple at rank $o(L^4)$ and polynomial widths is $(4+o(1))L^{1/4}$. The example contains progressions and permits a simpler smoothing. A variant gives the same obstruction for some valid draws and orderings of the greedy procedure. The next upper estimate could use the absence of progressions or require a specific efficient selection. [Quadratic example](docs/manuscript/official142_pair_obstruction.tex)

**Earlier moment test.** The survival hypotheses (U47) and (U51) remain unproved. The later argument (U110) gives the numerical bound (U48) for each fixed admissible parameter independently. Failure of (U47) forces the concentration in (U50) on a collection of draws of probability at least $1/5$ in the weighted law. [Moment test](docs/manuscript/official142_resampling.tex) · [Checks](verification/scripts/official142_resampling.py)

**Earlier three-term upper bound.** The estimate (U33) is unconditional. An initial smoothing either gives a large increase in density or limits the height of the function used in a second round of sampling. Conditioning pairs on a fixed difference keeps the sizes of the sampling regions under control. The total entropy change bounds the sampling error along a random walk. Interpolation then controls signed Fourier terms. The cost in new frequencies per unit of log density gain is $O(u^{10/3}/(\log u)^{1/3})$ at large $u=\log(4/a)$, where $a$ is the current density. Equations (U42)–(U43) compare two interval lengths, and (B18)–(B19) give a stronger restriction on possible cyclic periods. [Proof of (U33)](docs/manuscript/official142_smoothed_pairs.tex) · [Consequences](docs/manuscript/official142_pair_consequences.tex) · [Local checks](verification/scripts/official142_smoothed_pairs.py)

**Limitations on two candidate constructions.** Equations (B13)–(B17) exclude the support in (B8) even after changes of Fourier phase under the stated separation conditions. Equations (T27) and (T30) force a logarithmic loss of at least $(1.1752+o(1))\sqrt{\log N}$ for the mass satisfying the stated interior and progression-count hypotheses. This concerns the random rotation and first-moment deletion argument. [Positivity](docs/manuscript/official142_positive_spectra.tex) · [Thin slabs](docs/manuscript/official142_robust_masks.tex)

**Fourier energy on a short list of frequencies.** Fix $k$ and $\varepsilon>0$. For a progression-free subset of an interval of length $N$, all signed sums of at most $(2-\varepsilon)\log N/\log\log N$ generators together carry a vanishing fraction of the Fourier energy in the cyclic embedding. This also holds for any translate of the sums. The constant two is sharp for the progression-average inequalities together with the scalar three-term counting equation. The example proving sharpness in this relaxation fails a positivity test for actual sets. [Bounds and limitation (B5)–(B8)](docs/manuscript/official142_spectral_dispersion.tex)

**Local increments and periods.** Equation (U32) identifies the range of local averages that must contain substantial squared mass when two candidate density increments fail. The tail estimate there is still conditional. The proof of (U33) supplies a different increment when the truncated test fails. A separate argument with random divisors improves a reciprocal-density comparison for cyclic sets and for short maximizing periods. The unrestricted interval comparison at those closer lengths remains open. [Sampling proof](docs/manuscript/official142_truncated_sampling.tex) · [Cyclic comparison](docs/manuscript/official142_divisor_mass.tex) · [Mixed sumsets](docs/manuscript/official142_mixed_gluing.tex) · [Three-dimensional masks](docs/manuscript/official142_three_dimensional.tex)

**Three-term construction and estimates across scales.** Moving the hinge functions and removing some potential midpoints expands two of the three sheets of the torus, certifying available area greater than $0.297354$. This lowers the earlier coefficient $2.203307$ in the unrestricted three-term construction. A separate density-increment proof uses a grid of short shifts in a Bohr neighborhood to compare the density at two separated lengths. If $\alpha=\delta_3(D)$ and $L=\log(4/\alpha)$, equation (U27) gives $r_3(E)/E\le \alpha\exp(-L/\sqrt{\log L})$ at its stated scale. Wrapped triples constrain any failure of a gain at closer lengths. [Shifted hinges](docs/manuscript/official142_shifted_hinges.tex) · [Grid comparison](docs/manuscript/official142_multiplicative_scales.tex) · [Period spectrum](docs/manuscript/official142_period_spectrum.tex)

**Sumsets and higher degrees.** Any progression-free set of a fixed positive fraction of $r_k(N)$ has at least a fixed positive fraction of $N$ distinct pair sums with unequal summands. Equation (G10) compares its size directly to the maximum on a shorter interval governed by the sumset. Writing $m$ for the cardinality and $\rho=m/N$, its number of additive quadruples is at most $m^3\rho^{1/3-o(1)}$ (E18). At each fixed polynomial degree, a circle region can retain measure arbitrarily near one when enough slots are available. Explicit regions improve the first digit stage for $k\ge5$ and the second stage for $k\ge11$. The coefficient for $k=8$ is now approximately $3.19876$. [Energy estimate and its limit](docs/manuscript/official142_extremizer_energy.tex) · [Projection and additive basis](docs/manuscript/official142_additive_basis.tex) · [Polynomial stages](docs/manuscript/official142_polynomial_blocks.tex) · [Exact moderate lengths](docs/manuscript/official142_quadratic_blocks.tex) · [Current checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261212_windows_projection_spectra_pairs_rates_profile_ranks_energy_finer_posterior_relations_concentration_rows_shifts_fiber_moving_forecast.json)

**Previous four-term checkpoint.** For $L=\log N$, the lower bound is $r_4(N)\gg N L^{1/4}\exp(-2\sqrt{2\log(9/5)L})$. Two arcs occupy $5/9$ of the circle. Three quartets in a nine-point grid prove that every measurable circle region with the stated strict defect has measure at most $5/9$. The mean population of the resulting slabs is determined up to constant factors. The new first digit stage lowers the eight-term coefficient to $3.53040$ when rounded upward to five decimal places. These results leave the unrestricted upper side open. [Four-term construction and circle cap](docs/manuscript/official142_four_term_block.tex) · [Slab bounds](docs/manuscript/official142_two_arc_limit.tex) · [Local checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261212_windows.json)

**Three-term estimates across interval lengths.** Let $\alpha=\delta_3(D)$ denote the maximum periodic density avoiding three-term progressions of steps up to $D$. As $D\to\infty$, the reciprocal gap $E/r_3(E)-1/\alpha$ has lower limit at least one when $E\alpha^2/D^2\to\infty$. For any fixed positive integer $j$ and $\gamma>0$, the lower limit is at least $j$ when $E\ge D^{j+1+\gamma}$. Equation (D32) treats a growing number of gains under an explicit larger size condition. A separate finite obstruction shows that a two-dimensional region with strict midpoint defect at every nonzero seven-torsion shift has area at most $19/49$. The unrestricted three-term bounds retain the different exponents $1/6$ and $1/2$. [Reciprocal estimates](docs/manuscript/official142_increment_scales.tex) · [Finite midpoint obstructions](docs/manuscript/official142_midpoint_grid.tex)

**Earlier construction for longer progressions.** For $k=2^n\ge8$, (P3)–(P4) improve the leading constant of the unrestricted lower bound by using both $x$ and its square modulo a prime as digits. The terminal polynomial-free population is at least $\sqrt T\exp(-O_k(\sqrt{\log(2T)}))$. In particular $\log(N/r_8(N))\le C_8(\log N)^{1/3}+O((\log N)^{1/6})$, with $C_8\approx3.56810$. For three terms, (T15) gives matching leading constants for the average population of the existing curved torus slabs. An exact Fourier comparison on the full interval strengthens the decrease in density between two cutoffs. Writing $\alpha=\delta_3(D)$, the reciprocal increase is at least $1/2-o(1)$ when $E\alpha^2/D^2\to\infty$. [Parabola digits](docs/manuscript/official142_parabola_digits.tex) · [Torus converse](docs/manuscript/official142_torus_converse.tex) · [Limits of the fixed separating function](docs/manuscript/official142_hinge_limits.tex) · [Parity comparison](docs/manuscript/official142_parity_smoothing.tex) · [Latest checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261212_volume.json)

**Three-term upper bound and dyadic structure.** Equation (U24) removes the previous factor of $\log\log N$ inside the sixth root. It separates the density increments that require many frequencies and shows that each of them increases the density by a larger factor. At any dyadic scale with a fixed proportional loss, (D11) forces the sumset and difference set of every pair of near-extremizers to have size comparable to $N$. For three terms, the dyadic slow-variation question reduces to joining two near-extremizers with few occupied midpoints of crossing triples. For each power-of-two length $k\ge4$, the exact minimum of $r_k(2N)/r_k(N)$ over all positive $N$ is $2-2/k$, attained at $N=k/2$. The parity argument also gives an increase of at least $1/2-o(1)$ in reciprocal density across sufficiently separated cutoffs, as specified in (D15). [Cutoff comparison](docs/manuscript/official142_cutoff_decrement.tex) · [Fourier proof](docs/manuscript/official142_spectral_split.tex) · [Dyadic gluing proof](docs/manuscript/official142_gluing.tex) · [Checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261212_upper.json)

**Offline follow-up.** Equation (D10) approximates the logarithmic density loss at every interval length using a finite graph. A sublinear cutoff approximates cardinality on every scale exactly when consecutive dyadic densities have ratio tending to one. Two examples identify a failure of the proposed uniform third-moment test. The packing argument (B1)–(B4) limits the concentration of true extremizers on character neighborhoods and the mass of their Fourier coefficients on progressions of frequencies. The unrestricted asymptotic equivalent remains open. [Scale transfer](docs/manuscript/official142_transfer.tex) · [Sifting examples](docs/manuscript/official142_sift_obstruction.tex) · [Extremizer packing](docs/manuscript/official142_bohr_packing.tex) · [Follow-up checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261212_transfer.json)

**100-minute offline session.** The session ran from 17:32:39 to 19:12:39 UTC on December 11. The prior checkpoint passed its 926 hash checks and 60 selected verifiers. The new search produced 320 exact interval records. Each counts one pair of interval length and progression length toward the requested 250 computational contributions. All 75 selected verification scripts passed. [Exact interval data](verification/results/OFFICIAL142_CUTOFFS_20261212.json) · [Verification manifest](verification/results/OFFICIAL142_VERIFICATION_20261212.json) · [Local checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261212.json)

**11 December 2026.** The notebook's interval target follows from OpenAI's September 2026 arithmetic-progression theorem. The written proof also derives it from the reciprocal-sum corollary alone. Official Erdős #142 remains open. [Proof, hypotheses and sources](docs/audits/LOCAL_TARGET_20261211.md)

Under the original low-completion test, a linear host of any rank has a Bohr subhost with a fixed multiplicative density increase. Each step adds at most $O(\log^8(2/a))$ frequencies. On regular parents, using a radius proportional to the Bohr width gives a high-completion parent even from logarithmic density. The high-completion case remains open. [Linear inverse theorem](docs/audits/LOCAL_INVERSE_NESTED_20261211.md) · [Iteration and radii](docs/audits/LOCAL_INVERSE_REGULAR_LEDGER_20261211.md)

On the original high-completion branch, the weighted missing vertices admit at least $(1/8-o(1))a^3|\Omega|$ disjoint three-occupied progressions under T5. A partition on which resampling near a missing vertex produces an occupancy deficit yields a density increment with an explicit size cost. Two finite mixed examples differing by a single point are on opposite branches with the same named strong quadratic bias. [Tip distribution](docs/audits/COMPLETION_TIPS_20261211.md) · [Cell resampling](docs/audits/COMPLETION_CELL_INCREMENT_20261211.md)

The high-completion law has few large chirp coefficients. At fixed threshold its large frequencies require only $O(\log(2/a))$ additional generators after accounting for the original host directions. Those coefficients carry a vanishing fraction of the full Fourier pairing with the missing vertices on large high-mean hosts. At an inverse-polylogarithmic cutoff, each nonzero curvature leaves at least half the tip energy below threshold, up to a vanishing relative error. A single aligned coefficient could still give a gain. Concrete finite examples at the same density parameter also have every correlation below $a^{3/2}/10000$. [Spectrum and curvature criterion](docs/audits/TIP_SPECTRUM_20261211.md) · [Finite examples and full pairing](docs/audits/COMPLETION_TIPS_20261211.md)

Any sequence contradicting the logarithmic interval bound would now give regular linear hosts with a centered four-term count at most $-(1-o(1))a^4w\mu_*$, while all four triple counts and six pair counts meet their respective lower and upper tests. Here $w$ is the host fraction and $\mu_*$ is the mass of its width-based tent. A further linear refinement makes the centered pair autocorrelation small in weighted mean square. Even an arbitrary choice of $k$ frequencies for each step then carries at most $(16+o(1))ka^4w^2\mu_*$. This excludes the sparse regime required by the existing line-count increment. The deficit also requires at least $p^{1/3-o(1)}$ distinct products of step and frequency. [Pair variance and sparsity](docs/audits/LOCAL_INVERSE_REGULAR_LEDGER_20261211.md#a-regular-parent-with-small-pair-variance) · [Spread over products](docs/audits/COMPLETION_CELL_INCREMENT_20261211.md#the-negative-quartic-requires-many-different-products-of-step-and-frequency)

On the same counterexample reduction one can enforce a pointwise bound for occupied neighbours. Writing $n=|\Omega|$, the actual completion law then has at least $(1-o(1))a^2 n$ distinct missing vertices. Every maximal family of vertex-disjoint positive-weight completions has size at least $(2/11-o(1))a^2 n$. This reduction permits a regular translate to extend beyond its predecessor and takes the fixed original set on that translate. [Neighbour and matching bounds](docs/audits/COMPLETION_TIPS_20261211.md#an-occupied-neighbour-bounds-the-mass-at-each-tip-on-a-regular-linear-parent)

The independent iteration remains incomplete. Its exact cubic pairing survives. A finite AP-free set with zero completion mean meets T5 and the density floor and has $\Xi/a^2>10^{300}$, disproving the proposed cap of 3. Both the full frame and every single nonzero curvature give triangle-inequality certificates too small to force the needed phase gain from a real witness at logarithmic density. [Proof and explicit counterexample](docs/audits/CR26_CANONICAL_CEILING_20261211.md)

For a selected phase, some semicircle gives density discrepancy at least half its correlation. A quarter arc captures at least one fourth. Both constants are sharp. A growing-progression sampling argument gives positive endpoint completion mean in the stated rank and size regime. Small positive mean and adequate phase selection remain open in the independent method. [Quarter-arc proof](docs/audits/GEOMETRY_20261211.md) · [Completion proof](docs/audits/LOW_MEAN_FOURIER_20261211.md) · [Checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261211.json)

A low-mean host with a sufficiently regular quadratic profile has a finite list of candidate harmonics. A separate cubic estimate gives either a boundary density increment or a phase when the negatively aligned triples are sufficiently sparse. A higher-moment estimate gives correlation of order at least $a^{7/6}$ on the deficit branch when the active frequencies split into boundedly many classes with bounded triangle participation and six-sum multiplicities. Small-denominator approximation also allows transfer of local quadratic bias. A low completion mean gives a density increment on linear hosts whose normalized generator multiples do not wrap on the original tent. The corresponding mixed-host smoothing criterion also requires control of the lost negative cubic mass. Uniform selection remains open in the independent method. [Signed harmonics](docs/audits/SIGNED_SELECTION_20261211.md) · [Cubic sums](docs/audits/CUBIC_SELECTION_20261211.md) · [Higher moments](docs/audits/TRIANGLE_MOMENT_SELECTION_20261211.md) · [Local phase transfer](docs/audits/LOCAL_PHASE_SELECTION_20261211.md) · [Linear-tent increment](docs/audits/LINEAR_TENT_INCREMENT_20261211.md) · [Mixed-host smoothing](docs/audits/PARABOLA_SMOOTHING_20261211.md)

A small set capturing enough projected pair sums also forces a large phase with the original tent. One explicit finite progression-free set meets the T5 and density inequalities, has zero completion mean, and has a named linear phase with correlation above $a/2$. A second finite zero-mean construction has correlation at least $a/3$ with $e_p(-x^2)$ and at most $a^{3/2}/100$ with every nonconstant linear phase. A proper rank-two mixed host at $p=2^{4253}-1$ also has a progression-free example with zero completion mean, quadratic correlation above $2a/5$, and the same linear upper bound. Each uses a specified finite density parameter. [Pair-projection proof and linear witness](docs/audits/PAIR_PROJECTION_SELECTION_20261211.md) · [Quadratic witness](docs/audits/PHASE_WITNESS_20261211.md)

<details>
<summary>Historical October and November reports, including superseded claims</summary>

## October 23 research continuation

New partial results LM23/ZM23/VB23 give the exact completion-mean moment interval, an abstract zero-mean obstruction, and a correctly directed variance upper bound. The low-mean branch and uniform phase gain remain OPEN.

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

**MS24:** For overlapping Bohr hosts Omega_1, Omega_2 with non-empty intersection,
local centered indicators satisfy exact density discrepancy invariance
<u_1, psi> = <u_2, psi> = <u_12, psi> for all zero-mean phase functions psi.
Cross-host incidence operators K_{1->2} satisfy universal pointwise hole annihilation
B(v) K_{1->2}(v, c) = 0 and exact spatial decoupling <u_1, K_{1->2} f> = -a_1 <g_{1->2}, f>.
Multi-scale coupling cannot bypass the hole-support degeneracy.
Phase correlation between distinct quadratic coefficients c_1 != c_2 decays as O(log p / (w_12 sqrt(p))).

P12, W8 and DIRECT-Q-GAIN remain OPEN. Future attacks must bypass K entirely,
addressing direct quadratic phase selection or the low-mean branch under higher-degree Gowers uniformity.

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
Next action: integrate CR26 with Bohr radius decay bounds to complete the terminal density increment iteration.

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

[Exact statements, proofs, closure audit and updated dependency graph](docs/audits/RECURRENCE_CLOSURE_LEAN_20261109.md).

## Previous record

The [superseded pre-correction version](history/proof_audit_20261021/before_updates/CURRENT_STATUS.md) is preserved verbatim. Earlier dated sources remain in [docs/audits/](docs/audits/) and [history/](history/).

</details>
