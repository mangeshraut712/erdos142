"""Each change must make the affected arithmetic proof fail to check."""
from pathlib import Path
import tempfile, subprocess, shutil, re
src=Path('src/Orbit.antt').read_text()
cases=[
 ('multiplicity','2 ≤ h','1 ≤ h'),
 ('fold','count ≤ N * (e + w)','count ≤ N * (e + w) + 1'),
 ('foldPack','16 * N * den * k * f','15 * N * den * k * f'),
 ('uniquePeriod','3 * N ≤ 4 * P','N ≤ 4 * P'),
 ('parity','p ≡ 2 * h + 1','p ≡ 2 * h'),
 ('replacement','(x + v ≡ c + c → 1 ≤ 0)','(x + v ≡ c + c → 0 ≤ 1)'),
 ('inner','a ≤ 2 → b ≤ 2','a ≤ 3 → b ≤ 2'),
 ('supply','5 * b ≤ 4 * (d + a)','4 * b ≤ 4 * (d + a)'),
 ('robust','e + 8 * D','e + 7 * D'),
 ('contact','old ≤ e →','old ≤ e + 1 →'),
 ('packing','3 * den * M * e ≤','4 * den * M * e ≤'),
 ('packing','d * cut + w ≤','d * cut ≤'),
 ('crowded','8 * b * b * D + eU','7 * b * b * D + eU'),
 ('largePacking','24 * b * b * f','23 * b * b * f')]
for name,old,new in cases:
    start=src.index('pub '+name+' :')
    end=src.find('\npub ',start+1)
    if end<0: end=len(src)
    assert old in src[start:end]
    with tempfile.TemporaryDirectory() as path:
        q=Path(path)
        shutil.copy('antt-project.json',q)
        shutil.copytree('src',q/'src')
        (q/'src/Orbit.antt').write_text(src[:start]+src[start:].replace(old,new,1))
        a=subprocess.run(['antt','check','--no-cache','src'],cwd=q,capture_output=True,text=True,timeout=60)
        log=a.stdout+a.stderr
        print(name,old,'=>',new, 'exit',a.returncode, log[:220].strip(),flush=True)
        assert a.returncode!=0 and 'Orbit.antt' in log and ('TacticRefused' in log or 'NoProofFound' in log)
        pos=re.search(r'Orbit.antt:(\d+):',log)
        assert pos and src[:start].count('\n') < int(pos[1]) <= src[:end].count('\n')+1
