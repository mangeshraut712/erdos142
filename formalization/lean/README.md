# Lean sources and mathematical assumptions

The [December 13 formal audit](../../output/erdos142_dec13/lean/README.md) uses Lean 4.34.1 and a separate external build. This directory uses Lean 4.8.0 and pins mathlib to its v4.8.0 revision. The two standard-library files can be checked without installing mathlib.

**11 December 2026.** The September preprint supplies the estimate that implies the notebook’s local asymptotic target. The files here express auxiliary statements from the notebook. [Current target and sources](../../docs/audits/LOCAL_TARGET_20261211.md)

| Source | What the statement assumes or establishes |
|---|---|
| [SeparatedBlocks.lean](Erdos142/SeparatedBlocks.lean) | Proves gluing for every length at least three and arbitrary progression-free sets in the separated intervals. Also proves the all-scale smallness criterion given vanishing tails, monotonicity and interval splitting. Checked locally with Lean 4.8.0 and warnings treated as errors. |
| [HoleSupport.lean](Erdos142/HoleSupport.lean) | Expresses pointwise hole support for the completion channels under cyclic four-term progression exclusion. |
| [TightFrame.lean](Erdos142/TightFrame.lean) | Uses four explicit character axioms to obtain the chirp-frame resolution of the identity. |
| [ChirpResidual.lean](Erdos142/ChirpResidual.lean) | The low-mean arithmetic uses a balance equation with the diagonal already omitted. The correlation implication takes the spectral residual bound as hypothesis `hub`. The universal coefficient estimate invoked to justify it in November has a counterexample. [Spectral correction](../../docs/audits/CR26_CANONICAL_CEILING_20261211.md) |
| [BohrGeometry.lean](Erdos142/BohrGeometry.lean) | The scalar density increment takes the projection, boundary, cell-mass and correlation bounds as hypotheses. The physical shift estimate claimed for general quadratic cells fails. [Quarter-cell correction](../../docs/audits/GEOMETRY_20261211.md) |
| [RecurrenceClosure.lean](Erdos142/RecurrenceClosure.lean) | The terminal contradiction takes the upper and lower bounds on the terminal density as inputs. The underlying numerical gap is `4/5 − 7/11 = 9/55`. |

The project names its toolchain in [lean-toolchain](lean-toolchain) and its dependency in [lakefile.lean](lakefile.lean). The December source audit assessed the hypotheses in these files. The five historical mathlib modules did not receive a full Lake build in the December audit. To reproduce the standalone December check from this directory with the pinned toolchain, run `lean -DwarningAsError=true Erdos142/SeparatedBlocks.lean`.

## The reciprocal-sum implication

[ReciprocalBridge.lean](Erdos142/ReciprocalBridge.lean) closes the gap between the two conditional parts of the separated-block proof. It defines the true interval maximum, proves splitting and monotonicity, and uses reciprocal convergence only for the single set made from translated extremizers. The theorem `littleOOfReciprocal` assumes $k\ge3$ and the integer reciprocal Cauchy condition for every positive $k$-progression-free set. The cutoff is allowed to depend on the set. The statement of that hypothesis and its relation to real convergence are explained beside `ReciprocalCauchy`. The external convergence theorem and the separate comparison with simultaneous tails are outside this Lean proof.

With local Lean 4.8.0 on the path, run this from `formalization/lean`. The two files use only the standard distribution.

```sh
(
  set -eu
  build_dir="$(mktemp -d)"
  mkdir -p "$build_dir/Erdos142"
  export LEAN_PATH="$build_dir"
  lean -DwarningAsError=true -o "$build_dir/Erdos142/SeparatedBlocks.olean" Erdos142/SeparatedBlocks.lean
  lean -DwarningAsError=true -o "$build_dir/Erdos142/ReciprocalBridge.olean" Erdos142/ReciprocalBridge.lean
  printf '%s\n' 'import Erdos142.ReciprocalBridge' '#print axioms Erdos142.ReciprocalBridge.littleOOfReciprocal' '#check Erdos142.ReciprocalBridge.littleOOfReciprocal' > "$build_dir/Verify.lean"
  lean -DwarningAsError=true "$build_dir/Verify.lean"
)
```

The local run reported only `Classical.choice`, `propext` and `Quot.sound`. The input on reciprocal convergence is an explicit argument of the theorem. [Mathematical scope](../../docs/audits/RECIPROCAL_REWARD_20261212.md)
