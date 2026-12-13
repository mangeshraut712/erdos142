# Reproducing finite checks

> **13 December 2026** · [Study guide](docs/STUDY.md) · [Working papers and checks](output/erdos142_dec13/README.md) · [Current checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261213_release.json)
>
> The Python runner covers the December 12 suite and its predecessors. The December 13 replay uses a separate driver.

## Verification paths

| Scope | Command after activating the environment |
| --- | --- |
| Repository files and links | `python verification/check_repository.py` |
| Regression tests and generated dashboards | `python -m unittest discover tests` |
| 175 Python scripts | `python verification/run_current.py --suite all --output .verification-runs/latest` |
| December 13 papers | Install `python -m pip install -e '.[research]'` and run `sh output/erdos142_dec13/check.sh` with a C++17 compiler |
| Earlier construction checks | `sh output/erdos142_hybrid/verify_all.sh` and `sh output/erdos142_continuation/verify_all.sh` |

See the [prefix](output/erdos142_prefix_review/README.md) and [density](output/erdos142_density_drops/README.md) replays for their independent datasets. The [external Lean replay](output/erdos142_dec13/lean/README.md) needs a prepared build.

## December 12 verification record

Updated 12 December 2026. The current suite includes the offline proofs and finite checks for the official problem. [Research manuscript](docs/manuscript/official142_offline.tex) · [Finite cutoff data](verification/results/OFFICIAL142_CUTOFFS_20261212.json)

The [local corollary](docs/audits/LOCAL_TARGET_20261211.md) uses an external theorem. The finite checks test the arithmetic steps and the auxiliary results.
The [proof correction](docs/audits/OCT21_CLOSURE_CORRECTION_20261021.md)
explains why the October 21 closure claims were withdrawn even though their
sample-based scripts passed. DIRECT-Q-GAIN and conditional P12/W8 remain open.

## Checks for the latest estimates

The [run manifest](verification/results/OFFICIAL142_RECIPROCAL_VERIFICATION_20261212.json) records the script hashes and exit statuses. The following programs also run independently from the project root.

- [Reciprocal tails](verification/scripts/verify_reciprocal_tails.py) checks interval separation, the prime digit construction, averaging over translations, upper tails and weighted sums with integer or rational arithmetic. The [Lean instructions](formalization/lean/README.md) reproduce the separate conditional proof. [Mathematical scope](docs/audits/RECIPROCAL_REWARD_20261212.md)

