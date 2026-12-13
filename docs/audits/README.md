<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Mangesh Raut -->

> **13 December 2026** · [Mathematical review of all 21 working papers](REVIEW_21.md)

> **11 December 2026 correction.** Begin with the December proof of the local corollary, the spectral and geometric corrections, and the growing-block bound on endpoint completion. The November integration is historical. [Local target](LOCAL_TARGET_20261211.md) · [Chirp frame](CR26_CANONICAL_CEILING_20261211.md) · [Quarter cells](GEOMETRY_20261211.md) · [Endpoint completion](LOW_MEAN_FOURIER_20261211.md)

Under the original low-completion test, a linear host of any rank has a Bohr subhost with a fixed multiplicative density increase. Each step adds at most $O(\log^8(2/a))$ frequencies. On regular parents, using a radius proportional to the Bohr width gives a high-completion parent even from logarithmic density. The high-completion case remains open. [Linear inverse theorem](LOCAL_INVERSE_NESTED_20261211.md) · [Iteration and radii](LOCAL_INVERSE_REGULAR_LEDGER_20261211.md) For mixed hosts see the [smoothing marginal](MIXED_RETENTION_20261211.md), [distribution of missing vertices](COMPLETION_TIPS_20261211.md), [entropy bound for their spectrum](TIP_SPECTRUM_20261211.md), and [cell increment](COMPLETION_CELL_INCREMENT_20261211.md). The [extremal scale estimates](EXTREMAL_PROFILE_20261211.md) bear directly on the official question.

>
> The material below records the earlier state of the argument.

# Research audits (chronological trail)

These files are the original offline notes, hostile audits, and
continuation briefs. They are the source of truth for what was proved,
refuted, or left open across all research phases. The digest is [docs/PROGRESS.md](../PROGRESS.md).

## September 2026 audits (foundations and initial frontier)

| File | Role |
|---|---|
| [CORE_AUXILIARY_IDENTITIES.md](CORE_AUXILIARY_IDENTITIES.md) | Original 2026-09-06 root README: U³ / atom / spectral identities |
| [CODEX_TASK.md](CODEX_TASK.md) | Early increment brief (later superseded for mixed lane) |
| [INCREMENT_ATTEMPT.md](INCREMENT_ATTEMPT.md) | One density-increment attempt; cyclic-reuse obstruction |
| [PHASE2_AUDIT.md](PHASE2_AUDIT.md) | α^(3/2) lemma; actual-U³ C<2 no-go |
| [SIGNED_RESEARCH.md](SIGNED_RESEARCH.md) | Signed operator / Rayleigh / mass bookkeeping |
| [RELATIVE_WINDOWS.md](RELATIVE_WINDOWS.md) | Controlled windows; relative counting (12)–(15) |
| [frontier_audit_geometry.md](frontier_audit_geometry.md) | Referee of relative formulas (1)–(18) |
| [frontier_audit_operator.md](frontier_audit_operator.md) | Referee of operator/frame (19)–(24) |
| [frontier_audit_iteration.md](frontier_audit_iteration.md) | Referee of conversion/recurrence (25)–(33) |
| [frontier_audit_bohr.md](frontier_audit_bohr.md) | Regular Bohr geometry and fibers |
| [ASTRA_MIXED_LANE.md](ASTRA_MIXED_LANE.md) | Mixed-form increment brief |
| [MIXED_INCREMENT.md](MIXED_INCREMENT.md) | Negative mixed mass is not an increment |
| [COMPATIBILITY.md](COMPATIBILITY.md) | Compatibility continuation |
| [GLOBAL_COMPATIBILITY.md](GLOBAL_COMPATIBILITY.md) | Regular-center laws; cubic recurrence ledger |
| [LOW_SIGMA_SAMPLING.md](LOW_SIGMA_SAMPLING.md) | Weighted sampling; uncontrolled domain |
| [FINAL_FRONTIER_REPORT.md](FINAL_FRONTIER_REPORT.md) | Historical frontier; later closing claim corrected |
| [LOCALIZATION_BRIDGE.md](LOCALIZATION_BRIDGE.md) | Signed-compression → factor energy; terminal window |
| [UNIFORM_ENERGY_COUNTEREXAMPLE.md](UNIFORM_ENERGY_COUNTEREXAMPLE.md) | Unrestricted energy lemma false |
| [AP_RICHNESS_COUNTEREXAMPLE.md](AP_RICHNESS_COUNTEREXAMPLE.md) | AP richness does not force relative coarse energy |
| [ENDPOINT_INCIDENCE_AUDIT.md](ENDPOINT_INCIDENCE_AUDIT.md) | Stars, entropy, Gram; names the remaining energy theorem |
| [FULL_GROUP_ENERGY_AUDIT.md](FULL_GROUP_ENERGY_AUDIT.md) | Ω = Z_p partial theorems; Freiman-embedded sphere family |
| [FULL_GROUP_HOSTILE_AUDIT_20260914.md](FULL_GROUP_HOSTILE_AUDIT_20260914.md) | Hostile audit on full-group energy assumptions |
| [TARGET_SCALE_ENERGY_BUDGET_20260914.md](TARGET_SCALE_ENERGY_BUDGET_20260914.md) | Target-scale energy budget formulation |

