from pathlib import Path
root=Path('../erdos142-offline')
link='ERDOS_142.md#bn-restarting-b1-at-a-short-row'
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    s=s.replace('27 December 2026','29 December 2026',1)
    if f.name=='ERDOS_142.md':
        note=r"""**Restarting B1.** [BN](#bn-restarting-b1-at-a-short-row) selects lengths where every residue rank sum is at least a prescribed fraction of the score. Equations (289)–(296) separate small excess from a fixed halving loss."""
        key='## Evidence and recovery'
        s=s.replace(key,Path('BN.md').read_text()+'\n'+key+'\n\n### Checks for BN\n\nThe [workspace review and exact tests](../erdos142-review-2026-12-29/README.md) check the transfer inequality, ceiling division and the rounding losses in (294)–(295).')
    elif f.name.startswith('FINAL'):
        note=r"""**29 December · Simultaneous row bounds.** [BN, (289)–(296)](ERDOS_142.md#bn-restarting-b1-at-a-short-row) proves a selection theorem under failure of A1. For any fixed $0<b<1$ there would be B1 lengths retaining a fixed excess, depending on $b$, with
$$
 \min_{2\le q\le N}\sum_{i\bmod q} r_k(|I_i|)\ \ge\ (b-o(1))C_{H(N)}(N),
$$
where $I_i$ are the residue classes in $[N]$ modulo $q$. Thus a prescribed prime mean cutoff strictly below one can be excluded on a suitable selection. This gives no uniform exclusion for cutoffs approaching one.

**Proof.** Choose $1<a<1/b$ below the limsup of the score ratio. If a B1 test length has rank density below $b$ times the selected score density, partition and transfer the price to restart there with ratio greater than $a$. Every block shrinking by the mixed-prime scale increases score density by a fixed factor. The digit bound limits total logarithmic shrinkage to $O((\log\log M)^2)$ from the starting length $M$. At termination rounded subdivisions give the displayed estimate. For every fixed $\epsilon>0$ choose $b>1/(1+\epsilon)$. Either infinitely many selected ratios are at most $1+\epsilon$, or (296) forces a positive fraction of the half-set as local cover cost. Both cases remain open. [Workspace audit and exact checks](../erdos142-review-2026-12-29/README.md)."""
    else:
        note=r"""**29 December checkpoint.** [BN](ERDOS_142.md#bn-restarting-b1-at-a-short-row) allows any fixed row floor $b<1$ close to one under A1 failure. Choose $b$ before the excess $a$ and the sequence. Do not assume the archived low prime mean at a fixed threshold below $b$ on that selection. Test (166) at the actual gap $\Delta$, which may shrink relative to the chosen floor as $b$ changes.

For (259), separate the two cases in (296). When $A(N)>1+\epsilon$ and $b>1/(1+\epsilon)$, seek a single height with cover $o(g)$ or a cost below the enlarged cap for $D$ bounded. When $A(N)\le1+\epsilon$, retain the original demand and test directed switches on genuine maxima with the exact clipping loss. A contradiction in only one case leaves A1 unresolved. [Review and checks](../erdos142-review-2026-12-29/README.md)."""
    idx=s.index('**Switching') if not f.name.startswith('FINAL') else s.index('**Inequality (259)')
    s=s[:idx]+note+'\n\n'+s[idx:]
    (Path('after')/f.name).write_text(s)
    p.write_text(s)
