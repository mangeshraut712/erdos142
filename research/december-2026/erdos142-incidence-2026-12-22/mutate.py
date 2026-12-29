"""Each edit must fail in the proof of its stated lemma."""
import re, subprocess, shutil, tempfile
from pathlib import Path
src=Path('src/Incidence.antt').read_text()
cases=[
('nine','≤ 21 +','≤ 20 +'),
('ten','≤ 11 +','≤ 10 +'),
('internalNine','right ≤ 3','right ≤ 4'),
('uniqueNine','3 * d < n','3 * d ≤ n'),
('uniqueNine','n < 6 * d','n ≤ 6 * d'),
('triangle','2 ≤ a','3 ≤ a'),
('half','c + a ≡ p','c + a ≡ 2 * p'),
('rows','≤ n * (m * bound)','< n * (m * bound)'),
('hit','link ≤ h','link ≤ h + 1'),
('group','≡ v\n','≡ v + 1\n'),
('expose','3 * D','2 * D'),
('localProduct','p 0 ≡ c','p 0 + 1 ≡ c'),
('localRatio','unit ≤ 2','unit ≤ 3'),
('ledger','H * S n y ≡','H * S n y + 1 ≡'),
('two','small ≤ k * g','small ≤ k * g + 1'),
('alone','small ≤ k * g','small ≤ k * g + 1'),
('threshold','left < j','left ≤ j'),
('average','≤ S n y + n','< S n y + n'),
('best','target < D','target ≤ D'),
('convert','m + X ≤ r + removed','m + X ≤ r + removed + 1'),
('gap','H * D * X + allowance','H * D * X + allowance + 1'),
('change','e + over + spare →','e + over + spare + 1 →'),
('outside','H ≤ d','H ≤ d + 1'),
('fork','4 * lp','3 * lp'),
('heavy','g * sel i ≤ y i','g * sel i ≤ y i + 1'),
('cycles','4 * num','3 * num'),
('digit','a ≤ 2','a ≤ 3'),
('parity','r ≤ 1','r ≤ 2'),
('clique','3 ≤ pairs','2 ≤ pairs'),
('factors','H ≤ 4','H ≤ 5'),
('maskBudget','used ≤ H','used ≤ H + 1'),
('model','M ≤ 5','M ≤ 6'),
('lift','z ≤ 4','z ≤ 5'),
('concatenate','a + b + 2 * z ≡','a + b + 1 + 2 * z ≡'),
('transfer','a + b + 2 * z ≡','a + b + 1 + 2 * z ≡'),
('expansion','count * per ≤ r','count * per ≤ r + 1'),
('rankBound','H * D * m + D * H * X','H * D * m + D * H * X + 1'),
('residual','s ≤ r + k * v','s ≤ r + k * v + 1'),
('residualCover','v ≤ y','v ≤ y + 1'),
('residualExcess','≤ 2 * D * H','≤ 1 * D * H')]
for name,old,new in cases:
    start=src.index('pub '+name+' :')
    end=src.find('\npub ',start+1)
    if end<0: end=len(src)
    assert old in src[start:end]
    with tempfile.TemporaryDirectory() as path:
        q=Path(path)
        shutil.copy('antt-project.json',q)
        shutil.copytree('src',q/'src')
        (q/'src/Incidence.antt').write_text(src[:start]+src[start:].replace(old,new,1))
        a=subprocess.run(['antt','check','--no-cache','src'],cwd=q,capture_output=True,text=True,timeout=60)
        log=a.stdout+a.stderr
        print(name,old,'=>',new, 'exit',a.returncode, log[:220].strip(),flush=True)
        assert a.returncode!=0 and 'Incidence.antt' in log and ('TacticRefused' in log or 'NoProofFound' in log)
        pos=re.search(r'Incidence.antt:(\d+):',log)
        assert pos and src[:start].count('\n') < int(pos[1]) <= src[:end].count('\n')+1
