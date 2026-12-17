# Private verification checkpoint · 15 December 2026

**Status — incomplete.** Signed.conditional in Final.lean still requires Signed.Remaining. Signed.from_slices still requires Signed.Assembly.SliceBounds. Neither premise is a theorem. The all-moduli bound has not been verified end to end.

## Evidence

* The combined build passed on Lean 4.34.1 using the local mathlib. The final.log transcript prints the theorem with its premise. Every printed dependency list in that log is contained in propext, Classical.choice and Quot.sound.
* The build covers 123 proof or data modules. The source scan found no proof placeholders or native decision procedures. The 34 numerical batches checked 606404 profile inequalities with kernel reduction. All 34 batch logs match their source and input digests. The two signed density tables are inputs to those inequalities.
* A second check with leanchecker replayed 84 distinct modules, including Final and AllRows. The five transcripts are kernel.log, more.log, exact.log, replayH.log and replayFinal.log. It did not repeat the 34 bulk batches or Bills, Cost, RightGrid, InnerGrid and Minorants. A kernel replay is an additional implementation check, with no implication of independent peer review.
* The three executable entry points are CheckG, ExportX and CheckCells. Their results are in nested.log and execells.log. The nested computation matches the 886 stored entries. The rectangle calculation matches the cell counts and the integer credit 663671. These are executable checks only. No proof imports their output as evidence.
* The source generation test reproduced 46 generated Lean files byte for byte. The two earlier private manifests checked 52 and 32 entries. The new source manifest and the check transcripts are stored here. The full build was done in stages. The combined fresh replay script has been syntax-checked and its module order verified. It has not been run a second time as a single clean build.

## Proof boundary

Read README.md for the dependency list. The main missing step is passing from the actual open slice recurrences to simultaneous lower density estimates for the restricted inputs, then bounding the two terminal measures in Assembly.lean. The sum of the real triangle integrals and the gate integral have checked bounds. Their use as deletion bills still requires change-of-variable and comparison arguments. The computed profiles need estimates on the continuum, and the two executable-only calculations need kernel certificates or mathematical replacements. No publication is authorized.
