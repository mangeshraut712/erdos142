# Private checkpoint band17

Base 61362eb1fac09d59f0da5765848fceede614be73. Local only. No submission, publication, priority claim or external peer review.

The proof compares the worst fixed-factor bands with one smaller-interval rank test. It proves equivalence, without establishing a successful Q. Failure forces simultaneous asymptotic linearity of free numbers and saturation on a sequence at every fixed proportional scale. On that sequence the elementary row replacement gain cannot be proportional even with mixed constraints removed. The isolated joint17 cutoff implies failure of the fixed-factor gap. Its converse is not established, nor does the note show that arbitrary exceptional lengths meet that cutoff. Two independent internal reviewers checked the written reduction and the conditional application. No Lean formalization.

## Finite challenge

The stronger speculative inequality k M(Qm) ≤ Q r(m) for Q≥2 would suffice. This was tested in the following ranges only. No counterexample appeared.

- test.py computes r and M for k from 3 through 6 and lengths through 22 by extending partial sets in increasing order. It allows isolates while extending. A new edge must end at the new site, and two new edges or any overlap with an old edge permanently invalidates a branch. All subsets through length 13 are enumerated independently for comparison. All factorizations through length 22 are checked in validate.py.
- inputs.py forms 174 further tests with m≤22, Q≥2 and 22<Qm≤55 for triples or ≤44 for k from 4 through 6, excluding r(m)=m where disjointness suffices.
- search.cpp asks for floor(Q r(m)/k)+1 labels. It explores increasing lists of disjoint labels, rejecting any extra progression. For triples the forbidden mask excludes sites completing two previous sites and the pair loop tests two new sites against one old. For longer progressions every newly formed extra progression meets the new label and is checked through its sites. Any subset of labels of an induced matching is induced, so pruning is hereditary. Mask sizes limit this program to lengths ≤63. Negative cases are computational results without separate proof certificates.
- validate.py checks the output and also runs 223 independent positive and negative threshold comparisons against the small maxima. It reconstructs all progressions on every returned positive witness.

Run sh verify.sh for hashes and replay. Rebuild the PDF separately with tectonic -C note.tex and sh diagnostics/preview.sh.
