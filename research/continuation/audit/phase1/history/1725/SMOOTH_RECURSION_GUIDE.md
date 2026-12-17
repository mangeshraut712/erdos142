# Recursive smooth-step bound

SMOOTH_RECURSION.tex follows SMOOTH_STEPS.tex and uses the same pinned source inputs. The argument replaces the inner CB call by the SG proof with the restricted step set whenever a smaller grid already supplies this test. A fixed cutoff gives the CB base case. The integer grid height decreases strictly at recursive calls. The displayed product of logarithm ratios uses exponents 4^(-j).

Run in this folder with the frozen local toolchain.

```sh
set -eu
umask 077
mkdir -p tmp
python3 -B smooth_recursion_check.py | cmp - smooth_recursion.json
sh lean_check.sh SmoothRecursion.lean > tmp/smooth-recursion-rerun.log 2>&1
cmp tmp/smooth-recursion-rerun.log smooth_recursion.log
tectonic --untrusted --only-cached --keep-logs -o tmp smoothrecdoc.tex
shasum -a 256 -c checkpoint_1725.sha256
```

The finite and Lean checks cover scalar recurrence, dilation, prefix addition, and partial product arithmetic. They omit the continuous logarithm estimates, the local and iteration hypotheses, and the two prior analytic arguments.
