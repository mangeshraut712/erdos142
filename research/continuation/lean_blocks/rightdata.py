"""Build per-panel integer witnesses. Lean recomputes every entry."""
from pathlib import Path
import re
from fractions import Fraction as F
import math
assert __debug__
src=Path('Supports.lean').read_text().split('def old : List Plane := [')[1].split(']')[0]
planes=[tuple(map(int,m)) for m in re.findall('⟨(-?\\d+),(-?\\d+),(-?\\d+)⟩',src)]
assert len(planes)==31
Path("OldData.lean").write_text("""namespace Signed.RightCost
structure Row where
  A : Int
  B : Int
  C : Int
def source : List Row := ["""+src+"""]
end Signed.RightCost
""")
base=[(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),(565,77),(580,61),(600,41),(620,22),(640,4),(645,0)]+[(i,0) for i in range(649,758,4)]
assert len(base)==40
def vertex(i,j):
    r,z=base[i]; a=1169*r-324000+1000*z+2000*j
    d=1414*a-436000000
    h=max([0]+[(A*10**6+B*r*1000+C*a-d*1000+999)//1000 for A,B,C in planes])
    return h,a*1000,d
def expected(t):
    # Exact cubic quadrature with the centroid and three permutations.
    s=0
    for p,weight in [((1,1,1),-27),((3,1,1),25),((1,3,1),25),((1,1,3),25)]:
        h,a,b=[F(sum(x*y for x,y in zip(p,q)),sum(p)*10**9) for q in zip(*t)]
        s+=weight*h*(278692-75628*a+1743*a*a+(1404124-50737*a)*(b+h/2)+396183*(b*b+b*h+h*h/3))
    return s*360*10**27/48
checks=[]
for i in range(39):
    x=0
    for k in range(56):
        l,u,m,v=vertex(i,k),vertex(i,k+1),vertex(i+1,k),vertex(i+1,k+1)
        x+=expected((l,u,m))+expected((u,m,v))
    assert x.denominator==1
    checks.append(int(x)*(base[i+1][0]-base[i][0]))
D=360*10**39
assert math.ceil(F(sum(checks)*10**15,D*16*562123))==103317
s=['import RightCost','namespace Signed.RightCost','set_option maxRecDepth 18000','set_option maxHeartbeats 80000000']
for i,v in enumerate(checks):
    s.append(f'theorem eq{i} : panel {i} = (true,{v}) := by decide +kernel')
s.extend(['def result : Bool × Nat :=','  '+(' :: '.join('panel '+str(i) for i in range(39))+' :: []').join(['let t := ','']),'  (t.all Prod.fst, (t.map Prod.snd).sum)',
 f'theorem totals : result = (true,{sum(checks)}) := by','  unfold result','  rw ['+','.join('eq'+str(i) for i in range(39))+']','  decide +kernel',
 '''theorem bound : result.1 = true ∧
    result.2 * 10^15 ≤ 103317*(360*10^39)*16*562123 ∧
    103317*116 ≤ 119848*100 := by
  rw [totals]
  decide +kernel
#print axioms bound
end Signed.RightCost'''])
Path('RightGrid.lean').write_text('\n'.join(s)+'\n')
print(sum(checks))
