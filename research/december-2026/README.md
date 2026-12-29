# Erdős #142 · Research update, December 29, 2026

Mangesh Raut · Research conducted with OpenAI Codex

**The problem remains open.** For a fixed integer $k\ge 3$, how large can a subset of the first $N$ integers be if it contains no nonconstant arithmetic progression of length $k$? Write $r_k(N)$ for this maximum. We seek an independent formula whose ratio to the maximum tends to one.

## Can one set predict the optimum after random deletion?

The [new argument](erdos142-binary-join/persistent_parent.md) studies what would happen if the estimate called A1 failed by a fixed proportion. In that case, at a suitable sampling probability, we argue that one can choose a set before a second round of random deletions. Even after independently deleting half the points on average, that set would still contain a progression-free subset nearly as large as the best one in the entire surviving sample.

The error would be smaller than the predicted gain over simply keeping half an old optimum. The missing step is to rule out such sets. We welcome scrutiny of the continuous choice of probability and the simultaneous concentration argument. The [earlier degree bound](erdos142-binary-join/sparse_parent.md) and [finite checks](erdos142-binary-join/sparse_parent.log) cover only parts of the reasoning.

## What changed since the odd-defect construction

The [sparse density test](erdos142-binary-join/sparse_score.md) gives a sufficient condition for the estimator to work for each fixed progression length. It allows individual losses when doubling the interval, provided the total relative loss across each specified block tends to zero. Proving that condition remains open.

For three-term progressions, the [cut bound](erdos142-binary-join/blocker_cut.md) gives a necessary condition for replacing old points with more new ones. It counts conflicts across several proposed insertions together. The [finite example and checks](erdos142-binary-join/blocker_cut.log) illustrate the argument. We have yet to show that it rules out every exceptional optimizer.

The [proof summary](erdos142-offline/FINAL_SOLUTIONS_AND_PROOFS.md) contains the arguments and their assumptions. We welcome independent checks, especially of the transition from finite examples to uniform bounds. We make no priority claim.

## Earlier construction for three-term progressions

The [new argument](erdos142-binary-join/common_carry.md) constructs one nearly maximum progression-free set for any prescribed short list of odd multiples of a suitable prime. At each chosen height, the set has enough disjoint witnesses to force the full capped covering cost. The list can grow with the interval length. The construction uses a common modulus and changes the displacement at each step.

This limits what a proof based on near-maximality alone can establish. The constructed set may depend on the list, its allowed size loss exceeds the B1 tolerance, and the list is shorter than the full range. **Inequality (259) for exact optimizers remains unresolved.** These are working results awaiting independent review.

The [finite check](erdos142-binary-join/common_carry.py) records [773,970 identities](erdos142-binary-join/common_carry.log). It checks the transformation identities only. See the [proof summary](erdos142-offline/FINAL_SOLUTIONS_AND_PROOFS.md), [notebook](erdos142-offline/ERDOS_142.md) and [research plan](erdos142-offline/RESEARCH_PLAN.md).

## Pair covers and the remaining gap

When each triple is a three-term arithmetic progression on rational labels, the [proof summary](erdos142-offline/FINAL_SOLUTIONS_AND_PROOFS.md) bounds the minimum number of pairs covering the triples by **5/3 times** the largest number of triples that share no pair. The proof colors progressions by a ternary digit of their centers and uses matching theory. Under the notebook’s local realization assumptions the factor becomes $5/3+o(1)$.

The [intersection experiments](erdos142-intersection/README.md) explore the underlying progression structure. The key outstanding question is how many triples can be packed after paying for site deletions in genuine extremal sets. The comparison alone gives no asymptotic formula.

## What changed since December 18

Splitting an interval into halves gives an upper bound immediately. Joining two large progression-free sets is harder because a progression can cross the boundary. The [proof summary](erdos142-offline/FINAL_SOLUTIONS_AND_PROOFS.md) studies the relative gap

$$
D(N)=\frac{2r_k(\lceil N/2\rceil)}{r_k(N)}-1.
$$

* **Choosing lengths in advance.** The notebook gives a proof that the limsup of $(\log\log N)D(N)$ is preserved on an explicit sparse list of doubled lengths. The half-lengths can be chosen divisible by many small integers. This reduces the number of lengths to study. It does not establish that the limsup vanishes.
* **The cost of deleting whole classes.** Once the shared pairs are fixed, the notebook bounds how cheaply entire residue classes can cover the remaining progressions. For a common modulus built from the permitted primes, at most heights either the unrestricted cover is small or the whole-class cover costs at least a fraction $1/k-o(1)$ of the source. The exceptional primes may depend on the shared pairs.
* **The unresolved step.** Inequality (259) needs an upper bound on the combined cost of shared pairs and individual site deletions. The restriction to whole classes leaves that question open. The finite checks do not exclude every exceptional sequence.

## Review the evidence

Start with the [proof summary](erdos142-offline/FINAL_SOLUTIONS_AND_PROOFS.md) and [research plan](erdos142-offline/RESEARCH_PLAN.md). The [full notebook](erdos142-offline/ERDOS_142.md) is large. Download it locally and search for “BD.4” for the precise missing inequality. See the [combined cover calculations](erdos142-combined-259/README.md) and [workspace review](erdos142-review-2026-12-29/README.md) for supporting evidence.

These are working arguments for independent review. No claim of priority or improved record bound is made. A useful review would identify an error, a prior equivalent result, or a bound for unrestricted covers that applies uniformly to genuine maximizers.

The dated directories preserve scripts, outputs, earlier versions and corrections. Historical manifests refer to their original snapshots and may include local files. The older workspace backup is represented by its checksum. Compiled executables and interpreter caches are omitted. See the [December 18 archive](https://github.com/mangeshraut712/erdos142/releases/tag/open-notebook-2026-12-18) for earlier materials.
