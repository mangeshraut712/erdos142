# Reproducing the repair tests

The working document is `../erdos142-offline-20260906/ERDOS_142.md`. The two versions in this folder bracket the AA through AD update. The mathematical hypotheses, statements, examples and proof limits are in `after.md`. All masks use bit zero for the left endpoint. Nothing in the checks below establishes a solution to Erdős 142.

## Integrity and environment

Run the following in this directory. The second comparison assumes no later edits to the working document. The tools used here were Python 3.15.3 with the standard library, clang++ with C++17, and local Rattle revision `3237c1496bb7566637d2bacf51c67d8c984d4e56`. Set `ANTT` to that checkout's `antt` directory with both `antt` and `antt-core` built. Neither network access nor installation is required for the Python and C++ checks.

```sh
shasum -a 256 -c SHA256SUMS
cmp after.md ../erdos142-offline-20260906/ERDOS_142.md
export PYTHONDONTWRITEBYTECODE=1
python3 audit.py
```

To regenerate files, work in a separate copy, preserving the original log inputs and manifest here. Some checks can take tens of minutes. Keep assertions enabled. Use the standard shell to run the commands below.

```sh
work=$(mktemp -d)
cp -R . "$work/run"
cd "$work/run"
```

## Formal checks

```sh
sh lower.sh
sh proof.sh
sh pay.sh
sh lift.sh
```

Each creates a temporary project, generates `Rows.antt`, checks it without a cache, exports a standalone proof, removes duplicate built-in Prim blocks using `replay.py`, replays with `antt-core --kernel new --allow-native-ext nat -j 1` and tests altered statements. A successful run ends with intentional tactic failures or type mismatches on these alterations. Each script checks the error type and declaration. The logs retain source and core checksums. The four generators are `lower.py`, `generate.py`, `pay.py` and `liftproof.py`. The shared imports are in `src`. This is not a second kernel. AnTT proves the supplied arithmetic implications, including finite incidence inequalities. It assumes the tabulated minima, correct lists, price conditions and stated inputs. The separate programs check those finite data. Selections, real estimates, expectations and limiting arguments are in the document.

## Independent interval computation

The earlier archive `../erdos142-connect-2026-12-23` provided the tables and original enumerators. Its manifest was checked before the work, recorded in `prior`. This folder has local copies of the input tables, triple span representatives and helper modules. The checked ranges end at 52, 48, 58, 58 and 62. Rows beyond a stated endpoint in an input file do not extend a claim.

```sh
clang++ -O3 -std=c++17 interval.cpp -o "$work/interval"
"$work/interval" 3 52 <front3 >"$work/check3"
"$work/interval" 4 48 <long4 >"$work/check4"
"$work/interval" 5 58 <long5 >"$work/check5"
"$work/interval" 6 58 <long6 >"$work/check6"
"$work/interval" 7 62 <long7 >"$work/check7"
python3 negative.py
python3 split.py
```

`interval.cpp` first recounts a witness for every putative minimum by shifted intersections. For a lower bound it can insist on both endpoints, by induction on the interval and monotonicity of the supplied table. It branches alternately at the left and right, breaking only reflection symmetry. The undecided sites remain an interval. Add to its known internal minimum the complete edges and a lower bound from edges needing one or two more sites. For two-site terms use $x_ix_j\ge x_i+x_j-1$ on bits. The smaller sums of sorted coefficients give valid bounds for every remaining cardinality. Take the stronger of this and the one-site bound, never their sum. A contradiction fails an assertion. Columns in `interval3` through `interval7` are progression length, interval length, search nodes and elapsed seconds. Only the last column depends on timing. `negative.py` uses the undefined-behavior sanitizer through 24 and requires rejection of both a bad count and a valid but nonminimal witness.

## Quadratic price intervals

```sh
clang++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=undefined repairs.cpp -o "$work/solve"
python3 cases.py | "$work/solve" >"$work/range"
cmp range "$work/range"
python3 analyze.py range
python3 critical.py range
python3 greedy.py
python3 common.py
python3 recount.py
python3 phase.py
python3 stripe.py
python3 findgrid.py
python3 contract.py
python3 twins.py
python3 holes.py
python3 lifts.py
```

The four `range` lines for each case are the lower outward, lower inward, upper inward and upper outward prices, including repeats. Columns are $k,N,t,B,e$, scaled price, denominator, scaled initial signed bill, scaled minimum bill, deletion mask and visited nodes. The common-deletion search prints one witness with a tie-breaking order that may differ from the proof. `critical.py` checks the continuous crossing intervals. `recount.py` independently clips the pattern polygons and derives words from the two endpoints. `contract.py` exercises the maps and both invalid relaxations. `twins.py` reconstructs the finite equal-data examples. `lifts.py` checks the block labels of both constructions, actual copied rows and the full single-site example.

The following more expensive comparison retains all signed words for triples. Its input prices are distinct within each mask-height group. Results at or above the cutoff are censored to one scaled unit beyond the integer part of the logarithmic benchmark. The mask at that cutoff need not attain the reported number. `offset.py` rechecks every successful witness and the rational rounding of each cutoff. A preliminary run generated some longer-progression data too. Only its complete triple output was retained.

```sh
clang++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=undefined fullsolve.cpp -o "$work/fullsolve"
python3 full.py | "$work/fullsolve" >"$work/full3"
cmp full3 "$work/full3"
python3 offset.py
```

## Cubic price intervals and weighted certificates

```sh
python3 cube.py 2>"$work/cubic.mask" | "$work/solve" >"$work/cubic"
cmp cubic.mask "$work/cubic.mask"
cmp cubic "$work/cubic"
python3 cube.py check <cubic
clang++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined allcube.cpp -o "$work/allcube"
cut -d' ' -f1-4 cubic.mask | "$work/allcube" >"$work/tied3"
cmp tied3 "$work/tied3"
python3 cube.py ties 2>"$work/ties.mask" | "$work/solve" >"$work/ties.cost"
cmp ties.cost "$work/ties.cost"
python3 cube.py check <ties.cost
python3 cube.py ties full 2>"$work/entire.mask" | "$work/solve" >"$work/entire.cost"
cmp entire.cost "$work/entire.cost"
python3 cube.py check <entire.cost
python3 dual.py
python3 strong.py
sh pay.sh
```

`cubic.mask` lists the representative masks with feasible cubic prices. The first four fields are $k,N,m,e$. `allcube.cpp` enumerates all tied complements at those sizes. It records the number of ties and visited nodes in `ties.log`. The `*.cost` solver files use the same columns as `range` except that there is only one price per case. The unscreened solver preserves parallel charges when old and signed supports coincide. The older partial result before that correction is excluded. In `dual.cost` each prefix $k,N,t,B,e,D,f$ is followed by pairs of support mask and assigned integer weight, scaled by denominator $D$ with per-site cap $f$. `pay.py` validates this table against an independent support generator and supplies the incidence rows to AnTT. The replay checks the linear lower certificate at the lower free-rank price. Monotonicity extends it to the entire feasible interval. The real bounds on the logarithms are evaluated separately by `strong.py` and `critical.py`.

