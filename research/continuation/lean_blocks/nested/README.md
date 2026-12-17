# Private Lean checkpoint · 15 December 2026

**The 0.562123 all-moduli theorem is still conditional.** The new results concern the negative part of the P recurrence. Neither the existence of Signed.Assembly.SliceBounds nor Signed.Remaining has been proved. This directory extends the parent checkpoint without changing it.

## Exact scope

The main statements are in namespace Signed.Step. Write U(d) = 10⁻²⁸ μᵈ with μ = 562123001/10⁹. PSlice C n v w is the actual open P slice in tower frame n+4. It measures a subset of the (n+4)-torus and has normalization U(n+5). Indices in this note refer to n, not the dimension of the final block.

* SeedPaths.lean proves **initialCredit**. For every chart C, 4 ≤ n ≤ 38, −1 < v < 1, natural z and s with cut v 0 = z/10⁶, the integral of PSlice C n v w over −s/10⁶ ≤ w ≤ 0 is at least U(n+5) times Scalar.negative z s. There is no table-correctness or recursive lower-bound hypothesis here. These indices correspond to P frames 8 through 42. This does not prove a whole-set lower bound in dimension 42.
* SignedCredit.lean proves **directCredit**. For all n ≥ 4 with Earlier C n, every −1 < v < 1 and real l ≤ u ≤ 0, the P integral over [l,u] is at least 1000 U(n+4)/3 times the difference of area formula evaluated at cut v u and cut v l. Here formula is the three-level mathematical sum in NestedMass.lean. It uses no stored G entries.
* **Earlier** requires the ordinary low T profile on frames n and n+3 and the whole-set bound at dimensions n and n+1. LowX in MeshProfile.lean specifies the bilinear interpolation of the original table, in the open parameter and coordinate ranges. FirstCredits.lean proves LowX through frame 41, massInitial at dimensions 1 through 41 and earlierInitial for 4 ≤ n ≤ 38.
* **tableCredit** derives the integer credit for arbitrary such n from Earlier and TableLower. TableLower means Gval i ≤ formula i for every i < 886. ProgramBridge.lean proves **exactCheck** for the existing program at every length. Its specialization at 886 is equivalent to equality of all entries. The proof of **creditFromCheck** requires valid (compute 886) = true as a hypothesis. The saved executable run matched all entries, with sum 497981927. Direct kernel evaluation was stopped at the 65-second trial limit. There is no theorem here asserting this Boolean equals true.

## How the proof works

PathLift and CenterGrow use open images under the two lifts. Their common open interval has left boundary W−1+trim, right boundary min(W,1.886), and is restricted to positive coordinates. The ordinary rule applies at equality. The middle coordinate above one uses the free input without further restrictions. The open projection onto the last coordinates lies in the center domain. The images are also in the open T family, which gives inclusion in negEntry.

CellCuts checks the integer endpoints for all three projected coordinates. MeshVolume integrates only the open interval after removing 10⁻⁹ from the left of each 1/2000 cell. The remaining length divided by 2μ suffices for the multiplier 500/(563·2000), including the truncated natural subtraction. NestedMass and FromEarlier apply the estimate three times. MeshProfile checks the left endpoint interpolation for 2000 indices with kernel reduction and the product term at the opposite endpoints. NegativeSection and TailInput cover the truncated last cell, nonpositive cuts, and the affine continuation above 0.443. The integral comparisons use open subintervals and need no values at individual division points.

Ramps integrates the piecewise density using positive-part powers. MomentBridge proves the squared-strip identity from prefix recurrences and proves monotonicity. AreaScaling matches the two different denominators of the integer formula and checks the direction of the floor in the shift, including odd shifts. Loops, PrefixSpec and ProgramBridge prove that prefix arrays, free extensions, skipped rows and subtraction in the existing Lean program give exactly the finite sums.

For initialization, SeedMass, SeedLift and OrdinarySeed establish a lower measure ½·5⁻ⁿ for the free set in positive dimension n and the low T slices at frame n. BoxWindows and SeedPaths use intervals of length 2/5 twice lifted at each of the three steps. The resulting uniform center bound for frame n+3 dominates the checked upper bound on every stored G entry when n+3 ≤ 41. This alternative avoids the Boolean check in initialCredit. Its exponential rate cannot supply the whole induction.

## Open obligations

1. Extend the simultaneous T, P, Z, restricted free and whole-set estimates through the remaining indices. In particular the general table argument needs either a kernel certificate for TableLower or an alternative comparison of the integrated areas. The short-window initialization alone decays too quickly.
2. Connect remaining real panel controls, endpoint and loss estimates to the actual slices. Prove the comparison for the restricted free input, including the change of variables and the deletion costs. Supply the terminal high and seven low inequalities in the parent Assembly.lean. The separate cell credit 663671 still lacks a kernel proof.
3. Discharge the volume premise in the parent Final.lean and inspect the resulting unconditional statement. The existing replay checks implications with their hypotheses intact.

## Reproduction

From this directory run `sh verify.sh` to check the parent source and evidence hashes, the new source and transcript manifests, import order, axiom reports and replay coverage. With the parent modules already built, `sh verify.sh rebuild` recompiles these modules, replays them with leanchecker and reruns CheckG. It requires the local Lean 4.34.1 and mathlib paths used by the parent. The module builds and replays were performed in stages. The default audit uses those saved transcripts. The scratch directory contains development trials and is outside the proof set. No external submission is authorized.
