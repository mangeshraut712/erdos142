# Private audit of the 0.562123 bound

15 December 2026. Four fresh internal reviewers split the proof by dependency. They were separate AI agents working from the construction and the same proposed result. The geometry and transfer reviews overlap on the score, and the volume and certificate reviews overlap on the numerical comparisons. No reviewer claimed to have independently certified the whole theorem alone. No outside referee was contacted.

## Verdict and scope

The [revised proof](PROOF.md) and [volume argument](VOLUME.md) together support the following computer-assisted result. For each fixed integer \(m\ge2\), in every sufficiently large dimension \(n\) depending on \(m\),
\[
r_3((\mathbb Z/m\mathbb Z)^n)\ \ge\ (0.562123\,m)^n .
\]
Here a forbidden progression has three distinct elements. In particular \((x,y,x)\) with \(2x=2y\) is allowed. The written argument gives normalized liminf at least 0.562123001. A strict gap to 0.562123 is used for the eventual inequality. This audit gives no uniform threshold in the modulus, priority finding, matching upper bound or resolution of the interval problem.

I found no remaining mathematical gap in this route after the corrections below. The finite-score proof replaces the stronger quantitative potential originally considered. The conclusion does not require that stronger potential, a convergence claim about the search, or any estimate of an unknown extremal number. The original private sources remain intact.

## Dependency ledger

| Obligation | Independent evidence | Scope |
|---|---|---|
| Definitions, disjoint lifts, measurable membership and positive wraps at varying real indices | [Geometry review](../fresh_geometry/REPORT.md), [transfer review](../fresh_transfer/REPORT.md) | Written induction using [construction](../audit/geometry/geometry_rim.tex), initial [rule (3)](../../../output/erdos142_dec13/envelopes.tex) and [table](../GATE_TABLE.tex) |
| Fixed-index score on every finite subset, including repeated endpoints | [Corrected section 4](PROOF.md#4-terminal-score), [rational plane checks](../fresh_geometry/check.py), [second vertex calculation](../fresh_certificate/gates.py) | Written proof plus exact finite inequalities. The minimum mirror margin before subtracting two millionths is 248466227/38648000 millionths. |
| Nonnegative, negative and restricted comparisons, signed contributions, deleted portions and induction from the base dimensions | [Volume review](../fresh_volume/REFEREE.md), [checks](../fresh_volume/checks.log) | Written continuous argument with rational and integer calculations. It relies on the ordinary cell credit in the next row. |
| Ordinary cell credit, deletion bills, profile consistency and final margins | [Certificate review](../fresh_certificate/REVIEW.md), [run](../fresh_certificate/run.log) | The independent [cell check](../fresh_certificate/cells.cpp) certifies floor 663671 at the internal rate. The regenerated candidate and the separately archived 402-row profile agree. |
| Translate the finite grid, choose a type, absorb the floor loss and fill all remaining dimensions | [Transfer review](../fresh_transfer/REPORT.md), [Lean target](Grid.lean), [padding](AllLengths.lean), [type proof](TypeTransfer.lean) | Lean checks the eventual conclusion **given Blocks**. The written arguments above supply Blocks. Lean does not certify the entire geometry or volume calculation. |
| Limiting constant | [Section 1](PROOF.md#1-the-transfer-and-its-exact-scope) | For fixed modulus and block dimension take the liminf over all lengths, then let block dimension increase. |

The two numerical implementations agree on floor margins 742, 830 and 901 for X, Z and R respectively. With the interpolation, gap and trim allowances, the smaller remaining profile margin is at least 323.8125 and the scalar margin at least 618 in certificate units. These margins are internal to the induction. They are not additional digits of the growth rate.

## Attempts to break the proof

* Two actual modular midpoints in the five-dimensional torus set refute broad readings of the old hinge sentence. In the first, a later Ψ entry has defect −15041/20000. The earlier Φ entry at zero has defect 68947319/20000000000, strictly positive, and every preceding Φ entry is nonnegative. In the second, the center hinge height is smaller than D even though E₀ exceeds D. See the [exact witnesses](hinge.py) and [results](hinge.log). The revised proof uses precisely the ordered comparisons required.
* The [old auxiliary grid test](../moduli_review/grids.py) applied the wrong lower cutoff to an upper lift for part of the interval \(.114-\gamma/2<h<.114\). [Separate lift tests](grids.py) repair it. Among 192 deliberately selected boundary cases the old test missed 33 valid points. The simpler [independent probe](../fresh_certificate/probe.py) reproduces one. The volume argument already used the separate cutoffs. The revised volume text also specifies how the two cutoffs enter the nested comparison.
* [All 19 grids and sections](grids.json) were unchanged. They include moduli 4, 8, 12, 16, 20, 24 and 32, with 658113 unordered distinct endpoint pairs admitting a midpoint across all moduli tested, including 5529 pairs with equal doubles. These finite checks could reveal errors but cannot prove the general conclusion.
* A score strict only on proper triples can fail in a direct sum argument modulo four. The [transfer reviewer](../fresh_transfer/REPORT.md) gave a separate repair. On a finite set replace the score at y by the maximum over all u with 2u=2y. Endpoint values can only increase. A maximizing center still satisfies the original midpoint equation, and repeated endpoints now give equality. [Doubling.lean](Doubling.lean) checks this repair independently. The main proof already gives the weak inequality. In particular, the geometry report's sentence about strict gains with coincident endpoints should be read as a case implication. Applying the reversed weak inequality shows that these strict cases cannot occur with coincident endpoints.
* The low Z slice comparison is now stated on every surviving measurable subinterval, starting at dimension ten. At η≥1 the intermediate row takes its free value and the φ cap is absent. Both points matter to the volume proof. A separate numerical reporting issue concerned an insufficient coarse bound on a 128-bit diagnostic product. The [updated check](../fresh_certificate/cells.cpp) asserts the sharper bound before multiplication and runs with undefined-behavior sanitization.

## Reproduction and trust boundary

From this directory run `sh replay.sh` on the local project setup. It uses a temporary sibling directory, Python with assertions, Clang C++17 and the local Lean 4.34.1 installation. It compares regenerated outputs, the complete signed tables, the corrected finite tests, the Lean axiom reports and the previous review manifest. [Replay log](replay.log) and [Lean log](lean.log) record the results. To check the saved files use `shasum -a 256 -c manifest.sha256`. The [revision script](revise.py) reconstructs the revised proof and volume text from the archived drafts.

The mathematical translation of the continuous estimates into code, the exact programs, compiler, runtimes and hardware remain part of the trust boundary. The four Lean statements report only propext, Classical.choice and Quot.sound. No publication, external peer review or novelty determination is part of this audit.
