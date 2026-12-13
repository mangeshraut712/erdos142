# Reviewing a working paper

Choose one [paper](../output/erdos142_dec13/README.md) and record its filename, section, equation and Git commit. Each paper starts its own numbering. The [study guide](STUDY.md) lists the important dependencies.

- **Analytic claims.** Restate all hypotheses. Check which variables are fixed, whether constants are uniform, and where the proof takes a limit. For an estimate on the logarithm of the reciprocal density, check the direction after exponentiating.
- **Computer-assisted steps.** Identify the exact finite statement used by the argument. Compare the recurrence, rounding directions, mesh endpoints and stopping condition with the code. Try perturbing the claimed margin in a disposable checkout.
- **Finite examples.** Give the set, modulus or interval, forbidden steps, and a minimal script. A large collection of examples can expose an error without establishing a universal statement.
- **Formal statements.** Inspect the hypotheses and imported theorems in the [Lean notes](../formalization/lean/README.md). Distinguish a source audit, a kernel replay and the translation from the intended mathematics.

For the older independent argument, begin with the [October correction](audits/OCT21_CLOSURE_CORRECTION_20261021.md), [chirp counterexample](audits/CR26_CANONICAL_CEILING_20261211.md) and [quarter-cell correction](audits/GEOMETRY_20261211.md).

Report a concrete gap through the [mathematical audit template](https://github.com/mangeshraut712/erdos142/issues/new?template=mathematical_audit.md). Include the first unsupported implication, its consequences and a proposed correction if available.
