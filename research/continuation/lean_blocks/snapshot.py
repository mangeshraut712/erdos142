from pathlib import Path
import hashlib
import sys
p=Path('.')
file=Path(sys.argv[1])
files=[x for x in p.iterdir() if x.is_file() and (x.suffix in {'.lean','.md','.sh','.py'} or x.name=='build')]
files+=[Path(x) for x in ['../certificates/gates.json','../certificates/gate_duals.json','../certificates/gate_duals.py','../GATE_TABLE.tex','../audit/geometry/rim_witness.json','../fresh_volume/G.txt','../fresh_volume/D.txt','../behrend_review/replay/profile.txt','../../../output/erdos142_dec13/envelope/planes.json','../fresh_review/manifest.sha256']]
file.write_text(''.join(hashlib.sha256(x.read_bytes()).hexdigest()+'  '+str(x)+'\n' for x in sorted(files)))
print('saved',len(files),'sources and inputs')
