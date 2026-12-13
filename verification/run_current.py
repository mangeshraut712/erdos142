#!/usr/bin/env python3
"""Run checked-in verifiers in an isolated copy, preserving saved evidence."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
CURRENT = [
    "verification/scripts/official142_additive_basis.py",
    "verification/scripts/official142_algebraic_shells.py",
    "verification/scripts/official142_anchors.py",
    "verification/scripts/official142_annuli.py",
    "verification/scripts/official142_batch.py",
    "verification/scripts/official142_bohr.py",
    "verification/scripts/official142_bohr_packing.py",
    "verification/scripts/official142_certificates.py",
    "verification/scripts/official142_cubic_shapes.py",
    "verification/scripts/official142_cutoff_decrement.py",
    "verification/scripts/official142_cutoffs.py",
    "verification/scripts/official142_dilation.py",
    "verification/scripts/official142_divisor_mass.py",
    "verification/scripts/official142_dyadic_refinement.py",
    "verification/scripts/official142_ellipses.py",
    "verification/scripts/official142_enlargements.py",
    "verification/scripts/official142_extremizer_energy.py",
    "verification/scripts/official142_folded_offsets.py",
    "verification/scripts/official142_four_term_block.py",
    "verification/scripts/official142_four_term_cap.py",
    "verification/scripts/official142_fractional.py",
    "verification/scripts/official142_gluing.py",
    "verification/scripts/official142_greedy_obstruction.py",
    "verification/scripts/official142_guard_converse.py",
    "verification/scripts/official142_hinge_limits.py",
    "verification/scripts/official142_increment_scales.py",
    "verification/scripts/official142_interior_slices.py",
    "verification/scripts/official142_interleaving.py",
    "verification/scripts/official142_level_transport.py",
    "verification/scripts/official142_long_blocks.py",
    "verification/scripts/official142_mask.py",
    "verification/scripts/official142_midpoint_grid.py",
    "verification/scripts/official142_midpoint_seven.py",
    "verification/scripts/official142_mixed_gluing.py",
    "verification/scripts/official142_moment_profile.py",
    "verification/scripts/official142_moments.py",
    "verification/scripts/official142_multiplicative_scales.py",
    "verification/scripts/official142_near_double.py",
    "verification/scripts/official142_odd_pencil.py",
    "verification/scripts/official142_moment_unions.py",
    "verification/scripts/official142_partial_moments.py",
    "verification/scripts/official142_uniform_marginals.py",
    "verification/scripts/official142_nested_steps.py",
    "verification/scripts/official142_nested_correlations.py",
    "verification/scripts/official142_opaque_sums.py",
    "verification/scripts/official142_oriented.py",
    "verification/scripts/official142_pair_consequences.py",
    "verification/scripts/official142_pair_obstruction.py",
    "verification/scripts/official142_parabola_digits.py",
    "verification/scripts/official142_parity_smoothing.py",
    "verification/scripts/official142_partition_ranks.py",
    "verification/scripts/official142_period_spectrum.py",
    "verification/scripts/official142_plateau.py",
    "verification/scripts/official142_polygonal_hinges.py",
    "verification/scripts/official142_polynomial_blocks.py",
    "verification/scripts/official142_positive_spectra.py",
    "verification/scripts/official142_posterior_sampling.py",
    "verification/scripts/official142_frequency_relations.py",
    "verification/scripts/official142_escaping_moments.py",
    "verification/scripts/official142_joint_concentration.py",
    "verification/scripts/official142_shared_rows.py",
    "verification/scripts/official142_row_erasure.py",
    "verification/scripts/official142_prediction_cost.py",
    "verification/scripts/official142_prime_gluing.py",
    "verification/scripts/official142_prime_moments.py",
    "verification/scripts/official142_products.py",
    "verification/scripts/official142_quadratic_blocks.py",
    "verification/scripts/official142_quantitative_removal.py",
    "verification/scripts/official142_radix_defects.py",
    "verification/scripts/official142_rate_limit.py",
    "verification/scripts/official142_removal.py",
    "verification/scripts/official142_resampling.py",
    "verification/scripts/official142_robust_masks.py",
    "verification/scripts/official142_row_information.py",
    "verification/scripts/official142_scales.py",
    "verification/scripts/official142_shells.py",
    "verification/scripts/official142_shift_information.py",
    "verification/scripts/official142_shifted_hinges.py",
    "verification/scripts/official142_sift_obstruction.py",
    "verification/scripts/official142_slab_refinement.py",
    "verification/scripts/official142_smoothed_pairs.py",
    "verification/scripts/official142_spectral_dispersion.py",
    "verification/scripts/official142_spectral_split.py",
    "verification/scripts/official142_thickening.py",
    "verification/scripts/official142_three_dimensional.py",
    "verification/scripts/official142_threesheets.py",
    "verification/scripts/official142_torus.py",
    "verification/scripts/official142_torus_converse.py",
    "verification/scripts/official142_transfer.py",
    "verification/scripts/official142_translated_slices.py",
    "verification/scripts/official142_transplant.py",
    "verification/scripts/official142_truncated_sampling.py",
    "verification/scripts/official142_two_arc_limit.py",
    "verification/scripts/official142_upper.py",
    "verification/scripts/official142_weighted_collisions.py",
    "verification/scripts/official142_overlap_windows.py",
    "verification/scripts/official142_fractional_dilation.py",
    "verification/scripts/official142_endpoint_counterexample.py",
    "verification/scripts/official142_short_windows.py",
    "verification/scripts/official142_triple_windows.py",
    "verification/scripts/official142_moving_hinges.py",
    "verification/scripts/official142_punctures.py",
    "verification/scripts/official142_large_relations.py",
    "verification/scripts/official142_compressed_maps.py",
    "verification/scripts/official142_sequence_test.py",
    "verification/scripts/official142_fiber.py",
    "verification/scripts/official142_fiber_cost.py",
    "verification/scripts/official142_predictive.py",
    "verification/scripts/official142_forecast_cost.py",
    "verification/scripts/official142_signed_defects.py",
    "verification/scripts/official142_contact_transport.py",
    "verification/scripts/official142_three_sets.py",
    "verification/scripts/official142_weighted_energy.py",
    "verification/scripts/official142_weighted_hinges.py",
    "verification/scripts/TIP_SPECTRUM_20261211.py",
    "verification/scripts/LOCAL_INVERSE_NESTED_20261211.py",
    "verification/scripts/LOCAL_INVERSE_REGULAR_LEDGER_20261211.py",
    "verification/scripts/verify_completion_tips_20261211.py",
    "verification/scripts/verify_completion_cell_increment_20261211.py",
    "verification/scripts/verify_mixed_retention_20261211.py",
    "verification/scripts/EXTREMAL_PROFILE_20261211.py",
    "verification/scripts/verify_separated_blocks_20261211.py",
    "verification/scripts/verify_reciprocal_tails.py",
    "verification/scripts/verify_cr26_canonical_ceiling_20261211.py",
    "verification/scripts/verify_geometry_20261211.py",
    "verification/scripts/verify_low_mean_fourier_20261211.py",
    "verification/scripts/verify_signed_selection_20261211.py",
    "verification/scripts/verify_cubic_selection_20261211.py",
    "verification/scripts/verify_triangle_moment_selection_20261211.py",
    "verification/scripts/verify_parabola_smoothing_20261211.py",
    "verification/scripts/verify_linear_tent_increment_20261211.py",
    "verification/scripts/verify_linear_box_localization_20261211.py",
    "verification/scripts/verify_linear_box_model_20261211.py",
    "verification/scripts/verify_local_phase_selection_20261211.py",
    "verification/scripts/verify_pair_projection_selection_20261211.py",
    "verification/scripts/verify_phase_witness_20261211.py",
    "verification/scripts/verify_all_pair_operator_20261103.py",
    "verification/scripts/verify_multiscale_bohr_overlap_20261024.py",
    "verification/scripts/verify_bilinear_pair_incidence_20261024.py",
    "verification/scripts/verify_growing_overlap_20261024.py",
    "verification/scripts/verify_overlap_constraints_20261023.py",
    "verification/scripts/verify_low_mean_moments_20261023.py",
    "verification/scripts/verify_boolean_occupancy_20261017.py",
    "verification/scripts/verify_boolean_o2_diagnostics_20261017.py",
    "verification/scripts/verify_o2_cubic_quantifiers_20261017.py",
    "verification/scripts/verify_finite_pattern_terminal_20261018.py",
    "verification/scripts/verify_o2_cubic_audit_20261018.py",
    "verification/scripts/verify_weighted_completion_20261018.py",
    "verification/scripts/verify_weighted_quartic_covariance_20261018.py",
    "verification/scripts/verify_boolean_alteration_chirp_20261018.py",
    "verification/scripts/verify_boolean_typical_alteration_20261018.py",
    "verification/scripts/verify_positive_density_branch_20261019.py",
    "verification/scripts/verify_o2_covariance_attack_20261019.py",
    "verification/scripts/verify_completion_energy_resolution_20261021.py",
    "verification/scripts/verify_quadratic_frame_certificate_20261021.py",
    "verification/scripts/verify_quadratic_projection_selection_20261021.py",
    "verification/scripts/verify_end_to_end_iteration_closure_20261021.py",
    "verification/scripts/verify_quantitative_threshold_20261021.py",
    "verification/scripts/verify_phase_boundary_step_cap_20261021.py",
    "verification/scripts/verify_higher_degree_polynomial_chirp_20261021.py",
    "verification/scripts/verify_spectral_phase_alignment_20261021.py",
    "verification/scripts/verify_oct21_closure_correction_20261021.py",
]
LEGACY = [
    f"verification/scripts/{name}.py"
    for name in (
        "verify_ap_richness", "verify_compat", "verify_compatibility",
        "verify_core", "verify_endpoint_incidence", "verify_energy_counterexample",
        "verify_full_group_energy", "verify_increment", "verify_localization",
        "verify_mixed", "verify_phase2", "verify_relative", "verify_signed",
    )
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", choices=["current", "legacy", "all"], default="current")
    parser.add_argument("--output", type=Path,
                        help="Log directory outside the checkout or under .verification-runs/")
    args = parser.parse_args()
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        parser.error("Assertions must be enabled; remove -O and PYTHONOPTIMIZE.")
    paths = CURRENT.copy() if args.suite != "legacy" else []
    if args.suite != "current":
        paths += LEGACY
    if not paths or any(not (ROOT / p).is_file() for p in paths):
        parser.error("A selected verifier is missing; run from a complete checkout.")
    numpy_version = None
    if args.suite != "legacy":
        try:
            import numpy
        except ImportError:
            parser.error('Current verifiers require NumPy: python -m pip install -e ".[verification]"')
        numpy_version = numpy.__version__
    output = args.output.resolve() if args.output else None
    # Put reports outside the temporary copy; never overwrite original captures.
    if output:
        if output.is_relative_to(ROOT) and not output.is_relative_to(ROOT / ".verification-runs"):
            parser.error("Inside this checkout, output must be under .verification-runs/ to preserve saved evidence.")
        output.mkdir(parents=True, exist_ok=True)
    results = []
    with tempfile.TemporaryDirectory(prefix="erdos142-verify-") as directory:
        copied = Path(directory) / "repo"
        ignore = shutil.ignore_patterns(".git", ".venv", "__pycache__", "*.pyc", ".verification-runs", "node_modules", ".next", "tmp", "*.zip", ".lake", ".pytest_cache")
        # Copy symlink targets as ordinary files so a verifier cannot write
        # through a preserved link into the original checkout.
        shutil.copytree(ROOT, copied, ignore=ignore, symlinks=False)
        env = os.environ.copy()
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        env["PYTHONPATH"] = os.pathsep.join([str(copied), str(copied / "verification/scripts")])
        for path in paths:
            started = time.monotonic()
            source_hash = hashlib.sha256((copied / path).read_bytes()).hexdigest()
            process = subprocess.run([sys.executable, str(copied / path)], cwd=copied, env=env,
                                     capture_output=True, text=True)
            result = {"script": path, "exit_code": process.returncode,
                      "seconds": round(time.monotonic() - started, 3),
                      "source_sha256": source_hash}
            try:
                payload = json.loads(process.stdout)
                if isinstance(payload, dict):
                    result["reported_checks"] = next((payload[k] for k in ("total_checks", "checks", "counts") if k in payload), None)
            except json.JSONDecodeError:
                pass
            results.append(result)
            print(f"{'PASS' if process.returncode == 0 else 'FAIL'} {path}", flush=True)
            if output:
                (output / (Path(path).name + ".stdout")).write_text(process.stdout)
                (output / (Path(path).name + ".stderr")).write_text(process.stderr)
            if process.returncode:
                print(process.stderr[-5000:] or process.stdout[-5000:], file=sys.stderr)
                break
    report = {"suite": args.suite, "python": sys.version.split()[0], "numpy": numpy_version,
              "isolated": True, "saved_reports_overwritten": False,
              "passed": len(results) == len(paths) and all(x["exit_code"] == 0 for x in results),
              "results": results,
              "scope": "Selected current and/or original September verifiers, not every archived experiment; no asymptotic target proof."}
    if output:
        (output / "summary.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
