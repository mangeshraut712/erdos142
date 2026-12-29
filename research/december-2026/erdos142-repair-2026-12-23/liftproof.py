from pathlib import Path
from cases import data,weighted
from catalog import bits
print(Path('src/Lift.antt').read_text())
L=data(7)[49]
B=554084599824127
for i,(g,x) in enumerate(L):
    name='cubic'+str(i)
    lhs=390+89*i;rhs=89*43
    eq='a + 89 * 43 ≡ 390 + 89 * '+str(i) if lhs>=rhs else '390 + 89 * '+str(i)+' < 89 * 43 → a ≡ 0'
    arg='eq' if lhs>=rhs else 'small eq'
    print(f"""pub {name} : (g a : ℕ) → {g} ≤ g → {eq} →
    a * a * a ≤ 27 * 13 * 13 * 1000 * g
{name} g a lower {arg} =
    let p : a ≡ {max(lhs-rhs,0)} = omega
    in omega (ap (λ x. x * x * x) p)
""")
for t,E,H in weighted(7,49,B,49,True):
    if t%7:continue
    W=[(x,int(20*w)) for A in (E,H) for x,w in A.items()]
    assert all((20*w).denominator==1 for A in (E,H) for w in A.values())
    name='single'+str(t)
    z=['z'+str(i) for i in range(len(W))]
    cost=178+sum(w for x,w in W if x&2==0)-260
    print(f'pub raw{t} : 20 * 13 * 3 < 2 * ('+' + '.join(str(int(w*20)) for w in H.values())+')')
    print(f'raw{t} = omega')
    print(f'pub {name} : ('+' '.join(z)+' : ℕ) →')
    for j,(x,w) in enumerate(W):
        print('   '+' → '.join(f'{z[j]} ≤ {int(i!=1)}' for i in bits(x))+' →')
    print('   178 + '+' + '.join(f'{w} * z{j}' for j,(x,w) in enumerate(W))+f' ≤ 260 + {cost}')
    print(name+' '+' '.join(z+['h'+str(i) for i in range(7*len(W))])+' = omega\n')