- [Two future observations](verification/scripts/official142_predictive.py) checks 474 ordered histories, 104 mixed moment estimates and 22 capped laws. The entropy identities are checked with rational coefficients of logarithms of primes. [Parameter costs](verification/scripts/official142_forecast_cost.py) tests the two branches of (K5), the tangent continuation and 29,032 recurrence steps. See [K1–K17](output/tex/forecast.tex) for the proof.
- [Signed defects](verification/scripts/official142_signed_defects.py) tests the images and source defects in 326,369 progressions for offsets 1 through 25.
- [Fiber identities](verification/scripts/official142_fiber.py) checks weighted moments, repeated positions and 381 variance identities. [Iteration costs](verification/scripts/official142_fiber_cost.py) checks five branches, 840 parameter choices for the moving penalty, 324 mixed chains and 511 nonempty subfamilies of a product. The proof of the asymptotic statement is in [J1–J17](output/tex/fiber.tex).
- [Coupled cuts](verification/scripts/official142_contact_transport.py) checks the fixed point bounds and both directions of the mass enclosure in (T74)–(T76). It generates candidate lists numerically and verifies the certificates using integer and rational arithmetic.
- [Moving cuts](verification/scripts/official142_moving_hinges.py) checks the directed mass and coefficient enclosures in (T64) using rational arithmetic on 4,988 cells for the new profile. Keep the weighted hinge program alongside it.
- [Sequence tests](verification/scripts/official142_sequence_test.py) checks the product likelihoods, shift identities, 5,716 one-row deletions and 2,715 conditional posteriors. [Long relations](verification/scripts/official142_large_relations.py) tests the modular arithmetic and volume calculation in (I1)–(I6), including 540 width comparisons. [Compressed maps](verification/scripts/official142_compressed_maps.py) checks 33,066 transfers of denominators and 1,140,376 progressions under eight injective restrictions for (I7)–(I9). The asymptotic implications require the analytic proofs.
- [Replacing a residue class](verification/scripts/official142_punctures.py) checks 11,980 finite models and 245,312 insertion trials, including punctures with central holes.
- [Shared observations](verification/scripts/official142_shared_rows.py) tests 639 predictive laws and 973 terminal paths. [Independent shifts](verification/scripts/official142_row_erasure.py) checks 1,941 conditional couplings, 15,552 relative test inequalities, 252 interpolation identities and 2,883 posterior likelihoods. Only the entropy comparisons use floating point tolerances in the latter program.
- [Nested faces](verification/scripts/official142_nested_steps.py) checks all 32,768 four-level tables, including 6,991 admissible tables and 104,865 selections of levels in the majority recursion. The proof of (S56) uses the analytic argument for arbitrary depth. [Correlations of nested flips](verification/scripts/official142_nested_correlations.py) verifies 2,774 four-point sums on all 1,387 admissible tables in (S68) and the exact discrepancy of $-1/162$ between the required expectations. The positive gap in (S61) also requires the limiting argument.
- [Mixed representations](verification/scripts/official142_three_sets.py) checks the projection counts for 26,857 lifted progressions and the first-site deletion bound on 205 shift vectors.
- [Matching lists](verification/scripts/official142_escaping_moments.py) checks the moment decomposition and signed tests, including 272 passing groups of tuples. [Small sumsets](verification/scripts/official142_joint_concentration.py) verifies 5,334 rational transport examples by augmenting paths, 10,368 quantile covers and 36 enlargement inequalities. The proposed improvement in (H1) remains conditional.
- [Digit couplings](verification/scripts/official142_uniform_marginals.py) checks integer step identities, conditional probabilities and frequency estimates, including 120 admissible pairs and 2,044 frequency comparisons. The limiting distributions in (S25)–(S38) require the analytic argument.
- [Tripling](verification/scripts/official142_triple_windows.py) generates the 288 weights of (D153) and verifies 382,340 inequalities, including 59 equalities, and 96,346 integer remainders. [Short windows](verification/scripts/official142_short_windows.py) tests 708 comparisons over a quadratic field. [Numerical obstruction](verification/scripts/official142_endpoint_counterexample.py) computes 3,540 covering costs for six abstract sequences.
- [Short relations](verification/scripts/official142_frequency_relations.py) checks 782 parameter choices, 34 chains at the proof precision, eight exhaustive small chains, 370 tests of the multiple argument, 204 stopping grids and 4,128 counterexamples to omitting the coarse arcs. It also tests the positive products. The asymptotic bound requires the [proof](output/tex/frequency_relations.tex).
- [Fractional dilation](verification/scripts/official142_fractional_dilation.py) checks 58,184 bounds, 13,275 phase cells and 119,073 lifted progressions using integer and rational arithmetic. Keep the overlapping translates program alongside it.
- [Overlapping translates](verification/scripts/official142_overlap_windows.py) checks 291,494 windows, 87,335 matching bounds, 7,648 insertions, 20,139 overlap tests and 95,905 lengths.
- [Partial moment classes](verification/scripts/official142_partial_moments.py) checks 2,268 pairs of steps, 628 short progressions, 2,952 sparse ratios, integer rounding, and the rational bounds on the entropy constant (S17).
- [Posterior sampling](verification/scripts/official142_posterior_sampling.py) tests 352 paths through 640 stages, including 8,920 candidate posteriors, 992 joint updates and 528 choices of nonuniform prior. Entropy comparisons use tolerance $3\cdot10^{-9}$. It checks five threshold inequalities with rational arithmetic and 9,999 walk schedules. Additional numerical checks cover 1,065 stopping grids and 292 parameter choices in (B20). The general entropy estimate and iteration are proved in the [paper](output/tex/posterior_sampling.tex).
- [Shift information](verification/scripts/official142_shift_information.py) checks 34,186 posterior laws in 2,994 experiments. Probability arithmetic is rational and numerical entropy tests use tolerance $2\cdot10^{-10}$. [Level transport](verification/scripts/official142_level_transport.py) checks the example on a cyclic group of order 693, parity counts and numerical weight distributions.
- [Rate optimization](verification/scripts/official142_rate_limit.py) computes both directed bounds for (T60) using the support data in the weighted hinge module. The lower bound on the coefficient is specific to the stated class of constructions.
- [Digit doubling](verification/scripts/official142_radix_defects.py) tests 39,600 selections. [Shifting individual terms](verification/scripts/official142_thickening.py) checks 12,072 lifts, including the conditions for distinct residues. [Prime moments](verification/scripts/official142_prime_moments.py) checks 11,475 increments and 528 singleton cancellations, including moduli divisible by the prime being added.
- [Weighted collisions](verification/scripts/official142_weighted_collisions.py) checks 28,172 divisor tuples, 3,306 exceptional set inequalities, 5,076 graphs and 233,528 surviving subsets. These calculations use a fixed divisor weight. Equations (D116)–(D120) give the asymptotic argument.
- [Moment classes](verification/scripts/official142_moment_unions.py) checks 540 explicit progressions, 563 odd-prime descents and 3,841 choices of dimension. The uniform asymptotic uses (S2), the spacing proof (S9) and the optimization following (S10).
- [Three slices](verification/scripts/official142_translated_slices.py) checks 10,000 certificates for the $13/11$ bound. [Interior slices](verification/scripts/official142_interior_slices.py) verifies the improvement to $123/104$ with 15,744 affine inequalities and 256 checks of coefficient cancellation covering all residue classes modulo 128.
- [Enlargements](verification/scripts/official142_enlargements.py) tests the real-length comparison and its integer obstructions. [Prime gluing](verification/scripts/official142_prime_gluing.py) checks the 2,047 finite prime intervals and 79,400 enlargement parameters.
- [Weighted hinges](verification/scripts/official142_weighted_hinges.py) contains the integer lists specifying the support in (T53). It checks the area and both terms of the same construction using directed rounding and rational arithmetic.
- [Prediction](verification/scripts/official142_prediction_cost.py) checks 524 active triples, 602 posterior distributions and 10,296 clipped intervals. Entropies use a floating point tolerance. [Cyclic sums](verification/scripts/official142_opaque_sums.py) tests the parity characters and checks 30,720 interior column convolutions. These tests do not prove that a predictor exists in the progression-free case.
- [Weighted energy](verification/scripts/official142_weighted_energy.py) checks the high multiplicity case, both signs of the weighted counts, 7,029 exact gradients and 52,698 ordered path inequalities. It uses rational trial weights and checks the last integration on 609 choices satisfying the exchange test. Existence of a minimizing weight vector for general inputs is proved by compactness in the paper.
- [Curvature and guards](verification/scripts/official142_guard_converse.py) checks the two specified polygons, contractions, angle bounds and mixed block estimates under (T46).
- [Orientations](verification/scripts/official142_oriented.py) and [exterior representations](verification/scripts/official142_plateau.py) test the mixed triple rules, 24,217 covering inequalities and 96 rounding steps.
- [Information in an extra row](verification/scripts/official142_row_information.py) checks posterior ratios, truncations, translated walks and entropy identities. These finite tests do not establish the hypothesis (U76).

