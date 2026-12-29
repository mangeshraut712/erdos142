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
    s=s.replace('It leaves the general B1 exclusion open.', 'AM gives an exact individual-prime test for (166). The aggregate B1 exclusion remains open.',1)
    s=s.replace('| [Other routes]',r'''| [AM. Threshold for (166)](#am-an-exact-threshold-for-166) | (168) decides each prime. (169) is sufficient at the endpoint and (170) controls all tolerances together. | Force a contradiction from B1 using the total qualifying weight, or violate the necessary rank inequality (171). |
| [Other routes]''',1)
    return s.replace('## Evidence and recovery\n',Path('AM.md').read_text()+r'''
## Evidence and recovery

### Checks for AM on 26 December 2026

The private sibling folder @../erdos142-threshold-2026-12-26/@ contains the notebook versions, summary, section, programs, checksums and logs. Run @LEAN=/path/to/lean ./run.sh@ with Lean 4.34.1 and Python 3. The archived toolchain path is recorded under AF.

* Lean checked seven arithmetic lemmas after clearing denominators, including comparisons of individual lines, the rank obstruction, interpolation, the sampling implication given its expectation bound, and summation. The inverse construction, probabilistic argument, integration and asymptotic interpretation remain written proofs.
* For $3\le k\le5$, $k\le N\le15$, Python compared direct subset minima with independently combined row minima on 305 profiles. Exact rational calculations used $H=2,5,12,64$ and the original price, retaining positive excess cases. They tested 3,717 thresholds at tolerances $1/10,1/2,3/4$ and 19,083 comparisons with direct score maximization. There were 1,030 strict successes and 357 positive thresholds checked at equality, all rejected by the strict test there. Lower sums for the integral bound were checked in 1,239 cases. The rank-only inequality (171) passed 540 checks with unit, modulus and prime-indicator weights, 282 having positive left side. The five-site example at the original price was checked separately.
'''.replace('@',chr(96)),1)
def summary(s):
    s=s.replace('erdos142-prices-2026-12-26/tests.log','erdos142-threshold-2026-12-26/verify.log',1)
    s=s.replace('**Nonflat profiles.**','''**Inequality (166).** [The exact threshold](#exactly-when-a-prime-satisfies-166) characterizes each prime and gives a sufficient test using shorter free ranks. The weighted contradiction required for all B1 sequences is still missing.

**Nonflat profiles.**''',1)
    s=s.replace('## Evidence and limits',Path('summary.md').read_text()+'\n## Evidence and limits')
    return s.replace('| Remaining work |','''| [Threshold checks](../erdos142-threshold-2026-12-26/Threshold.lean) | Seven Lean arithmetic lemmas and [19,083 exact comparisons](../erdos142-threshold-2026-12-26/verify.log) supplement the written argument. |
| Remaining work |''',1)
change('ERDOS_142.md',book)
change('FINAL_SOLUTIONS_AND_PROOFS.md',summary)
change('RESEARCH_PLAN.md',lambda s:s.replace('**Nonflat checkpoint',r'''**Threshold checkpoint, 26 December.** [AM](ERDOS_142.md#am-an-exact-threshold-for-166) separates the individual strict test from the required prime weight. An endpoint test is only sufficient. Use the exact inverse ratios in (168) and compare the same tolerances with (170). The next missing input is an upper bound on enough shorter rank or row-score curves under B1. A single successful prime or another upper bound on the qualifying weight does not prove that input.

**Nonflat checkpoint''',1))
