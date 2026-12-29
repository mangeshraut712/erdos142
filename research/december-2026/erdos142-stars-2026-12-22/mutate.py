"""Each edit must fail in the proof of its stated lemma."""
import re, subprocess, shutil, tempfile
from pathlib import Path
src=Path('src/Stars.antt').read_text()
cases=[
('delete','retained + H * e ≤ m','retained + H * e ≤ 1 + m'),
('insert','v ≤ H * fresh','v < H * fresh'),
('margin','A + d ≤ B','A + d ≤ B + 1'),
('votes','kept + 4','kept + 3'),
('damage','A ≤ 2','A ≤ 3'),
('reject','v ≤ cap','v ≤ cap + 1'),
('omit','d + 2','d + 1'),
('extent','2 ≤ h','1 ≤ h'),
('retained','edges ≤ e','edges ≤ e + 1'),
('shrink','2 * k','1 * k'),
('transfer','count + edgeErr','count + edgeErr + 1'),
('nearOpt','H * trim ≤ R + left','H * trim ≤ R + left + 1'),
('balance','tests ≤ k * left + err','tests ≤ k * left + err + 1'),
('threeBins','3 * num','2 * num'),
('totalBins','3 * num * S','2 * num * S'),
('charged','≤ k * S n w','< k * S n w'),
('incidence','≡ k * S n w','≡ k * S n w + 1'),
('positive','predicted + 2','predicted + 1'),
('absolute','3 * err','2 * err'),
('finish','gap + err','gap'),
('ternary','i ≤ 1','i ≤ 2'),
('coverDigit','d < 4','d < 5'),
('guard','2 * l < base','2 * l ≤ base'),
('noHole','(2 * y) % q','(3 * y) % q'),
('endpoint','2 * t + 3','2 * t + 2'),
('intervalCount','4 * j','3 * j'),
('pointCost','d ≤ q + eps','d ≤ q + eps + 1'),
('carry','e ≤ 1','e ≤ 3'),
('roles','2 * a + d','3 * a + d'),
('packing','used ≤ 3','used ≤ 4'),
('projection','x + z ≡ 2','x + z ≡ 3'),
('pairLoss','≤ 2 + hits','≤ 1 + hits'),
('success','2 * overlap','1 * overlap'),
('sample','origin ≤ retained + b','origin ≤ retained + b + 1'),
('forced','2 ≤ k','1 ≤ k'),
('pairEstimate','size ≤ p * m + a','size ≤ p * m + a + 1'),
('excess','gap + err ≤','gap ≤'),
('pairWitness','hit + 3','hit + 2')]
for name,old,new in cases:
    start=src.index('pub '+name+' :')
    end=src.find('\npub ',start+1)
    if end<0: end=len(src)
    assert old in src[start:end]
    with tempfile.TemporaryDirectory() as path:
        q=Path(path)
        shutil.copy('antt-project.json',q)
        shutil.copytree('src',q/'src')
        (q/'src/Stars.antt').write_text(src[:start]+src[start:].replace(old,new,1))
        a=subprocess.run(['antt','check','--no-cache','src'],cwd=q,capture_output=True,text=True,timeout=60)
        log=a.stdout+a.stderr
        print(name,old,'=>',new, 'exit',a.returncode, log[:220].strip(),flush=True)
        assert a.returncode!=0 and 'Stars.antt' in log and ('TacticRefused' in log or 'NoProofFound' in log)
        pos=re.search(r'Stars.antt:(\d+):',log)
        assert pos and src[:start].count('\n') < int(pos[1]) <= src[:end].count('\n')+1
