"""Each edit must fail in the proof of its stated lemma."""
import re, subprocess, shutil, tempfile
from pathlib import Path
src=Path('src/Rows.antt').read_text()
cases=[
 ('replica','2 * copies * gain','3 * copies * gain'),
 ('residual','2 * l * gap','3 * l * gap'),
 ('fourReps','e < 4 * R','e < 5 * R'),
 ('projectCount','4 * m * T','3 * m * T'),
 ('maximalPacking','12 * selected','11 * selected'),
 ('halfSources','m ≤ 4 * h','m ≤ 3 * h'),
 ('avoidPairs','0 < avoid','1 < avoid'),
 ('rounds','2 * (k * n * m)','3 * (k * n * m)'),
 ('linearTerm','2 * l * gap','3 * l * gap'),
 ('repair','Q * e ≤ Q * inner','Q * e + 1 ≤ Q * inner'),
 ('cap','≤ k * Q * (met','+ 1 ≤ k * Q * (met'),
 ('matchTest','lost < e','lost ≤ e'),
 ('gain','+ H * e','+ 2 * H * e'),
 ('growth','y * (x ^ suc n)','2 * y * (x ^ suc n)'),
 ('exactCost','Q * loss ≡','2 * Q * loss ≡'),
 ('twoGaps','y + M * r + c','y + 2 * M * r + c'),
 ('combine','scale * e + win * old','scale * e + 2 * win * old'),
 ('relative','W ≤ e → e ≤ 2 * inner','W ≤ e → e ≤ 1 * inner'),
 ('signedBlock','p * (2 * j)','p * (3 * j)'),
 ('largerRadius','2 * A + L','3 * A + L'),
 ('parallel','a + d ≡ b + c','a + d ≡ b + c + 1'),
 ('notLarge','≤ 5 * n * n','≤ 4 * n * n'),
 ('modeDouble','2 * missedA','3 * missedA'),
 ('majority','3 * bad','2 * bad'),
 ('changed','3 * k * bad','2 * k * bad'),
 ('singleHeight','u ≤ v + 1','u ≤ v + 0'),
 ('singleLower','v ≤ u + 1','v ≤ u + 0'),
 ('rowSize','4 * p * (trim + old) + m','4 * p * (trim + old) + 2 * m'),
 ('rowCount','reserve ≤ target','reserve + 1 ≤ target'),
 ('options','n + 1','n + 0'),
 ('linearBound','2 * outer ≤ 4 * fee','2 * outer ≤ 3 * fee'),
 ('slope','e ≤ 4 * r * fee','e ≤ 3 * r * fee'),
 ('largeMode','9 * fail < 2','8 * fail < 2'),
 ('boundedDouble','a (dbl t) ≡ 2 * a t','a (dbl t) ≡ 1 * a t'),
 ('modeWeight','2 * n * R ≤ 3 * fail','2 * n * R ≤ 2 * fail'),
 ('integerHeight','2 * A * e ≤ 2 * B * F','3 * A * e ≤ 2 * B * F'),
 ('heightSlope','4 * R * F','3 * R * F'),
 ('packHeight','2 * B * k + A','1 * B * k + A'),
 ('uniqueHeight','c * b < a * d','c * b ≤ a * d'),
 ('mark','bad ≤ N','bad + 1 ≤ N'),
 ('priceDrop','gain ≤ margin + charged','gain + 1 ≤ margin + charged'),
 ('packDrop','gain ≤ k * S + err','gain + 1 ≤ k * S + err'),
 ('localRepair','incident ≤ fee','incident ≤ fee + 1'),
 ('relativeDrop','→ gap * e ≤ err','→ gap * e + 1 ≤ err'),
 ('twentyThreeRepair','18 + 6 * lost','19 + 6 * lost'),
 ('twentyThreePower','8 * j ≤ 84','8 * j ≤ 83'),
 ('accumulate','productN n left * G zero ≤','productN n left * G zero + 1 ≤'),
 ('compareProduct','productN n left * s ≤','productN n left * s + 1 ≤'),
 ('keepRatio','a * s ≤ b * r','a * s ≤ b * r + 1'),
 ('halveLog','mass ≤ 2 * constant','mass ≤ 1 * constant'),
 ('rootBound','root ≤ C * scale','root + 1 ≤ C * scale'),
 ('terminal','surplus ≤ voutside','surplus + 1 ≤ voutside'),
 ('thirdSite','i * z + j * x','i * z + 2 * j * x'),
 ('thirdDistinct','i * x < i * y','i * x + 1 < i * y'),
 ('pairLoss','removed ≤ k * k * e','removed + 1 ≤ k * k * e'),
 ('fourAt1','11 + 1 * (l0','10 + 1 * (l0'),
 ('fourAt7','88 + 1 * (l0','87 + 1 * (l0'),
 ('fourRepair','8 + 4 * lost','9 + 4 * lost'),
 ('eight','4 + 1 * (l0','3 + 1 * (l0'),
 ('score8','86 + 1 * (l0','85 + 1 * (l0'),
 ('optimum','378 + 5 * g','377 + 5 * g')]
for name,old,new in cases:
    start=src.index('pub '+name+' :')
    end=src.find('\npub ',start+1)
    if end<0: end=len(src)
    assert old in src[start:end]
    with tempfile.TemporaryDirectory() as path:
        q=Path(path)
        shutil.copy('antt-project.json',q)
        shutil.copytree('src',q/'src')
        altered=src[start:end].replace(old,new,-1 if name in ('maximalPacking','projectCount','singleHeight','singleLower','heightSlope','twentyThreePower') else 1)
        (q/'src/Rows.antt').write_text(src[:start]+altered+src[end:])
        a=subprocess.run(['antt','check','--no-cache','src'],cwd=q,capture_output=True,text=True,timeout=60)
        log=a.stdout+a.stderr
        print(name,old,'=>',new, 'exit',a.returncode, log[:220].strip(),flush=True)
        assert a.returncode!=0 and 'Rows.antt' in log and ('TacticRefused' in log or 'NoProofFound' in log or 'TypeMismatch' in log)
        pos=re.search(r'Rows.antt:(\d+):',log)
        assert pos and src[:start].count('\n') < int(pos[1]) <= src[:end].count('\n')+1
