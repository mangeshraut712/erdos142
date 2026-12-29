from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Optimizer insertions.')
        msg=r"""**Parity and odd cycles.** [BY](#by-splitting-the-new-sites-by-parity) gives disjoint witnesses using at most two progressions, then optimizes the splitting by deleting vertices to make a graph bipartite."""
        key='## Evidence and recovery'
        assert s.count(key)==1
        s=s.replace(key,Path('BY.md').read_text()+'\n'+key+'\n\n### Checks for BY\n\nThe [parity tests](../erdos142-parity-switch/README.md) enumerate marked witnesses and compare (367) with direct assignments.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**Insertions into genuine price optimizers,')
        msg=r"""**Two choices for the replacement row, (361)–(369).** [BY](ERDOS_142.md#by-splitting-the-new-sites-by-parity) splits new sites by parity. Under BS near equality, at least $(1-o(1))G/[4(2k-1)]$ physically disjoint witnesses are necessary, each a mixed progression or two progressions sharing a displaced site. Both progressions of a pair may be ordinary. Allowing an arbitrary split gives an exact minimum deletion formula (367) with the common sites fixed. For $k=3,4$ every odd cycle in that formula uses both a mixed progression and an ordinary progression. The compulsory single-site deletions can already exhaust the gap. A uniform upper bound on their cost together with the cycle cost remains open, as does (259). [Checks](../erdos142-parity-switch/README.md)."""
    else:
        pos=s.index('**Insertion checkpoint.')
        msg=r"""**Parity checkpoint.** [BY](ERDOS_142.md#by-splitting-the-new-sites-by-parity) gives two tests at budget $J=d_0-2d$. First choose the odd omissions to reduce the cost of hitting pin labels. For $k=3,4$, look for a small cover of ordinary labels projecting to equal-parity pairs on paths joining the ends of mixed terminals. Every surviving odd cycle needs such a pair. In (368) weight common sites twice. For larger $k$ account for the extra pins in BY.4 or use (367) directly. The target is a total below $J$ in BS near equality. The larger-loss branch and the identical-copy cost (259) remain separate."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
