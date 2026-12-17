# Private Lean audit of the rate 0.562123

**The full theorem remains open in Lean.** This directory is a private verification workspace. No external review, novelty claim or release is implied. Earlier checkpoints record earlier states of this development.

For each fixed integer m ≥ 2 the proposed conclusion is that for all sufficiently large n there is a subset of (ℤ/mℤ)ⁿ of size at least (0.562123 m)ⁿ in which x + z = 2y forces x = z. This convention allows repeated endpoints in groups with 2-torsion. The threshold in n can depend on m. This is separate from the interval asymptotic in Erdős problem 142.

## Exact open statement

In Final.lean, Signed.conditional takes Signed.Remaining as its first argument. The required proof is

    scale * mu ^ blockDim ≤ volume.real (massRegion concrete blockDim)

where scale = 802533767 / 10²⁸, mu = 562123001 / 10⁹ and blockDim = 562123000 × 64 = 35,975,872,000. OneBlock.lean proves that this single dimension suffices using Bernoulli's inequality and 2⁶⁴ scale > 1. There is no construction of a proof of Remaining in this directory. An axiom report on a conditional theorem checks only the implication.

An alternative sufficient statement is the same mass inequality for every dimension d ≥ 42. Base.lean handles the earlier dimensions. Route.lean gives a sufficient comparison on measured double sections for every j ≥ 40, where d = j+2. The structure VolumeComparison is an explicit list of hypotheses. Assembly.lean reduces this statement to panel estimates and two explicit inequalities on the actual interiors of the high piece and seven low pieces, using the real gate and triangle costs. It proves that these pieces fit without overlap. The structure Signed.Assembly.SliceBounds gives the remaining analytic hypotheses. Their existence is unproved. Its fields must be supplied from mathematical estimates of the actual recursive sets. Assigning artificial values to the fields by assuming the conclusion would be circular.

## Geometry and transfer

The underlying period-four coordinates are mapped to UnitAddCircle by t ↦ t/4. The ambient probability is product Haar measure. Recursion.lean defines the tower on streams, with zero padding from a finite torus. Volume.lean uses the open interior of its free set. This is an explicit envelope designed for the score proof. No equality with the manuscript's gapped set is asserted.

* Thin, Stream, Lifts, Paths, Tower and Merge prove the finite selection and carry arguments. A score is constructed by removing a suitable center from each finite support and repairing on doubling fibers.
* Terminal, Mixed, Cases and Select treat the terminal union. The proof selects a hinge for each finite support. GateCore, Planes, Data and Concrete instantiate the 49 plane tests and the eight-knot interpolation. Signed.concreteScore applies in every dimension.
* Support, Supports, Interpolate, Hinge, Inclusion and Credits prove the auxiliary inequalities for admission, including the seven signed lift patterns and descent from a feasible cell top. Forced proves the high right path is automatic. Separation decodes the low lift code, separates the low pieces from the high set, and adds measures of disjoint open subfamilies.
* Sections proves the one- and two-coordinate section formulas. Band, BoxVolume and Base prove the required lower bound for 5 ≤ d ≤ 41 by an open product box. Its explicit lower estimate falls short at 42. This says nothing adverse about the larger set.
* OpenSlices, HaarHigh, TwoLift, HaarLow, OffsetOpen, HaarOffset, Translation, SignedOpen and HaarSigned work on joint open interiors of parameter, slice and remaining torus. The unconditional high estimate integrates the actual preceding P slices. The low one applies on any subinterval of the ordinary window. The offset estimate uses both separate windows. The signed low estimate incorporates the translated free input on both lifts and the lower path restriction. Translation preserves Haar mass. HaarNegative proves the negative P lower estimate by the real integral of T restricted to the center path, with the full T input above 0.443. The size of the path-restricted input still needs a proof.
* Grid, Doubling, TypeTransfer and AllLengths handle arbitrary moduli. The proof never cancels multiplication by two in the group. The finite group step uses a translated grid, constant type on blocks and zero padding for the final coordinates.

## Numerical and analytic distinctions

The row data are witnesses. No claim about how the optimizer found them is required. All numerical scales in the row formulas and the two different values at one matter.

