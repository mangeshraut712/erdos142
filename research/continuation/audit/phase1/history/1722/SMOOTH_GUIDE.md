# Progressions with smooth greatest common divisor

In SMOOTH_STEPS.tex the restricted grid theorem uses only CB. The upper estimate for the interval uses that theorem and the proof of SG through its volume estimate, with altered grid, coefficients, common multiple and checked parameter inequalities. Both references are the 13 December private files in output/erdos142_dec13. Their source hashes are pinned in smooth_check.py.

The first use of CB permits all progression differences divisible by a prime too large to keep in the common multiple. For each prime separately the new digit calculation gives an exponentially small upper bound on this part of the progression count, uniformly over the translated sites. Smaller primes are included with all needed powers only once each in the common multiple. The new upper bound improves a logarithm and leaves the difference of leading powers between the two sides unresolved.

## Reproduce locally

Use this folder as the current directory.

```sh
set -eu
umask 077
mkdir -p tmp
python3 -B smooth_check.py | cmp - smooth_check.json
sh lean_check.sh SmoothSteps.lean >tmp/smooth-recheck.log 2>&1
cmp tmp/smooth-recheck.log smooth_lean.log
tectonic --untrusted --only-cached --keep-logs -o tmp smoothdoc.tex
shasum -a 256 -c checkpoint_1722.sha256
```

In a relocated distribution the Python script checks the pinned hashes automatically when it finds the 13 December source directory at its original relative position. The recorded hashes remain available in the output. The Lean script uses the local frozen toolchain and library objects. The Lean statements cover integer divisibility in the phase estimate, the abstract digit and injection counts, the no-wrap comparison, scalar inequalities and an affine identity. The finite tests include exact rational toy partitions with both types of character and checks against false analogues without coprimality or with equality allowed at the threshold. They do not certify the full analytic proof, nor do small grid experiments establish the asymptotic bounds.
