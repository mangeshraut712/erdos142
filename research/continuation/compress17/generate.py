from itertools import product
def witness(coeff,z):
    return next(t for t in product(range(-1,2),repeat=len(coeff)) if sum(a*i for a,i in zip(coeff,t))+z==0)
print('import Mathlib.Tactic.Linarith\nimport Mathlib.Tactic.IntervalCases\nnamespace Compress')
for l in (2,3):
    for key in product([1,2],repeat=l):
        coeff=(key[0],-key[1]) if l==2 else (key[0],-2*key[1],key[2])
        m=2 if key[0]==key[-1]==2 else 1
        u=sum(map(abs,coeff))
        r=(8*u-1)//(7*m)
        name='case'+''.join(map(str,key))
        terms=' + '.join('('+str(c)+')*'+i for c,i in zip(coeff,'ijk'))
        constraints=' ∧ '.join('-1 ≤ '+i+' ∧ '+i+' ≤ 1' for i in 'ijk'[:l])
        print(f'theorem {name} (z : ℤ) (h : -8*{u} < 7*({m}*z) ∧ 7*({m}*z) < 8*{u}) :')
        print(f'    ∃ {" ".join("ijk"[:l])} : ℤ, {constraints} ∧ {m}*z + {terms} = 0 := by')
        print(f'  have lo : -{r} ≤ z := by omega\n  have hi : z ≤ {r} := by omega\n  interval_cases z')
        for i in range(-r,r+1):
            print('  · exact ⟨'+', '.join(map(str,witness(coeff,m*i)))+', by decide⟩')
        print('#print axioms '+name)
print('end Compress')
