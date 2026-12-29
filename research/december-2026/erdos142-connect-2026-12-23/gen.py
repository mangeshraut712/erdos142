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
print("""
pub branch : (i a b : ℕ) → i ≤ 1 → (i ≡ 0 → a ≤ b) → (i ≡ 1 → a ≤ b) → a ≤ b
branch i a b bit low high = grind (low,high)""")
statement('eight',8,3,1,1,4,0)
for g,c in [(2,16),(4,36),(6,60),(8,86),(10,114),(12,144),(16,208)]:
  statement('score'+str(g),17,3,g,1,c,4 if g<=4 else 0)
print("""
pub contact : (j g : ℕ) → j ≤ 17 →
  2 * j ≤ 16 + g → 4 * j ≤ 36 + g → 6 * j ≤ 60 + g →
  8 * j ≤ 86 + g → 10 * j ≤ 114 + g → 12 * j ≤ 144 + g →
  16 * j ≤ 208 + g → 18 * (j - 8) * (j - 8) ≤ 25 * g
contact j g atMost a b c d e f h =""")
for i in range(10):
    print('  '+('in ' if i else '')+'let a'+str(i)+' : j - 8 ≡ '+str(i)+' → 18 * (j - 8) * (j - 8) ≤ 25 * g =')
    print('    λ z. omega (ap (λ x. 18 * x * x) z)')
print('  in grind ('+', '.join('a'+str(i) for i in range(10))+')')
print("""
pub optimum : (j g : ℕ) →
  6 * j ≤ 60 + g → 8 * j ≤ 86 + g → 36 * j ≤ 378 + 5 * g
optimum j g a b = omega
""")
for g,c in [(1,11),(4,47),(5,60),(7,88),(10,133),(13,181)]:
    statement('fourAt'+str(g),17,4,g,1,c,4 if g==5 else 0)
print("""
pub fourPower : (j g : ℕ) → j ≤ 17 →
    j ≤ 11 + g → 4 * j ≤ 47 + g → 5 * j ≤ 60 + g →
    7 * j ≤ 88 + g → 10 * j ≤ 133 + g → 13 * j ≤ 181 + g →
    (j - 11) * (j - 11) ≤ g
fourPower j g top a b c d e f =""")
for i in range(7):
    print('  '+('in ' if i else '')+'let a'+str(i)+' : j - 11 ≡ '+str(i)+' → (j - 11) * (j - 11) ≤ g =')
    print('    λ z. omega (ap (λ x. x * x) z)')
print('  in grind ('+', '.join('a'+str(i) for i in range(7))+')')
print("""
pub fourRepair : (sites lost units : ℕ) →
  lost ≤ 1 → lost ≤ sites →
  (sites ≡ 0 → 8 ≤ units) →
  (sites ≡ 1 → lost ≡ 1 → 6 ≤ units) →
  8 + 4 * lost ≤ 8 * sites + units
fourRepair sites lost units single hit none one = grind (none,one)
""")
