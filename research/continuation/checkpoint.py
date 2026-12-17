"""Private in-run, content-addressed snapshots. No external calls except reading the local Git revision."""
import datetime as dt, sys, time, hashlib, json, os, pathlib, subprocess
from pathlib import Path
os.umask(0o077)
base=Path(__file__).resolve().parent
vault=base/'checkpoints'
data=vault/'blobs'
data.mkdir(exist_ok=True,parents=True)
sha=lambda b: hashlib.sha256(b).hexdigest()
def snapshot(note):
    entries={}
    excludes={'tmp','sources','__pycache__','.git','.lake','checkpoints','build','cache','venv','.venv','render','objects','scratch','deps','public'}
    keep={'.py','.sh','.lean','.cpp','.h','.tex','.md','.txt','.log','.csv','.tsv','.out','.rb','.sage','.toml','.json','.jsonl','.bib','.sty','.jl','.rs','.c','.pdf','.sum','.sha256'}
    for sub, dirs, files in os.walk(base):
        dirs[:]=sorted(x for x in dirs if x not in excludes and not (Path(sub)/x).is_symlink())
        for f in sorted(files):
            p=Path(sub)/f
            if p.is_symlink() or p.suffix.lower() not in keep: continue
            try:
                if p.stat().st_size>32*1024*1024: continue
                b=p.read_bytes()
            except FileNotFoundError: continue
            d=sha(b)
            q=data/d
            if not q.exists():
                t=data/(d+'.'+str(os.getpid())+'.part')
                t.write_bytes(b)
                if sha(t.read_bytes())!=d: raise ValueError(p)
                os.replace(t,q)
            entries[str(p.relative_to(base))]=d
    stamp=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ')
    root=subprocess.check_output(['git','-C',str(base),'rev-parse','HEAD'],text=True).strip()
    obj={'time_utc':stamp,'description':note,'base_revision':root,'files':entries}
    manifest=vault/(stamp+'.json')
    with manifest.open('x') as h: json.dump(obj,h,sort_keys=True,indent=2); h.write('\n')
    print(stamp,len(entries),note,flush=True)
def check(manifest):
    rows=json.loads(manifest.read_text())['files']
    for p,d in rows.items():
        if sha((data/d).read_bytes())!=d: raise ValueError(p)
    print('Verified',manifest.name,len(rows),'files')
if __name__=='__main__':
    if sys.argv[1:2]==['--run']:
        # First timed backup by 07:50 UTC, one per 29 minutes of this research run only.
        start=dt.datetime(2026,12,14,7,50,tzinfo=dt.timezone.utc).timestamp()
        end=dt.datetime(2026,12,15,7,20,tzinfo=dt.timezone.utc).timestamp()
        while start<time.time()-5: start+=1740
        while start<=end:
            if (vault/'STOP').exists(): break
            if time.time()>=start: snapshot('In-run source and evidence checkpoint'); start+=1740
            else: time.sleep(min(30,start-time.time()))
    elif sys.argv[1:2]==['--verify']:
        for p in sorted(vault.glob('*.json')): check(p)
    else: snapshot(' '.join(sys.argv[1:]) or 'Research checkpoint')
