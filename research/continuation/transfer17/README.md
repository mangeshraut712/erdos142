# Private checkpoint transfer17

Base 61362eb1fac09d59f0da5765848fceede614be73. All files are local. No external review, submission, priority claim or publication.

The finite result on page 1 is unconditional for prime k. The eight-site example on page 2 reaches the exact matching bound and passes the replacement test with zero original crossings. Its row lengths differ by one. The unbounded balanced construction illustrates simultaneous local replacements. Its saturation ratio is at most 4/5. Neither example refutes the asymptotic question.

Pages 3–4 assume joint17's hypothetical cutoff and the cited earlier implications. The uniform estimate concerns every subset in the short interval. The exterior witness bound allows arbitrary additional deletions. The equivalent flow formula is restricted to extra deletions within one specified right row. An upper bound contradicting the exterior witness requirement is missing. The fixed-factor gap and exclusion of isolated length sequences are unresolved.

Two independent internal reviews checked pages 1–2 and 3–4 respectively. No Lean formalization. Run sh verify.sh for checksums and exact Python replay. The tests scan all nonempty induced matchings for prime k in {3,5} and k through 13 as interval lengths. They test the available-site rank inequalities for every extra deletion, matching bounds with positive right side and clone identities at lengths divisible by k up to 10. All deletion choices for the examples at lengths 8 and 84 are tested. They do not verify any limiting implication. Rebuild the note separately with tectonic -C note.tex and sh diagnostics/preview.sh.
