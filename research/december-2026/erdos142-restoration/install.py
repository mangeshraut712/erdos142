from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Replacing one row.')
        msg=r"""**Restoring old sites.** [BV](#bv-restoring-old-sites-along-directed-paths) replaces the full overlap charge by a directed boundary and forces short conflicts on disjoint progression sites even for poor overlap."""
        key='## Evidence and recovery'
        s=s.replace(key,Path('BV.md').read_text()+'\n'+key+'\n\n### Checks for BV\n\nThe [restoration tests](../erdos142-restoration/README.md) compare the path formula with direct free-set search and check abstract and physical deletion bounds.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**Replacing one row,')
        msg=r"""**Restoring the old row, (344)–(350).** [BV](ERDOS_142.md#bv-restoring-old-sites-along-directed-paths) gives an exact optimization when the odd row and the shared even sites are kept. The cost of displaced old sites depends on a directed boundary. In BS near equality, every choice of even maximum and omissions forces $\gg_k g/(\log\log N)^2$ short conflicts, even for poor overlap. Different witnesses have disjoint sites on the progressions supplying their arcs and terminal constraints. The matching used to route paths is held fixed.

An upper bound of $o(G)$ on the sites needed to hit these short conflicts for one choice would exclude this branch. That bound and the larger-loss case remain open. [Finite checks](../erdos142-restoration/README.md)."""
    else:
        pos=s.index('**One-row checkpoint.')
        msg=r"""**Restoration checkpoint.** [BV](ERDOS_142.md#bv-restoring-old-sites-along-directed-paths) applies without assuming large overlap. For each ordinary projection fix its matching before testing mixed conflicts. Seek a set of $o(G)$ physical sites meeting all witnesses of depth $\lceil4s/G\rceil$ in (349). Count the progressions that supply each arc and terminal. A site used only in defining the matching does not remove the routed arc. The larger-loss case remains separate."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
