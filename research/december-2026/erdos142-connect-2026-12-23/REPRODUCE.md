# Reproducing sections Q through Z

The working document is `../erdos142-offline-20260906/ERDOS_142.md`.
This directory preserves the inputs and evidence for the 23 December update.
`before.md` is the previous snapshot. `after.md` is the updated document.
The derivations, mathematical scope and remaining gap are in that document.

## Check the saved artifacts

From this directory run the following commands.

```sh
shasum -a 256 -c SHA256SUMS
cmp after.md ../erdos142-offline-20260906/ERDOS_142.md
```

The comparison assumes the working document has not received later edits.

## Repeat the principal calculations

Use a local checkout of Rattle at revision
`3237c1496bb7566637d2bacf51c67d8c984d4e56` with `antt` and `antt-core`
built in its `antt/target/debug` or `antt/target/release` directory.
Set `ANTT` to the absolute path of that checkout's `antt` directory.
The recorded runs used Darwin arm64, Python 3.15.3 with its standard library,
Apple clang 21.0.0 and the native natural-number extension.
Keep Python assertions enabled.

```sh
export ANTT=/absolute/path/to/rattle/antt
export PYTHONDONTWRITEBYTECODE=1
./verify-all.sh
python3 readback.py
```

`verify-all.sh` runs the seven checks recorded in `aggregate.log` in a fresh
temporary directory. It compares counts and hashes with the saved logs.
The scripts use temporary directories for the AnTT projects and compiled code.

| Program | Evidence and limitations |
|---|---|
| `run.sh` | Rebuilds the principal proof, compares the standalone export, runs the negative tests and checks the enumerations, repair tables and samples. See `validation.log`. |
| `wide.sh` | Generates the two larger triple certificates. See `wide.log`. |
| `unique.sh` | Verifies the four-term example including its optimality and the 16 repair values. See `unique.log`. |
| `grid.sh` and `grids.py` | Check the window and grid arithmetic and finite tests. See `grid.log` and `grids.log`. |
| `refine.sh` and `refinement.py` | Check the residue arithmetic and finite tests. See `refine.log` and `refinement.log`. |
| `readback.py` | Checks the inputs of the generated certificates against separately calculated progressions and weights. See `readback.log`. |

Replay uses the same AnTT kernel with native naturals. `replay.py` removes
duplicate built-in primitive declarations and checks that all project
declarations are retained. The analytical or asymptotic results are written
proofs. None of these runs establishes N.12 or Erdős #142.

## Inputs and longer runs

The files `history`, `front3` and `spans` match the previous exchange archive.
`ranks2` and `long4` through `long7` match the earlier price archive.
`prior` records the check of the preceding snapshot. All required input
tables are included here.

The optional `./rebuild.sh` runs the four complete price-one searches from
scratch. It can take much longer than the seven checks. The ordinary
workflow rechecks the saved results, reconstructs all price-one optimizers
and reruns smaller inputs under undefined-behavior checks. The optional
wrapper itself was not part of that replay. For the longer progressions,
`repairs.cpp` and `dualcheck.py` are the complete checks. The much slower
unpruned comparison in `higher.py` was stopped during the seven-term run.