* Numeric, Ordinary and SignedCells check the Z prefix, the scalar quadrature 449746998, the G and L moments, positive differences and the signed amounts 233250 and 88045 per low lift. The total 451123591 there uses the literals 663671, 119848 and 16795. It cannot certify those amounts by itself.
* Knots defines the actual X and Z update on the input arrays, including rounding, loss and exchange. Range, RowsNNN and AllRows cover 201 X rows and one Z row, each with 3002 entries. The one-sided columns 1000 and 1001 are separated. Primitive and TableIntegrals identify the rounded prefixes with sums of real integrals of the affine panels, with error less than one. Windows and RealWindows check the clipping, subtraction and endpoint comparison with the real primitive integrals at the rounded cuts. They do not identify the panels with a slice volume.
* Continuum, Trapezoid, ProfileBridge, ScalarBridge and Crossing prove conditional interpolation and quadrature inequalities, the crossing payment, and error arithmetic. Actual curvature and jump control are separate requirements. Minorants, InnerGrid, Majorants and Lowers verify the profile inequalities on the indicated rectangles including their cell interiors. The squared coefficient in the right-majorant integer test is 174300 i². The units are 1743 × 10⁶ / 100².
* Cost and Bills check all 443 restricted-input bills from the discretized Z formula. RightCost and RightGrid recompute all 4368 triangle expressions, the active vertex tests and the bound 119848. SamePlanes identifies the 31 planes. TriangleCover and Strip prove affine coverage on each triangle and exclusion above the top edge and beyond r = 0.757. Simplex, Solid, ScaleMoments, PanelCost and RightIntegral verify the real moments and the upper bound on the summed triangle integrals. GateIntegral proves the explicit piecewise triple integral is at most 16795 after scaling. GateShape places rejected points inside the integration range.
* NestedCheck and CellCheck implement the two largest remaining calculations. CheckG and CheckCells are executable comparisons. Their successful execution does not produce a proof term. SameForms verifies the tabulated plane lists, Endpoint verifies local interpolation feasibility and midpoint algebra, and NestedCheck proves index bounds. These facts do not prove the full computed sums in the kernel.

## What is needed to finish

1. Establish a simultaneous Haar measure induction for the actual T, P, Z and free inputs, including estimates for the restricted free input. The open slice lemmas already account for translation and the two lift factors. Prove the initialization, remaining lagged path inclusions and the signed and ordinary lower densities on every required measurable subinterval. Control openness or almost-everywhere exceptions after projection.
2. Prove the nested minorant comparison giving G and the geometric inequality that makes each L step a conservative debit. The G computation still needs a kernel certificate. The separate Lean executable reconstructed all 886 entries, with sum 497981927. Verify the signed kernel integrals and the seven disjoint contributions in measure.
3. The Lean executable evaluated 22095093 parameter rectangles, obtaining 39530464547 and 1746591941 accepted cells, minimum slack 35011 and credit 663671. Verify the full ordinary-cell count and credit in the kernel, including conversion of a whole accepted cell to open subsets with the required Haar mass. Relate the transformed domain of the triangles to the original deletion domain and bound the original comparison integrals by the two verified costs, including both changes of variables and lift factors. Bound deleted prescribed density on subintervals, avoiding an unjustified upper bound on actual removed mass.
4. Derive the corner, curvature, jump, exchange and gap hypotheses for the actual update integrals. Combine these with the preceding estimates to produce the required volume bound. Finite row checks cannot discharge these analytic hypotheses.

The written comparison being formalized is in ../fresh_review/VOLUME.md. The original geometric definitions are in ../audit/geometry/geometry_rim.tex. Those arguments are not imported as formal evidence.

## Offline replay

Use the existing private toolchain, Lean 4.34.1 for Apple Silicon, and the matching local mathlib path in ../../dec13-prize/external. Run from this directory. No network, installation, repository writes outside this private run, or publication are required.

    shasum -a 256 -c manifest.sha256
    sh verify.sh

The fresh build regenerates the witnesses, compares their source hashes, builds with warnings as errors and forces fresh row checks one at a time. It can be expensive. To resume only the row calculation with the existing compiled dependencies, use the following two commands.

    python3 -B runrows.py
    sh build Final

The optional independent kernel replays are sh replay_kernel.sh, sh replay_more.sh, sh replay_exact.sh, sh replay_haar.sh and sh audit.sh AllRows Final. These scripts check selected modules from the geometric core and its extensions. These replay lists omit expensive bulk declarations already checked by Lean during compilation. Cached row results are for resumption only. For an audit use the fresh build.

The generated source manifest includes the local input files. It excludes compiled objects, scratch files and transient logs. The checksum files for older checkpoints are historical and refer to the sources as they stood at those checkpoints.
