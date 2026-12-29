from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Parity and odd cycles.')
        msg=r"""**Optimizer conflicts in (259).** [BZ](#bz-paying-for-conflicts-between-two-rows-in-259) gives an exact resource cover for directed switches. It also exhibits three omissions that are pairwise feasible but jointly impossible without a common projection."""
        key='## Evidence and recovery'
        assert s.count(key)==1
        s=s.replace(key,Path('BZ.md').read_text()+'\n'+key+'\n\n### Checks for BZ\n\nThe [conflict tests](../erdos142-conflict-cover/README.md) compare (370), (371) and (375) with direct enumeration of genuine maxima and reproduce the strict BM.3 example.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**Two choices for the replacement row,')
        msg=r"""**Optimizer conflicts and (259), (370)–(375).** [BZ](ERDOS_142.md#bz-paying-for-conflicts-between-two-rows-in-259) computes the best combined cost over genuine maxima between the intersection and union of two parents. Fix an ordinary projection and one proposed omission per mixed row where possible. Pay for unavoidable rows and at least one row of each incompatible pair. Minimizing over the choices gives the exact cost. Without a fixed projection, obstructions of size three are already necessary at length seven. Under the BF density and B1 gap assumptions the same-height conflicts give a fractional certificate of the original demand for $D_k<8$. The independent upper bound needed to prove (259) remains open. [Finite checks](../erdos142-conflict-cover/README.md)."""
    else:
        pos=s.index('**Parity checkpoint.')
        msg=r"""**Conflict checkpoint.** [BZ](ERDOS_142.md#bz-paying-for-conflicts-between-two-rows-in-259) returns to the original cost (259). Seek two maxima with few rows confined to the intersection. After covering those rows, try to concentrate incompatible omission pairs on a small set of actual payment resources in (370). Use the residual perfect matching test in BZ.5 to change the ordinary projection. A global pair can pay only when both sites occur in one constituent row. Without a common projection use (375), including larger obstructions. The conditional packing (374) is a lower bound that the independent upper estimate must contradict."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
