"""Each edit must fail in the proof of its stated lemma."""
import re, subprocess, shutil, tempfile
from pathlib import Path
src=Path('src/Exchange.antt').read_text()
cases=[
 ('sparseSlope','4 * s ≤ K','1 * s ≤ K'),
 ('highStage','4 * B + 2 * (A + B)','3 * B + 2 * (A + B)'),
 ('geometricStep','≤ 8 * (A + B)','≤ 7 * (A + B)'),
 ('translateOverlap','2 * u ≤ both','3 * u ≤ both'),
 ('blockCount','M * u ≤ 4','M * u ≤ 2'),
 ('maskEdge','z ≤ 2','z ≤ 1'),
 ('maskVariance','+ n * N\n','+ n * N + 1\n'),
 ('largeStage','4 * b + 2 * (d * X + b)','3 * b + 2 * (d * X + b)'),
 ('largeBudget','g ≤ 4 * v * b','g ≤ 3 * v * b'),
 ('triangle','gap y z ≡ 2','gap y z ≡ 3'),
 ('flipSame','≡ gap u v','≡ 2 * gap u v'),
 ('exchange','2 * current + minus','2 * current + 1 + minus'),
 ('cubeClip','+ 6 * u','+ 7 * u'),
 ('curvature','(n + 3) * (n + 2)','(n + 4) * (n + 2)'),
 ('sharp','+ 2 * (n + 2) * p','+ 3 * (n + 2) * p'),
 ('quadraticCase','+ p * p * t * t','+ 2 * p * p * t * t'),
 ('signedCut','+ gap a b * gap a b','+ 2 * gap a b * gap a b'),
 ('birth','+ 2 * ((x','+ 3 * ((x'),
 ('repair','2 * cost ≤','1 * cost ≤'),
 ('shortPhi','2 * a * x ≤ b','1 * a * x ≤ b'),
 ('longPhi','≤ b * b +','≤ 0 * b * b +'),
 ('compare','born ≤ 3 *','born ≤ 2 *'),
 ('boundedSum','sumN n f ≤','sumN n f + 1 ≤'),
 ('ledger','4 * e + sites','3 * e + sites'),
 ('stage','4 * (1 + K)','3 * (1 + K)'),
 ('deletion','(8 * d + l)','(7 * d + l)'),
 ('slackPair','+ 5 * g','+ 4 * g'),
 ('mixed','M * u ≤ 4','M * u ≤ 3'),
 ('positiveSide','+ M * t ≤','+ 2 * M * t ≤'),
 ('negativeSide','M - t ≤','M - t + 1 ≤'),
 ('powerChord','t ≤ M','t ≤ M + 1'),
 ('powerPositive','≤ g * (B ^ n)','+ 1 ≤ g * (B ^ n)'),
 ('powerNegative','≤ g * (B ^ suc n)','+ 1 ≤ g * (B ^ suc n)'),
 ('clipNegative','D ≤ v','D ≤ 2 * v'),
 ('ten','16 + 2 * (l0','15 + 2 * (l0'),
 ('rankTwelve','6 + 1 * (l0','5 + 1 * (l0'),
 ('middle','29 + 1 * (l0','28 + 1 * (l0'),
 ('top','68 + 1 * (l0','67 + 1 * (l0')]

for name,old,new in cases:
    start=src.index('pub '+name+' :')
    end=src.find('\npub ',start+1)
    if end<0: end=len(src)
    assert old in src[start:end]
    with tempfile.TemporaryDirectory() as path:
        q=Path(path)
        shutil.copy('antt-project.json',q)
        shutil.copytree('src',q/'src')
        altered=src[start:end].replace(old,new,-1 if name in ("highStage","largeStage","stage","sharp","quadraticCase","cubeClip","signedCut") else 1)
        (q/'src/Exchange.antt').write_text(src[:start]+altered+src[end:])
        a=subprocess.run(['antt','check','--no-cache','src'],cwd=q,capture_output=True,text=True,timeout=60)
        log=a.stdout+a.stderr
        print(name,old,'=>',new, 'exit',a.returncode, log[:220].strip(),flush=True)
        assert a.returncode!=0 and 'Exchange.antt' in log and ('TacticRefused' in log or 'NoProofFound' in log)
        pos=re.search(r'Exchange.antt:(\d+):',log)
        assert pos and src[:start].count('\n') < int(pos[1]) <= src[:end].count('\n')+1
