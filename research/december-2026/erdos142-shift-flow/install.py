from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Optimizer conflicts in (259).')
        msg=r"""**One maximum and its translates.** [CA](#ca-switching-a-single-maximum-by-translation) gives a switch test for (259) with fixed boundary sites. In the trimmed network the rank gap forces paths with distinct marked pairs at every BF height."""
        key='## Evidence and recovery'
        assert s.count(key)==1
        s=s.replace(key,Path('CA.md').read_text()+'\n'+key+'\n\n### Checks for CA\n\nThe [translation checks](../erdos142-shift-flow/README.md) compare exact switches, paths and the strict finite example.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**Optimizer conflicts and (259),')
        msg=r"""**Translated switches, (376)–(380).** [CA](ERDOS_142.md#ca-switching-a-single-maximum-by-translation) starts with one maximum and allows individual sites to move by a fixed offset. Retaining boundary constraints gives an exact test for (259) within this family. At length 12 moving 7 to 11 lowers the combined cost from six to five while all three local costs stay two. In a separate trimmed network, under the BF density and B1 gap assumptions, every prescribed height admits the original demand of index-disjoint paths for every fixed $k\ge3$. Each path marks a pair in a triple of absolute second difference $3h,5h$ or $8h$, with no marked pair repeated globally. Other sites can recur and ordinary progressions can supply marks. A uniform upper bound remains open. [Checks](../erdos142-shift-flow/README.md)."""
    else:
        pos=s.index('**Conflict checkpoint.')
        msg=r"""**Translation checkpoint.** [CA](ERDOS_142.md#ca-switching-a-single-maximum-by-translation) separates two tests. For (377) keep one translation for all heights and count the forbidden choices caused by the frozen boundary. For (378) discard the boundary, use $t=4h$ separately and seek a separator smaller than the rank gap. In the parity trial separate ordinary crossings of defect $8h$ from mixed crossings of defects $3h,5h$. Target the number of distinct path indices needed to intercept both kinds. The marked pairs in (380) alone need not be mixed payments."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
