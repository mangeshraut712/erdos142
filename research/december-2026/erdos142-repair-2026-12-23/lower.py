from cert import tree,setup,bits
import sys
def stat(n,T,bound):
    B,v,D,e,F=setup(n)
    name='lower'+str(n)
    M=list(bits(B))
    z=['z'+str(i) for i in M]
    keys=sorted({x for t in T for x,w in F[t]})
    index={x:i for i,x in enumerate(keys)}
    aux=['l'+str(index[x]) for x in keys]
    print(f'\npub {name} : ('+' '.join(z+aux)+' : ℕ) →')
    print('   '+' → '.join(i+' ≤ 1' for i in z)+' →')
    for x in keys:print('   1 ≤ '+' + '.join(['z'+str(i) for i in bits(x)]+['l'+str(index[x])])+' →')
    for t in T:
        print('   '+str(v)+' * ('+' + '.join(z)+') + '+' + '.join(f'{w} * l{index[x]}' for x,w in F[t])+f' ≤ {bound-1+e*D} →')
    print('   1 ≤ 0')
    print(name+' '+' '.join(z+aux+['b'+str(i) for i in M]+['r'+str(index[x]) for x in keys]+['a'+str(t) for t in T])+' =')
    def walk(u):
        if len(u)>3:
            t,low,value,gain,Z,U=u
            args=['r'+str(index[x]) for x,w in F[t] if not x&Z]
            args+=['b'+str(i) if U>>i&1 else 'h'+str(i) for i in M if not (U>>i&1) or i in dict(gain)]
            args+=['a'+str(t)]
            return 'omega only ('+', '.join(args)+')'
        i,L,R=u
        return f'branch z{i} b{i}\n (λ h{i}. '+walk(L)+')\n (λ h'+str(i)+'. '+walk(R)+')'
    root,nodes=tree(n,T,bound)
    assert root
    print('   '+walk(root))
print("""from Prim.Native.Nat use ℕ, ◌+◌, ◌*◌, ◌≤◌, ◌<◌
from std.Path use ◌≡◌
pub branch : (i : ℕ) → i ≤ 1 → (i ≡ 1 → 1 ≤ 0) → (i ≡ 0 → 1 ≤ 0) → 1 ≤ 0
branch i bit high low = grind (low,high)""")
for n,T,bound in [(49,[15,17,47,48],694),(50,[49],67),(58,[47],382)]:
    if len(sys.argv)==1 or str(n) in sys.argv[1:]:stat(n,T,bound)

def upper(n,S,t,name):
    B,v,D,e,F=setup(n)
    Z=sum(1<<i for i in S)
    assert Z&B==Z
    V=list(bits(B))
    W=F[t]
    outside=[int(i not in S) for i in V]
    cost=v*len(S)-D*e+sum(w for x,w in W if not x&Z)
    print('--',n,t,*S,'cost',cost,'scale',D)
    print(f'pub {name} : ('+' '.join(f'l{i}' for i in range(len(W)))+' : ℕ) →')
    for i,(x,w) in enumerate(W):
        print('   '+' → '.join(f'l{i} ≤ {int(j not in S)}' for j in bits(x))+' →')
    print(f'   {v} * ('+' + '.join(str(1-b) for b in outside)+') + '+' + '.join(f'{w} * l{i}' for i,(x,w) in enumerate(W))+f' ≤ {cost+D*e}')
    print(name+' '+' '.join(f'l{i}' for i in range(len(W)))+' '+' '.join(f'h{i}' for i in range(sum(x.bit_count() for x,w in W)))+' = omega')
    return cost
if len(sys.argv)==1:
    certificates=[
      (49,'common',[4,15,35],range(1,49),694),
      (49,'early',[15,37],range(1,47),668),
      (49,'late',[6,17,43],[47,48],683),
      (50,'short',[17,35,44],range(1,50),69),
      (50,'common',[6,33,38,44],range(1,50),67),
      (58,'swap',[12,25,46],[47],382)]
    for n,tag,S,T,H in certificates:
        assert max(upper(n,S,t,tag+str(n)+'t'+str(t)) for t in T)==H

    print("""
pub logTwo : (z r : ℕ) → 0 < r → 693 * r < 1000 * z → 10000 * z < 6932 * r →
    683 * r + 1 ≤ 22 * 45 * z
logTwo z r pos low high = omega
pub commonFails : (z r : ℕ) → 0 < r → 10000 * z < 6932 * r →
    22 * 45 * z < 694 * r
commonFails z r pos high = omega
pub commonWorks : (z r : ℕ) → 0 < r → 693 * r < 1000 * z →
    69 * r < 2 * 51 * z
commonWorks z r pos low = omega
pub swapWorks : (z r : ℕ) → 0 < r → 693 * r < 1000 * z →
    382 * r < 6 * 46 * 2 * z
swapWorks z r pos low = omega
pub firstFails : (z r : ℕ) → 0 < r → 10000 * z < 6932 * r →
    6 * 46 * 2 * z < 383 * r
firstFails z r pos high = omega
""")
