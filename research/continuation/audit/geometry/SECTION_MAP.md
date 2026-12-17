# Geometry integration guide

Updated 2026-12-14 at 17:38 UTC. These notes are private. Paths below are relative to this directory, which is `P/audit/geometry` for run root `P`. TeX sections require amsmath, amssymb, amsthm, booktabs, and environments theorem, lemma, proposition, corollary. The proof of CE (2), the terminal and profile machinery, and the transfer to integers are cited from the local `output/erdos142_dec13/envelopes.tex`. The CE calculations are changed in the places specified by the succeeding sections.

## Strongest verified construction

Currently λ12 = 562123/10^6 in geometry_rim.tex, Theorem geom:mainrate. The coefficient of √log N lies strictly between 2.1466897154 and 2.1466897155. The integrated proof with the 49 forms compiles in replay/test-rim.tex to 15 pages at 11pt on A4. Run ./verify_rim.sh for the two integer implementations, comparison with the saved witness, independent verification of the gate witnesses in Python, 198 arithmetic checks in Z3 and 27 Lean arithmetic roots. It uses no intermediate construction scripts.

The section geometry_rim.tex is self-contained apart from the cited portions of CE, the parent GATE_TABLE.tex, and rim_summary.tex generated from the witness. In a root manuscript add the geometry directory to TeX's input path or copy the summary into the build directory. If also including the serial proofs, define GeometryPrintedGateTable before including the compact section. The only label it shares with the parent source is cl:planes on the gate table. The full numerical replay passed, see replay/verify_rim.log.

The files of the compact proof itself are geometry_rim.tex, rim_summary.tex, rim_summary.py, rim_witness.json, rim_geometry.json, rim_terminal.json, RimInput.lean, verify_rim.sh, rim_replay.sh, rim_cert.py, rim_aux.py, rim_loss.py, rim_credit.py, rim_state.cpp, rim_loss.hpp, rim_integral.hpp, verify_rim.py, verify_rim_terminal.py, local.sh, lean.sh. They require the parent's GATE_TABLE.tex, certificates/gates.json and lean/GateClosed.lean, plus the old output/erdos142_dec13/envelopes.tex and its envelope/{constants.py,lower.py,planes.json}. The parent gate_duals.py/json and the GateCore, GateClosed Lean modules additionally supply the complete gate certificates. No other geometry files are required for this version.

## Exact reduction and real graph estimate

The new stand-alone theorem geom:rescount in resistance_real.tex gives the full-interval real recording bound by effective resistance. It applies to arbitrary partitions and any bounded difference within classes. The proof is independent of the derivative papers. The next result geom:rtcount in resistance_transfer.tex reduces the modular recording count to the exact π-constant rational polynomial subgroup at degree D. This needs geom:jetweights and geom:jetpadic from jet_encoding.tex, geom:jfhalf from jet_folding.tex, the parent's jv:summary in ../../JET_VALUATIONS.tex, and geom:rescount. It uses only uniform scalar precision and the unrestricted ER estimate. The subgroup estimate needed for B_k ≪ (log k)^2 now follows either from the parent’s EXACT_TORSION.tex (xt:main) or the unrestricted form below.

The combined replay/test-rt.pdf is 30 pages, compiling jet_encoding, jet_random_time, jet_folding, ../../JET_VALUATIONS, resistance_real and resistance_transfer. Its last seven pages are the new sections. The first real proof alone is replay/test-resistance.pdf, four pages. Run ./verify_resistance.sh for check_resistance.py, resistance_checks.json and Resistance.lean. This is in addition to the other applicable root and geometry checks. The theorem and the analytic reductions still require independent review.

## Unrestricted exact subgroup and present general result

The stand-alone torsion_periods.tex, theorem geom:periodmain, proves log |H| ≤ log N + 1024 D log k + 1024 (Dm/k) log N for all positive integers D and N, k≥2, and every partition into m classes. No cutoff on primes is needed. It uses the parent’s cyclotomic relation, then a period for each higher layer and stopped sampling of quotient labels. The 4-page replay/test-periods.pdf compiles separately. Run ./verify_periods.sh for the exact group tests in check_periods.py against period_checks.json, and the twelve roots in PeriodHits.lean. The proofs of the operator and interpolation steps remain written. TORSION_REVIEW.md checks the parent’s original proof and revised √D version.

For the strongest current general-k conclusion, B_k ≪ (log k)^2, follow resistance_transfer.tex by ../../EXACT_TORSION.tex ending in xt:bk. Alternatively, use torsion_periods.tex and the final coefficient subsection of EXACT_TORSION with the reference xt:main replaced by geom:periodapp. The unrestricted theorem also stands independently of the recording application. Neither theorem addresses the exact equivalent at fixed k.