- [Partition ranks](verification/scripts/official142_partition_ranks.py) reconstructs the 13 rows of (N2) and tests 310,755 supports using integer arithmetic. It also checks the four small even-degree cases of (N4).
- [Odd degrees](verification/scripts/official142_odd_pencil.py) verifies the finite graph sizes, the 286 cubic signatures and the 240 tied partitions, and checks the Chebyshev differential identity through degree 128. The proof for arbitrary degree is in the [short paper](output/pdf/polynomial_word_ranks.pdf).
- [One missing slot](verification/scripts/official142_near_double.py), [algebraic shapes](verification/scripts/official142_algebraic_shells.py) and [cubic shapes](verification/scripts/official142_cubic_shapes.py) check the finite hypotheses in (P8)–(P16). At $k=61$ the last program uses 261,145 coprimality tests and 260,710 reflected cases.
- [Transplantation](verification/scripts/official142_transplant.py) and [dilation](verification/scripts/official142_dilation.py) test the shift and marking arguments for (D58)–(D65). They do not prove existence of the assumed near-extremizers.
- [Fractional prediction](verification/scripts/official142_fractional.py) checks (U66)–(U74) on finite probability spaces and the two-axis family.

The [previous manifest](verification/results/OFFICIAL142_PROFILE_VERIFICATION_20261212.json) includes the following four earlier programs.

