from pathlib import Path
root=Path('../erdos142-offline')
def save(name,func):
    src=Path('before')/name
    s=src.read_text()
    assert s==(root/name).read_text()
    t=func(s)
    assert t!=s
    (Path('after')/name).write_text(t)
    (root/name).write_text(t)
def summary(s):
    s=s.replace('erdos142-join-2026-12-26/verification.txt','erdos142-blocks-2026-12-26/tests.log',1)
    s=s.replace('**Joining update.**',r'''**Exception count.** [The score bound](#how-tightly-b1-lengths-must-cluster) confines all fixed-excess lengths to $O(\sqrt J\log J)$ blocks among $J\le j<2J$. An explicit numerical model attains that order. Exclusion for genuine interval optimizers remains open.

**Joining update.**''',1)
    s=s[:s.index('### Why the selected-length')]+Path('summary.md').read_text()+'\n'+s[s.index('## Evidence and limits'):]
    return s.replace('| Remaining work |','''| [Block checks](../erdos142-blocks-2026-12-26/Block.lean) | Six Lean lemmas cover integer telescoping and step charging. [Numerical probes](../erdos142-blocks-2026-12-26/tests.log) test the model. The asymptotic comparison and minimizer arguments are written proofs. |
| Remaining work |''',1)
def notebook(s):
    s=s.replace('The priority is now to control those exceptions on B1 sequences.',r'''AI sharpens the block count to $O_{k,\delta}(\sqrt J\log J)$ for genuine fixed score excess. The numerical model in AI.2 attains this order without actual site sets.''')
    s=s.replace('| [Other routes]',r'''| [AI. Score excess by block](#ai-counting-blocks-with-genuine-score-excess) | (155) confines all fixed excesses to $O_{k,\delta}(\sqrt J\log J)$ blocks. This order is sharp for the stated numerical tests. | Find a constraint involving common site assignments that rules out the surviving clusters. |
| [Other routes]''',1)
    return s.replace('## Evidence and recovery\n',Path('AI.md').read_text()+'''
## Evidence and recovery

### Checks for AI on 26 December 2026

The private sibling folder @../erdos142-blocks-2026-12-26/@ contains the before and after documents, AI, the summary, source, logs and hashes. Use @LEAN=/path/to/lean ./run.sh@ with Lean 4.34.1 and Python 3. The toolchain used here was extracted from the archive path recorded under AF.

* Lean checked six integer lemmas including the sliding sum identity, its bound for a monotone integer potential and the small-modulus step charge. Real logarithms, prime estimates, rank comparisons, asymptotics, and the construction and selection arguments remain written mathematics.
* Python tested 100,000 increments, 125,250 product and split pairs and 15,532,032 modulus cases including 185 positive shortfalls. It used powers of two from 16 through 21 in the exponent, both reduced cutoffs and the stated cutoff when admissible. The 3,572,362 selection probes at 490 powers of two sample logarithmic offsets on a mesh of 1/64. They use floating point and omit exponentially small rounding terms. A separate 20 integer tests exercise the step charge at large sizes using test masses. The probes are diagnostics only. No model score is claimed to be the score of an arithmetic set.
'''.replace('@',chr(96)),1)
save('FINAL_SOLUTIONS_AND_PROOFS.md',summary)
save('ERDOS_142.md',notebook)
save('RESEARCH_PLAN.md',lambda s:s.replace('**Joining checkpoint',r'''**Block checkpoint, 26 December.** [AI](ERDOS_142.md#ai-counting-blocks-with-genuine-score-excess) proves the sharper score count and exhibits a numerical model saturating its order. For any proposed contradiction, check first whether it also applies to the model in (157). A useful next test must use additional information. For instance derive restrictions on how the same occupied sites can support the joint counts for intersecting residue classes, before summing away their identities.

**Joining checkpoint''',1))
