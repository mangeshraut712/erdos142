from pathlib import Path
root=Path('scratch')
s=Path('Arrays.lean').read_text().splitlines()
sel=[x for x in s if any(x.startswith(f'def {n}{i} :') for n in ('data','pref') for i in [0,1,100,101,199,200])]
sel.append('def data (i k : Nat) := ((if i = 200 then data200 else if i = 199 then data199 else if i = 100 then data100 else data101) >>> (32*k)) % 4294967296')
sel.append('def pref (i k : Nat) := ((if i = 200 then pref200 else if i = 199 then pref199 else if i = 100 then pref100 else pref101) >>> (48*k)) % 281474976710656')
sel.append('end Signed.Profiles')
Path('Sample.lean').write_text('\n'.join([s[0]]+sel)+'\n')
Path('Preview.lean').write_text(Path('Knots.lean').read_text().replace('import Arrays','import Sample')+'''
open Signed.Profiles
theorem preview : (List.range 10).all (accepts 200) = true := by decide +kernel
#print axioms preview
''')
