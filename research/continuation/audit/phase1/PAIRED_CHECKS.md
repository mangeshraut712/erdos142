# Local verification of the paired-slot audit

The core audit and optimization are in PAIRED_AUDIT.md. The finite sampling version for all ambient groups is in PAIRED_SAMPLING.md. Dependencies are the current physical expansion and character estimates, the proof of (se:weighted) and the conditional entropy inequality (sb:info), for which the sampling adaptation is supplied. The fractional powers use only symmetry and Cauchy–Schwarz at each merge.

The checks can be run in this directory.

* sh lean_check.sh PairedAudit.lean verifies six arithmetic statements used in the entropy split, telescope, weighted recursion and final level recurrence. Its recorded output is paired_audit.log.
* PYTHONDONTWRITEBYTECODE=1 python3 paired_audit_check.py checks the two conditional information identities and the coefficient 3 by comparing exact rational exponentials of entropies for 64 joint laws. It also checks weighted tilts, normalizers and subtree marginals for 48 small finite laws with rational Fourier powers. The last tests check the numerical recurrence weights and finite-horizon parameters.
* PYTHONDONTWRITEBYTECODE=1 python3 paired_sampling_check.py checks 464 frequency grids, 2320 bounds on sums in unions of progressions and 2980 difference-representative families. The large-sieve argument itself uses Parseval and integration of the derivative, as proved on paper.

The mathematical proof is written and is supplemented by these Lean and finite checks. The full entropy and Fourier arguments remain outside Lean.