## Barrier for the general-k first-moment budget

The independent thinning_barrier.tex proves geom:boxfirst, geom:boxperiod and geom:boxorder. It only needs ER for definitions of the stage coefficient, and the current O((log k)^2) result to state order optimality. For arbitrary measurable cells with a common convex bound on within-cell differences, charging one minimum cell volume per offending unordered set forces the optimized coefficient to have order at least (log k)^2. This remains true if only charging words on distinct cells that avoid finitely many cuts, survive finitely many central folded radius tests and fail every one of those fixed folds. The stronger constant uses periodic words and requires the entire ER repetition rule. Both are budget obstructions, not bounds on r_k. Replay ./verify_barrier.sh for check_barrier.py, barrier_checks.json and BoxBudget.lean, eight arithmetic roots. The proof of the subexponential probability using a full-rank sum map is analytic. Prototype replay/test-barrier.pdf is four pages.

## Superseded general progression lengths

The preceding estimate is B_k ≪ (log k)^2 log log k, label geom:jfbound in jet_folding.tex. This follows jet_encoding.tex and jet_random_time.tex and requires only the sampling lemma geom:jetleverage and the argument at geom:jetnewanchor from the latter. The combined prototype in replay/test-folding.pdf is 20 pages at 11pt, of which pages 14–20 cover the new argument. Run ./verify_jet_folding.sh for check_jet_folding.py, jet_folding_checks.json and JetFolding.lean (eight algebraic roots). The proof controls the p-adic denominators of polynomial differences globally even while they vary from one jet to the next. It uses a uniform fold M independent of the partition, and different retention probabilities on a short sequence of nested labels. Independent analytical audit requested.

The previous estimate is B_k ≪ (log k)^(5/2) in jet_random_time.tex after jet_encoding.tex, label geom:jettimebound. The combined build in replay/test-time.pdf is 13 pages at 11pt. This version includes Lemma geom:jetleverage with the all-degree sampling and bad-site argument of the parent’s DISCRETE_JETS.tex. When combining all three sections this subsection can be replaced by (dj:anchor) with f replaced by L on bad sites. A separate review of that argument is in DISCRETE_REVIEW.md. Addition of the integer-valued time polynomial and position-wise grouping is in jet_random_time.tex. Run ./verify_jet_time.sh for check_jet_time.py, jet_time_checks.json and JetTime.lean (seven algebraic roots) in addition to ./verify_jets.sh. Both rely on local.sh and lean.sh. Geometry scripts for three-term progressions are unrelated.

The section jet_encoding.tex (8 pages in replay/test-jet.pdf) is independent of the geometric papers. It uses ER, the local output/erdos142_dec13/encoding.tex of 13 December, Sections 2–4 and 6–9. Theorem geom:jetbound gives B_k ≪ (log k)^3 / sqrt(log log k) with an absolute constant. This is a lower bound on r_k, reducing the growth of the leading coefficient as a function of k. The exponent of log N for fixed k is unchanged. The proof is analytic. The companion ./verify_jets.sh script replays finite algebra checks in check_jets.py against jet_checks.json, then seven algebraic roots in JetEncoding.lean including injectivity of Hermite interpolation over any integral domain. It uses local.sh and lean.sh. The asymptotic claim requires separate review and does not follow from these checks alone.

## Superseded compact version

λ11 = 562007/10^6 in geometry_main.tex has coefficient between 2.1470742393 and 2.1470742394. The incorporated rows, witnesses, checkers and scripts use the names cells and CellsInput in place of rim and RimInput. Run ./verify_cells.sh to reproduce this earlier version. The two compact articles have the same TeX labels. Include only one. The upgrade to λ12 changes the translation, two edge cuts, the σ and φ ranges in the mixed wrap proof, and the cost and interpolation constants. All terminal hinge and envelope rows are unchanged.

## Superseded serial construction

Previously λ10 = 561950/10^6 in `seven_input.tex`, Theorem `geom:seveninput`. The coefficient of √log N lies strictly between 2.1472631902 and 2.1472631903. No change in the exponent or matching upper bound is claimed. Ignore provisional rates in exploration files.

The present serial manuscript resolves its references in the following order. The compiled wrapper `replay/test-seven.tex` has 45 pages at 11pt on A4. It is superseded by the 15-page section above.