- [Polygonal profiles](verification/scripts/official142_polygonal_hinges.py) checks 20,301 vertices, the area calculation, a 471-row rational upper certificate, both integer sums in (T44) and the perturbation in (T45).
- [Interleavings](verification/scripts/official142_interleaving.py) enumerates 44,015 cases and checks selected inequalities in the numerical model following (D56).
- [Intersection sampling](verification/scripts/official142_anchors.py) checks conditional expectations, covariances, and the transfer from powers to the original function on nine small examples.
- [Moment ratios](verification/scripts/official142_moment_profile.py) computes small product moments, weighted variances, mixed Fourier coefficients, and clipping and projection examples. The proof for arbitrarily large orders and ranks is in the [manuscript](docs/manuscript/official142_moment_profile.tex). The examples have nonzero counts away from the diagonal.

The [previous run](verification/results/OFFICIAL142_RATES_VERIFICATION_20261212.json) covers the following six earlier programs as well.

- [Three-sheet construction](verification/scripts/official142_slab_refinement.py) checks the mass by rational quadrature, the carries and the constants in (T32)–(T37).
- [Quantitative removal](verification/scripts/official142_quantitative_removal.py) checks the margins of (R7)–(R14), the diagonal marginals and the counting comparisons. It tests small products and avoids constructing the full recursive thresholds. The entropy comparison uses floating-point logarithms alongside exact rational inequalities.
- [Growth across scales](verification/scripts/official142_dyadic_refinement.py) checks the linear identity in (D48), the piecewise linear example, transfer constants and the Cantor inequalities.
- [Conditional pair obstruction](verification/scripts/official142_pair_obstruction.py) checks the quadratic sums, slice identities and rank estimates in (U44)–(U46).
- [Greedy selection](verification/scripts/official142_greedy_obstruction.py) checks the frequency list, the set inclusions and the support argument in the variant of (U44)–(U46). The finite model uses the middle coordinate as the ideal test for (U15). The manuscript proves the error estimate for the actual test.
- [Resampling](verification/scripts/official142_resampling.py) enumerates the full Bernoulli selection law including repeated sites. It also checks the averaged square inequality used in (U50), the exponent balances and the conditional iteration in (U51). Neither of the extra moment hypotheses follows from these calculations.

## Checks for the three-term estimate

Run `python verification/scripts/official142_smoothed_pairs.py` for the finite identities underlying (U33)–(U41). The program enumerates conditional shifts, including the dependence of the new position on the resampled tuple. It checks the entropy inequalities, the interpolation weights and the signed Fourier transfer separately. The other new checkers cover (U42)–(U43), (B13)–(B19) and the geometric slab restrictions. These calculations test identities and constants. The proofs of the asymptotic estimates are in the manuscript.

## Environment and isolated execution

