"""Each edit must fail in the proof of its stated lemma."""
import re, subprocess, shutil, tempfile
from pathlib import Path
src=Path('src/Price.antt').read_text()
cases=[
 ('support','d * (x ^ suc n) ≤','d * (x ^ suc n) + 1 ≤'),
 ('young','(n + 1) * x','(n + 2) * x'),
 ('converse','(z ^ n) * y *','(z ^ n) * y * 2 *'),
 ('separation','D ≤ v','D + 1 ≤ v'),
 ('endpoint','(j - r) * y ≤','(j - r) * y + 1 ≤'),
 ('endpointPower','a * y ≤','a * y ≤ 2 *'),
 ('binom2','+ n * x * x','+ 0 * x * x'),
 ('insertion','2 * D * d * s','1 * D * d * s'),
 ('tripleMean','27 * a','28 * a'),
 ('chord','19 * t','18 * t'),
 ('survival','19 * t','18 * t'),
 ('chordCost','qnum * E ≤','qnum * E ≤ 1 +'),
 ('slope','D * G ≤','D * G ≤ 2 *'),
 ('forcedOutside','y ≤ charge','y ≤ 1 + charge'),
 ('largeSurplus','4 * d * s','3 * d * s'),
 ('aggregate','T * S n y ≤','T * S n y + 1 ≤'),
 ('lift','15 * m * P','16 * m * P'),
 ('wraps','3 * v * m','4 * v * m'),
 ('wrapPacking','P ≤ Q * cap','P ≤ 2 * Q * cap'),
 ('part','g * (y ^ suc n) ≡','g * (y ^ suc n) ≡ 2 *'),
 ('anchor','e * (y ^ suc n) ≤','e * (y ^ suc n) ≤ 2 *'),
 ('remainder','s ≤ b','s ≤ 2 * b'),
 ('strideSum','f ≤ hits i','f ≤ 1 + hits i'),
 ('squareBound','2 * b ≤','1 * b ≤'),
 ('smallBound','1 ≤ g','0 ≤ g'),
 ('sameSide','2 * R ≤ 3 * V','2 * R ≤ 4 * V'),
 ('oneOver','2 * M ≤','1 * M ≤'),
 ('twoOver','2 * M ≤','1 * M ≤'),
 ('bothLow','2 * M ≤','1 * M ≤'),
 ('bothHigh','2 * M ≤','1 * M ≤'),
 ('diagonal','T ≤ M','T ≤ 2 * M'),
 ('sumPairs','2 * Z ≤','1 * Z ≤'),
 ('central','t ≤ parity','t ≤ 2 * parity'),
 ('thinLow','12 * r * m','8 * r * m'),
 ('thinHigh','m ≤ r + g','m ≤ r + 4 * g'),
 ('deficit','≡ m * (N - r)','≡ m * (N - r) + 1'),
 ('pathCount','2 * i + 1','2 * i + 2'),
 ('combine','a ≤ oddEven','a ≤ oddEven + 1'),
 ('threshold','z ≤ k * x','z ≤ k * x + 1'),
 ('shared','g ≤ r','g ≤ r + 1'),
 ('saturated','T * s ≤ k * a','T * s ≤ k * a + 1'),
 ('rounds','z ≤ k * r','z ≤ k * r + 1'),
 ('carry','u < T','u < 3 * T'),
 ('lowDigits','a + c ≡ 2 * b','a + c ≡ 2 * b + 1'),
 ('digitOrder','a < b','a ≤ b'),
 ('blockScore','E * m + (T + 2 * E)','E * m + (T + 3 * E)'),
 ('freeBlocks','4 * E ≤','3 * E ≤'),
 ('high8','22 + 1 * (l0','21 + 1 * (l0'),
 ('low8','138 + 27 * (l0','137 + 27 * (l0'),
 ('high19','189 + 1 * (l0','188 + 1 * (l0'),
 ('low19','1078 + 27 * (l0','1077 + 27 * (l0')]

for name,old,new in cases:
    start=src.index('pub '+name+' :')
    end=src.find('\npub ',start+1)
    if end<0: end=len(src)
    assert old in src[start:end]
    with tempfile.TemporaryDirectory() as path:
        q=Path(path)
        shutil.copy('antt-project.json',q)
        shutil.copytree('src',q/'src')
        altered=src[start:end].replace(old,new,-1 if name in ("low19","high19","insertion","part","anchor","largeSurplus","wraps","wrapPacking","slope") else 1)
        (q/'src/Price.antt').write_text(src[:start]+altered+src[end:])
        a=subprocess.run(['antt','check','--no-cache','src'],cwd=q,capture_output=True,text=True,timeout=60)
        log=a.stdout+a.stderr
        print(name,old,'=>',new, 'exit',a.returncode, log[:220].strip(),flush=True)
        assert a.returncode!=0 and 'Price.antt' in log and ('TacticRefused' in log or 'NoProofFound' in log)
        pos=re.search(r'Price.antt:(\d+):',log)
        assert pos and src[:start].count('\n') < int(pos[1]) <= src[:end].count('\n')+1
