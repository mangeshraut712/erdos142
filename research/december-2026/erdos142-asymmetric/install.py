from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Shorter tests from a matching.')
        msg=r"""**Replacing one row.** [BU](#bu-replacing-one-row-and-keeping-the-other-flexible) retains half the rank gap for repairs in the BS near-equality case. It gives an exact matching formula when a genuine maximum in the other row is held fixed."""
        key='## Evidence and recovery'
        s=s.replace(key,Path('BU.md').read_text()+'\n'+key+'\n\n### Checks for BU\n\nThe [asymmetric tests](../erdos142-asymmetric/README.md) compare both omission formulas with direct optimization, check the deficit identity and verify the probability bound on new sites.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**Transferring the matching.')
        msg=r"""**Replacing one row, (337)–(343).** [BU](ERDOS_142.md#bu-replacing-one-row-and-keeping-the-other-flexible) restores a repair allowance of $G/2+o(G)$ in the BS near-equality case, where $G=2r_k(\lceil N/2\rceil)-r_k(N)$. Keep one parity row of the priced parent and use a genuine free maximum in the other. Equation (341) computes the remaining cost by optimizing omissions and bipartite matchings. Equation (343) bounds how many new sites can survive together when the previously occupied sites are retained.

A cost below the allowance at one height would give a contradiction. Finding that cost uniformly remains open. This test permits different sources in the two rows and does not establish (259) for identical copies. [Exact checks](../erdos142-asymmetric/README.md)."""
    else:
        pos=s.index('**Shorter-rank checkpoint.')
        msg=r"""**One-row checkpoint.** [BU](ERDOS_142.md#bu-replacing-one-row-and-keeping-the-other-flexible) recovers an allowance $G/2+o(G)$ in the BS near-equality case. At height one put a genuine free maximum in the even row. Test the remaining odd-row cost (341) against $G-d_1$. For (343), first measure $s$ for a maximum with largest overlap with the old even row. If $s=o(G)$, seek a positive fraction of available sites with bounded conditional degree. If overlap is poor, (341) still applies. This is a separate route from the identical-source bound (259)."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