Use Python 3.10 or newer. Current Fourier diagnostics require NumPy; the
thirteen original September checkers use the standard library. Install the
optional verification dependency in an isolated environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[verification]"
python verification/check_repository.py
python verification/run_current.py --suite all --output .verification-runs/latest
```

The runner selects 162 current diagnostics and 13 original suites
(175 total). `--suite current` and `--suite legacy` select either group.
These choices do not include every historical experiment. The runner
copies the research tree to a temporary directory, sets module paths,
keeps assertions enabled, and records exit statuses, source hashes,
runtime versions, and logs. It does not overwrite saved report captures.
In-repository log destinations must be under `.verification-runs/`, which
Git ignores. Checkers themselves run offline; dependency installation may
need network access. Do not use `python -O` or `PYTHONOPTIMIZE`.

For only the original standard-library suite:

```bash
python verification/run_current.py --suite legacy
```

Some discovery scripts additionally require SciPy:

```bash
python -m pip install -e ".[exploration]"
```

The declared lower Python version is also used by GitHub Actions. CI runs
the repository checker and both selected finite suites on Python 3.10 and
3.12, then uploads narrowly scoped diagnostic logs. It does not prove any
analytic statement or compile Lean or LaTeX.

## What the results mean

- **Exact checks:** integer/modular enumeration and rational arithmetic
  establish the tested finite identities without rounding error.
- **Floating checks:** Fourier and matrix calculations use explicit
  tolerances. Last-digit differences across runtimes are expected; inspect
  the tolerance and normalization instead of silently replacing evidence.
- **Asymptotic and probabilistic claims:** need complete written arguments.
  Neither seeded examples nor finite phase sweeps establish a uniform
  concentration theorem, a divergent multiplier, or an asymptotic rate.
- **Classical input:** the positive-density reduction invokes qualitative
  four-term Szemerédi. The verifier does not prove that theorem or a rate.
- **Eligibility:** the correction's finite examples fail T5 and prescribed
  radius. They diagnose auxiliary errors, not eligible P12 counterexamples.

The new [correction verifier](verification/scripts/verify_oct21_closure_correction_20261021.py)
checks the reversed variance bound, false correlation bound, and finite
phase-budget overclaims. It also checks the universal Boolean fourth-moment
identity on AP-rich and AP-free sets. The [saved report](verification/results/OCT21_CLOSURE_CORRECTION_VERIFICATION_20261021.json)
separates exact and floating calculations.

Older October 21 script names, counters, and archived reports sometimes use
words such as “theorem” or “divergent.” These are finite observations on the
listed examples, not certified universal conclusions. Their corrected scope
is controlled by the proof audit, not by those historical labels.

The seven additional December verifiers cover rank-uniform localization, Bohr radii in successive steps, the mixed smoothing marginal, protected completion tips, the cell increment, entropy bounds for the tip spectrum, and extremizer profiles. Their exact small-instance and finite parameter checks complement the written arguments. [New proofs](docs/audits/README.md)

The December phase verifiers check the signed profile against the actual lift, reconstruct the cubic sums and their negative-triangle weights, and test local phase transfer and chart refinement. The pair-projection verifier checks the Fourier estimates and integer bounds in the finite zero-completion construction. The quadratic-witness verifier checks the large-prime bounds for the full-field and mixed-host examples, including the exclusion of 170 linear constraints for the latter. It exercises the deletion rule on a small set. The large sets are specified by deterministic decisions. [Signed profiles](docs/audits/SIGNED_SELECTION_20261211.md) · [Cubic sums](docs/audits/CUBIC_SELECTION_20261211.md) · [Negative triangle moments](docs/audits/TRIANGLE_MOMENT_SELECTION_20261211.md) · [Local phases](docs/audits/LOCAL_PHASE_SELECTION_20261211.md) · [Pair projections](docs/audits/PAIR_PROJECTION_SELECTION_20261211.md) · [Quadratic witness](docs/audits/PHASE_WITNESS_20261211.md)

The box-localization verifier checks squared-size sampling, individual point marginals, signed triple counts and boundary windows for arbitrary linear generators. The model verifier checks the cyclic encoding of lifted cells. The earlier single-window checker tests the signed triple identity and the tent mixture. [Fixed-rank localization](docs/audits/LINEAR_BOX_INCREMENT_20261211.md) · [Cyclic model](docs/audits/LINEAR_BOX_MODEL_20261211.md)

The smoothing check reconstructs both physical cubic sums and verifies that the same translated cell has the claimed density and mass. [Linear tents](docs/audits/LINEAR_TENT_INCREMENT_20261211.md) · [Parabola smoothing](docs/audits/PARABOLA_SMOOTHING_20261211.md)

## Checking the torus, polynomial alphabet and parity comparison

The torus checker tests the finite grid reduction, the count of low-degree monomials, quadratic bands and short returns. The hinge checker tests specific points blocking an enlarged sheet. The parabola checker tests the polynomial alternatives and the integer carry constraints. The interval checker tests cyclic smoothing, superlevel components, lattice approximations and the full-interval Fourier identity. [Verification manifest](verification/results/OFFICIAL142_VOLUME_VERIFICATION_20261212.json)

## Checking the three-term bound and the dyadic arguments

The Fourier checker tests the numerical margins used in both cases of the spectral split and the local spectrum calculation. The gluing checker enumerates crossings, reflected copies and exterior continuations. The cutoff-decrement checker tests finite inequalities used to compare densities across scales. The proofs for unbounded intervals are in the manuscript. [Verification manifest](verification/results/OFFICIAL142_UPPER_VERIFICATION_20261212.json)

## Checking the all-scale transfer and Bohr packing

The transfer checker bounds the maximum mean of a finite directed cycle using upper potentials and cycles attaining the bound. It also checks the interval interpolation estimates. The sifting checker tests the coset-correlation and Jensen calculations. The packing checker exercises the single-hit selection, dependent characters, wrapping progressions, the relative parent construction, and Fourier smoothing. These finite calculations supplement the proofs for general parameters. [Follow-up verification manifest](verification/results/OFFICIAL142_TRANSFER_VERIFICATION_20261212.json)

## Exact interval records for the official problem

For each interval length `n` and progression length `k`, the dataset gives the maximum size `r` and the smallest step cutoff `D` at which that same maximum already holds. Each row includes a set of size `r` without a progression and, when `D>0`, a set of size `r+1` avoiding every step smaller than `D`. Coordinates start at zero. The upper certificate is the exhaustive branch-and-bound computation. The native search uses translation-invariant bounds on consecutive blocks with already certified extrema. To replay a prefix locally with Clang or GCC, run

```sh
c++ -O3 -std=c++17 verification/experiments/official142_cutoff.cpp -o /tmp/official142-cutoff
/tmp/official142-cutoff 3 48
```

Replace the two integers with another progression length and interval limit (at most 126). The Python verifier checks all stored witnesses, independently calculates both extrema for every interval through length 16, and tests the repair and packing lemmas. A second native run reproduced all fields through length 78 for each of the three progression lengths. A separate binary optimization model reached certified optimum in 25 of its 51 bounded-time runs. The verification manifest contains all outcomes, including timeouts. [Run manifest](verification/results/OFFICIAL142_VERIFICATION_20261212.json) [Native search](verification/experiments/official142_cutoff.cpp) · [Python verifier](verification/scripts/official142_cutoffs.py) · [Exact records](verification/results/OFFICIAL142_CUTOFFS_20261212.json)

## Reports and preservation

Some scripts write next to `__file__`, others relative to the working
directory. Running an individual script directly may overwrite a saved
JSON file; changing only the working directory is not sufficient isolation.
Use the runner, or a separate complete checkout, to preserve captures.

Current source groups are under `docs/audits/`, `verification/scripts/`,
and `verification/results/`. Historical captures and pre-edit copies are
under `history/`; checkpoints live under `checkpoints/`. The
[latest December 12 checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261212_windows_projection_spectra_pairs_rates_profile_ranks_energy_finer_posterior_relations_concentration_rows_shifts_fiber_moving_forecast_reciprocal.json)
binds the corrected current files to their hashes. A historical checkpoint
records its own snapshot, not a certification of later edited sources.

The repository checker tests Python syntax, JSON parsing, current local
navigation links, and latest checkpoint hashes. A successful check is not a
mathematical proof. A nonzero exit, missing input, or skipped suite is not a
successful verification.

## Lean and manuscript

Lean 4.8.0 checks the [separated-block argument](formalization/lean/Erdos142/SeparatedBlocks.lean) using the standard distribution. The five earlier modules encode auxiliary statements and assumptions. Their full Lake build remains unverified. [Build instructions and theorem scope](formalization/lean/README.md)

The [manuscript](docs/manuscript/README.md) gives the two external deductions. It links to the withdrawn October and November attempts.

## Historical finite results

The [October 23 verifier](verification/scripts/verify_low_mean_moments_20261023.py) adds 26,477 exact rational assertions for the moment cone, low-mean laws, completion fields, diagonal corrections, and variance bounds. Its small arithmetic examples test universal identities, not eligible-host phase selection.

The overlap verifier checks 293,771 exact assertions across 1,056 finite arithmetic cases. Its nine phase records are separately labeled floating diagnostics; none establishes eligible-host failure.

The October 24 growing-overlap verifier adds 43,045 exact assertions across 982 arithmetic cases. These test the incidence bounds and complete residual identity, not asymptotic phase selection.
