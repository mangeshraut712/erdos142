from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Across prices.')
        msg=r"""**Omissions and shared payments.** [BR](#br-using-ordinary-progressions-to-pay-for-mixed-words) gives an upper bound on the cost in (259) by matching mixed word groups to choices of omitted sites. It also quantifies the loss for a shorter optimizer at a price just above one."""
        key='## Evidence and recovery'
        s=s.replace(key,Path('BR.md').read_text()+'\n'+key+'\n\n### Checks for BR\n\nThe [omission tests](../erdos142-omission/README.md) compare the matching formula against direct optimization over free outcomes and their covers.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**First halving across prices.')
        msg=r"""**An upper bound for the combined cover.** [BR, (317)–(321)](ERDOS_142.md#br-using-ordinary-progressions-to-pay-for-mixed-words) uses a shorter optimizer at price one. Its ordinary progressions are disjoint. Omitting one site per progression produces a maximum free set. A weighted matching assigns groups of mixed words to these omissions, leaving only unmatched groups to pay for. Optimizing the grouping gives the exact minimum over those free outcomes. At prices just above one, (321) bounds the possible size deficit and (320) gives a test against the halving gap.

At length eight, one choice of omissions and shared pairs costs three against a cap of four, while each height separately reaches its cap. [Finite checks](../erdos142-omission/README.md) verify all nine outcomes. This example uses test demand two. Finding a sufficiently cheap grouping at the asymptotic demand of (259) remains open."""
    else:
        pos=s.index('**First-halving checkpoint.')
        msg=r"""**Omission checkpoint.** [BR](ERDOS_142.md#br-using-ordinary-progressions-to-pay-for-mixed-words) supplies a matching test on shorter optimizers. At price one seek a grouping in (318) below the threshold in (259). At the price in (321) charge the size deficit first and test (320) with the actual clipping and pair counts. Inspect which groups share eligible omission indices. A large matching requires many independent choices, and BQ does not guarantee these choices at the shorter length. Separate that sparse case from the case of many ordinary edges."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
