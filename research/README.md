# Open research archive · Erdős #142

**Paused on December 18, 2026. The interval problem remains unresolved here.** This is a public research record by Mangesh Raut with AI assistance. It includes failed proofs, experiments, proposed results and internal reviews. The drafts have no implied priority or independent peer review. The earlier words “private”, “local only” and “do not publish” describe the working conditions when those files were written. The author subsequently opened these materials for scrutiny. Earlier mathematical caveats still apply.

[Project website](https://mangeshraut712.github.io/erdos142/) · [Download the supplementary files](https://github.com/mangeshraut712/erdos142/releases/tag/open-notebook-2026-12-18) · [File index](INDEX.md)

## Read by question

| Question | Where to start |
| --- | --- |
| What is the target? | [Study guide](../docs/STUDY.md), [chronology](../docs/PROGRESS.md), [historical offers](historical-offers.md) |
| Which arguments failed? | [October withdrawal](../docs/audits/OCT21_CLOSURE_CORRECTION_20261021.md), [December corrections](../docs/audits/REVIEW_21.md), [failed approaches](continuation/FAILED_APPROACHES.md) |
| Which results survived internal review? | [21 working papers](../output/erdos142_dec13/README.md), [evidence ledger](continuation/VERIFIED_RESULTS.md), [dependencies](continuation/PROOF_DEPENDENCIES.md), [portfolio audit](continuation/priority17/portfolio.md) |
| Can a sparse count estimate the maximum? | [Counting](continuation/SPARSE_COUNTING.tex), [quadratic estimator](continuation/QUADRATIC_TEST.tex), [sufficient unproved profile](continuation/UNWEIGHTED_PROFILE.tex), [sampling](continuation/SAMPLE_OPTIMIZER.tex), [audit](continuation/audit/sparse/PROGRESS.md) |
| What blocks the all-length result? | [Gaps](continuation/OPEN_GAPS.md), [bridge ledger](continuation/BRIDGE_LEDGER.md), [matching notes](../output/erdos142_matching/README.md), [research iterations](INDEX.md) |
| Why was the Behrend record attempt dropped? | [Prior work comparison](continuation/behrend_review/PUBLIC_COMPARISON.md), [audit](continuation/behrend_review/AUDIT.md), [geometry log](continuation/audit/geometry/LOG.md) |
| What did the AI experiments cost in tokens? | [Usage and classifier evaluation](retrospective/README.md) |

## Separate working paper on powers of cyclic groups

[Open draft PDF](continuation/paper17/AllModuli.pdf) · [Source and checker](continuation/paper17/README.md) · [Download AllModuli.zip](https://github.com/mangeshraut712/erdos142/releases/download/open-notebook-2026-12-18/AllModuli.zip)

The proposed statement is that for each fixed integer m ≥ 2, in all sufficiently large dimensions d depending on m, there is a subset of (ℤ/mℤ)ᵈ of size at least (0.562123 m)ᵈ with no three distinct elements forming an arithmetic progression. This is a group construction. It does not establish the interval asymptotic in #142.

Read the [proof](continuation/fresh_review/PROOF.md), [volume argument](continuation/fresh_review/VOLUME.md), [transfer](continuation/fresh_transfer/REPORT.md), [geometry](continuation/fresh_geometry/REPORT.md), [finite certificate review](continuation/fresh_certificate/REVIEW.md) and [literature assessment](continuation/priority17/report.md). The internal reviews used AI agents. Novelty and the analytic reductions remain open to outside checking.

To replay the finite comparisons in a clean checkout, with Python 3 and a compatible C++17 compiler, run:

```sh
cd research/continuation/paper17
shasum -a 256 -c SHA256SUMS
sh verify.sh > replay.log && cmp check.log replay.log
```

The output matched during preparation of this archive. This checks arithmetic for the specified witness. It cannot validate the entire manuscript. The PDF embeds the same source ZIP offered separately.

### Lean status

The [last theorem](continuation/lean_blocks/certificates/panels/lower/StaticPanels.lean) explicitly takes five hypotheses. [The accompanying ledger](continuation/lean_blocks/certificates/panels/lower/README.md) describes GroundTarget, CellTarget, RetainedStep, HighTarget and ZEnvelope tableHigh. The computational total for the cell inequality is distinct from a kernel proof. The [parent](continuation/lean_blocks/CHECKPOINT.md), [nested](continuation/lean_blocks/nested/README.md), [table](continuation/lean_blocks/certificates/README.md) and [upper panel](continuation/lean_blocks/certificates/panels/README.md) checkpoints document earlier stages. There is no end-to-end Lean claim.

## Reconstruct the work

The main tree includes the continuation notes, code, manuscripts, formalization, review files and 94 dated checkpoint manifests. The [release](https://github.com/mangeshraut712/erdos142/releases/tag/open-notebook-2026-12-18) holds bulk data. Download assets to a clean directory and compare their SHA-256 values with [ASSETS.sha256](ASSETS.sha256). Run the following from the download directory, adjusting the repository path.

```sh
shasum -a 256 -c /path/to/erdos142/research/ASSETS.sha256
```

| File | Contents and use |
| --- | --- |
| AllModuli.zip | Self-contained paper source, witness, checker and reference result. Extract separately. |
| checkpoint-blobs.zip | Content-addressed files for the December snapshots. Use restore.py below. |
| numerical-data.zip | 125 numerical arrays and binary tables. Extract under research/ in a fresh copy to restore relative paths. |
| earlier-runs.zip | Earlier scratch sources, verification evidence and study notes. Extract under research/ alongside continuation/. |
| earlier-variants.zip | Earlier local variants grouped by original Git blob prefix and path. Some claims were withdrawn. These are historical comparisons, not a branch to apply. |
| finite-run-logs.zip | 6,186 nonempty finite verification outputs from earlier runs. |
| codex-insights.patch | Local analysis tooling changes for the separate Codex Insights project. See the retrospective for the base and license. |

To reconstruct a dated snapshot without executing its code, run from the repository root:

```sh
python3 research/restore.py /path/to/checkpoint-blobs.zip --verify
python3 research/restore.py /path/to/checkpoint-blobs.zip 20261214T072414_747174Z /tmp/erdos-snapshot
```

Use a new destination. The restoration checks every selected file. The snapshots precede the later December notes and do not replace them.

### Provenance and limits

The release preserves historical text and failed experiments, including inconsistent intermediate claims. Current repository corrections and later dated scope reports take precedence. Treat scratch scripts as historical source. Review them in isolation before use. Some assume a particular working directory, temporary files, network access or a local Lean 4.34.1 and Mathlib installation. The standalone paper replay above is the recommended starting point.

Machine paths have been generalized and snapshot hashes recomputed for the exported bytes. Some original internal manifests still refer to the original paths, external bibliographic caches or compiled outputs and will not match this export. Use the repository checkpoint for current files and ASSETS.sha256 for downloads. External packages, cached third-party publications, executables, duplicate renderings, raw chats, account identifiers and unrelated work are excluded. No mathematical claim is certified by a file digest.
