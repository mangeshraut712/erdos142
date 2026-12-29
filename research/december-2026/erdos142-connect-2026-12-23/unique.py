"""Certify the unique four-term optimizer and all repair minima at N=17."""
from itertools import permutations
from collections import Counter
import os
V=(0,1,2,4,5,7,9,11,12,14,15,16)
E=(5,7,9,11)
allSites=tuple(range(17))
old={(x,x+d,x+2*d,x+3*d):1 for d in range(1,6) for x in range(17-3*d)}
assert [k for k in old if set(k)<=set(V)]==[E]
assert len(old)==40
def form(v):
    return '('+' + '.join('u'+str(i) for i in v)+')'
def emit(name,v,weights,left,right,depth):
    q=list(weights)
    us=['u'+str(i) for i in v]
    ls=['l'+str(i) for i in range(len(weights))]
    bs=['b'+str(i) for i in v]
    hs=['h'+str(i) for i in range(len(weights))]
    print(f'\npub {name} : ('+' '.join(us+ls)+' : ℕ) →')
    print('   '+' → '.join(u+' ≤ 1' for u in us)+' →')
    for i,key in enumerate(q):print('   '+form(key)+f' ≤ 3 + l{i} →')
    print(f'   {left} ≤ {right}')
    print(name+' '+' '.join(us+ls+bs+hs)+' =')
    def process(level,zero):
        if level==depth:
            args=['b'+str(i) for i in v if i not in order[:level]]+['z'+str(i) for i in order[:level]]
            args+=['h'+str(i) for i,k in enumerate(q) if not zero.intersection(k)]
            return 'omega only ('+', '.join(args)+')'
        i=order[level]
        return (f'branch u{i} ({left}) ({right}) b{i}\n'
                f' (λ z{i}. '+process(level+1,zero|{i})+')\n'
                f' (λ z{i}. '+process(level+1,zero)+')')
    degree=Counter()
    for k,w in weights.items():
        for i in k:degree[i]+=w
    order=sorted(v,key=lambda x:(-degree[x],abs(x-8)))
    print('   '+process(0,set()))
def attainment(name,v,weights,S,score,mult):
    # The site values are given constants. Each indicator is at most each site.
    q=list(weights)
    print(f'\npub {name} : ('+' '.join(f'l{i}' for i in range(len(q)))+' : ℕ) →')
    for i,k in enumerate(q):
        print('   '+' → '.join(f'l{i} ≤ {int(x in S)}' for x in k)+' →')
    costs=' + '.join(f'{a} * l{i}' for i,a in enumerate(weights.values()))
    print(f'   {costs} + {score} ≤ {mult} * ('+' + '.join(str(int(j in S)) for j in v)+')')
    print(name+' '+' '.join(f'l{i}' for i in range(len(q)))+' '+' '.join(f'b{i}' for i in range(len(q)*4))+' = omega')
print("""from Prim.Native.Nat use ℕ, ◌+◌, ◌*◌, ◌≤◌
from std.Path use ◌≡◌
pub branch : (i a b : ℕ) → i ≤ 1 → (i ≡ 0 → a ≤ b) → (i ≡ 1 → a ≤ b) → a ≤ b
branch i a b bit low high = grind (low,high)""")
left='36 * '+form(allSites)+' + 12 + '+form(set(allSites)-set(V))
right='414 + 18 * ('+' + '.join('l'+str(i) for i in range(len(old)))+') + '+form(V)
emit('unique',allSites,old,left,right,int(os.environ.get('DEPTH','4')))
attainment('optimal',allSites,old,V,23,2)
print("""
pub strictGap : (m g inside outside : ℕ) →
  inside ≤ 12 →
  36 * m + 12 + outside ≤ 414 + 18 * g + inside →
  23 + g ≤ 2 * m → 12 + outside ≤ inside
strictGap m g inside outside cap slope best = omega""")
scores=[24,28,24,28,34,32,22,28,32,16,16,22,32,16,8,30]
W=[Counter({E:8}) for i in range(17)]
for word in permutations(V,4):
    if len(set(word)&set(E))>=2:continue
    u,v,w=[b-a for a,b in zip(word,word[1:])]
    if len({u,v,w})!=2:continue
    t=max(u,v,w)-min(u,v,w)
    if t<=16:W[t][tuple(sorted(word))]+=2 if u==w else 1
for t,target in enumerate(scores,1):
    weights=W[t]
    def cost(keep):
        return 16*(len(V)-len(keep))-8+sum(w for k,w in weights.items() if keep.issuperset(k))
    keep=min(({x for j,x in enumerate(V) if i>>j&1} for i in range(1<<len(V))),key=cost)
    assert cost(keep)==target
    print('\n-- Height',t,'minimum times eight',target,'retain',*sorted(keep))
    left='16 * '+form(V)+' + '+str(target)
    right='184 + '+' + '.join(f'{a} * l{i}' for i,a in enumerate(weights.values()))
    emit('minimum'+str(t),V,weights,left,right,0)
    attainment('witness'+str(t),V,weights,keep,184-target,16)
