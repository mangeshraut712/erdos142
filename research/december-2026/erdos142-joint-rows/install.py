from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Restarting B1.')
        msg=r"""**Sparse rows.** [BO](#bo-a-joint-selection-and-a-test-for-sparse-rows) selects a single interval with a halving gap and a supporting price. If the halving loss is of the smallest permitted order, each parity row and each consecutive half contains a positive share of the priced optimizer's edges."""
        key='## Evidence and recovery'
        s=s.replace(key,Path('BO.md').read_text()+'\n'+key+'\n\n### Checks for BO\n\nThe [joint row checks](../erdos142-joint-rows/README.md) separate exact arithmetic on finite optimizers from a floating-point check of the price function.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**29 December · Simultaneous')
        msg=r"""**Joint length and price selection.** [BO, (297)–(302)](ERDOS_142.md#bo-a-joint-selection-and-a-test-for-sparse-rows) shows that failure of A1 would give a halving gap of order at least $1/\log\log N$ and a genuine optimizer at a supporting price $v\le H(N)^{1+o(1)}$ on the same interval. If the loss $1-r_k(N)/(2r_k(\lceil N/2\rceil))$ is $O(1/\log\log N)$, each parity row and each consecutive half must contain a positive fraction of its progressions. At the smallest slope in (300), almost every progression has even step and stays in one consecutive half.

The proof prices each restricted row according to its shares of sites and edges. Keeping the full price function gives the logarithmic penalty (299) for sparse rows. The parent price may exceed $H(N)$. The free half-set in (259) is a different optimizer. The required upper bound remains open. [Finite checks](../erdos142-joint-rows/README.md)."""
    else:
        pos=s.index('**29 December checkpoint.')
        msg=r"""**Joint selection checkpoint.** [BO](ERDOS_142.md#bo-a-joint-selection-and-a-test-for-sparse-rows) gives the row penalty (299) and stability estimate (302) at the same length as a halving gap. In the small-loss case test whether a priced maximizer satisfying (57) can have positive edge shares in both parity rows and both consecutive halves. At the minimum slope, focus on steps divisible by two inside the two halves. Outside the small-loss case, seek an upper bound at the enlarged demand using the actual loss. Keep the priced parent distinct from a free half-set. BN and BO need not choose the same length."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
