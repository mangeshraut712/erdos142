from pathlib import Path
p=[262,324,390,461,534,608,682,753,822,890,951,1005,1053,1094,1129,1159,1184,1205,1223,1239,1243,1243]
def base(i,k):
 j,t=divmod(k,100)
 return 10*((100-t)*p[j]+t*p[j+1])+(1999-i)*(1999-k)//50
def prefix(f):
 v=[0]
 for k in range(2000): v.append(v[-1]+f(k))
 return v
def packed(v):
 return '0x'+''.join(f'{i:08x}' for i in reversed(v))
s='import Fast\nnamespace Signed.Fast\nset_option maxRecDepth 20000\nset_option maxHeartbeats 50000000\n'
for i in range(4):
 s+=f'def a{i} : Nat := {packed(prefix(lambda k:base(i,k)))}\n'
 s+=f'theorem t{i} : audit a{i} (NestedCheck.base {i}) = true := by decide +kernel\n'
Path("Bench.lean").write_text(s+"end Signed.Fast\n")
