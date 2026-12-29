from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**One rank controls')
        msg=r"""**Across prices.** [BQ](#bq-one-length-for-the-original-cap-and-the-whole-price-interval) selects a steeper first-halving slope while retaining excess at the original cap. At near equality it produces a single price with excess and small row deficits for two partitions."""
        key='## Evidence and recovery'
        s=s.replace(key,Path('BQ.md').read_text()+'\n'+key+'\n\n### Checks for BQ\n\nThe [price-interval checks](../erdos142-price-integral/README.md) include all tied optimizers at the tested breakpoints and the interiors of the price segments.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**Two partitions,')
        msg=r"""**First halving across prices.** [BQ, (310)–(316)](ERDOS_142.md#bq-one-length-for-the-original-cap-and-the-whole-price-interval) shows that if the original score ratio reaches $a>1$ infinitely often, then for any fixed $0<c<\log a$ there are lengths retaining fixed excess at $H(N)$ with
$$
 1-\frac{r_k(N)}{2r_k(\lceil N/2\rceil)}
 \ge 1-2^{-c/\log T},\qquad \log T\sim(4k-3)\log\log N .
$$
The original B1 coefficient was $(\log a)/2$. The retained excess here depends on $c$ and can decrease as $c$ increases. The proof weights the full score curve in log price. Near equality forces a price below or at the parent cap with a fixed score excess, normalized edge penalty at least $A/(4L)$, and negligible fractions of odd-step or boundary-crossing edges. At that price both partitions have small row deficits relative to the edge penalty. The priced optimizer is distinct in role from the free source needed for (259). [Checks including price ties](../erdos142-price-integral/README.md)."""
    else:
        pos=s.index('**Two-partition checkpoint.')
        msg=r"""**First-halving checkpoint.** [BQ](ERDOS_142.md#bq-one-length-for-the-original-cap-and-the-whole-price-interval) retains the original cap and allows any fixed $c<\log a$ at starting excess $a$. Use the actual loss in (313) when testing the one-height cover. At near equality test (316) by comparing parity and consecutive restrictions of the same optimizer. Both have deficits negligible on the scale $e/t$. A contradiction limited to this case leaves larger losses unresolved. Do not impose (57) on this price without an additional argument."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
