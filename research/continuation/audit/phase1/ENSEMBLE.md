# Ensemble considerations, 14 December 12:39 UTC

The final paragraph of `MATRIX_ENTROPY.tex` extends the transfer to physical scalar ensembles. This addresses one analytic issue in `../../notes/ensemble.md`. The arithmetic iteration still needs a new source of width variation.

## A cancellation in auxiliary progressions

Fix one good progression of grid centers. Write ρ₀,ρ₊,ρ₋ for their prescribed residual variances in old units and τ for the site scale. Let the midpoint offset be P and the step offset be H_v for the new physical variance v. Labels have fixed variance τ and the physical variable has variance vτ. The three conditions for ordinary Gaussian offsets in any one old coordinate are

* Var P = ρ₀−2τ
* Var(P+H_v) = ρ₊−4τ(1+v)
* Var(P−H_v) = ρ₋−4τ(1+v).

Necessarily Cov(P,H_v)=(ρ₊−ρ₋)/4 is fixed, and Var H_v=K−4τv for fixed K. Conditional on P the reference step center is independent of v, but adding the physical Gaussian back after integrating H_v cancels the desired v variation exactly. Fixing the same standardized random step for every v gives correct marginals and keeps all centers on a common line. Their displacements are of the form √(K'−4τv) times a typical vector of norm comparable to √d. A curve of this type with v increasing quadratically on a nontrivial grid cannot be an affine progression of centers. The second difference of the squared norm of an affine progression is nonnegative.

## Splitting a scalar prior after the lift

Suppose a broad output center is Gaussian with covariance (v−2θ)I on the lifted space and independent residual covariance Σ=t_*Π_W+t₀Π_V on E. Such a representation is available by the conditional auxiliary lift, to negligible relative errors. On an interval v∈[v₀,v₀+t_*/4], choose a common Gaussian offset of covariance (v₀−2θ)I plus a second offset of covariance (v−v₀)Π_{W^⊥}. The desired residual width in W becomes t_*+v−v₀. For an argument using Jensen to decrease the residual, instead take the common offset covariance (v₀−2θ)I+(t_*/2)Π_W. The new residual on W is t_*/2+v−v₀, and its V part can remain t₀. Thus all residual variability can be imposed on W while the visible offsets remain fixed there. Only the lower-dimensional transverse directions have a new variable center.

This is a useful exact Gaussian identity. After averaging one may select an interval and a common offset, keeping the varying transverse offsets, to obtain a large mean square. The lattice version requires a rounding or coset construction respecting the stated accuracies. The main issue for the arithmetic step is then persistence of the conditional distribution of the transverse offsets. A shell linking a narrow transverse direction to the W radius can encode v. Conditioning on density events in the new transverse variables may therefore reduce the available set of future v values. An argument using only the measure of good centers would have to control this repeatedly.

## A possible direction

If the transverse variables can be retained as part of the next physical parameter with a controlled deficit relative to a jointly Gaussian prior, the next lift can still be made independent of that parameter. The additive parameter-dependent centers in the transfer may be arbitrary. The next arithmetic edge test needs a midpoint independent of that parameter, and endpoints with opposite shifts. Choosing opposite Gaussian shifts with a variance increasing in v (in the transverse space) leaves positive curvature there. This differs from using them to compensate a fixed pair of endpoint variances, which causes the exact cancellation above. I have not established a uniform reset of the conditional center deficit, or a deterministic substitute for it.
