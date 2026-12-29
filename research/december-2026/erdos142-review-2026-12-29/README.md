# Workspace review and B1 restart checks

The [notebook](../erdos142-offline/ERDOS_142.md#bn-restarting-b1-at-a-short-row) contains the proof in [BN.md](BN.md). The selected lengths depend on the prescribed cutoff. The uniform upper estimate (259) remains open.

## Inventory before editing

[inventory.tsv](inventory.tsv) records size and SHA-256 for 4,932 regular files under all 27 preexisting project directories, including the local Git data. [inventory.log](inventory.log) reports each directory, file count, manifest entries, mismatches and missing files. All 596 entries in 22 manifests matched. The check covered paths and bytes, with selective mathematical review of the live files and older handoff. It did not validate every historical proof.

[git.log](git.log) lists dangling objects from a successful full Git integrity check. The three live Markdown files are outside the tracked snapshot. [joint17.tex](joint17.tex) is copied from research/continuation/joint17/note.tex at a7b1ae9a85961b61388ea6e60ca9bef9df2559fd. The system tar initially lacked a zstd command as recorded in archive.err. Streaming the archive through [stream.c](stream.c) with libzstd into tar -tf - listed 110,359 entries in archive.txt without extraction.

[previous.log](previous.log) records the successful run of the combined-259 check script before editing. Its audit expects that version of the live documents. Use this review's before/ files for comparison. The 13 earlier handoffs are checked byte for byte by audit.py.

## Reproduction

Run from this directory with Python 3.11 or later.

    python3 check.py | diff - checks.log
    python3 audit.py
    shasum -a 256 -c SHA256SUMS

[check.py](check.py) enumerates all subsets for each length through 16 for k from 3 to 6. It counts new progressions by final site and computes exact optimum scores for seven integer prices. It tests (291) for all strictly ordered price pairs and all shorter lengths. For each K the minimum tested density substitutes for the lower bound in (290), checking the row rounding and the second term in (295). In 66 cases replacing the rounded conclusion by the uncorrected ceiling estimate would fail. The script also checks iterated ceiling division through starting length 200. [Results](checks.log) verify finite algebra only. The asymptotic selection and termination arguments are analytic.
