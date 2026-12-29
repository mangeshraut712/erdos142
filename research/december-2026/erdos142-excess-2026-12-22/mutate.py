"""Each edit must fail in the proof of its stated lemma."""
import re, subprocess, shutil, tempfile
from pathlib import Path
src=Path('src/Excess.antt').read_text()
cases=[
('envelope','4 * r * r + 2','4 * r * r + 1'),
('units','10 * pos ≤ Q','9 * pos ≤ Q'),
('barrier','15 * H * m * U + P * e','15 * H * m * U + 2 * P * e'),
('toll','e ≤ 14 * b','e ≤ 13 * b'),
('ceiling','n ≤ 126 * m','n ≤ 125 * m'),
('freeTie','N * w ≤','0 * w ≤'),
('global','D ≤ T →','D ≤ T + 1 →'),
('global','T * d < R →','T * d + 1 < R →'),
('aggregate','R * S n U ≤','R * S n U + 1 ≤'),
('ordinary','(U + N * L * m) * e','(N * L * m) * e'),
('obstruction','b ≤ L * m * e','b ≤ L * m * e + 1'),
('few','8 * q * L * m','7 * q * L * m'),
('gapFold','clean + bad + gap','clean + bad'),
('nearOrdinary','N * (D + n * gap)','N * D'),
('coarse','2 * W + 4 * L','W + 4 * L'),
('fine','4 * L < d','4 * L ≤ d'),
('insertion','removed ≤ K * c','removed ≤ K * c + 1'),
('sampling','7 * R + gap','6 * R + gap'),
('claims','S n gain ≤ D * m','S n gain + 1 ≤ D * m'),
('clean','16 * H * c ≤ R','15 * H * c ≤ R'),
('quotient','3 * N ≤ 4 * P','2 * N ≤ 4 * P'),
('tail','16 * q * S n bad','15 * q * S n bad'),
('graphTail','32 * q * K * L','31 * q * K * L'),
('bound','g ≤ D * e','g ≤ D * e + D'),
('third','3 * x < N','x < N'),
('localRank','3 * r','2 * r'),
('allBlocks','3 * n * r ≤ R','2 * n * r ≤ R'),
('binary','x ≤ 1','x ≤ 2'),
('near','4 * L < P','3 * L < P'),
('patternCut','live ≤ L * w','live ≤ L * w + 1'),
('sheet','H * b * L ≤ D','H * b * L ≤ 2 * D'),
('affine','H * C + H * Q + H * V','H * C + H * Q'),
('hardPack','H * m ≤ 16 * k * f','H * m ≤ 15 * k * f'),
('editedRank','inside ≤ l','inside ≤ l + 1'),
('exchange','H * a ≤ fresh','H * a ≤ fresh + 1')]
for name,old,new in cases:
    start=src.index('pub '+name+' :')
    end=src.find('\npub ',start+1)
    if end<0: end=len(src)
    assert old in src[start:end]
    with tempfile.TemporaryDirectory() as path:
        q=Path(path)
        shutil.copy('antt-project.json',q)
        shutil.copytree('src',q/'src')
        (q/'src/Excess.antt').write_text(src[:start]+src[start:].replace(old,new,1))
        a=subprocess.run(['antt','check','--no-cache','src'],cwd=q,capture_output=True,text=True,timeout=60)
        log=a.stdout+a.stderr
        print(name,old,'=>',new, 'exit',a.returncode, log[:220].strip(),flush=True)
        assert a.returncode!=0 and 'Excess.antt' in log and ('TacticRefused' in log or 'NoProofFound' in log)
        pos=re.search(r'Excess.antt:(\d+):',log)
        assert pos and src[:start].count('\n') < int(pos[1]) <= src[:end].count('\n')+1
