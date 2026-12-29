from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Transition near price one.')
        msg=r"""**Shorter tests from a matching.** [BT](#bt-transferring-a-matching-to-many-first-halving-tests) transfers the BS matching into a sequence of halving tests with a new loss coefficient. It also separates uniform sparsity below price two from persistent excess at a fixed price."""
        key='## Evidence and recovery'
        s=s.replace(key,Path('BT.md').read_text()+'\n'+key+'\n\n### Checks for BT\n\nThe [shorter-rank tests](../erdos142-short-transfer/README.md) check slot and divisor bounds on disjoint sources and the deficit inequalities at finite prices.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**A transition near price one.')
        msg=r"""**Transferring the matching.** [BT, (330)–(336)](ERDOS_142.md#bt-transferring-a-matching-to-many-first-halving-tests) shows that the near-equality case of BS forces shorter lengths $M$ with fixed excess at $H(M)$ and
$$
 \liminf (\log\log M)\left(1-\frac{r_k(M)}{2r_k(\lceil M/2\rceil)}\right)
 \ge c\log 2
$$
for any fixed $0<c<\log(k/(k-1))$. The length sequence can depend on $c$. For the smaller range in BT.4, either a fixed positive halving loss occurs along a subsequence or increasingly many steps have the displayed scale of loss and every shorter optimizer in a fixed price range below two has linearly many disjoint progressions. The deficit after omissions may still exceed the allowance for (259). [Exact finite checks](../erdos142-short-transfer/README.md)."""
    else:
        pos=s.index('**Transition checkpoint.')
        msg=r"""**Shorter-rank checkpoint.** [BT](ERDOS_142.md#bt-transferring-a-matching-to-many-first-halving-tests) yields a test at reselected lengths. In the many-step alternative compare the actual crossing counts in (330) with the deficit $d_i$ in (334). Seek a step where the deficit fits the BR budget, or a cover using both copies with different omissions. In the complementary case (336) excludes BS near equality but leaves growing-price excess unresolved. The fixed positive loss alternative also requires a separate argument."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
