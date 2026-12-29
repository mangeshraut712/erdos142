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
    order=[9,8,10,6,12,7,11,5,13,4,14,2,16] if n>=17 else [5,6,4,7,3,8,2,9,1,0]
    def tree(k,Z):
        if k==depth:
            hs=['b'+str(i) for i in range(n) if i not in order[:k]]+['c'+str(i) for i in order[:k]]+['h'+str(i) for i,e in enumerate(rows) if not Z.intersection(e)]
            return 'omega only ('+', '.join(hs)+')'
        i=order[k]
        return f'branch u{i} ({left}) ({right}) b{i}\n'+f' (λ c{i}. '+tree(k+1,Z|{i})+')\n'+f' (λ c{i}. '+tree(k+1,Z)+')'
    print('   '+tree(0,set()))
print("from Prim.Native.Nat use ℕ, ◌+◌, ◌*◌, ◌≤◌, ◌-◌\nfrom std.Path use ap, ◌≡◌")
print("""
pub branch : (i a b : ℕ) → i ≤ 1 → (i ≡ 0 → a ≤ b) → (i ≡ 1 → a ≤ b) → a ≤ b
branch i a b bit low high = grind (low,high)""")
for n,pairs in [(23,[(1,9),(2,20),(4,44),(6,73),(8,105),(10,140),(13,196),(16,256)]),(24,[(2,20),(4,45),(5,60),(8,108),(10,144),(12,182),(15,242)])]:
    for g,c in pairs:
        statement('b'+str(n)+'t'+str(g),n,3,g,1,c,8 if (n,g) in [(23,4),(24,2),(24,4),(24,5)] else 6)
    rank=n-14
    num=n-19
    u='(j - %d)'%rank
    goal=f'{num} * {u} * {u} ≤ 9 * g'
    print(f'\npub quadratic{n} : (j g : ℕ) → j ≤ {n} →')
    for a,c in pairs:print(f'   {a} * j ≤ {c} + 1 * g →')
    print('   '+goal)
    print(f'quadratic{n} j g hi '+' '.join('s'+str(a) for a,c in pairs)+' =')
    for i in range(15):
        print('   '+('in ' if i else '')+f'let p{i} : {u} ≡ {i} → {goal} =')
        print(f'        λ z. omega (ap (λ x. {num} * x * x) z)')
    print('   in grind ('+', '.join(f'p{i}' for i in range(15))+')')
    rows=[t for t in combinations(range(n),3) if t[0]+t[2]==2*t[1]]
    v=[f'u{i}' for i in range(n)];p=[f'l{i}' for i in range(len(rows))]
    J='('+' + '.join(v)+')';G='('+' + '.join(p)+')'
    args=' '.join(v+p+[f'b{i}' for i in range(n)]+[f'h{i}' for i in range(len(rows))])
    print(f'\npub full{n} : ('+' '.join(v+p)+' : ℕ) →')
    print('   '+' → '.join(i+' ≤ 1' for i in v)+' →')
    for j,e in enumerate(rows):
        print('   '+' + '.join(v[i] for i in e)+' ≤ 2 + '+p[j]+' →')
    print('   '+goal.replace('j',J).replace('g',G))
    print(f'full{n} '+args+' =')
    print(f'   let u : {J} ≤ {n} = omega only ('+', '.join(f'b{i}' for i in range(n))+')')
    print(f'   in quadratic{n} {J} {G} u')
    for a,c in pairs:
        print(f'      (b{n}t{a} '+args+')')