## October 2, 2026 audits (structural attack and select algebra)

Key notes exploring structural geometry, generic factors, and the select operator:
- [NEW_RESULTS_20261002.md](NEW_RESULTS_20261002.md) · [CURRENT_STATUS_20261002.md](CURRENT_STATUS_20261002.md)
- [CANDIDATE_LEMMAS_20261002.md](CANDIDATE_LEMMAS_20261002.md) · [GENERIC_FACTORS_20261002.md](GENERIC_FACTORS_20261002.md)
- [SELECT_ATTACK_20261002.md](SELECT_ATTACK_20261002.md) · [SELECT_ALGEBRA_20261002.md](SELECT_ALGEBRA_20261002.md)
- [BOUNDED_RANK_VACUITY_20261002.md](BOUNDED_RANK_VACUITY_20261002.md) · [CELL_BOOKKEEPING_20261002.md](CELL_BOOKKEEPING_20261002.md)
- [STRUCTURAL_HYPOTHESIS_ATTACK_20261002.md](STRUCTURAL_HYPOTHESIS_ATTACK_20261002.md) · [WINDOW_LATTICE_MODEL_20261002.md](WINDOW_LATTICE_MODEL_20261002.md)

## October 12–15, 2026 audits (degree-six Fourier, multi-position completion & residual field)

- [NEW_RESULTS_20261012.md](NEW_RESULTS_20261012.md) · [NEW_RESULTS_20261012_DEGREE6.md](NEW_RESULTS_20261012_DEGREE6.md)
- [DEGREE_SIX_ATTACK_20261012.md](DEGREE_SIX_ATTACK_20261012.md) · [SIXTH_ORDER_FOURIER_ATTACK_20261012.md](SIXTH_ORDER_FOURIER_ATTACK_20261012.md)
- [COMPLETION_PROJECTION_20261013.md](COMPLETION_PROJECTION_20261013.md) · [MULTI_POSITION_COMPLETION_20261014.md](MULTI_POSITION_COMPLETION_20261014.md)
- [TWO_CHANNEL_SPECTRAL_ATTACK_20261014.md](TWO_CHANNEL_SPECTRAL_ATTACK_20261014.md) · [TWO_BRANCH_AUTONOMOUS_CLOSURE_20261014.md](TWO_BRANCH_AUTONOMOUS_CLOSURE_20261014.md)
- [FINAL_STRUCTURAL_BOTTLENECK_20261014.md](FINAL_STRUCTURAL_BOTTLENECK_20261014.md) · [RESIDUAL_FIELD_AUDIT_20261015.md](RESIDUAL_FIELD_AUDIT_20261015.md)

## October 16–19, 2026 audits (frontier, terminal theorems & covariance attack)

