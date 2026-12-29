from pathlib import Path
root=Path('../erdos142-offline')
out=Path('after')
out.mkdir(exist_ok=True)
names=['ERDOS_142.md','FINAL_SOLUTIONS_AND_PROOFS.md','RESEARCH_PLAN.md']
old=[Path('before',n).read_text() for n in names]
for n,v in zip(names,old):
    assert (root/n).read_text() in [v,(out/n).read_text() if (out/n).exists() else v]
book,final,plan=old
def add(s,needle,value):
    assert s.count(needle)==1,needle
    return s.replace(needle,value+needle)
be='#be-testing-259-by-residue-classes'
book=add(book,'**Odd heights.**',f'''**Testing (259).** [BE]({be}) separates the column costs from actual crossings. On a B1 sequence (264) forces modular progressions for all maximum half-sets on most levels and moduli in the stated sampling scheme. The cost of the realized words remains open.

''')
book=add(book,'| [Other routes]',f'| [BE. Testing (259)]({be}) | (260) gives the exact capped cost. (264) constrains all maximum sources simultaneously. | Bound the realized crossings together with the internal column costs. |\n')
book=add(book,'## Evidence and recovery\n',Path('BE.md').read_text().strip()+'\n\n')
book=add(book,'### Checks for BD on','''### Checks for BE

The [audit](../erdos142-columns-259/check.py) enumerates 270 maximum triple-free sets on lengths 3 through 18. The [log](../erdos142-columns-259/checks.log) records 15,510 clipped column identities, 91,770 source and 6,464 parent constructions checked against exact ranks. On the smaller cases it verifies 124 cost sandwiches and evaluates 248 capped costs at demands one and two, comparing with direct pair enumeration for two heights. It checks the odd-modulus transitions through 14 levels. The finite audit does not prove the asymptotic estimate.

''')
final=final.replace('[Latest finite checks](../erdos142-odd','[Latest finite checks](../erdos142-columns-259/checks.log) · [Odd heights](../erdos142-odd')
final=add(final,'**Odd heights.**','''**Testing (259).** [The column comparison](#testing-inequality-259-on-genuine-optimizers) gives an exact cost formula and a new restriction on all maximum half-sets under B1. The upper bound needed for a contradiction remains open.

''')
final=add(final,'## An upper bound at the prescribed odd heights',Path('summary.md').read_text().strip()+'\n\n')
plan=add(plan,'**Odd heights checkpoint',f'''**Testing (259).** [BE]({be.replace('#','ERDOS_142.md#')}) separates costs at heights divisible by one odd modulus. Use the same retained heights across columns. Bound the realized crossing words directly and allow them to share sites with internal words. By (264), restricting the occupied residues to a modular free set would already cost too much on most moduli under the stated sampling scheme. A modular witness alone gives no prescribed ordinary lift.

''')
import re
for i in range(260,265):
    assert book.count(r'\tag{'+str(i)+'}')==1
for n,v,prev in zip(names,[book,final,plan],old):
    assert all(h in v for h in prev.splitlines() if h.startswith('#'))
    assert v.count('$$')%2==prev.count('$$')%2
    for line in v.splitlines():
        if line in prev:continue
        assert line.count('$')%2==0,line
        for url in re.findall(r'\]\(([^)]+)\)',line):
            path,_,anchor=url.partition('#')
            if path:assert (root/path).exists(),url
            if anchor:
                target=book if path=='ERDOS_142.md' or (not path and n==names[0]) else final
                assert any(re.sub('[^a-z0-9 -]','',h.lstrip('# ').lower()).replace(' ','-')==anchor for h in target.splitlines() if h.startswith('#')),anchor
    (out/n).write_text(v)
for n in names:
    (root/n).write_bytes((out/n).read_bytes())
    assert (root/n).read_bytes()==(out/n).read_bytes()
    print(n,'OK')
