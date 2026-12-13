# Research questions

The [study guide](STUDY.md) defines the notation. Each item below can be investigated independently.

1. **Review the transfer to integers.** In [Convex envelopes](../output/pdf/envelopes.pdf), trace each wrap case to the corresponding region of the [geometry checker](../output/erdos142_dec13/envelope/geometry.py). Check the continuous interpolation error and the strict slack needed for the last rounding step.
2. **Audit the upper estimate.** Trace the order-eight input from [convolution bounds](../output/pdf/concentration.pdf) into [restricted grids](../output/pdf/powers.pdf). Check the induction for a loss that depends on the grid size.
3. **Study exceptional losses.** The [window reduction](../output/pdf/window.pdf) requires a small loss somewhere in each sufficiently late interval of one fixed ratio. Can translated copies of the same extremizer give this uniformity?
4. **Separate the quantifiers.** Determine what extra input could extend the recurring intervals in the [ratio paper](../output/pdf/ratios.pdf) to all large integers for a single fixed length.
5. **Revisit the independent four-term route.** Any replacement for the phase-selection argument should explain why the [known counterexample](audits/CR26_CANONICAL_CEILING_20261211.md) falls outside its hypotheses.

For a first contribution, reproduce one calculation and write down precisely which step of the paper uses it. See the [review guide](PEER_REVIEW_GUIDE.md).
