"""Each edit must fail in the proof of its stated lemma."""
import re, subprocess, shutil, tempfile
from pathlib import Path
src=Path('src/Joint.antt').read_text()
cases=[
('unique21','1 + x0 + x5 + x15 + x20 ≤ 4','1 + x0 + x5 + x15 + x20 ≤ 5'),
('fixed21','v19 ≤ 4','v19 ≤ 3'),
('free21','v20 ≤ 9','v20 ≤ 8'),
('endpoint','2 * H * site','1 * H * site'),
('fractionRepair','D * (size + X)','D * size'),
('sparse','16 * price','15 * price'),
('alternating','2 * soft + 1','2 * soft'),
('surplus','(d - h)','(d - h + 1)'),
('contact','bad ≤ D * cap','bad ≤ D * cap + 1'),
('twoSites','2 * C + extra','1 * C + extra'),
('residual','H * u ≤','H * u + 1 ≤'),
('mixed','2 * H * site','1 * H * site'),
('cycleOnly','4 * (2 * sigma','3 * (2 * sigma'),
('oneLayer','gap ≤ 48 * y','gap ≤ 47 * y'),
('cliquePairs','5 ≤ 2 * a','6 ≤ 2 * a'),
('maskBound','2 * M * u + u','2 * M * u + 2 * u'),
('maskCost','2 * M * u + u','2 * M * u + 2 * u'),
('cutPair','a ≤ d','a ≤ d + 1'),
('cutUnary','a ≤ 1','a ≤ 2'),
('cutSingleton','a ≡ 0','a ≡ 1'),
('projected','+ over + slack','+ over + slack + 1'),
('cutRound','3 ≤ p + q','2 ≤ p + q'),
('cutZero','i ≤ 1','i ≤ 2'),
('fullRepair','2 * H * site','1 * H * site'),
('shortBound','8 * path','7 * path'),
('supports','3 * k * b','2 * k * b'),
('packedBoth','12 * k + 2','12 * k + 1'),
('interval9','≤ 10 + p0','≤ 9 + p0'),
('interval10','≤ 11 + p0','≤ 10 + p0'),
('interval17','16 + p0','15 + p0'),
('pair','2 ≤ l + r','3 ≤ l + r'),
('both','l ≤ 1','l ≤ 2'),
('core','a < 2','a ≤ 2'),
('forced','a ≤ r','a ≤ r + 1'),
('account','≡ S n w + S n over','≡ S n w + 1 + S n over'),
('tight','2 * p ≡ w →','2 * p ≡ w + 1 →'),
('partner','0 < w','0 ≤ w'),
('saturate','2 * 1','3 * 1'),
('doublePaid','1 ≤ x + y','0 ≤ x + y'),
('paid','W ≡ K','W ≡ K + 1'),
('original','2 * D * e ≤','1 * D * e ≤'),
('walk','v (suc i) + len i','v (suc i) + len i + 1'),
('opposite','truth ≤ flip + f','truth ≤ flip + f + 1'),
('direction','D ≤ a + b','D ≤ a + b + 1'),
('ball','4 * radius','3 * radius'),
('boundary','distance < radius','distance ≤ radius'),
('arcCost','1 ≤ count','0 ≤ count'),
('volume','3 * Z','2 * Z'),
('region','12 * R','11 * R'),
('convert','loss ≤ W + Z','loss ≤ W + Z + 1'),
('signed','D * (m + X) ≤ D * r','D * (m + X) ≤ D * r + 1'),
('anchor','2 * p + u','1 * p + u'),
('zeroCost','p + u) ≤ total','p + u) < total'),
('exchange','blocked ≤ neighbors','blocked ≤ neighbors + 1'),
('hall','free ≤ other','free ≤ other + 1'),
('regular','e ≡ n','e ≡ n + 1'),
('balance','2 * gain + paid ≡','2 * gain + paid + 1 ≡'),
('mass','e ≤ live + H * p','e ≤ live + H * p + 1'),
('repair','4 * H * d','3 * H * d'),
('long','L < terms','L < terms + 2'),
('obstruction','8 * slack','7 * slack'),
('packing','8 * k + 2','8 * k + 1'),
('kfour','3 ≤ n','4 ≤ n'),
('exactHalf','a + c ≡ den','a + c ≡ den + 1'),
('midpointSwitch','2 * u →','3 * u →')]
for name,old,new in cases:
    start=src.index('pub '+name+' :')
    end=src.find('\npub ',start+1)
    if end<0: end=len(src)
    assert old in src[start:end]
    with tempfile.TemporaryDirectory() as path:
        q=Path(path)
        shutil.copy('antt-project.json',q)
        shutil.copytree('src',q/'src')
        altered=src[start:end].replace(old,new,-1 if name=="interval17" else 1)
        if name=="free21":altered=altered.replace(") 9 h",") 8 h")
        (q/'src/Joint.antt').write_text(src[:start]+altered+src[end:])
        a=subprocess.run(['antt','check','--no-cache','src'],cwd=q,capture_output=True,text=True,timeout=60)
        log=a.stdout+a.stderr
        print(name,old,'=>',new, 'exit',a.returncode, log[:220].strip(),flush=True)
        assert a.returncode!=0 and 'Joint.antt' in log and ('TacticRefused' in log or 'NoProofFound' in log)
        pos=re.search(r'Joint.antt:(\d+):',log)
        assert pos and src[:start].count('\n') < int(pos[1]) <= src[:end].count('\n')+1
