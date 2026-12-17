# Erdős 142 matching bounds

**Research status · 17 December 2026 · Open**

These three AI-assisted working notes study a sufficient route through induced matchings of arithmetic progressions. They have received internal mathematical and computational review. No external peer review or end-to-end formal verification is claimed. The notes do not establish the asymptotic formula in Erdős problem 142.

For fixed $k\ge3$, let $r_k(m)$ be the largest size of a subset of $[m]=\{0,\dots,m-1\}$ with no nonconstant $k$-term arithmetic progression. Let $M_k(n)$ count the maximum number of disjoint progressions whose union contains no further progressions.

## Results and limits

| Working note | Result | Scope |
|---|---|---|
| [Fixed-factor intervals](band17/note.pdf) · [Files](band17/README.md) | The interval gap is equivalent to a uniform inequality at one multiplier. | No successful multiplier is established for all base lengths. |
| [Subadditivity](fixed17/note.pdf) · [Files](fixed17/README.md) | For the least prime factor $p$ of $k$, the stronger inequality $kM_k(Qm)\le Qr_k(m)$ holds for every $Q\ge2$ when $m\le(k-1)p$. | The computational extension for triples reaches $m=22$ for every multiplier. |
| [Exact tilings](tile17/note.pdf) · [Files](tile17/README.md) | Exact partitions bound the contribution of steps divisible by prime powers. | For triples and $Q=60$, the two finite ranges below follow analytically. |

For triples the ratio $2M_3(60m)/(60r_3(m))$ is at most $20/23$ through $m=103{,}766{,}362{,}376$ and at most $1807/1837$ through $m=19{,}381{,}424{,}329{,}554{,}463{,}401{,}825{,}600$. The test script checks the integer constants and small examples. The proof covers the full stated ranges.

## Next proof obligation

Find one fixed integer $Q\ge2$ and one fixed $0<\epsilon<1$, allowed to depend on $k$, such that for **every** integer $m\ge1$,

$$
(k-1)M_k(Qm)\le (1-\epsilon)Q r_k(m).
$$

Start with the last two pages of the tiling note. Any proposed extension must control large base lengths where almost all steps can be divisible by the least common multiple of the integers through $Q$. The supremum over base lengths cannot be exchanged with the limit in $Q$. Even a proof of this matching inequality would still require an argument connecting the gap to all exceptional lengths of the original problem.

## Reproduction

From the repository root, run `sh output/erdos142_matching/verify.sh` with Python 3.10 or newer, a C++17 compiler, and `shasum`. The script checks the paper manifests and replays finite computations in a temporary directory. Each note includes its TeX source. For background, see the [sparse-counts paper](../erdos142_sparse_counts/README.md).
