from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Restoring old sites.')
        msg=r"""**Simultaneous packing.** [BW](#bw-leaving-one-site-of-each-mixed-progression-unmatched) forces disjoint mixed progressions with freely chosen unmatched representatives. For $k=3,4$ it reaches the original demand at every BF height under the gap and density assumptions."""
        key='## Evidence and recovery'
        assert s.count(key)==1
        s=s.replace(key,Path('BW.md').read_text()+'\n'+key+'\n\n### Checks for BW\n\nThe [packing tests](../erdos142-routed/README.md) check deletion costs, rematching and the four-term parity count.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**Restoring the old row,')
        msg=r"""**Packing at every height, (351)–(356).** [BW](ERDOS_142.md#bw-leaving-one-site-of-each-mixed-progression-unmatched) shows that a row gap $\Delta$ forces at least $\Delta/k$ disjoint mixed progressions. Choose any one eligible even site from each. A matching saturating the old sites can leave all those representatives unmatched. Under the BF.3 density estimate and B1 failure, for $k=3,4$ all $m$ prescribed heights simultaneously admit $s=\lceil\delta g/(16k)\rceil$ words each, disjoint within heights with no pair reused anywhere, even after a common deletion of size up to $\delta g/8$ containing $S_q$. The matching can vary with the height and choices. For four terms the conflict degree is at most 11 by parity. This certifies $U_s=ms$ under the gap. The independent upper bound (259) remains open. [Finite checks](../erdos142-routed/README.md)."""
    else:
        pos=s.index('**Restoration checkpoint.')
        msg=r"""**Simultaneous packing checkpoint.** [BW](ERDOS_142.md#bw-leaving-one-site-of-each-mixed-progression-unmatched) reaches the original demand on all BF heights for triples and four terms under the BF hypotheses. Seek a compatible even set $C$ and a projection for which every candidate packing has some representatives $T$ and some $U\subseteq W$ with $|N_H(U)\setminus T|<|U|$. This would contradict the rematching conclusion. Alternatively find a cheap terminal cover in (352). For $k\ge5$ the full-family constant in (356) still loses too much. The subprogression result BG remains available."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
