from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Omissions and shared payments.')
        msg=r"""**Transition near price one.** [BS](#bs-a-transition-near-price-one-at-the-first-halving) identifies a branch in which near equality forces a nearly saturated induced matching on the parent. Above the transition the shorter optimizer incurs nearly the entire halving deficit."""
        key='## Evidence and recovery'
        s=s.replace(key,Path('BS.md').read_text()+'\n'+key+'\n\n### Checks for BS\n\nThe [price transition tests](../erdos142-price-transition/README.md) verify (322), (323) and both crossing estimates for finite optimizers.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**An upper bound for the combined cover.')
        msg=r"""**A transition near price one.** [BS, (322)–(329)](ERDOS_142.md#bs-a-transition-near-price-one-at-the-first-halving) adds a price to the BQ selection. If the first halving is within $o(1/L)$ of its prescribed log slope, the parent has an induced matching of size $(1-o(1))r_k(N)/(k-1)$ and the original score ratio is at least $k/(k-1)-o(1)$. This connects that branch to the matching question in F at multiplier two.

The shorter optimizer has $o(g)$ ordinary progressions at the BR price. Above the transition it has $(1-o(1))g/(k-1)$, but the size deficit after omissions is asymptotic to the whole halving allowance. The estimate leaves the larger-loss case and the strict saving in (259) open. [Finite verification](../erdos142-price-transition/README.md)."""
    else:
        pos=s.index('**Omission checkpoint.')
        msg=r"""**Transition checkpoint.** [BS](ERDOS_142.md#bs-a-transition-near-price-one-at-the-first-halving) uses the additional price in (324). At near equality test the induced matching against F, using (328) for larger multipliers only with the extra dyadic hypothesis. Check whether the disjoint parent edges, with $o(G)$ crossing either partition, admit a local enlargement. At the shorter length the BR price has only $o(g)$ omission indices, which can still exceed the demand. For prices above the transition subtract the full deficit in (326). Separately seek a cover in the larger-loss branch where this matching conclusion is unavailable."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
