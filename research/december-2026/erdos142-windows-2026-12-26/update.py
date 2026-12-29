from pathlib import Path
root=Path('../erdos142-offline')
def change(name,f):
    s=(Path('before')/name).read_text()
    assert (root/name).read_text()==s
    new=f(s)
    assert new!=s
    (Path('after')/name).write_text(new)
    (root/name).write_text(new)
def book(s):
    s=s.replace('The numerical model in AI.2 attains this order without actual site sets.', 'The model in AI.2 attains this order numerically. AJ excludes its exact large-length ranks by shared-site counting. A two-unit perturbation evades that test.')
    s=s.replace('| [Other routes]',r'''| [AJ. Sliding windows](#aj-shared-sites-in-sliding-residue-windows) | (158) couples the same occupied sites across strides. Equation (159) excludes the exact AI rank plateaus. | Obtain a loss robust to the perturbation in AJ.3 and to B1 sequences without plateaus. |
| [Other routes]''',1)
    return s.replace('## Evidence and recovery\n',Path('AJ.md').read_text()+'''
## Evidence and recovery

### Checks for AJ on 26 December 2026

The private sibling folder @../erdos142-windows-2026-12-26/@ contains the before and after documents, section, summary, sources, outputs and hashes. Use @LEAN=/path/to/lean ./run.sh@ with Lean 4.34.1 and Python 3. The toolchain used here came from the archived path recorded under AF.

* Lean checked nine lemmas on the window update, unit deficit, existence and uniqueness of the phase, one partition's cleared deficit bound, affine indexing, combining counts and two numerical consequences. The progression-family counting, partition construction, rounding approximation and asymptotic arguments remain written proofs.
* Python checked all subsets at lengths 5 through 13, progression lengths 3 through 5 and all positive parameters with four times their product smaller than the interval length. It added 4,000 seeded cases for lengths of progressions 3 through 6. The 197,440 cases included 98,034 free sets, 468,111 phase partitions and 322,882 individual charges. For sets with progressions the code used an explicit cover by first sites and checked the bound with the original short-edge counts. Minimum-cover existence and its use in (158) follow from the written proof.
'''.replace('@',chr(96)),1)
def summary(s):
    s=s.replace('erdos142-blocks-2026-12-26/tests.log','erdos142-windows-2026-12-26/tests.log',1)
    s=s.replace('**Exception count.**','''**Shared-site update.** [The window theorem](#what-shared-residue-incidences-rule-out) excludes the exact numerical rank profile in AI.2. Its conclusion is sensitive to additive errors of only two sites. The general B1 exclusion remains unproved.

**Exception count.**''',1)
    s=s.replace('The model has no established realization by actual subsets of $[N]$. The remaining step is to exploit a constraint that requires the same sites to realize the progression incidences across the different rows, or another property absent from the model.', 'The following result shows why the exact rank profile cannot come from actual subsets.')
    s=s.replace('## Evidence and limits',Path('summary.md').read_text()+'## Evidence and limits')
    return s.replace('| Remaining work |','''| [Window checks](../erdos142-windows-2026-12-26/Windows.lean) | Nine Lean lemmas verify parts of the finite argument. [Tests](../erdos142-windows-2026-12-26/tests.log) covered 197,440 cases. The full theorem and asymptotics are written proofs. |
| Remaining work |''',1)
change('ERDOS_142.md',book)
change('FINAL_SOLUTIONS_AND_PROOFS.md',summary)
change('RESEARCH_PLAN.md',lambda s:s.replace('**Block checkpoint',r'''**Shared-site checkpoint, 26 December.** [AJ](ERDOS_142.md#aj-shared-sites-in-sliding-residue-windows) rules out the exact AI profile using sliding windows. Use the perturbed profile in AJ.3 for the next test. A single unit of slack in the middle rank can absorb the entire free-set charge. Seek a bound that controls multiple window deficits jointly without paying that unit per window. The selected-length argument must work without assuming a plateau.

**Block checkpoint''',1))
