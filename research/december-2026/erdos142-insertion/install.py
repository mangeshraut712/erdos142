from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Simultaneous packing.')
        msg=r"""**Optimizer insertions.** [BX](#bx-insertion-obstructions-for-a-genuine-price-optimizer) tests simultaneous omissions on the original progressions and bounds the cost of hitting minimal obstructions involving both rows."""
        key='## Evidence and recovery'
        assert s.count(key)==1
        s=s.replace(key,Path('BX.md').read_text()+'\n'+key+'\n\n### Checks for BX\n\nThe [insertion tests](../erdos142-insertion/README.md) enumerate small price optimizers and compare the mixed obstruction bound with exact physical hitting numbers.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**Packing at every height,')
        msg=r"""**Insertions into genuine price optimizers, (357)–(360).** [BX](ERDOS_142.md#bx-insertion-obstructions-for-a-genuine-price-optimizer) considers all new progressions created by inserting external sites. If at most one omission per old progression clears them, the insertion has size at most the rank deficit $d$. Every minimal obstruction has more incident blockers than labels on every nonempty subset of its active labels. In the BU row replacement, hitting the unions of just the minimal obstructions involving a mixed progression costs at least $d_0-d$, asymptotic to $G/2$ in BS near equality. A contrary arithmetic upper bound would exclude that branch. It remains open. [Checks](../erdos142-insertion/README.md)."""
    else:
        pos=s.index('**Simultaneous packing checkpoint.')
        msg=r"""**Insertion checkpoint.** [BX](ERDOS_142.md#bx-insertion-obstructions-for-a-genuine-price-optimizer) gives a test before choosing any omissions. Start with the new even sites $X$. Separate singleton obstructions, including blockers avoiding every label. For the remaining $u$ sites compare the distinct minimal external supports with $u^2/(4d)$ when $u\ge2d>0$. For (360) seek a set of $o(G)$ physical sites after whose removal every remaining minimal obstruction uses only ordinary progressions. Keep the original labels fixed while removing blockers. This targets BS near equality only."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
