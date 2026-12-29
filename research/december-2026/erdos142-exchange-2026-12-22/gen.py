from pathlib import Path
import sys
from itertools import combinations
def statement(name,n,k,g,h,c,depth):
    rows=[t for t in combinations(range(n),k) if len(set(b-a for a,b in zip(t,t[1:])))==1]
    v=[f'u{i}' for i in range(n)];p=[f'l{i}' for i in range(len(rows))]
    print('\npub '+name+' : ('+' '.join(v+p)+' : ℕ) →')
    print('   '+' → '.join(i+' ≤ 1' for i in v)+' →')
    for j,e in enumerate(rows):
        print('   '+' + '.join(v[i] for i in e)+' ≤ '+str(k-1)+' + '+p[j]+' →')
    left=str(g)+' * ('+' + '.join(v)+')'
    right=str(c)+' + '+str(h)+' * ('+' + '.join(p)+')'
    print('   '+left+' ≤ '+right)
    print(name+' '+' '.join(v+p+['b'+str(j) for j in range(n)]+['h'+str(j) for j in range(len(rows))])+' =')
    order=[9,8,10,6,12,7,11,5,13,4,14,2,16] if n==19 else [5,6,4,7,3,8,2,9,1,0]
    def tree(k,Z):
        if k==depth:
            hs=['b'+str(i) for i in range(n) if i not in order[:k]]+['c'+str(i) for i in order[:k]]+['h'+str(i) for i,e in enumerate(rows) if not Z.intersection(e)]
            return 'omega only ('+', '.join(hs)+')'
        i=order[k]
        return f'branch u{i} ({left}) ({right}) b{i}\n'+f' (λ c{i}. '+tree(k+1,Z|{i})+')\n'+f' (λ c{i}. '+tree(k+1,Z)+')'
    print('   '+tree(0,set()))
print("""
pub branch : (i a b : ℕ) → i ≤ 1 → (i ≡ 0 → a ≤ b) → (i ≡ 1 → a ≤ b) → a ≤ b
branch i a b bit low high = grind (low,high)""")
for (name,n,g,h,c),depth in zip([('ten',10,3,2,16),('rankTwelve',12,1,1,6),('middle',12,4,1,29),('top',12,8,1,68)],map(int,sys.argv[1:])):
    statement(name,n,3,g,h,c,depth)
