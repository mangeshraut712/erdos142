# Private upper terminal certificate

This extension uses the TableLower and LowComparison checkpoint in the parent directory. The high panel estimate and its geometric use are separate claims. The final rate still has explicit premises.

## Kernel proofs

* ZDensity defines the density on the entire real line, setting it to zero outside (0,3). Piece.idx uses separate one-sided table entries at 1. The integral up to each millionth from 0 through 3 agrees with zIntegral. ZShape proves that the density plus 1700000000 times the coordinate is nondecreasing below 3, using the upward jump at 1. Its integrated support inequality is one-sided.
* Vertical recovers GateCost.integralCost exactly. Replacing this quantity by its ceiling in the terminal hypothesis would require a separate slack argument. The proof of exceptOne permits one exceptional point per interval. It applies first at v = U b and then at b = −1/2.
* LowColumn integrates the signed correction, ordinary Z contribution and gate deduction on 0 < v < 1. The hypotheses are earlier whole-set masses, a lower bound on the index and the outer parameter restrictions. No high profile is assumed in this step.
* HighPanel constructs the 2000 unit panels from the integral of zDensity above U b. The density vanishes below zero, so a negative cutoff causes no loss. The change of variables is b = i/1000 − 1 + t/1000. The support bound pays at most 850000000·(1169/1000000)² times the squared displacement, below 8430/2. Concavity of the corrected function gives the required PanelBound. The interval endpoints use scalarEval and natural subtraction, including its truncation at zero.
* topBound proves the actual upper mass estimate with gapH = 0, conditional on the earlier masses and HighZ. The high column uses the actual upper set above max(1,U b). The two circle factors are 1/4 each. Unit scaling is by mu at each dimension. The exact signed contribution is used as a lower bound and the gate cost enters with a minus sign.

## The restricted lower lift

Survivors defines the retained part of the terminal set before any claim about its measure. The low piece with first bit zero needs the edge restriction. The retained piece with first bit one needs second bit zero, a below 1 and the moving plane restriction. The high piece needs both the edge and the moving plane. For v above 1 the high Z witness supplies a P point, which supplies the required T membership when the next branch is reached. This argument needs no uniqueness of lifted coordinates.

For t < u the product of the open half-line below u with the interior of the finite-dimensional truncated retained region lies in limitSet. Taking interiors before projecting is important. Thus keptFree and survivorVolume control the actual lower lift. The value u is the right endpoint 1+(i+1)/500 of a debit interval. This use of a strict inequality does not cover the right endpoint itself.

stripEdge identifies the edge and plane constants. In units of unit(j+1), stripLoss i equals 1200000 + 180 d(i+1) + sum(i+1)/16000000000. stripBill proves that the rounded step 4000 μ³ Lval(i) covers the charge for each of the 443 entries. paidLift still requires the restricted volume inequality KeptEstimate. It combines that inequality with survivorVolume and the signed translation to get the lower free-lift input. The numerical bill alone does not imply KeptEstimate.

StartLift proves KeptEstimate for 3 ≤ j ≤ 76 and all i < 443. The upper rectangle −1 < b < 0 and 6/5 < v < 5/2 survives the edge and plane for each right endpoint through 1.886. Its contribution at j = n+1 is at least (13/10) amp(n)/16. In particular mass78 is unconditional, and the parent estimate covers all smaller positive dimensions.

The separate high Z seed highZInitial holds for frames 1 through 77. Using the same constant on frame 78 would require a false numerical inequality. The calculation in limits.py compares the two exact sides using rational arithmetic. Its failure beyond the certified range is a limitation of this bound, not a counterexample to the theorem. The complete upper terminal inequality topInitial is unconditional for frames 9 through 77.

## Remaining inputs

For n ≥ 71, put j = n+5 and d = n+7. priorMass n only involves dimensions 1 through d−1. posToZ inserts the already proved negative section into the high recursion. It only needs the remaining positive integral in PositiveInput n to yield HighZ at frame j. The split at zero uses min(0,V a) on the negative side and max(0,V a) on the positive side.

The first reduction rateFromInputs uses InputsLeft for n ≥ 71. The tighter induction rateFromOutstanding in StartLift.lean skips already proved base cases. Its explicit hypothesis Outstanding has the following two components.

1. Starting at n = 73 (d = 80), prove PositiveInput n for every −1 < a < 1 from priorMass n. It integrates the actual P slice at frame n+4 over max(0,V a) to 3. In particular the lower free lift requires the LeftPath restriction. A total volume bound alone supplies no estimate on its surviving fraction. In the present route the open estimate must control the measure retained at later indices. The signed lift and rounding in paidLift do not prove that estimate or the remaining continuous positive-profile comparison.
2. Starting at n = 72 (d = 79), construct Bottom n from earlier masses. This includes the real left and right panels, the right deletion, the extra cells and the signed contributions, and the volume estimate on the seven actual lower pieces, with all 13 loss units available here. The 663671 numerical credit from the executable is neither a kernel certificate for its 22095093 rectangles nor a proof of their inclusion in the region.

Both are sufficient conditions for this route. Neither has been inferred from finite tests. No proof of the unconditional all-moduli theorem or resolution of Erdős 142 is asserted.

## Reproduction

Run `sh verify.sh` in this directory for parent verification and the local source and transcript audit. The optional `sh verify.sh rebuild` uses a new private sibling directory to recompile these modules and replay them, with the previously built ancestors available. Scratch files are outside the certificate. No external service is needed.
