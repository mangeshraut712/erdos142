from pathlib import Path
src=Path('../moduli_review/PROOF.md').read_text().splitlines()
assert 'Consequently every hinge defect' in src[78]
src[78]=Path('hinge.txt').read_text().rstrip()
s='\n'.join(src)+'\n'
s=s.replace('Private audit, 15 December 2026.','Revised private proof, 15 December 2026.').replace('](inputs.py)','](../moduli_review/inputs.py)')
s=s.replace('The grid averaging, score construction, volume, padding and limiting steps are written mathematics.',r'''[AllLengths.lean](AllLengths.lean) absorbs the floor and type loss and embeds the padded words in the actual group. [Grid.lean](Grid.lean) proves the eventual 0.562123 conclusion from its explicit hypothesis Blocks, including translation averaging, injectivity, choice of dimension, and all lengths. Divide every torus coordinate by four to convert these period-four sets to the unit torus used in Lean. This is an additive homeomorphism and its pushforward of normalized product length is translation-invariant probability. Borel membership follows by the finite recursion with affine comparisons, representatives and translations. In the existential cut for Q′ one may intersect the witness interval with each affine segment and test its endpoints. The score on a finite subset extends by zero elsewhere without any measurability requirement on the score. The geometric construction of Blocks and the stronger liminf statement use written proofs.''')
s=s.replace('positive leading coefficient at zero','positive coefficient at its least nonzero degree')
s=s.replace('These cases include all equal-endpoint triples.',r'''These cases include all equal-endpoint triples. In a fixed set \(2x=2y\) permits both \((x,y,x)\) and \((y,x,y)\). The two weak inequalities force equal scores, so a branch giving strict gain cannot actually contain a repeated-endpoint triple. This also explains why the center lift bit must remain free in the equality analysis.''')
assert 'Consequently every hinge defect' not in s
Path('PROOF.md').write_text(s)
t=Path('../moduli_review/VOLUME.md').read_text()
for target in ('inputs.py','endpoint.py','endpoint.json'):
 t=t.replace(']('+target+')','](../moduli_review/'+target+')')
i=t.index('For the clipped ordinary window')
t=t[:i]+r'''Here is the stronger inductive comparison required for terminal cuts. In a low \(Z_i\) slice, \(i\ge10\), fix \(0\le a<1\) and divide its measure by \(c_*\mu^i\). On **each lift** of \(s\in[\max(0,V(a)-1),V(a))\) use the following comparison density with respect to \(ds\).
* Use zero in the unit gap \(|s-1|<e\) and on discarded low \(T_{i-1}(a)\) bands.
* For other \(s<1\) use \(X(a,s)/(4\mu)\) by the preceding slice estimate.
* For other \(s>1\) use \(M_\mu/(4\mu)\) by the free estimate in dimension \(i-2\).

Fubini on the two lifts gives this comparison on every measurable subset of the projection. The low ordinary update below proves that the sum of the two integrals reaches the target profile \(Z(a)\), including at \(i=10\) using the earlier base bounds. Thus a deletion leaves at least that target minus the **prescribed** integral on the deleted portion. A separate negative projection adds disjoint credit. No upper estimate on the actual deleted mass is needed.

'''+t[i:]
t=t.replace('in millionths. In the earlier',r'''in millionths. In particular extend the intermediate \(E\) row by this same value whenever \(\eta\ge1\), since then the \(\phi\) test is absent. The gap around one is still charged. In the earlier''')
t=t.replace('the two bottoms are at most',r'''the two bottoms are \(.772+h+\gamma\) and \(1-h\), respectively. Their order can reverse near \(h=.114\). For the nested comparisons both are at most''')
t=t.replace('## Starting the induction',r'''The independent [continuous comparison](../fresh_volume/REFEREE.md) and [cell implementation](../fresh_certificate/cells.cpp) give separate checks. The latter tests feasibility directly at the left admissible parameter and the remaining knots, then bisects for the final accepted height. Its direct floor at \(\mu\) is 663671, covering the ordinary cell input used in the former calculation.

## Starting the induction''')
assert 'intermediate' in t and 'reverse near' in t
Path('VOLUME.md').write_text(t)
