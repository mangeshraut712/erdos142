# Working papers · 13 December 2026

[Study guide](../../docs/STUDY.md) · [Mathematical review and corrections](../../docs/audits/REVIEW_21.md) · [Earlier volume](../erdos142_continuation/research.pdf) · [Verification guide](../../VERIFYING.md)

These are working arguments for independent review. Each paper numbers its own equations. The third column points to a selected calculation, dataset or formal dependency. The calculations cover only the stated finite steps.

Start with **Convex envelopes** for the lower construction and **Short grids with restricted differences** for the upper estimate. The latter uses the **Convolution bounds** paper. **Successive progression lengths** states separately which result needs the grid estimate.

## Constructing large sets

| Paper | Source | Evidence |
| --- | --- | --- |
| [Convex envelopes and ordered lifts in a torus construction for three-term progressions](../pdf/envelopes.pdf) | [TeX](envelopes.tex) | [envelope/test.sh](envelope/test.sh) |
| [Three lifts and a strip in a torus construction for three-term progressions](../pdf/triple_lift.pdf) | [TeX](triple_lift.tex) | [triple_lift.py](triple_lift.py) |
| [Encoding repeated values of a polynomial sequence on a product of circles](../pdf/encoding.pdf) | [TeX](encoding.tex) | [check_encoding.py](check_encoding.py) |
| [Repeated boxes and polynomial lifts for sets without long arithmetic progressions](../pdf/boxes.pdf) | [TeX](boxes.tex) | [check_boxes.py](check_boxes.py) |
| [The limit of equal digit counts in the polynomial construction](../pdf/balance.pdf) | [TeX](balance.tex) | [balance_examples.json](balance_examples.json) |

## Forcing three terms

| Paper | Source | Evidence |
| --- | --- | --- |
| [Convolution bounds from predicting several translates at once](../pdf/concentration.pdf) | [TeX](concentration.tex) | [check_concentration.py](check_concentration.py) |
| [Short grids with restricted differences in a three-term progression bound](../pdf/powers.pdf) | [TeX](powers.tex) | [check_powers.py](check_powers.py) |
| [Common shifts and short grids in a three-term progression bound](../pdf/grid.pdf) | [TeX](grid.tex) | [check_grid.py](check_grid.py) |
| [Simultaneous control at two sites of a three-term progression](../pdf/alignment.pdf) | [TeX](alignment.tex) | [check_alignment.py](check_alignment.py) |
| [Increasing a prescribed moment on one side of a progression](../pdf/advancement.pdf) | [TeX](advancement.tex) | [check_advancement.py](check_advancement.py) |
| [Selecting shifts with two separate costs](../pdf/twocost.pdf) | [TeX](twocost.tex) | [check_twocost.py](check_twocost.py) |
| [How weak an overlap can the two-function argument detect?](../pdf/edge_limit.pdf) | [TeX](edge_limit.tex) | [check_edge_limit.py](check_edge_limit.py) |
| [How long can an interval set survive successive midpoint deletions?](../pdf/deletion.pdf) | [TeX](deletion.tex) | [check_deletion.py](check_deletion.py) |

## Positive moments

| Paper | Source | Evidence |
| --- | --- | --- |
| [Positive moments at every fixed order for the three-term progression constraints](../pdf/positivity.pdf) | [TeX](positivity.tex) | [check_positivity.py](check_positivity.py) |
| [An exponential bound for positive moments with forbidden progressions](../pdf/masks.pdf) | [TeX](masks.tex) | [check_masks.py](check_masks.py) |
| [A converse estimate for positive moments with no three-term progression](../pdf/positive_upper.pdf) | [TeX](positive_upper.tex) | [check_positive_upper.py](check_positive_upper.py) |

## Density and progression length

| Paper | Source | Evidence |
| --- | --- | --- |
| [How long must a density drop persist?](../pdf/window.pdf) | [TeX](window.tex) | [check_window.py](check_window.py) |
| [Counting by matchings in residue classes and the loss at exceptional lengths](../pdf/counting.pdf) | [TeX](counting.tex) | [check_counting.py](check_counting.py) |
| [Prescribing nonzero errors in one large set without three-term progressions](../pdf/prescribe.pdf) | [TeX](prescribe.tex) | [check_prescribe.py](check_prescribe.py) |
| [Successive progression lengths on long intervals](../pdf/ratios.pdf) | [TeX](ratios.tex) | [check_ratios.py](check_ratios.py) |

## Reciprocal sums

| Paper | Source | Evidence |
| --- | --- | --- |
| [Reciprocal sums, weighted maxima and the two questions of Erdős](../pdf/reciprocal.pdf) | [TeX](reciprocal.tex) | [lean/README.md](lean/README.md) |

## Replay the finite checks

From the repository root, activate a Python 3.10+ virtual environment. Install a C++17 compiler with undefined-behavior sanitizer support. The scripts default to clang++ and accept CXX. Leave Python assertions enabled.

```sh
python -m pip install -e '.[research]'
sh output/erdos142_dec13/check.sh
```

The [driver](check.sh) runs in a POSIX shell. It uses a temporary directory, compares regenerated witnesses with the saved records and exits on the first discrepancy. For just the envelope certificate, run the following in the same environment.

```sh
(
  set -eu
  scratch=$(mktemp -d)
  trap 'rm -rf "$scratch"' EXIT
  sh output/erdos142_dec13/envelope/test.sh "$scratch" "$(command -v python)"
)
```

The [Lean audit](lean/README.md) uses its own pinned dependencies. To typeset the papers with Tectonic, run the following from the root. TeX support files may need downloading on the first run.

```sh
mkdir -p build/papers
for paper in output/erdos142_dec13/*.tex; do
  tectonic --untrusted -o build/papers "$paper" || exit 1
done
```
