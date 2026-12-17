# Independent check of the reciprocal-sum argument

14 December 2026. Private research record.

## What was checked

The [OpenAI article and TeX sources](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026), [public proof source](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions), [scope note](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/159.md), and [formal AP definitions](https://api.github.com/repos/google-deepmind/formal-conjectures/git/blobs/c081b077c0faaaa69dd9d4d8e993766bb0254d0c) are external inputs. The public Progressions directory, article and scope note have the same Git object identifiers at the [later revision](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1) checked in this run. The comparison covers those named paths. See [trees.log](trees.log) and [sources.log](sources.log). All 29 Markdown and TeX source blobs of the pinned article were independently checked against Git blob identities. [source_index.txt](source_index.txt) locates the 124 numbered theorem-like environments.

The public [Model](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Model.lean) defines the quantitative target with an exponential in a power of log log N. The [conclusions](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean) include that target and the qualitative reciprocal statement. The article's estimate uses a power of log N. Its stronger quantitative claim is expressly outside the [selected comparator](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/ComparatorChallenges/ErdosReciprocal.lean). A search through the inspected Progressions sources found no unconditional theorem proving the stronger finite estimate. Names containing “manuscript” cannot substitute for the definition of the conclusion.

The qualitative theorem concerns a problem previously solved in public. None of the checks or additions in this directory establish priority or reward eligibility. They do not identify an asymptotic equivalent for the extremum.

## Dependency map

| Claim | Inputs | Verification boundary |
|---|---|---|
| Article Theorem 1.1 | Theorem 2.1, scalar density amplification and triangular forecasts for dimensions and widths | The closure and inversion are checked in [PHASE1.tex](PHASE1.tex). The full analytic increment remains an external input. |
| Article one-step construction | Appendices A–I feed Lemma 2.2. Sections 3–9 control cells, cutting, forward mass, sampling, returns and the descent. Section 10 compresses. | The writeup checks the advertised interfaces and selected algebraic steps. It gives no claim of independent line-by-line certification of every analytic lemma. |
| Public finite bound | Relative lifting, absolute seed, relaxed amplification, patch return and interval descent | First two roots of the fresh kernel replay, with the subsequent dyadic deduction. |
| Public reciprocal theorem in the AP set convention | Word/set correspondence, equality of finite extrema and summability bridge | Four further roots use the pre-existing December 13 local proof terms. The Formal Conjectures problem files were not proof inputs. |
| Balanced interval-return bound | The public seed, relative lifting and scored return, plus [BalanceCore.lean](BalanceCore.lean) and [BalanceOAI.lean](BalanceOAI.lean) | Formalized for each admissible lifting exponent with its initial rule and discount, and unconditionally with an existential exponent for all lengths at least three. |
| Two-site inequalities | Vector rotation, tensor powers, weighted Cauchy and the small quadratic forms | [GRAM.tex](GRAM.tex) gives the proof. [Gram.lean](Gram.lean) and [Weighted.lean](Weighted.lean) check the algebraic identities and the upper certificates. The tensor and sampling arguments are written proofs. |
| Linear loss with sharp leading coefficient | Orthogonal decomposition, positivity of tensor moments, local even orders and a second moment of the density ratio | [PERSPECTIVE.tex](PERSPECTIVE.tex) gives a written proof. The finite and directed numerical checks have narrower scope. The example proving sharpness is a probability model. |

For the fixed lifting power E, the balanced estimate is

\[
\log(N/r_k(N))\ge c\left(\frac{\log\log N}{\log\log\log N}\right)^{1+\log 2/\log E}
\]

for all sufficiently large integers N. This improves the schedule of the public formal proof at fixed E. The article's estimate remains stronger. The public existence result does not supply a numerical E. In the private development, the statement is printed at the end of [balance_public.log](balance_public.log).

The key public intermediate declarations are in the OAI.Erdos3 namespace. Their roles, in dependency order, are as follows.

* `exists_initial_relative_absolute_rule` supplies the absolute seed.
* `exists_relative_amplification_discount` sets the discount before choosing E.
* `exists_manuscriptRelativePatchPower` supplies an admissible integer E for the native dimension. No public headline bound is a premise.
* `LowDensityRelativeAbsoluteRule.amplify` gives the exact recursion before the relaxed increase of the integer exponent. The gain, threshold, and rank lemmas in the same public development control the iteration.
* `APFreeInterval.patch_of_relative_absolute` produces the one-dimensional slice.
* `scored_patch_density_step` returns a true interval. `APFreeInterval.reindex` preserves freeness.
* `concave_power_drop`, `no_invariant_of_descent`, and `fixed_density_terminal` close the argument with the new logarithmic factor in the potential.
* `exists_zero_based_extremalSet` connects that failure to the specified maximum. Positivity is checked directly on a singleton.

## Local checks and reproducibility

Run the commands below from this directory in the prepared workspace with a POSIX shell. The default scripts operate offline. They reuse the read-only public-source and compiler artifacts at `.verification-runs/dec13-prize/external`. The incoming December 13 [Lean reconstruction instructions](../../../../output/erdos142_dec13/lean/README.md) give the pinned versions and procedure in a separate prepared workspace. The checks use Lean 4.34.1, Mathlib revision `d13f23b723b8a846827a245b89c10fc7d3f11612`, Python 3 with the standard library, and a cached Tectonic bundle for typesetting.

```sh
umask 077
python3 -B public_pins.py | cmp - trees.log
python3 -B public_pins.py --sources | cmp - sources.log
python3 -B source_index.py | cmp - source_index.txt
python3 -B gram_check.py | cmp - gram_check.json
python3 -B perspective_check.py | cmp - perspective_check.json
sh lean_check.sh Gram.lean
sh lean_check.sh Weighted.lean
sh balance.sh
sh replay.sh
sh balance_replay.sh
tectonic --only-cached --untrusted --keep-logs -o tmp expanded.tex
```

The optional `public/` cache contains public references only. If omitted, `python3 -B public_pins.py --fetch` and `python3 -B public_pins.py --sources --fetch` restore the needed files by public GitHub GET requests to the two fixed source revisions. No manuscript text, proof attempt or experimental data is sent. The optional `tmp/` contains only regenerated objects, proof-development diagnostics and previews. Historical digests in `checkpoint_0742.sha256`, `checkpoint_0758.sha256` and `checkpoint_0802.sha256` refer to the corresponding historical directories, when retained.

The [replay log](replay.log) records a fresh check of 135,019 transitive declarations in an initially empty Lean kernel environment and exact type comparisons for six roots. In addition to the two public declarations, these are `PrivateAudit.extrema_equal`, `PrivateAudit.qualitative_iff_subtype`, `PrivateAudit.erdos_3` and `PrivateAudit.any_log_power`. The provenance check also verified 4,774 public blob records, the 4,136-module dependency closure, all chapter stamps and the transcripts from the prior day. These counts measure different things and overlap.

The compiler had previously grouped the public files into 154 dependency-ordered chapters and two separate modules. The checked source transformations include additional scope openings. The current work reused those frozen objects and rechecked the relevant proof terms. The checker rejects unsafe or partial declarations and unexpected axioms in the mathematical closure. A second run of the same Lean kernel is distinct from an independently implemented proof checker. Imported definitions, compiler trust, mathematical correspondence to the intended statements and the source-to-chapter transport remain part of the trust boundary.

The two balance files compile with warnings treated as errors. All 14 requested axiom reports show just propositional extensionality, classical choice and quotient soundness, as do the nine separate affine-algebra reports. [core.log](core.log), [balance_public.log](balance_public.log), [gram.log](gram.log) and [weighted.log](weighted.log) record the successful checks. [balance_replay.sh](balance_replay.sh) separately applies the same kernel replay to the private schedule.

The directed rational [rescaling checks](perspective_check.json) verify the numerical bounds for the least even integer at least 7L or 20L, for L at least 4,096 under the stated overlap and domination assumptions. They also test the local-order inequalities and vector rescalings on 10,119 discrete calculations, 144 self comparisons and 40 coupled comparisons. The separate [affine checks](gram_check.json) use another 2,500 coefficient cases, 658 coupled moment inequalities, and 1,692 cyclic examples. Finite checks do not certify the uniform theorems.

## Remaining limitations

The two-site gain holds while the opposite marginal is fixed. A new edge law can change that marginal. The sharp example leaves the arithmetic shift geometry unspecified. The formal balance theorem addresses only the interval return in the public proof. None of these results establishes supersaturation at extremal density or a matching construction for every sufficiently large interval. The short-grid upper argument depends on other private lemmas and requires its own separate audit.


## Follow-up checks

The [new endpoint replay](balance_replay.log) completed in 1,514.94 seconds using the same single-thread kernel check on a new empty environment. All 134,912 declarations passed and the types of all six named roots were identical. Only the standard three axioms occurred. This closure overlaps the separate public closure. The counts must not be added.

[MIDPOINT.tex](MIDPOINT.tex) gives a written estimate for the mass recovered at midpoints of a high convolution level. The proof is independent of the linear moment estimate. The finite check uses the exact median of the measured midpoint counts, avoiding any claim of computing the large external threshold for the interval extremum. Run `python3 -B midpoint_check.py | cmp - midpoint_check.json`. The 515 comparisons include the trivial group, odd prime and composite sizes, and unequal point weights. The combined preview including this section uses `working.tex`.
