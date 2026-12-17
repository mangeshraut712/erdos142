"""Extra private audit. Does not import a previous proof checker as an axiom."""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
import re,subprocess,tempfile,hashlib
assert __debug__
root=Path(__file__).resolve().parents[1]
src=root/'fresh_certificate'
lean=root/'lean_blocks/certificates/panels/lower/logs/experiment'
raw=int(re.search(r'^raw (\d+)',lean.read_text(),re.M)[1])
import array
data=(root/'behrend_review/replay/profile.txt').read_bytes()
assert array.array('q',map(int,data.split()+[b'802533767'])).tobytes()==(src/'tmp/profiles').read_bytes()
assert hashlib.sha256(data).hexdigest()=='c66100c93da1e10d3b763da3a3c18c734adb26a86d039604f8a61b811f6d3659'
with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as directory:
    tmp=Path(directory)
    source=(src/'cells.cpp').read_text()
    assert source.count('I value=')==1
    (tmp/'cross.cpp').write_text(source.replace('I value=', 'cout << "split " << (I)(total/1000000000000LL) << " " << (I)(total%1000000000000LL) << endl; I value='))
    subprocess.run(['clang++','-std=c++17','-O3','-fsanitize=undefined','-fno-sanitize-recover=all',str(tmp/'cross.cpp'),'-o',str(tmp/'cross')],check=True)
    out=subprocess.check_output([str(tmp/'cross')],cwd=src,input=(src/'tmp/inputs').read_bytes()).decode()
    hi,lo=map(int,re.search(r'split (\d+) (\d+)',out).groups())
    assert hi*10**12+lo==raw
den=4000*10**12*64*562123001
threshold=(663671*den+10**9-1)//10**9
assert 663671==raw*10**9//den
print('raw matching Lean log',raw,'threshold',threshold,'slack',raw-threshold)
print('fractional excess',F(raw*10**9,den)-663671)
A=F(802533767,10**28)
mu=F(562123001,10**9)
assert 2**64*A>1 and mu/F(562123,10**6)==1+F(1,562123000)
print('block d sufficient via Bernoulli',64*562123000)
assert 742-F(6475,16)-F(1,2)-13==F(5181,16) and 901-270-13==618
getcontext().prec=38
for c in ('0.554993','0.559340','0.560340','0.560674001','0.562123','0.580517'):
    print(c,'base2',(-8*D(c).ln()/D(2).ln()).sqrt(),'ratio-1',D('0.562123')/D(c)-1)
for m in range(4,21,4):
    print(m,F(1,2)+F(1,m),F(1,2)+F(1,m)>mu)
assert all((2*h)%4==0 for h in [2]) and (0+2-2*1)%4==0
print('replay output agrees',(root/'priority17/replay.log').read_bytes()==(root/'fresh_review/replay.log').read_bytes())
