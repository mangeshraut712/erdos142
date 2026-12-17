from pathlib import Path
import sys,json,math
sys.path.insert(0,'../certificates')
from gate_duals import OLD,GATES,DATA,claims
assert __debug__
def witness(xs):
 m=math.lcm(*(v for _,_,v in xs))
 return '('+str(m)+',['+','.join(f'({i},{u*(m//v)})' for i,u,v in xs)+'])'
pairs=list(zip(claims(),json.loads(DATA.read_text()),strict=True))
out=['import Support','namespace Signed','open Gate','noncomputable section',
'set_option maxRecDepth 8000','set_option maxHeartbeats 9000000',
'def old : List Plane := ['+',\n  '.join('⟨'+','.join(map(str,f))+'⟩' for _,fs in OLD for f in fs)+']']
pos=0
for k,planes in GATES:
 sub=pairs[pos:pos+18*len(planes)] # each row has 4 base tests, 12 right tests and 1 transfer
 group={}
 for idx in range(len(planes)):
    for j in range(17):
        (tag,_,_),co=pairs[pos];pos+=1
        if tag=='right':tag+=str(j-4)
        group.setdefault(tag,[]).append(witness(co))
 while pos<len(pairs) and pairs[pos][0][0]=='slope':pos+=1
 for label,form in [('ceiling',f'smallDomain (ceilingRow {k})'),('height','smallDomain heightRow'),('left','leftDomain leftRow')]:
    proof='['+',\n  '.join(group[label])+']'
    out.append(f'theorem {label}{k} : Gate.Valid (query table{k} {form}) :=\n  sound _ {proof} (by decide +kernel)')
 for seg in range(12):
    proof='['+',\n  '.join(group['right'+str(seg)])+']'
    out.append(f'theorem r{k}_{seg} : Gate.Valid (query table{k} (rightDomain old (segs[{seg}]\' (by decide))) above) :=\n  sound _ {proof} (by decide +kernel)')
 out.append(f'theorem support{k} : Bound old {k} (roof table{k}) := by\n  have e := boundRoof table{k} old {k} (by decide) ceiling{k} height{k} left{k}\n  norm_num at e\n  apply e\n  intro u hu\n  simp only [segs,List.mem_cons,List.not_mem_nil,or_false] at hu\n  rcases hu with '+'|'.join(['rfl']*12))
 for seg in range(12):out.append(f'  · exact r{k}_{seg}')
 out.append(f'#print axioms support{k}')
assert pos==len(pairs)
Path('Supports.lean').write_text('\n'.join(out+['end','end Signed'])+'\n')
