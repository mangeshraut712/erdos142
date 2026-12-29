<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Mangesh Raut -->

# Erdős 142 · How large can a progression-free set be?

[![Verification](https://github.com/mangeshraut712/erdos142/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/mangeshraut712/erdos142/actions/workflows/verify.yml)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)

**An open research notebook by Mangesh Raut · Research update · December 29, 2026**

**Erdős #142 remains open.** The [December research update](research/december-2026/README.md) explains how to test the doubling gap at predetermined lengths and why covering whole residue classes can be expensive. The main estimate for individual sites remains unproved.

[Proof summary](research/december-2026/erdos142-offline/FINAL_SOLUTIONS_AND_PROOFS.md) · [Research plan](research/december-2026/erdos142-offline/RESEARCH_PLAN.md) · [December 18 handoff](NEXT_AUTONOMOUS_ACTION.md) · [Visit the project website](https://mangeshraut712.github.io/erdos142/) · [Try the nine-number experiment](https://mangeshraut712.github.io/erdos142/#example-title) · [Read the research journal](https://mangeshraut712.github.io/erdos142/#journal)

[Study guide](docs/STUDY.md) · [Peer review guide](docs/PEER_REVIEW_GUIDE.md) · [Open research archive](research/README.md) · [All-moduli draft](research/continuation/paper17/AllModuli.pdf) · [Data and dated snapshots](https://github.com/mangeshraut712/erdos142/releases/tag/open-notebook-2026-12-18)

The archive includes unfinished arguments and failed attempts. The all-moduli draft concerns a separate group problem. Its [Lean theorem](research/continuation/lean_blocks/certificates/panels/lower/StaticPanels.lean) still has five hypotheses. No solution of #142 or priority claim is made.

[Study guide](docs/STUDY.md) · [21 working papers](output/erdos142_dec13/README.md) · [Mathematical corrections](docs/audits/REVIEW_21.md) · [Reproduce the calculations](VERIFYING.md) · [Review a claim](docs/PEER_REVIEW_GUIDE.md)

Let $r_k(N)$ be the largest size of a subset of $\{1,\ldots,N\}$ containing no arithmetic progression of length $k$ with positive step. [Erdős problem 142](https://www.erdosproblems.com/142) asks for an asymptotic formula. For each fixed $k\ge 3$ we seek an independently specified $f_k$ such that

$$
\lim_{N\to\infty}\frac{r_k(N)}{f_k(N)}=1.
$$

**The problem remains open here.** This repository presents partial results, computational evidence and corrections. The December manuscripts are AI-assisted working papers awaiting independent mathematical review.

## Matching bounds · 17 December 2026

[Three working notes and current status](output/erdos142_matching/README.md) cover the fixed-factor reduction, subadditive criterion and finite tiling bounds. The uniform inequality for unbounded base lengths remains open.

## A small example

For $N=8$, the set $\{1,2,4,5\}$ avoids three-term progressions. Checking all subsets shows that five points always contain one. At $N=9$ the set $\{1,2,4,8,9\}$ works, so a single new site can change the optimum. How regular is this growth at much larger scales?

Run this first experiment with Python 3.10 or newer from the repository root. It uses only the standard library.

```sh
python3 verification/scripts/official142_cutoffs.py
```

The script checks witnesses in [320 interval records](verification/results/OFFICIAL142_CUTOFFS_20261212.json) and independently computes 48 optima for $k=3,4,5$ through $N=16$. The data use zero-based positions. Add one to compare with the example above.

Open [the interactive dashboard](docs/dashboard.html) locally in a browser to explore all 320 sets. Change the progression length and interval size to see which positions the recorded construction uses.

## Research questions

| Question | Working paper | What still needs review |
| --- | --- | --- |
| How large a set can we construct for three terms? | [Convex envelopes and ordered lifts](output/pdf/envelopes.pdf) | The passage from finite volume certificates to an integer construction |
| How small must the density become? | [Short grids with restricted differences](output/pdf/powers.pdf) | The recursive grid argument and its [convolution input](output/pdf/concentration.pdf) |
| What changes when the progression length increases? | [Polynomial encoding](output/pdf/encoding.pdf) and [successive lengths](output/pdf/ratios.pdf) | Dependence on $k$ and the distinction between recurring intervals and a full limit |
| Can the density lose a fixed fraction on doubling? | [Density windows](output/pdf/window.pdf) | Whether such losses can recur on widely separated scales |

The [study guide](docs/STUDY.md) puts the estimates on a common scale and explains the assumptions. The [December 12 manuscript](output/pdf/official142_offline.pdf) records the earlier investigation. [Dated audits](docs/audits/) retain the failed approaches, including the [counterexample to the November coefficient bound](docs/audits/CR26_CANONICAL_CEILING_20261211.md).

The older four-term logarithmic target follows from [external work](docs/audits/LOCAL_TARGET_20261211.md). Our independent density-increment argument remains incomplete. The [Lean notes](formalization/lean/README.md) list the hypotheses and the [separate formal audit](output/erdos142_dec13/lean/README.md) identifies the external inputs.

## Reproduce the study

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[verification]'
python verification/check_repository.py
python -m unittest discover tests
python verification/run_current.py --suite all --output .verification-runs/latest
```

The runner executes 162 current and 13 legacy scripts in a temporary copy. The [December 13 replay](output/erdos142_dec13/README.md) is a separate Python, Z3 and C++17 suite. [Verification notes](VERIFYING.md) explain the evidence each command produces.

## Contribute and cite

A useful review identifies a specific statement, checks its hypotheses and supplies a counterexample or a reproducible calculation where possible. See [open questions](docs/ROADMAP.md), [contributor guidelines](CONTRIBUTING.md) and [issue templates](https://github.com/mangeshraut712/erdos142/issues/new/choose).

Mangesh Raut directed the research. Codex and model-assisted reviews contributed to arguments, software and checks. Please cite the [repository](CITATION.cff) with the commit and paper you used. See [attribution](docs/PRIORITY_AND_ATTRIBUTION.md), [NOTICE](NOTICE) and the [Apache 2.0 license](LICENSE).

[Repository guide](REPOSITORY_GUIDE.md) · [Contributing](CONTRIBUTING.md) · [Agent instructions](AGENTS.md)
