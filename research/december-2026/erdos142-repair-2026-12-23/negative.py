from pathlib import Path
from subprocess import run,PIPE
from tempfile import TemporaryDirectory
import resource
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
with TemporaryDirectory() as tmp:
    binary=tmp+'/test'
    run(['clang++','-std=c++17','-O2','-fsanitize=undefined','-fno-sanitize-recover=undefined','interval.cpp','-o',binary],check=True)
    for k in range(3,8):
        src=Path('front3' if k==3 else 'long'+str(k)).read_bytes()
        p=run([binary,str(k),'24'],input=src,stdout=PIPE,check=True)
        assert len(p.stdout.splitlines())==25-k
        print('UBSan complete',k,24)
    src=Path('front3').read_bytes()
    # 31 has the correct size and 4 triples. It is not optimal on [0,6).
    # Four is consistent with the previous minimum at size five.
    for new in [b'3 6 5 4 31',b'3 6 5 2 31']:
        data=src.replace(b'3 6 5 2 59',new)
        p=run([binary,'3','6'],input=data,stdout=PIPE,stderr=PIPE)
        assert p.returncode!=0 and b'Assertion' in p.stderr
        print(new,p.stderr[:145])
