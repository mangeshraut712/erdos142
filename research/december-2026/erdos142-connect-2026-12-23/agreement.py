from pathlib import Path
from catalog import records,rank
from collections import Counter
import sys
other=max(int(line.split()[0]) for line in Path('otherhistory').read_text().splitlines() if len(line.split())==5 and line.split()[0].isdigit())
assert 1<=other<=128
for (n,A),(j,B) in zip(records(other),records(other,'other')):
    assert j==n and A==B
def load(f):
    return [tuple(map(int,row.split())) for row in Path(f).read_text().splitlines()]
for name in ['maxhistory','otherhistory','directhistory']:
    table=load(name)
    if name=="directhistory":table.insert(0,(1,1,1))
    assert [row[0] for row in table]==list(range(1,len(table)+1))
    assert all(rank[row[0]]==row[1] for row in table)
    assert len(table)=={'maxhistory':128,'otherhistory':other,'directhistory':35}[name]
direct=load('directdata')
rows=load('opt')
assert len(rows)==len(set(rows))
assert Counter(rows0 for rows0 in rows if rows0[0]<=35 and rows0[2]&1 and rows0[2].bit_length()==rows0[0])==Counter(direct)
assert Counter(s for n,s,b in rows)=={0:38281,1:4107,2:170}
assert {n for n,s,b in rows if s==2}=={8,23,70,78,79,80,81,83,90,91}
print('Two searches agree through',other,'including all translates')
print('Exact-span direct scan agrees through 35:',len(direct),'masks')
print('Reconstructed',len(rows),'price-one optimizers')
print('Normalized maxima through 128',len(load('maxdata')))
orient=load('orienthistory')
lo,hi=orient[0][0],orient[-1][0]
assert [x[0] for x in orient]==list(range(lo,hi+1)) and lo<=other+1
assert all(rank[n]==r for n,r,*_ in orient)
assert Counter(load('orientdata'))==Counter(row for row in load('maxdata') if lo<=row[0]<=hi)
assert all(sum(1 for j,_,_ in load('orientdata') if j==n)==q for n,r,q,*_ in orient)
print('Gap symmetry agrees for',lo,'through',hi)

