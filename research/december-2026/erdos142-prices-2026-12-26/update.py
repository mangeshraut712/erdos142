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
    s=s.replace('B1 need not have such plateaus.', 'B1 need not have such plateaus. AL compares all prices on the same residue tests and excludes the earlier two-line score family. It leaves the general B1 exclusion open.',1)
    s=s.replace('| [Other routes]','''| [AL. All prices](#al-one-set-of-residue-tests-for-the-entire-price-interval) | (163) bounds simultaneous shortfalls without assuming flat ranks. AL.3 excludes the AI and AK.4 two-line scores. | Force (166) on actual optimizers, accounting for the alternative numerical curve in AL.4. |
| [Other routes]''',1)
    return s.replace('## Evidence and recovery\n',Path('AL.md').read_text()+r'''
## Evidence and recovery

### Checks for AL on 26 December 2026

The private sibling folder @../erdos142-prices-2026-12-26/@ contains the source, section, summary, before and after documents, outputs and checksums. Use @LEAN=/path/to/lean ./run.sh@ with Lean 4.34.1 and Python 3. The toolchain came from the archived path recorded under AF.

* Lean checked six integer lemmas covering the strict trigger, the increase bound after clearing denominators, accumulation, sum interchange, scaling and the joint budget given the row and step bounds. The optimizer selection on segments, identification of internal progressions, model calculations and limits are written proofs.
* Exact rational enumeration computed minimum edge counts at each size for $3\le k\le5$ and $k\le N\le14$. It used $H=64$ and factors $1,3/2,3,8,64$. The program included the breakpoints of the full and reduced-price row envelopes. It tested 18,948 endpoint comparisons in 165 families, with 283 positive-edge segments having tied optimizing sets and 104 positive modulus gaps. It checked the individual integral bounds even with the least internal count among ties for each modulus, and the joint bound for unit weights on primes. No asymptotic inference is made from these ranges.
'''.replace('@',chr(96)),1)
def summary(s):
    s=s.replace('erdos142-energy-2026-12-26/tests.log','erdos142-prices-2026-12-26/tests.log',1)
    s=s.replace('**New result.** [The squared','''**Nonflat profiles.** [The all-price comparison](#a-comparison-for-nonflat-density-profiles) rules out the earlier two-line score family. A different numerical curve passes this comparison, leaving the general exclusion open.

**Squared deviations.** [The squared''',1)
    s=s.replace('## Evidence and limits',Path('summary.md').read_text()+'\n## Evidence and limits')
    return s.replace('| Remaining work |','''| [All-price checks](../erdos142-prices-2026-12-26/Price.lean) | Six Lean lemmas verify arithmetic steps. [Exact tests](../erdos142-prices-2026-12-26/tests.log) cover 18,948 endpoint comparisons. The full argument and stress tests are written proofs. |
| Remaining work |''',1)
change('ERDOS_142.md',book)
change('FINAL_SOLUTIONS_AND_PROOFS.md',summary)
change('RESEARCH_PLAN.md',lambda s:s.replace('**Squared-window checkpoint','''**Nonflat checkpoint, 26 December.** [AL](ERDOS_142.md#al-one-set-of-residue-tests-for-the-entire-price-interval) proves a common comparison across all prices. The earlier two-line score model fails it. Use AL.4 for a new numerical test. The immediate target is a lower bound on the missing row score in (166), or a contradiction from the simultaneous row optimizers when that shortfall stays small. Keep the rank gain and the reduced-price score gain separate.

**Squared-window checkpoint''',1))
