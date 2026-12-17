# Private checkpoint cost17

Base 61362eb1fac09d59f0da5765848fceede614be73. Local only. No external review or priority claim.

For triples, under the distribution assumption (1), a target containing a progression of fixed positive relative length with O(s) holes requires at least (4/9−o(1))s extra deletions. Page 3 also improves the constant by ε/18 at fixed length fraction ε. Page 4 obtains (1) for a sequence selected under the hypothetical joint17 cutoff. Page 5 shows sharpness over all fixed positive length fractions under (1) alone. A target giving a fixed proportional violation of the balanced cost inequality must therefore have more than O(s) holes on every such progression. This does not exclude irregular targets. The fixed-factor gap and isolated exceptions are open.

Two internal reviewers checked the argument. The qualitative triangle removal lemma is a standard input. The conditional application relies on joint17 and shelf17. No Lean formalization. Run sh verify.sh for checksums and exact Python replay. The tests cover endpoint erasures, residue injections, explicit spacing examples and finite sumset estimates. They do not test an actual exceptional sequence or certify limiting claims. Rebuild with tectonic -C note.tex and sh diagnostics/preview.sh.