| Order | Section | Role retained by the final proof |
| --- | --- | --- |
| 1 | high_strip.tex | Distinct terminal inputs Z and Ẑ, active strip on Ẑ, CE (10d) chord method |
| 2 | shaped_window.tex | Twelve g knots, 31 half-spaces and quadratic majorant on the right deletion |
| 3 | third_window.tex | Intermediate Q″ and its hinge Θ. Entirely omitted at λ9. References remain in earlier versions |
| 4 | negative_strip.tex | Distinct ordinary and high-input calls. Its small support is superseded |
| 5 | ../../LOWER_BOUND_RESEARCH.tex | Root terminal modification, `cl:drop`, `cl:transfer`, `cl:charge`. Supply ../../GATE_TABLE.tex on the TeX input path |
| 6 | ceiling.tex | New W, asymmetric lifts, crossing argument and tail integration, CE (10d) substitutions. No active strip on cut 0 at λ9 |
| 7 | nested.tex | Successive wraps, interior profile, row operator, negative integral and initialization |
| 8 | high_input.tex | T and P families, short offset, constant C and phi row. Its translation and charge are superseded |
| 9 | plane_input.tex | Moving translation and clipped input, negative caps, mixed exclusion, charge integral, eta and sigma rows |
| 10 | signed_input.tex | Signed low projections, revised cuts in the negative region, profile corner corrections |
| 11 | seven_input.tex | Seven signed terminal lifts, new scalar credits and final comparison |

For the final-state construction replay `./verify_seven.sh` and the root gate/dual checks. The script checks the full integer witness by two independent implementations, the new branch code, the specified earlier Lean imports and ten Lean roots for this improvement. It does not run obsolete intermediate state iterations. Run `./gate_audit.sh` for the independent audit of the original gate TeX-to-row translation and original λ4 cost. The scaled gate cost and changed right charge are included in the final-state calculation. For the historical versions, in order run `./verify_geometry.sh`, `./verify_extensions.sh`, `./verify_nested.sh`, `./verify_high_input.sh`, `./verify_plane.sh`, `./verify_signed.sh`, `./verify_seven.sh`. These generate their own replay folders and rebuild Lean object files. Run sequentially in one copy.

## Other recommended sections

The following are independent of the construction chain and can go into a separate part. The duplicate label in the quartet article has been renamed to geom:quartetdyadic.

| Section | Requires | Purpose and checks |
| --- | --- | --- |
| dyadic_rank.tex | Mentions offline (T16), (T30), (T31), and CE (2). Only the final first-moment corollary needs the older estimates | Universal (.833845)^d obstruction plus noisy estimate. Run `./verify_dyadic.sh` |
| gradient_obstruction.tex | Directly after dyadic_rank.tex. Uses the scale reduction and tangential packing of (T30), docs/manuscript/official142_robust_masks.tex | Sharp √(8 log 2) first-moment coefficient in the common convex chart model with odd folding, extending the .833845 result to folding twice an odd integer. Run ./verify_gradient.sh |
| folding_rate.tex | Directly after gradient_obstruction.tex | Exact variational characterization of the optimal common convex first-moment coefficient for arbitrary sets of folds. For m = 2 this is exactly the CE block volume rate. Run ./verify_fold.sh |
| weighted_dyadic.tex | Directly after folding_rate.tex | Stronger .8021347842 bound, with the same noisy estimate. Replaces .833845 in the final interpretation. Run ./verify_weighted.sh |
| four_fold.tex | Directly after weighted_dyadic.tex | Γ_m ≤ .841390 for m four times odd. Run ./verify_fourfold.sh |
| planar_fold.tex | Directly after folding_rate.tex | Two-cell formula and planar 18/64 obstruction. Run ./local.sh check_fold8.py and ./local.sh fold8.py |
| quartet_bound.tex | Kneser's theorem | Area ≤5/16 in the two-dimensional positive-wrap model. Run `./local.sh check_quartet.py \| cmp - quartet_checks.json` |
| carrier_arcs.tex | Independent | General k construction and real-word widths. Run `./arc_replay.sh` |
| phase_cover.tex followed by adaptive_direct.tex | The first fixes the hypotheses and proves rigidity used in the second | Obstruction to balanced affine pullbacks and sharp simultaneous threshold. Included in `./verify_geometry.sh`. Separately run `./local.sh pullback_check.py \| cmp - pullback_check.json`, `./local.sh check_direct.py \| cmp - direct_checks.json`, and `./lean.sh GeometryRigidity.lean` |

