# Adaptive upper notes, 14 December

The sequence of complete TeX files and the minimal preamble for a combined preview are in threshdoc.tex. The 52-page preview is tmp/threshdoc.pdf and its detailed engine log is tmp/threshdoc.log. No TeX warnings remain. All files can be compiled using only amsmath beyond the document layout.

## Main dependency chain

The arithmetic inputs and prices are local to the 13 December manuscripts CB (concentration.tex) and TC (twocost.tex). The regularity convention used for TC is the one in PRODUCTS.tex. The new adaptive argument in CHANNEL.tex uses the notation from that file. Its finite lemma and observation construction can also be used separately. UNIVERSAL.tex strengthens the initial moment in CHANNEL by using a slightly wider midpoint mask. THRESHOLD.tex starts from the same posterior and changes the refinement rule.

* CHANNEL uses second moments throughout. Its third rank charges scale with mT. Its two weighted exceptions are the inexpensive comparison and the large individual maximum on an adaptive input.
* UNIVERSAL makes every posterior law on the original small scale available for the first arithmetic moment. For q the least odd integer at least 3L, the starting price H may be taken as 10 L². The comparison is uniform in every normalized weight with the specified cap and fixed arithmetic support.
* THRESHOLD uses fourth moments only in the inexpensive comparison. Its remaining weighted exception is that comparison alone. The charge per last candidate is no longer bounded by T. The unconditional third rank charge is quadratic in m. An additional sufficient condition for a linear charge is at the end of THRESHOLD.tex.

The examples in CHEAP_OBSTRUCTION.tex test a fixed-input selection principle. They do not obey an arithmetic prohibition and do not model weighted optimization. They have no bearing on a claim of arithmetic optimality.

## Verification commands

Use the assigned directory as the current directory. The Lean checks rely on the cached toolchain under the private repository.

```sh
set -eu
umask 077
for name in channel universal threshold; do
  PYTHONDONTWRITEBYTECODE=1 python3 "${name}_check.py" | cmp - "${name}_result.json"
done
for source in ObservationGain MidpointGram ThresholdGain; do
  sh lean_check.sh "$source.lean"
done
tectonic --untrusted --only-cached --keep-logs -o tmp threshdoc.tex
for manifest in checkpoint_1112.sha256 checkpoint_1124.sha256 checkpoint_1128.sha256; do
  shasum -a 256 -c "$manifest"
done
```

The Lean proofs check individual finite comparisons and report axioms. The arithmetic arguments, posterior implementation and continuous inequalities remain written mathematics.
