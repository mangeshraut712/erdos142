"""Rebuild only the external import closure of the selected Lean declarations.

Uses a clean checkout at the stated revision with public dependencies already
built. The output is private and separate from the checkout. Python 3.11+.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from pathlib import Path
from collections import defaultdict
from functools import cache
from hashlib import sha256
import heapq
import json
import os
import re
import subprocess
import sys
import time

REV = 'adc7f1241b42e322a6451854ab7e4b4c146bf78a'
MATH = 'd13f23b723b8a846827a245b89c10fc7d3f11612'
BASE = 'OAI.Combinatorics.Progressions.'
DEFAULT_ROOT = BASE+'Results.Conclusions'
if not __debug__:
    sys.exit("Keep assertions enabled.")

def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args],text=True).strip()

def collect(root):
    deps, paths = {}, {}
    for p in sorted((root/'OAI/Combinatorics/Progressions').rglob('*.lean')):
        mod='.'.join(p.relative_to(root).with_suffix('').parts)
        s=p.read_text()
        if re.search(r'\b(axiom|sorry|admit|native_decide|unsafe|run_cmd|implemented_by|ofReduceBool|ofReduceNat)\b|#eval',s):
            raise ValueError('Review declaration in '+mod)
        imports=re.findall(r'^(?:(?:public|private|meta) )*import (\S+)',s,re.M)
        assert all(x=='Mathlib' or x.startswith(('Mathlib.',BASE)) for x in imports), mod
        deps[mod] = sorted({x for x in imports if x.startswith(BASE)})
        paths[mod] = p.relative_to(root)
    assert len(paths)==4774
    return deps, paths

def trace(root,graph):
    @cache
    def depth(k):
        return 1+max((depth(j) for j in graph[k]),default=0)
    dist={}
    stack=[root]
    while stack:
        k=stack.pop()
        if k in dist:
            continue
        dist[k]=depth(k)
        stack.extend(graph[k])
    rev=defaultdict(set)
    for k in dist:
        for j in graph[k]:
            rev[j].add(k)
    @cache
    def rank(k):
        return 1+max((rank(j) for j in rev[k]),default=0)
    priority={k:rank(k) for k in dist}
    return dist,rev,priority

def run(args):
    src=args.openai.resolve()/'lean'
    lib=args.mathlib.resolve()
    work=args.out.resolve()
    assert git(src,'rev-parse','HEAD')==REV
    assert not git(src,'status','--porcelain','--','OAI/Combinatorics/Progressions')
    assert git(lib,'rev-parse','HEAD')==MATH
    version=subprocess.check_output(['lean','--version'],text=True).strip()
    print(version,flush=True)
    assert '4.34.1' in version
    graph,paths=collect(src)
    dist,rev,priority=trace(args.target,graph)
    print('Target',args.target,'files',len(dist),'depth',dist[args.target],flush=True)
    if args.describe:
        return
    artifacts=work/'lib'
    records=work/'logs'
    artifacts.mkdir(exist_ok=True,parents=True)
    records.mkdir(exist_ok=True,parents=True)
    def out(k):
        return artifacts/paths[k].with_suffix('.olean')
    mathpath=[str((lib/Path(q)).resolve()) for q in args.mathpath.read_text().strip().split(os.pathsep) if q]
    assert (lib/'.lake/build/lib/lean/Mathlib.olean').is_file()
    env=os.environ.copy()
    env['LEAN_PATH']=os.pathsep.join([str(artifacts)]+mathpath)
    env['LEAN_NUM_THREADS']=str(args.threads)
    (work/'leanpath.txt').write_text(env['LEAN_PATH']+'\n')
    abi=sha256((version+REV+MATH+'autoImplicit=false').encode()).hexdigest()
    def stamp(k):
        return records/(k+'.pass')
    done=set()
    for k in sorted(dist,key=dist.get):
        if (stamp(k).exists() and out(k).is_file() and all(j in done for j in graph[k])
            and stamp(k).read_text()==abi+' '+sha256(out(k).read_bytes()).hexdigest()):
            done.add(k)
        else:
            stamp(k).unlink(missing_ok=True)
    print('Resuming with',len(done),'checked modules',flush=True)
    def build(k):
        start=time.monotonic()
        o=out(k)
        o.parent.mkdir(exist_ok=True,parents=True)
        log=records/(k+'.log')
        with log.open('w') as f:
            rc=subprocess.run(['lean','-j'+str(args.threads),'-DautoImplicit=false',
                               '-o',str(o),str(paths[k])],cwd=src,env=env,
                              stdout=f,stderr=subprocess.STDOUT).returncode
        if rc or not o.is_file():
            raise RuntimeError(k+' exit '+str(rc)+'\n'+log.read_text()[-2400:])
        stamp(k).write_text(abi+' '+sha256(o.read_bytes()).hexdigest())
        return round(time.monotonic()-start,3)
    pending={k:len(set(graph[k])-done) for k in dist if k not in done}
    ready=[(-priority[k],k) for k in pending if not pending[k]]
    heapq.heapify(ready)
    running={}
    start=time.monotonic()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool, (work/'order.jsonl').open('a') as f:
        while ready or running:
            while ready and len(running)<args.jobs:
                _,k=heapq.heappop(ready)
                running[pool.submit(build,k)]=k
            for future in wait(running,return_when=FIRST_COMPLETED)[0]:
                k=running.pop(future)
                elapsed=future.result()
                done.add(k)
                f.write(json.dumps([k,elapsed])+'\n')
                f.flush()
                if len(done)<8 or len(done)%25==0 or k==args.target:
                    print(len(done),'of',len(dist),'after',round(time.monotonic()-start,1),'sec',k,flush=True)
                for j in rev[k]:
                    pending[j]-=1
                    if pending[j]==0:
                        heapq.heappush(ready,(-priority[j],j))
    assert args.target in done and len(done)==len(dist)
    print('Complete',len(done),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--openai',type=Path,default=Path('public-oai'))
    parser.add_argument('--mathlib',type=Path,default=Path('mathlib'))
    parser.add_argument('--mathpath',type=Path,default=Path('mathpath.txt'))
    parser.add_argument('--out',type=Path,default=Path('proof-build'))
    parser.add_argument('--target',default=DEFAULT_ROOT)
    parser.add_argument('--describe',action='store_true')
    parser.add_argument('--jobs',type=int,default=2)
    parser.add_argument('--threads',type=int,default=2)
    run(parser.parse_args())
