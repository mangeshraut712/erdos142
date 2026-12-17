"""Kernel-check separate groups. Keep transcripts for resuming unchanged inputs."""
from pathlib import Path
import hashlib, concurrent.futures, subprocess, time, sys
def build(name):
  log=Path('logs')/(name+'.txt')
  digest=hashlib.sha256(b''.join(Path(k+'.lean').read_bytes() for k in ['Fast','Residues','Sums',name])).hexdigest()
  ok=Path('logs')/(name+'.ok')
  if '--fresh' not in sys.argv and ok.is_file() and ok.read_text()==digest and Path(name+'.olean').exists() and log.is_file() and 'does not depend on any axioms' in log.read_text():return
  t=time.monotonic()
  with log.open('w') as f:
    p=subprocess.run(['sh','run.sh',name],stdout=f,stderr=subprocess.STDOUT)
  data=log.read_text()
  if p.returncode or 'does not depend on any axioms' not in data or 'sorryAx' in data:
    raise RuntimeError(name+': '+data[:480])
  ok.write_text(digest)
  print(name,round(time.monotonic()-t,2),flush=True)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(2) as pool:
  list(pool.map(build,[f'Group{i:03d}' for i in range(28,400,12)]))
