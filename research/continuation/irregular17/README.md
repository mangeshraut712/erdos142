# Private checkpoint irregular17

Base 61362eb1fac09d59f0da5765848fceede614be73. Local only. No external review, submission, priority claim or publication.

The zero-cost construction on page 3 satisfies cost17's fixed-modulus distribution test. The selected lengths need not be exceptional. The matching has s/r(n) approaching 1/150. Concentration is a sufficient condition for a cheap cut and also gives a direct pointwise strict gap. A general low-cost target need not come with a packing certificate. The random result is for independent fixed-probability inclusion on a prescribed sequence. It uses the small sumset lemma on page 2 of cost17. The conditional benchmark uses transfer17 and abundance17/cut.md. No argument forces concentration or a missing shift in the unrestricted case. The fixed-factor gap and isolated exceptions remain open.

Run sh verify.sh for checksums and exact Python replay. The script checks cyclic widths and shifts, small explicit labels, exterior midpoints for all internal matching survivor configurations at lengths 9,12,15,18, and a separate two-copy shift implication at lengths through 11. The checks do not establish existence at asymptotic lengths, probabilities or any saturation claim. No Lean formalization. Rebuild the PDF with tectonic -C note.tex and sh diagnostics/preview.sh.
