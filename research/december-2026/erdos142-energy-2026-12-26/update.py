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
    s=s.replace('A two-unit perturbation evades that test.', 'AK rules out the two-unit perturbation and all fixed additive errors on those plateaus. B1 need not have such plateaus.')
    s=s.replace('| [Other routes]',r'''| [AK. Squared deviations](#ak-squared-window-deviations-overcome-bounded-additive-errors) | (161) holds for ranks and scores. It excludes the two-site modification of AI. | Treat nonflat profiles without assuming an earlier plateau. |
| [Other routes]''',1)
    return s.replace('## Evidence and recovery\n',Path('AK.md').read_text()+'''
## Evidence and recovery

### Checks for AK on 26 December 2026

The private sibling folder @../erdos142-energy-2026-12-26/@ contains the document versions, proof, summary, Lean source, diagnostics, logs and checksums. Use @LEAN=/path/to/lean ./run.sh@ with Lean 4.34.1 and Python 3. The Lean toolchain came from the archive location recorded under AF.

* Seven Lean lemmas checked integer sum manipulations, the positive and negative bounds given the covering identities, squared-sum arithmetic and a variance inequality. The covering constructions, Fourier argument, interpretation for optimizers and asymptotic deductions are written proofs.
* Python used exact scaled integers on 15,902 sequences and 163,020 rows. All binary sequences of lengths 9 through 13 tested the intermediate estimates at unit window length. Thirty larger weighted and periodic cases met the full size hypothesis and tested (160), including windows longer than the minimum gap. The finite tests use the largest actual long-progression deviation. They do not compute the unknown large ranks. A separate integer check verified the parameter conditions and contradiction with squared tolerance 9 at five dyadic plateaus with indices 68, 100, 132, 260 and 516.
'''.replace('@',chr(96)),1)
def summary(s):
    s=s.replace('erdos142-windows-2026-12-26/tests.log','erdos142-energy-2026-12-26/tests.log',1)
    s=s.replace('**Shared-site update.**','''**New result.** [The squared window bound](#a-bound-that-survives-the-two-site-perturbation) rules out every bounded additive perturbation of the model's flat intervals. A proof for general B1 sequences remains open.

**Shared-site update.**''',1)
    s=s.replace('## Evidence and limits',Path('summary.md').read_text()+'\n## Evidence and limits')
    return s.replace('| Remaining work |','''| [Squared deviations](../erdos142-energy-2026-12-26/Energy.lean) | Seven Lean lemmas check arithmetic components. [Window tests](../erdos142-energy-2026-12-26/tests.log) and [plateau checks](../erdos142-energy-2026-12-26/exact.log) supplement the written proof. |
| Remaining work |''',1)
change('ERDOS_142.md',book)
change('FINAL_SOLUTIONS_AND_PROOFS.md',summary)
change('RESEARCH_PLAN.md',lambda s:s.replace('**Shared-site checkpoint',r'''**Squared-window checkpoint, 26 December.** [AK](ERDOS_142.md#ak-squared-window-deviations-overcome-bounded-additive-errors) excludes the bounded perturbation of AJ.3. Stop using that profile as a surviving test. Use AK.4 to test any argument based only on the largest rank deviation. The open problem is to control nonflat profiles on the same selected lengths, possibly by retaining the individual stride contributions before taking the maximum over lengths.

**Shared-site checkpoint''',1))
