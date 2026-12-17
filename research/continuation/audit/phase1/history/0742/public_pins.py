"""Compare the public OpenAI paper and Lean subtrees with the frozen local inputs.
With --fetch, only public code and references are requested. No private data leaves this host.
"""
import hashlib, json, os, sys, subprocess, pathlib, urllib.request, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
if not __debug__: raise SystemExit('enable assertions')
here = Path(__file__).resolve().parent
repo = here.parents[3]
pub = repo / ".verification-runs/dec13-prize/external/public-oai"
out = here / "public"
old = "adc7f1241b42e322a6451854ab7e4b4c146bf78a"
new = "0a7d702ba75db81ba09de7600adeefcd637588c1"
paper = "preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026"
lean = "lean/OAI/Combinatorics/Progressions"
fetch = '--fetch' in sys.argv
def get(url, target):
    if not target.exists():
        if not fetch: raise FileNotFoundError(str(target))
        target.parent.mkdir(parents=True,exist_ok=True)
        for i in range(4):
            try:
                with urllib.request.urlopen(url,timeout=30) as response:
                    data=response.read()
                break
            except OSError as ex:
                if i==3: raise
                time.sleep(i+1)
        with target.open('xb') as f: f.write(data)
    return target.read_bytes()
def git(*a):
    return subprocess.check_output(['git','-C',str(pub),*a], env={**os.environ, "GIT_NO_LAZY_FETCH":"1", "GIT_OPTIONAL_LOCKS":"0"}).decode().strip()
def tree(rev):
    return json.loads(get('https://api.github.com/repos/openai/math/git/trees/'+rev,out/('tree-'+rev+'.json')))
def check_tree(path):
    sha=new
    for component in path.split('/'):
        info=tree(sha)
        assert not info["truncated"]
        sha=next(x["sha"] for x in info["tree"] if x["path"]==component)
    print(path, "pinned",git("rev-parse",old+":"+path),"current",sha, 'same' if git("rev-parse",old+":"+path)==sha else 'CHANGED', flush=True)
    return sha
def get_tex(row):
    head,path=row.split('\t')
    sha=head.split()[2]
    name=path[len(paper)+1:]
    data=get('https://raw.githubusercontent.com/openai/math/'+old+'/'+path, out/name)
    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==sha, path
    return sha, name, len(data)
if __name__=='__main__':
    assert git('rev-parse','HEAD')==old
    if '--sources' in sys.argv:
        ls=git('ls-tree','-r',old,'--',paper).splitlines()
        rows=[row for row in ls if row.endswith(('.tex','.md'))]
        results=list(ThreadPoolExecutor(max_workers=3).map(get_tex,rows))
        print(len(results),'public paper source blobs verified',sum(r[2] for r in results),'bytes')
    else:
        print(f'Comparing {new} with {old}')
        for path in [lean, paper, 'lean/docs/159.md']:
            check_tree(path)