Do not include `pullback.tex` with `phase_cover.tex`, or `menus.tex` and `adaptive_cover.tex` with `adaptive_direct.tex`. Those are replaced drafts with overlapping labels. `lower_window.tex` is an alternative experiment superseded by the shaped window. `derivative_notes.md` is open research. Linear implication and Lean files establish the individual arithmetic statements, with the global memberships, asymptotic estimates and volume comparisons still given by written proofs.

## Environment

All scripts here expect the same run-root layout and use `local.sh` or `lean.sh` for the Python/Lean environment. They refer back to the repository, CE directory, project .venv, previous run math wheels and Lean libraries. The C++ checks use Clang C++17 with UBSan. The dyadic replay additionally uses Ruby. A copied archive needs these dependencies restored or its paths adjusted. TeX wrappers in replay are scratch files. For a root build, supply the root and geometry directories in TeX's input path so `GATE_TABLE.tex` resolves.


## First-moment and short-arc follow-up

* `thinning_barrier.tex`, labels geom:boxfirst and geom:boxperiod, independent of positive upper constructions. Matching (log k)² order barrier for the stated first-moment budget only. Run `./verify_barrier.sh` (BoxBudget.lean and exact integer checks).
* `cyclotomic_filters.tex`, labels geom:cycmain and geom:cycwords, independent of the other sections. Integer relations from root multiplicities and rational-subspace constraint for short-arc trajectories. Run `./verify_cyclotomic.sh` (CyclotomicFilters.lean and exact checks). The resulting polynomial order compares favorably with equation (2) in [Borwein and Mossinghoff](https://www.cecm.sfu.ca/~pborwein/PAPERS/P153.pdf). Priority is not asserted. A common relation need not control the span of squared values, so this section alone does not improve B_k.

## Ordered insertion lists, 18:00 UTC

All TeX names below are new wrapper files. Use \input{audit/geometry/GEOMETRY_CONSTRUCTION.tex} from the run root for the compact three-term proof and the periodic lifts, GEOMETRY_GENERAL.tex for polynomial recording through exact torsion and the budget barrier with the integer relation note, and GEOMETRY_LIMITS.tex for the remaining standalone obstructions. Supply \makeatletter\def\input@path{{audit/geometry/}}\makeatother in the parent preamble, appending any existing paths, so that rim_summary.tex resolves. The GENERAL list includes DISCRETE_JETS, JET_VALUATIONS and EXACT_TORSION from the parent exactly once. The optional, superseded GEOMETRY_HISTORY.tex lists the earlier construction sequence and includes LOWER_BOUND_RESEARCH.tex. If that history is used in the same volume as the final construction, define \GeometryPrintedGateTable before GEOMETRY_CONSTRUCTION.tex and print the gate table in the history. The older geometry_main.tex must stay out to avoid duplicate labels.

GEOMETRY_PREAMBLE.tex, GEOMETRY_VOLUME.tex and ./compile_geometry.sh give a standalone demonstration, staging an isolated mirror with no parent-directory writes. The new integrated private sample in replay/geometry-volume.g7ZyVx/GEOMETRY_VOLUME.pdf spans 106 pages with three pages of contents and 22 sections. The optional earlier serial proofs are in GEOMETRY_SUPPLEMENT.pdf there, 46 pages. Final logs have no LaTeX warnings, unresolved references or overfull boxes. CE and ER are separate prior papers cited by name.

## Exact profile, Dec 14 after 18:06 UTC

* Standalone insert `profile_shears.tex`, labels `geom:psmain`, `geom:psoffsets` and `geom:pstags`. This uses the standard Rankin exponent, also proved in the last part of carrier_arcs.tex, and Chebyshev's prime estimate. No cross-reference dependencies. It is a restriction on possible violations of the finite linear lower profile for D_G at fixed η. None of these statements implies that profile itself. Run `./verify_profile_shears.sh` (ProfileShears.lean, check_profile_shears.py and profile_shear_checks.json). Standalone four-page TeX demo in replay/test-profile.pdf. Use the same theorem environments as GEOMETRY_PREAMBLE.tex.

* `profile_exchange.tex` is independent of `profile_shears.tex`. It applies directly after the parent's `CRITICAL_SCORE.tex` or separately for any maximizing set of t|B|−e(B). Labels `geom:pexmain`, `geom:pexexpand`, `geom:pexmany`. Exact profile violation would force the parent's first-contact sets to obey these restrictions. Run `./verify_profile_exchange.sh` with ProfileExchange.lean, check_profile_exchange.py and profile_exchange_checks.json. The three-page sample replay/test-exchange.pdf is clean. This is the strongest result here at fixed displacement.
