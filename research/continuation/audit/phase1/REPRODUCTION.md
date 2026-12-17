# Continuation of the high-moment calculation

## Verified endpoint at 09:17 UTC

The sequence PHASE1, GRAM, PERSPECTIVE, MIDPOINT, MIXTURE, BALANCED, SPECTRAL compiles as spectraldoc.tex. The first four files and public proof checks are described in AUDIT.md. Later checks run privately with the following commands.

```sh
python3 mixture_check.py
python3 balance_check.py
python3 spectral_check.py
sh lean_check.sh Mixture.lean
sh lean_check.sh BalanceMixture.lean
sh lean_check.sh SpectralGain.lean
```

The three additional Lean files check scalar and finite algebra. The matrix scaling, conditioning, mixed tensor argument and rectangle extraction have written proofs. The decimal diagnostics are separate from the exact tests.

The square-biased sampling law can reproduce both old marginals exactly in expectation by balancing a strictly positive high Gram kernel. The affine comparison still gives a row variance after balancing. Conditional variance in the opposite direction is the remaining obstruction. That obstruction is ruled out at maximal correlation at most one fifth using both orientations of the conditional expectation operator.

The spectral condition can be enforced at the outset by rectangle selection. A positive result for every subsequent sample needs a new argument. The coordinate-revelation example specifically rules out inferring preservation from the spectral hypothesis alone. A universal statement at very small overlap with just the previous finite assumptions is contradicted by the construction in the December 13 edge_limit.tex.

## Unfinished directions at 09:27 UTC

* For a maximizer of a high ordinary moment [F^s] under an infinity-entropy price, let μ have density F^s/[F^s]. At any affordable row tilt the likelihood ratio A=F_new/F then has s-moment at most exp(cost/price) under μ. This controls its upper deviations even under additional weights of height exp(o(s)). Lower deviations can be large on small sets. If a family of tilted priors reproduces the maximizer in expectation, then E A=1 at every point. This controls the averaged negative deviation by the positive one. The missing estimate concerns negative deviations correlated with the very same tilt's other marginal.
* For a column label z let H_z average F_new/F with the row prior given z. Pointwise on actual disjoint edges the original column vanishes wherever H_z is positive. Although H_z has small weighted variance, its holes can support large column values. A law on columns that concentrates those values can have its weighted second moment on the same holes. The corresponding raw column height still costs order L per observation.
* Selecting a rectangle again after each balanced update is insufficient on its own. The divergence in the score of the rectangle can be large even if the mixed objective suffers. Mixing the old and selected laws recovers one factor, while repeated extraction needs a uniform argument.
* A full-group translation model has a stronger one-sided property. If both short-law self-correlation tests at order q are flat, then the conditional average H_y given a row has a small q-norm of its deviation from one uniformly in y, by translation and mixed Cauchy--Schwarz. This survives all row reweightings and controls the column. Restoring the reverse direction after changing the row is the unresolved step.
* Martingale potentials based on F^p/(K−G)^(p/2−1) increase under mean-preserving mixtures if E F_new² is large and G_new stays below K. This follows by Hölder on each physical point. Near the axes the mixed Gram input can be lost, and a usable cap K uniform over all paths is missing. A single entropy step cannot be repeated without controlling both issues.
