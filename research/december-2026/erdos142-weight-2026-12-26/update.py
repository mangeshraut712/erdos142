from pathlib import Path
root=Path('../erdos142-offline')
def change(name,f):
    s=(Path('before')/name).read_text()
    assert (root/name).read_text()==s
    t=f(s)
    assert t!=s
    (Path('after')/name).write_text(t)
    (root/name).write_text(t)
def book(s):
    s=s.replace('The aggregate B1 exclusion remains open.', 'AN bounds the qualifying weight from a single shorter score and tests the argument with integer step counts. The aggregate B1 exclusion remains open.',1)
    s=s.replace('| [Other routes]',r'''| [AN. Qualifying weight](#an-how-one-short-interval-can-supply-many-primes) | (173) counts disjoint prime ranges. The model (176) passes the step comparisons with only $O(t)$ qualifying weight. | Derive (172) at sufficient scale or exploit exact restrictions of a common set. |
| [Other routes]''',1)
    return s.replace('## Evidence and recovery\n',Path('AN.md').read_text()+r'''
## Evidence and recovery

### Checks for AN on 26 December 2026

The sibling folder @../erdos142-weight-2026-12-26/@ preserves both versions, the section and summary, the update script and the [exact checks](../erdos142-weight-2026-12-26/verify.py). Run @python3 verify.py@ there. These checks supplement the written proofs.

* For $2\le n\le N\le150$ and five rational tolerances, 81,633 prime inclusions passed disjointness and multiplier checks, 55,479 beyond the initial segment.
* Direct subset scores for $3\le k\le5$, $k\le N\le16$ gave 29,754 partition comparisons on positive-excess cases at $H=5,64,524288$. There were 136 strict qualifications certified by the extra intervals with $\eta=1/10$, counting parameter choices.
* Independent rational densities in (176) gave 77,124 step comparisons including 4,911 with positive child counts. The ramp asymptotics, B1 selection and prime number theorem application are written arguments.
'''.replace('@',chr(96)),1)
def summary(s):
    s=s.replace('erdos142-threshold-2026-12-26/verify.log','erdos142-weight-2026-12-26/verify.log',1)
    s=s.replace('**Inequality (166).**',r'''**Qualifying primes.** [One shorter score](#a-lower-bound-on-qualifying-prime-weight) can certify several disjoint prime ranges. The B1 numerical conditions still permit only $O(t)$ qualifying weight even with consistent upper bounds on child step counts. Exclusion for actual sets remains open.

**Inequality (166).**''',1)
    s=s.replace('## Evidence and limits',Path('summary.md').read_text()+'\n## Evidence and limits')
    return s.replace('| Remaining work |','''| [Prime weight checks](../erdos142-weight-2026-12-26/verify.log) | 29,754 partition comparisons, 136 strict qualifications and 77,124 numerical step comparisons. |
| Remaining work |''',1)
change('ERDOS_142.md',book)
change('FINAL_SOLUTIONS_AND_PROOFS.md',summary)
change('RESEARCH_PLAN.md',lambda s:s.replace('**Threshold checkpoint',r'''**Prime weight checkpoint, 26 December.** [AN](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) counts the primes certified by one shorter interval. Seek witnesses at common $t,\eta$ and count their union without multiplicity. The model (176) survives comparisons of integer step counts even under repeated subdivision. A possible next test is to retain the exact occupancy and edge counts of the restricted parent set in each row, including how the same occupied pairs determine triples across different moduli.

**Threshold checkpoint''',1))
