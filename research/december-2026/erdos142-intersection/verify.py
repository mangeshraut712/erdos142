from pathlib import Path
from itertools import combinations
from ast import literal_eval
rows=Path('primes.log').read_text().splitlines()
assert [int(l.split()[0]) for l in rows]==[p for p in range(3,193,2) if all(p%i for i in range(2,p))]
bad=[]
for l in rows:
 if 'counterexample' in l:
  p,_,s=l.split(' ',2);p=int(p);bad.append(p)
  F=literal_eval(s.replace('frozenset',''))
  assert all(len(e)==3 and any((sum(e)-3*x)%p==0 for x in e) for e in F)
  assert all(a&b for a,b in combinations(F,2))
  assert all(any(not e.intersection(pair) for e in F) for pair in combinations(set().union(*F),2))
assert bad==[5,7,11,13,17,19,29,31]
print(len(rows),bad)
