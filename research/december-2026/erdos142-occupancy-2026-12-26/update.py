from pathlib import Path

root=Path('../erdos142-offline')
files=['ERDOS_142.md','FINAL_SOLUTIONS_AND_PROOFS.md','RESEARCH_PLAN.md']
prior={name:(Path('before')/name).read_text() for name in files}
for name in files:
    last=Path('after')/name
    assert (root/name).read_text()==(last.read_text() if last.exists() else prior[name]),name
def insert(s,key,head):
    assert s.count(key)==1,key
    return s.replace(key,head+key)
sections=['AO','AP','AQ','AR','AS','AT','AU','AV','AW','AX','AY','AZ']
def read(stem):return Path(stem+'.md').read_text().strip()+'\n\n'
entries=[
('Shared runs','(181) excludes AN by exact site counts. (184) discounts repeated step charges.','Control the remaining charges.'),
('Complete row restrictions','Actual sets in restricted families realize the gains and only $O(t)$ qualifying weight.','Use competitors beyond these families.'),
('Every optimizer','(188) and (AQ4) lower the sufficient threshold. (193) detects row savings.','Prove a lower bound on the optimized internal cost.'),
('Joint selection','(195) certifies primes using only shorter ranks. (199) constrains all their divisors at once.','Force enough smaller ranks into the certified range.'),
('All prices','(201) tests all prices. (202) handles triples with at most seven sites per row.','The smaller moduli in B1 remain.'),
('All affine restrictions','In a restricted family the B1 gains coexist with zero qualifying primes.','Use full interval optimality.'),
('Exterior sites','(209) excludes certain separated block optimizers. (211) limits periodic replacements.','Treat irregular occupancies.'),
('Initial price range','(213) excludes low scores from the prime test.','Force witnesses outside this range.'),
('Mixed strides','(219) improves the B1 constant to $4/3$. (221) gives a matching obstruction for full partitions.','Use additional properties of genuine optimizers.'),
('Omitting the ends','(223) beats that constant for a positive penalty fraction.','Force qualifying weight even at small penalty fractions.'),
('One shorter optimizer','(227) certifies a union of prime intervals. (229) forces many words at prescribed differences.','Prove a cheap deletion for some height.'),
('Two interleaved copies','(231) tests binary lifts. (233) forces mixed packings for every pair at one length.','Show some required packing cannot occur.')]
def key(stem):
    import re
    return re.sub('[^a-z0-9 -]','',read(stem).splitlines()[0].lower()).strip().replace(' ','-')
def index():
    return ''.join('| ['+stem+'. '+label+'](#'+key(stem)+') | '+proof+' | '+gap+' |\n' for stem,(label,proof,gap) in zip(sections,entries))
def book(s):
    s=insert(s,'**26 December review.**',r'''**Shared occupancy, 26 December.** [AR](#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) selects one length and price with a rank test for qualifying primes and a constraint on the steps of every optimizer there. AO excludes the earlier numerical assignment. AP and AT distinguish exact site data from availability of arbitrary competitors. AQ reduces the weight sufficient for contradiction. AS, AU and AV give further genuine interval tests. AW improves the mixed-prime constant to $4/3$. AX gives a further gain at positive penalty fraction. [AY](#ay-a-prime-weight-test-on-one-actual-shorter-optimizer) and [AZ](#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) give direct tests of the occupied sites and necessary packing conditions. The general lower bound is still missing.

''')
    s=insert(s,'| [Other routes]',index())
    s=s.replace('**Where the latest argument stops.**','**Where the repair argument stops.**',1)
    return insert(s,'## Evidence and recovery\n',''.join(read(stem) for stem in sections)).replace('## Evidence and recovery\n','## Evidence and recovery\n\n'+read('evidence').rstrip()+'\n')
def summary(s):
    s=s.replace('../erdos142-weight-2026-12-26/verify.log','../erdos142-occupancy-2026-12-26/v23.log',1)
    s=insert(s,'**Qualifying primes.**',r'''**Exact occupancy.** [The tests on actual sets](#prime-weight-from-actual-occupied-sites) give sufficient conditions for the required weight. Every exceptional sequence must satisfy the packing bounds (229) and (233). [The rank test](#exact-occupancy-and-qualifying-primes) uses a common price and shorter free ranks. The earlier numerical assignment cannot come from actual occupied sites. A different family with all affine restrictions has zero qualifying weight but excludes unrestricted competitors. [Mixed strides](#a-stronger-mixed-prime-comparison) improve the B1 constant to $4/3$, with a further saving for positive penalty fractions. For triples, (238) tests the joint residue populations across multiple moduli. The proof for all genuine optimizers remains open.

''')
    s=insert(s,'## Evidence and limits',read('summary'))
    return insert(s,'| Remaining work |','''| [Shared occupancy checks](ERDOS_142.md#checks-for-ao-through-az-on-26-december-2026) | Lean checks the site inequality and selected finite price arguments. The [23-site enumeration](../erdos142-occupancy-2026-12-26/v23.log) covers every subset. [Joint residue tests](../erdos142-occupancy-2026-12-26/joint.log) check the input to (238). |
''')
def plan(s):
    return insert(s,'**Prime weight checkpoint',r'''**Next proof target, 26 December.** [AY](ERDOS_142.md#ay-a-prime-weight-test-on-one-actual-shorter-optimizer) gives a one-length test (227). [AZ](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) gives a single-height test per doubling in (231). The first free halving alone would suffice for a contradiction if two optimal sets could be interleaved at one odd height with total repair and clipping cost $o(r_k(\lceil N/2\rceil)/\log\log N)$. For triples, AZ.8 forces disjoint representations of a common exact sum for every prescribed class over a range of odd moduli. Use (238) to count each site only once across different moduli. The missing estimate is an upper bound on the weighted losses from discarding types and clipping. Keep the dependence of the exceptional heights on the set explicit.

**Exact occupancy checkpoint, 26 December.** [AR](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) obtains a rank-only test at a common price and bounds a weighted sum of inverse powers of the rank ratios in (199). Check any proposed proof against [AT](ERDOS_142.md#at-all-affine-restrictions-and-zero-qualifying-weight). Affine restrictions of real sets alone permit zero qualifying primes. Use the freedom to insert or exchange sites outside the generating sets, as in AU, and retain the reoptimization saving from (193). The missing step is to force a violation of (197) or (199), or rule out a failure by a different argument. The initial scores excluded by AV cannot supply the prime family. [AW](ERDOS_142.md#aw-a-sharp-partition-bound-for-mixed-prime-strides) permits the cutoff $(4/3)H\log N$. [AX](ERDOS_142.md#ax-an-improvement-using-the-end-occupancies-of-a-genuine-optimizer) uses partial partitions to beat the full-partition obstruction at positive penalty fractions. Track the fraction $e/(v C_v)$ explicitly when applying these results.

''')
new={name:func(prior[name]) for name,func in zip(files,[book,summary,plan])}
for name,t in new.items():
    assert t!=prior[name]
    for sec in sections:
        if '#'+key(sec) in t:assert new[files[0]].count(read(sec).splitlines()[0])==1
    (Path('after')/name).write_text(t)
    (root/name).write_text(t)
print('verified document sources and wrote',', '.join(files))
