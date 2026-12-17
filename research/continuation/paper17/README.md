# A common exponential lower bound for three-term progression-free sets in powers of cyclic groups

Open review draft, 17 December 2026. Mangesh Raut. Released for scrutiny as part of the open notebook. No submission or peer review is implied. AI-assisted drafting and verification. Priority and independent mathematical review remain open.

For each fixed integer m ≥ 2 the proposed common lower rate is 562123001/10^9. The smaller constant 562123/10^6 gives an eventual bound with a dimension threshold depending on m. Only three distinct elements are forbidden. This concerns powers of cyclic groups. It does not resolve the interval asymptotic in Erdős problem 142.

## Reproduce offline

Extract into a new directory. From that directory run

    shasum -a 256 -c SHA256SUMS
    sh verify.sh > replay.log
    cmp check.log replay.log

The checker uses Python 3 standard libraries and clang++ with C++17, signed 128-bit arithmetic and UBSan. Tested with Python 3.15.2 and Apple Clang 21. Set CXX to a compatible compiler if needed. The checker uses a temporary directory and runs with assertions enabled. No package installation or network calls are part of verification.

Build the manuscript with Tectonic and the requisite TeX packages cached.

    tectonic -C main.tex

This builds the manuscript with its tables. To recreate the distribution PDF, put the separate AllModuli.zip beside main.pdf and run

    pdfattach main.pdf AllModuli.zip AllModuli.pdf

## Review priorities

1. Check the midpoint induction in construction.tex and score.tex. Pay special attention to the mixed wrap and repeated endpoints at even moduli.
2. Compare the signed and ordinary integrals in mass.tex against the actual surviving domains. Check the free branch at eta ≥ 1 and initialization of the signed Z slice at dimension ten.
3. Check the handoff from each finite inequality to the interpolation and gap allowances. The scripts certify arithmetic for one fixed witness. They do not parse the full manuscript or prove the mathematical reductions.
4. Check priority separately, including implicit transfers of existing constructions to multiples of four.

The payload includes the exact profile, both plane tables, source code and reference output. Manuscript sections 3–7 contain the argument and Appendix B maps finite checks to files. No Lean verification is claimed. The SHA256 list checks file integrity only.

Based on the historical research checkpoint alongside repository revision 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. That revision identifies the underlying checkout and does not contain this draft. NOTICE and LICENSE accompany the inherited material.
