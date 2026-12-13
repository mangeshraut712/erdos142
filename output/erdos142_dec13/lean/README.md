# Local formal checks for the reciprocal-sum problem

These files belong to the 13 December 2026 research record. They connect existing public mathematics to several precise statements. They confer no priority for Erdős problem 3 and do not solve the full asymptotic question in problem 142.

## What came from where

The [OpenAI source](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions) supplies both substantive external theorems. Its two statements and the definition of the finite maximum were printed during elaboration in [interface.txt](interface.txt). See the [scope note](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/159.md). The stronger exponent in the accompanying research manuscript is outside these checks. The [Formal Conjectures definitions](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean) were compiled from their actual source. The files listing unsolved conjectures were never used as theorem inputs.

| Local file | Purpose |
| --- | --- |
| [Bridge.lean](Bridge.lean) | Relate arithmetic progressions expressed as words and sets. Derive the estimates for each fixed logarithmic power conditionally on the external quantitative theorem. |
| [FromReciprocal.lean](FromReciprocal.lean) | Get the power-one estimate through summability on powers of three, using only the qualitative reciprocal assertion as a hypothesis. |
| [Universal.lean](Universal.lean) | Give the weighted series criterion and uniform tails, and the elementary comparison with factor six. |
| [Quarter.lean](Quarter.lean) | Improve the comparison to four with the same one infinite set for every window and weight. A stronger intermediate inequality takes a separate extremum for each prefix. No import of the public solution is necessary. |
| [ApplyResults.lean](ApplyResults.lean) | Instantiate both routes with the two external theorems. |
| [Correspondence.lean](Correspondence.lean) | Prove the equality of finite extrema, the equivalence for infinite sets and the uniform reciprocal tail statement in the set convention. |
| [ReplayClosure.lean](ReplayClosure.lean) | Collect transitive dependencies, reject unsafe and partial declarations and unexpected axioms, replay in an empty Lean kernel environment, then compare theorem types. |

[Kernel run one](kernel.txt) covers seven theorem roots and 135,057 declarations. [Run two](kernel13.txt) covers these and six additional roots, with 135,121 declarations in all. [The separate factor-four run](kernelQuarter.txt) checks 10,245 declarations needed for the two additional statements. These counts overlap. They are not disjoint counts of new theorems. The only reported axioms were propositional extensionality, classical choice and quotient soundness. The runner itself needs ordinary executable IO and Lean's import interface. The theorem dependency check is distinct from trusting a program as a proof.

[Dyadic.lean](Dyadic.lean) and [Derived.lean](Derived.lean) are further developments outside the recorded 13-root and factor-four checks.

## Replay the recorded checks

The external build directory and compiler cache are excluded from Git. For a fresh checkout follow the reconstruction steps below. With the original prepared build, set the pinned Lean binaries on PATH and run this command from that build directory.

```sh
sh /absolute/path/to/erdos142/output/erdos142_dec13/lean/reproduce.sh --verify
```

This step uses no network. It checks the exact source and object digests and the kernel run transcripts. It does not re-elaborate the proofs. Compare [audit.txt](audit.txt), [axioms.txt](axioms.txt) and [extra_axioms.txt](extra_axioms.txt). The object hashes identify this particular machine's build. A new build can have different digests.

To run the kernel passes again, use `--resume` in a prepared copy. This will write build outputs and logs. It reuses verified stamped chapters where possible, recompiles the local deductions and invokes the replay runner. The audit at the end of a build checks the sources and the fresh results without imposing the recorded object digests. The full build took hours on this machine.

## Reconstruct the public inputs

Use a separate private directory. All checkout paths below are relative to it. Retrieve only public files. The code does not require sending a local draft or proof to any external service.

1. Use Lean 4.34.1, release commit `5045d0056413266e57c625dcd7c365b10e377c52`, Python 3.11 or newer, Git and a POSIX shell. The [official distribution](https://github.com/leanprover/lean4/releases/tag/v4.34.1) used here was `lean-4.34.1-darwin_aarch64.tar.zst` with SHA-256 `65f22a4f047738ec742667b3247e836a86ebf06eabc12655c3dee00637e37866`. Put its binaries first in PATH.
2. In `public-oai`, check out [OpenAI math](https://github.com/openai/math/commit/adc7f1241b42e322a6451854ab7e4b4c146bf78a) at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. A sparse checkout containing the Progressions subtree, the toolchain and the Lake manifest in `lean` is sufficient.
3. In `mathlib`, check out [mathlib4](https://github.com/leanprover-community/mathlib4/commit/d13f23b723b8a846827a245b89c10fc7d3f11612) at `d13f23b723b8a846827a245b89c10fc7d3f11612`. Install the eight package revisions in its Lake manifest under `mathlib/.lake/packages`. Their revisions must also agree with the OpenAI manifest. From that checkout run `lake exe cache get Mathlib`, then `lake env printenv LEAN_PATH > ../mathpath.txt`. Keep this directory layout fixed.
4. Place the AP definitions at `standin/FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean`. The file has Git blob `c081b077c0faaaa69dd9d4d8e993766bb0254d0c` and SHA-256 `62f0a0987d49c5dbfd7b4f82a4f3dd4faba7ad545c676df06d0cda009567b5c3`. If the main branch moves, use that [exact Git blob](https://api.github.com/repos/google-deepmind/formal-conjectures/git/blobs/c081b077c0faaaa69dd9d4d8e993766bb0254d0c).
5. From the prepared working directory run `sh /absolute/path/to/lean/reproduce.sh --build` using this bundle's script. It requires empty build destinations, leaves all original public sources unchanged and writes only in the working directory. Use `--resume` to continue an interrupted build.

## What the audit actually verifies

The [source audit](audit.py) recomputes the tree blob identities of 4,774 public source files and the 4,136-module dependency closure. Two modules, Model and Results.Basic, were elaborated individually. [groups.py](groups.py) combines the remaining sources in dependency order into 154 compilation units, preserving separate units for collisions. It moves the required imports to chapter boundaries. Local scope openings resolve ambiguity after combining files. The audit records 44 outer MvPolynomial openings, seven Set openings, one Set.univ opening and one additional scoped MvPolynomial opening inside a file before the affected declarations. It checks 1,008,673 original body lines. The final application import points at the chapter for Results.Conclusions. No proof tactic body was manually rewritten.

The procedure checks the resulting proof terms with the same Lean kernel twice. It does not constitute a second independently implemented theorem prover or a rebuild of every module with the original import boundaries. It relies on Lean, the public definitions and the correspondence of the displayed formulas to the intended mathematics. It supplies no formal verification of the new analytic upper bound, lower constructions or density window argument. See [the study guide](../../../docs/STUDY.md) for those distinctions.
