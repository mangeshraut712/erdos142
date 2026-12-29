from pathlib import Path
root=Path('../erdos142-offline')
for f in Path('before').glob('*.md'):
    p=root/f.name
    s=f.read_text()
    assert p.read_text()==s
    if f.name=='ERDOS_142.md':
        pos=s.index('**Sparse rows.')
        msg=r"""**One rank controls many strides.** [BP](#bp-testing-all-smaller-strides-at-one-rank) rules out the smallest BO slope above $(1+\epsilon)\log N$ subdivisions through $T$. Two partitions give an exact price reduction and a stronger loss at some halving in a chain."""
        key='## Evidence and recovery'
        s=s.replace(key,Path('BP.md').read_text()+'\n'+key+'\n\n### Checks for BP\n\nThe [two-partition tests](../erdos142-two-partitions/README.md) verify the edge accounting and both finite price bounds in (303) on small intervals.')
    elif f.name.startswith('FINAL'):
        pos=s.index('**Joint length and price selection.')
        msg=r"""**Two partitions, (303)–(309).** [BP](ERDOS_142.md#bp-testing-all-smaller-strides-at-one-rank) shows that the rank at $\lceil N/q\rceil$ tests all strides up to $q$. For each stride use two partitions with the same row count, starting from opposite ends. An edge internal to both has step divisible by that stride. Averaging over prime powers gives the finite comparison
$$
 q C_{v(1+r_*)/2}(\lceil N/q\rceil)\ge C_v(N),\qquad
 r_*=\min\left(1,\frac{\log\lfloor(N-1)/(k-1)\rfloor}{\log\operatorname{lcm}(1,\ldots,q)}\right)
$$
for $N\ge k$, $2\le q\le N$ and $v>0$. On BO lengths, throughout $(1+\epsilon)\log N\le q\le T$ the ratio $q r_k(\lceil N/q\rceil)/r_k(N)$ exceeds the baseline $q^{\sigma/2}$ by a relative amount $\gg_\epsilon\beta$. This forces extra loss at some halving in (309). It does not identify the first halving or prove the upper bound (259). [Exact checks](../erdos142-two-partitions/README.md)."""
    else:
        pos=s.index('**Joint selection checkpoint.')
        msg=r"""**Two-partition checkpoint.** [BP](ERDOS_142.md#bp-testing-all-smaller-strides-at-one-rank) excludes near equality at every $q$ above $(1+\epsilon)\log N$ through $T$ on BO lengths. Use (309) to select a halving with a certified gap. Test covers at that actual pair of lengths with its own clipping costs. A cheap first height only at the original length need not occur at the selected index. For smaller $q$, test the simultaneous divisor conditions (307) against occupancy of the same optimizer. The fixed-$q$ cases and the upper bound in (259) remain open."""
    s=s[:pos]+msg+'\n\n'+s[pos:]
    (Path('after')/p.name).write_text(s)
    p.write_text(s)