- [LOG_DENSITY_ATTACK_20261016.md](LOG_DENSITY_ATTACK_20261016.md) · [WEIGHTED_PAIR_REDUCTION_20261016.md](WEIGHTED_PAIR_REDUCTION_20261016.md)
- [BOOLEAN_OCCUPANCY_TERMINAL_20261017.md](BOOLEAN_OCCUPANCY_TERMINAL_20261017.md) · [O2_QUANTIFIERS_CUBIC_BOUND_20261017.md](O2_QUANTIFIERS_CUBIC_BOUND_20261017.md)
- [FINITE_PATTERN_TERMINAL_20261018.md](FINITE_PATTERN_TERMINAL_20261018.md) · [WEIGHTED_QUARTIC_COVARIANCE_20261018.md](WEIGHTED_QUARTIC_COVARIANCE_20261018.md)
- [WEIGHTED_COMPLETION_CERTIFICATE_20261018.md](WEIGHTED_COMPLETION_CERTIFICATE_20261018.md) · [BOOLEAN_TYPICAL_ALTERATION_20261018.md](BOOLEAN_TYPICAL_ALTERATION_20261018.md)
- [POSITIVE_DENSITY_BRANCH_ELIMINATION_20261019.md](POSITIVE_DENSITY_BRANCH_ELIMINATION_20261019.md) · [O2_COVARIANCE_ATTACK_20261019.md](O2_COVARIANCE_ATTACK_20261019.md)
- [O2_CONTINUATION_20261019.md](O2_CONTINUATION_20261019.md)

## October 21–24, 2026 audits (proof correction, moment cones, overlap systems & bilinear ceilings)

- [OCT21_CLOSURE_CORRECTION_20261021.md](OCT21_CLOSURE_CORRECTION_20261021.md) (Authoritative proof correction)
- [LOW_MEAN_MOMENT_CONE_20261023.md](LOW_MEAN_MOMENT_CONE_20261023.md) · [OVERLAP_CONSTRAINTS_20261023.md](OVERLAP_CONSTRAINTS_20261023.md)
- [GROWING_OVERLAP_SYSTEMS_20261024.md](GROWING_OVERLAP_SYSTEMS_20261024.md) · [BILINEAR_PAIR_INCIDENCE_20261024.md](BILINEAR_PAIR_INCIDENCE_20261024.md)
- [MULTISCALE_BOHR_OVERLAPS_20261024.md](MULTISCALE_BOHR_OVERLAPS_20261024.md) · [GOWERS_U3_LOW_MEAN_20261024.md](GOWERS_U3_LOW_MEAN_20261024.md)

## November 2026 audits (all-pair lift, cross-phase non-degeneracy & low-mean phase forcing)

- [ALL_PAIR_OPERATOR_20261103.md](ALL_PAIR_OPERATOR_20261103.md) (B-independent all-pair lift L, exact AP1 identities, 24-placement cross-phases)
- [CHIRP_RESIDUAL_LOW_MEAN_20261109.md](CHIRP_RESIDUAL_LOW_MEAN_20261109.md) (CR26 tight frame resolution of cubic pairing, quadratic chirp l1 scaling, and low-mean linear phase forcing)
- [END_TO_END_INTEGRATION_CR26_20261109.md](END_TO_END_INTEGRATION_CR26_20261109.md) (End-to-end iteration integration, 3-branch classification, presentation complexity decay, terminal contradiction)
- [QUADRATIC_BOHR_REGULARITY_20261109.md](QUADRATIC_BOHR_REGULARITY_20261109.md) (Quadratic Bohr slice regularity, 4-arc partition projection, boundary decoupling ratio <= 0.01 delta_Q, and physical density increment)
- [RECURRENCE_CLOSURE_LEAN_20261109.md](RECURRENCE_CLOSURE_LEAN_20261109.md) (Master recurrence closure, twelve-slot terminal contradiction 7/11 < 4/5, gap 9/55, and complete Lean 4 formalization)

Python checkers live in `verification/scripts/`; captured JSON in
`verification/results/`. Checkpoints live in `checkpoints/`.
