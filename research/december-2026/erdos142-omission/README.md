# Ordinary omissions and mixed covers

[Section BR](../erdos142-offline/ERDOS_142.md#br-using-ordinary-progressions-to-pay-for-mixed-words) gives the proof. [BR.md](BR.md) is the inserted section.

    python3 check.py | diff - checks.log
    python3 audit.py
    shasum -a 256 -c SHA256SUMS

[check.py](check.py) enumerates every triple-score optimizer through lengths 3 to 11 at prices 1, 6/5, 3/2 and 19/10. For optimizers with at least one edge it constructs mixed rows for both parent lengths and three height pairs by target progressions and by source equations. For at most six labelled rows, including empty families, all partitions into groups with a common site are checked by maximum weighted matching via subset recursion. Their minimum is compared with independent enumeration of omissions and exact resource covers for the retained rows. The nine omission outcomes for the eight-site example are evaluated separately with caps. [find.py](find.py) contains the example search and resource recurrence. [Results](checks.log) are finite checks only.

The previous price-integral audit passed before this insertion. The current audit compares the starting documents with that saved version and checks the updated files and tags.
