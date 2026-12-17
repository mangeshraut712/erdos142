# Reproducing the restricted-grid bound

Conventions here are CB for concentration.tex, CS for Common shifts and short grids in grid.tex, and the restricted-step paper for Short grids with restricted differences in powers.tex. All three are private 13 December sources in output/erdos142_dec13. The smooth gcd choice, Bézout projections and final bound H(N) appear in powers.tex. The argument here uses digit records to replace the lifted lattice proof of the residue estimate.

SMOOTH_RECURSION.tex follows SMOOTH_STEPS.tex and uses the same pinned source inputs. The argument replaces the inner CB call by the modified CS proof with the restricted step set whenever a smaller grid already supplies this test. A fixed cutoff gives the CB base case. The integer grid height decreases strictly at recursive calls. The displayed product of logarithm ratios uses exponents 4^(-j).

Run in this folder with the frozen local toolchain.

```sh
set -eu
umask 077
mkdir -p tmp
python3 -B smooth_recursion_check.py | cmp - smooth_recursion.json
sh lean_check.sh SmoothRecursion.lean > tmp/smooth-recursion-rerun.log 2>&1
cmp tmp/smooth-recursion-rerun.log smooth_recursion.log
tectonic --untrusted --only-cached --keep-logs -o tmp smoothrecdoc.tex
shasum -a 256 -c checkpoint_1733.sha256
```

The finite and Lean checks cover scalar recurrence, dilation, prefix addition, and partial product arithmetic. They omit the continuous logarithm estimates, the local and iteration hypotheses, and the two prior analytic arguments.
