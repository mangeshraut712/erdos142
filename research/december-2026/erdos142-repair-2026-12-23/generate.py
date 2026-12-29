"""Export all D=2 size inequalities and all 16 unfiltered bills."""
from fractions import Fraction as Q
from pathlib import Path
from recount import recalc,points,mask
from cases import data
print(Path('src/Rows.antt').read_text())
for k,n,B,p,q,name in [
 (3,49,555244782352511,90,11,'low'),
 (3,50,1110498154379391,17,2,'short'),
 (5,58,269634868012891631,85,6,'swap'),
 (3,50,1125897759883263,19,1,'grid')]:
    table=data(k)[n];m=B.bit_count();e=table[m][0]
    for j,(g,wit) in enumerate(table):
        # Every g is an input from a second algorithm. This conditional
        # implication uses a variable edge count and a variable positive part.
        f=name+'Size'+str(j)
        left=2*e*q+p*j;right=p*m
        print(f'\npub {f} : (h a : ℕ) → {g} ≤ h → ')
        if left>=right:
            print(f'   a + {p} * {m} ≡ 2 * {e} * {q} + {p} * {j} →')
        else:
            print(f'   2 * {e} * {q} + {p} * {j} < {p} * {m} → a ≡ 0 →')
        print(f'   a * a ≤ 4 * {e} * {q} * {q} * h')
        args='cap eq' if left>=right else 'cap small eq'
        print(f'{f} h a {args} =')
        print(f'   let part : a ≡ {max(left-right,0)} = omega')
        print('   in omega (ap (λ x. x * x) part)')
B=1125897759883263
for t in range(3,49,3):
    E,H=recalc(3,B,t,True)
    Z=mask(x for x in points(B) if x%3==2)
    W=sorted([(x,2) for x in E]+[(x,int(2*w)) for x,w in H.items()])
    a=int(2*sum(H.values()))
    assert sum(w for x,w in W if not x&Z)<=170
    name='allWords'+str(t)
    print(f'\npub raw{t} : 2 * 186 * 6932 < 10000 * ('+' + '.join(str(int(2*w)) for w in H.values())+')')
    print(f'raw{t} = omega')
    print(f'\npub {name} : ('+' '.join(f'l{i}' for i in range(len(W)))+' : ℕ) →')
    for i,(x,w) in enumerate(W):
        print('  '+' → '.join(f'l{i} ≤ {int(j%3!=2)}' for j in points(x))+' →')
    print('  2 * 19 * ('+' + '.join(str(int(j%3==2)) for j in points(B))+') + '+' + '.join(f'{w} * l{i}' for i,(x,w) in enumerate(W))+' ≤ 2 * 186 + 2 * 127')
    print(name+' '+' '.join(f'l{i}' for i in range(len(W)))+' '+' '.join(f'h{i}' for i in range(3*len(W)))+' = omega')
print("""
pub gridWorks : 1000 * 127 < 693 * 186
gridWorks = omega
""")
