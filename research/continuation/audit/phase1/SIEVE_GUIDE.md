# Checking the grid count

This is a consequence of the alternative digit argument for the working paper Short grids with restricted differences in a three-term progression bound, abbreviated SG. The underlying rate is unchanged. SIEVE_COUNTS.tex follows SMOOTH_STEPS.tex and SMOOTH_RECURSION.tex, using theorem 1 of concentration.tex and the physical lemma in Common shifts and short grids in a three-term progression bound. The conclusion is for Cartesian boxes at a specified height. It does not settle the interval supersaturation or exceptional-drop problems.

In this directory use the following commands.

```sh
umask 077
python3 -B sieve_check.py >tmp/sieve-check.json
cmp sieve_check.json tmp/sieve-check.json
sh lean_check.sh SieveCounts.lean >tmp/sieve-lean.log 2>&1
cmp sievelean.log tmp/sieve-lean.log
tectonic --untrusted --only-cached --keep-logs -o tmp sievedoc.tex
```

The finite Python checks cover exact composite digit division, injection with dilates coprime to each modulus, local exclusions at starting points, differences between steps, greedy quotas and numerical slack. They include all three source hashes when those inputs are present. The Lean file proves the simultaneous finite selection theorem assuming the stated supply for arbitrary masks, plus four supporting implications. With Lean 4.34.1 these declarations used only the three standard axioms. The grid iteration providing the hypothesis is a written argument. The compiled preview on pages 8–10 was inspected at the private checkpoint.
